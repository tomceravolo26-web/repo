"""Render cinematográfico (v5): spec de cenas -> cenas via CINE (2 processos) -> transições -> áudio (voz, trilha com ducking, efeitos) -> legenda elegante -> MP4.
Uso: python3 render_v5.py <episodio_dir> <spec.py> <saida_sem_ext> [--only id1,id2] [--preview]"""
import os, sys, json, re, importlib.util, subprocess, shutil
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cine

FPS = 30
def sh(cmd):
    r = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if r.returncode: raise SystemExit("ERRO:\n" + " ".join(cmd)[:500] + "\n" + r.stderr[-2000:])
def dur_of(p): return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]).decode())

SUBS_DEFAULT = {"font": "Inter SemiBold", "size": 58, "primary": "&H00F4F1F4", "accent": "&H4BA8D6", "outline": "&H00140C08", "margin_v": 62, "max_chars": 38,
                "keywords": r"(\b(?:aluguel|royalt(?:y|ies)|bilhões|milhões|lucro|receita|dois terços|vinte anos|franqueados?|McDonald's)\b)"}
STYLE = dict(SUBS_DEFAULT)
def load_spec(path):
    sp = importlib.util.spec_from_file_location("spec", path); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    STYLE.update(getattr(m, "SUBS", {}))   # cada episódio pode definir a própria tipografia/cores da legenda
    return m.scenes

import unicodedata
def _n(w):
    w = unicodedata.normalize("NFD", str(w).lower()); return re.sub(r"[^a-z0-9%]", "", "".join(c for c in w if unicodedata.category(c) != "Mn"))

def resolve(obj, mark, markw=None):
    if isinstance(obj, list):
        if len(obj) == 4 and obj[0] == "s" and isinstance(obj[1], int): return mark(obj[1], obj[2]) + obj[3]
        if len(obj) == 5 and obj[0] == "w" and isinstance(obj[1], int) and markw: return markw(obj[1], obj[2], obj[3]) + obj[4]
        return [resolve(x, mark, markw) for x in obj]
    if isinstance(obj, dict): return {k: resolve(v, mark, markw) for k, v in obj.items()}
    return obj

def timeline(scenes, timing, narr_dur, tail=2.5):
    _sent = {(x["para"], x["sent"]): x for x in timing["sentences"]}
    class _S(dict):                              # frase pulada na gravação: usa a frase gravada mais próxima antes dela
        def __missing__(self, k):
            prev = [x for x in _sent if x <= k]; key = max(prev) if prev else min(_sent)
            print(f"AVISO: frase {k} não está na narração; usando {key}", file=sys.stderr); return _sent[key]
    sent = _S(_sent)
    shift, cuts, out = 0.0, [], []
    for i, s in enumerate(scenes):
        if "insert" in s:
            nxt = next(x for x in scenes[i + 1:] if "start" in x)
            nt = sent[tuple(nxt["start"])]["start"] - 0.25
            cuts.append((nt, s["insert"])); s["_t0"] = nt + shift; shift += s["insert"]
        else:
            s["_t0"] = 0.0 if not out else sent[tuple(s["start"])]["start"] + shift - 0.18
        s["_shift"] = shift if "insert" not in s else None
        out.append(s)
    total = narr_dur + shift + tail
    for i, s in enumerate(out): s["dur"] = (out[i + 1]["_t0"] if i + 1 < len(out) else total) - s["_t0"]
    # resolve marcadores relativos à cena
    for s in out:
        sh_ = s["_shift"] if s["_shift"] is not None else 0
        def mark(p, q, s=s, sh_=sh_):
            cut_before = sum(d for (nt, d) in cuts if nt <= sent[(p, q)]["start"])
            return sent[(p, q)]["start"] + cut_before - s["_t0"]
        def markw(p, q, palavra, s=s):          # W(p, s, "palavra"): o instante em que a palavra é dita
            x = sent[(p, q)]; base = mark(p, q)
            alvo = _n(palavra)
            for w in x.get("words", []):
                nw = _n(w["w"])
                if nw.startswith(alvo) or (len(nw) >= 4 and alvo.startswith(nw)): return base + (w["start"] - x["start"])
            txt = x["text"]; i = _n(txt.replace(" ", "|")).find(alvo)   # voz sintética: estimativa pela posição no texto
            frac = (len(_n(txt[:max(0, txt.lower().find(palavra.lower()))])) / max(1, len(_n(txt)))) if palavra.lower() in txt.lower() else 0
            return base + frac * (x["end"] - x["start"])
        for k in ("layers", "camera", "flash", "sfx_at"):
            if k in s: s[k] = resolve(s[k], mark, markw)
        for L in s.get("layers", []):
            if "counter" in L and isinstance(L["counter"]["fmt"], str): L["counter"]["fmt"] = L["counter"]["fmt"]
    return out, cuts, total

def _render_one(args):
    spec_path, idx, root, work, preset = args
    scenes = json.load(open(spec_path))
    s = scenes[idx]
    for L in s.get("layers", []):
        if "counter" in L: L["counter"]["fmt"] = eval(L["counter"]["fmt"])
    out = f"{work}/sc{idx:03d}.mp4"
    cine.render_scene(s, root, out, extra=1.0, preset=preset)
    return out

TRD = {"cut": .04, "fade": .5, "dissolve": .7, "fadeblack": .8, "fadewhite": .5, "hblur": .45, "smoothleft": .6, "smoothup": .6, "wiperight": .6, "zoomin": .7, "circleopen": .8}

def assemble(ep, spec_py, outbase, only=None, preview=False, skip_render=False):
    SP = load_spec(spec_py)
    AD = STYLE.get("audio_dir", "03_AUDIO"); TAG = STYLE.get("tag", "")   # Shorts: pasta de áudio e cache próprios
    T = json.load(open(os.path.join(ep, AD, "timing.json")))
    narr = os.path.join(ep, AD, "narracao.wav"); nd = dur_of(narr)
    scenes, cuts, total = timeline(SP, T, nd, STYLE.get("tail", 2.5))
    work = f"/tmp/v5_{os.path.basename(ep)}{TAG}"; os.makedirs(work, exist_ok=True)
    jpath = f"{work}/scenes.json"; json.dump(scenes, open(jpath, "w"), ensure_ascii=False, default=str)
    idxs = [i for i, s in enumerate(scenes) if not only or s["id"] in only]
    if not skip_render:
     with Pool(2) as pool:
         for o in pool.imap_unordered(_render_one, [(jpath, i, ep, work, "ultrafast" if preview else "veryfast") for i in idxs]): print("ok", os.path.basename(o), flush=True)
    if only: return
    # transições: grupos que quebram em cortes secos, depois concat
    clips = [f"{work}/sc{i:03d}.mp4" for i in range(len(scenes))]
    groups, cur = [], []
    for i in range(len(scenes)):
        if cur and len(cur) >= 8 and scenes[i].get("trans", "cut") == "cut": groups.append(cur); cur = []
        cur.append(i)
    if cur: groups.append(cur)
    gfiles = []
    for g, ix in enumerate(groups):
        inp = sum([["-i", clips[i]] for i in ix], []); f = []; last = "[0:v]"; off = 0.0
        for k in range(1, len(ix)):
            i = ix[k]; off += scenes[i - 1]["dur"]; tr = scenes[i].get("trans", "cut"); td = TRD.get(tr, .5)
            typ = "fade" if tr in ("cut", "dissolve") else tr
            o = off - 0.02 if tr == "cut" else off - td / 2
            f.append(f"{last}[{k}:v]xfade=transition={typ}:duration={td:.3f}:offset={o:.3f}[x{k}]"); last = f"[x{k}]"
        gd = sum(scenes[i]["dur"] for i in ix)
        f.append(f"{last}trim=duration={gd:.4f},setpts=PTS-STARTPTS,format=yuv420p[v]")
        open(f"{work}/g{g}.txt", "w").write(";".join(f)); gf = f"{work}/g{g:02d}.mp4"
        sh(["ffmpeg", "-y", "-v", "error", "-threads", "2"] + inp + ["-filter_complex_script", f"{work}/g{g}.txt", "-map", "[v]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-r", str(FPS), gf]); gfiles.append(gf)
    open(f"{work}/list.txt", "w").writelines(f"file '{g}'\n" for g in gfiles)
    sh(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", f"{work}/list.txt", "-c", "copy", f"{work}/video.mp4"])
    # áudio
    parts, prev = [], 0.0
    for k, (nt, d) in enumerate(cuts):
        parts.append(f"[0]atrim={prev:.3f}:{nt:.3f},asetpts=PTS-STARTPTS[n{k}];aevalsrc=0:c=stereo:s=44100:d={d}[z{k}]"); prev = nt
    parts.append(f"[0]atrim={prev:.3f},asetpts=PTS-STARTPTS[n{len(cuts)}]")
    seq = "".join(f"[n{k}][z{k}]" for k in range(len(cuts))) + f"[n{len(cuts)}]"
    af = ";".join(parts) + f";{seq}concat=n={2*len(cuts)+1}:v=0:a=1,apad=whole_dur={total:.3f}[voz]"
    ain = ["-i", narr, "-i", os.path.join(ep, AD, "trilha.wav")]; idx = 2
    mus_db = STYLE.get("music_db", -15); labs = []
    sfxd = os.path.join(ep, AD)
    events = []
    for s in scenes:
        if s.get("sfx"): events.append((s["sfx"], s["_t0"] - (0.35 if s["sfx"] == "whoosh" else 0)))
        for nm, tt in s.get("sfx_at", []): events.append((nm, s["_t0"] + tt))
    for nm, at in events:
        vol = {"whoosh": -15, "hit": -12, "tick": -21, "riser": -18, "drop": -16, "paper": -17, "bell": -19}[nm]; ms = int(max(0, at) * 1000)
        ain += ["-i", os.path.join(sfxd, f"sfx_{nm}.wav")]; af += f";[{idx}]volume={vol}dB,adelay={ms}|{ms}[e{idx}]"; labs.append(f"[e{idx}]"); idx += 1
    af += (f";[voz]asplit=2[v1][v2];[1]volume={mus_db}dB,atrim=0:{total:.3f}[m0];[m0][v2]sidechaincompress=threshold=0.03:ratio=6:attack=40:release=700[md];"
           f"[v1][md]{''.join(labs)}amix=inputs={2+len(labs)}:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]")
    open(f"{work}/audio.txt", "w").write(af)
    sh(["ffmpeg", "-y", "-v", "error"] + ain + ["-filter_complex_script", f"{work}/audio.txt", "-map", "[a]", "-t", f"{total:.3f}", "-ac", "2", "-c:a", "aac", "-b:a", "192k", f"{work}/audio.m4a"])
    # legendas: SRT + ASS elegante (Inter SemiBold grande, sombra suave, palavras-chave em dourado)
    spell = {"Méc Dónalds": "McDonald's", "Méc Dónald": "McDonald", "Rêi Cróc": "Ray Kroc", "Cróc": "Kroc", "Ríchard": "Richard", "Morís": "Maurice",
             "Dés Plêins": "Des Plaines", "Chicágo": "Chicago", "Réri Sónenbórn": "Harry Sonneborn", "róialtis": "royalties", "róialti": "royalty"}
    subs = []                                   # (início, fim, texto, [(palavra, t0, t1)])
    spell.update(STYLE.get("spell", {}))
    for x in T["sentences"]:
        cb = sum(d for (nt, d) in cuts if nt <= x["start"])
        if x.get("words"):                      # gravação real (voz.py): blocos montados com os tempos de cada palavra
            ws = [(w["w"], w["start"] + cb, w["end"] + cb) for w in x["words"]]; cur = []
            for k, v in sorted(spell.items(), key=lambda kv: -len(kv[0].split())):   # grafia: funde as palavras da expressão num token só
                kk = k.split(); n = len(kk); i = 0
                while i + n <= len(ws):
                    seg = [re.sub(r"[,.:;!?…]+$", "", w[0]) for w in ws[i:i + n]]
                    if seg == kk:
                        tail = re.search(r"[,.:;!?…]+$", ws[i + n - 1][0]); ws[i:i + n] = [(v + (tail.group(0) if tail else ""), ws[i][1], ws[i + n - 1][2])]
                    i += 1
            for i, (w, t0, t1) in enumerate(ws):
                cur.append((w, t0, t1))
                txt_ = " ".join(c[0] for c in cur)
                if len(txt_) > STYLE["max_chars"] or (re.search(r"[,:;.!?]$", w) and len(cur) >= 3) or i == len(ws) - 1:
                    subs.append([cur[0][1], cur[-1][2], txt_, cur]); cur = []
            continue
        txt = x["text"]
        for k, v in spell.items(): txt = txt.replace(k, v)
        a, b = x["start"] + cb, x["end"] + cb
        words = txt.split(); chunks = []; cur = []
        for w_ in words:
            cur.append(w_)
            if len(" ".join(cur)) > STYLE["max_chars"] or (re.search(r"[,:;]$", w_) and len(cur) >= 4): chunks.append(" ".join(cur)); cur = []
        if cur: chunks.append(" ".join(cur))
        L_ = sum(len(c) for c in chunks); u = a
        for c in chunks:
            d = (b - a) * len(c) / L_; ws_ = c.split(); tot = sum(len(w) + 1 for w in ws_); acc = u; tl_ = []
            for w in ws_:
                dd = d * (len(w) + 1) / tot; tl_.append((w, acc, acc + dd)); acc += dd
            subs.append([u, u + d, c, tl_]); u += d
    subs.sort(key=lambda z: z[0])
    for i in range(len(subs) - 1):              # nada de buraco piscando entre blocos próximos, nem sobreposição
        gap = subs[i + 1][0] - subs[i][1]
        if 0 < gap < 0.35: subs[i][1] = subs[i + 1][0] - 0.02
        if gap < 0: subs[i][1] = subs[i + 1][0] - 0.02
    # posicionamento inteligente: mede o "conteúdo importante" (bordas e contraste) em cada faixa candidata no vídeo sem legenda
    import cv2
    cap = cv2.VideoCapture(f"{work}/video.mp4"); Wv, Hv = cine.W, cine.H
    base_y = Hv - STYLE["margin_v"]                                  # base da legenda padrão
    bh = int(STYLE["size"] * 2.6)                                    # altura de até 2 linhas
    if Hv > Wv: cands = {"baixo": base_y, "cima": 288 + bh + 20}      # vertical: dentro da zona segura das 3 redes
    else: cands = {"baixo": base_y, "cima": 70 + bh}
    def ocupacao(t, yb):
        cap.set(cv2.CAP_PROP_POS_MSEC, max(0, t) * 1000); ok, fr = cap.read()
        if not ok: return 0.0
        y0 = max(0, yb - bh); band = fr[y0:yb, int(Wv * .12):int(Wv * .88)]
        g = cv2.cvtColor(band, cv2.COLOR_BGR2GRAY); e = cv2.Canny(g, 60, 160)
        return float((e > 0).mean())
    posic = []
    for a, b, c, tl_ in subs:
        if STYLE.get("smart_pos", True) is False: posic.append("baixo"); continue
        oc = {k: max(ocupacao(t, y) for t in (a + .05, (a + b) / 2, b - .05)) for k, y in cands.items()}
        posic.append("cima" if oc["baixo"] > 0.035 and oc["cima"] < oc["baixo"] * 0.45 else "baixo")
    cap.release()
    for i in range(1, len(posic) - 1):          # evita pula-pula: bloco isolado segue os vizinhos
        if posic[i - 1] == posic[i + 1] != posic[i]: posic[i] = posic[i - 1]
    json.dump([{"t": round(a, 2), "texto": c, "posicao": p_} for (a, b, c, _), p_ in zip(subs, posic)], open(f"{work}/legendas_posicao.json", "w"), ensure_ascii=False, indent=0)
    def tsrt(t): h, r = divmod(max(0, t), 3600); m, s = divmod(r, 60); return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int((s-int(s))*1000):03d}"
    def tass(t): h, r = divmod(max(0, t), 3600); m, s = divmod(r, 60); return f"{int(h)}:{int(m):02d}:{s:05.2f}"
    with open(outbase + ".srt", "w") as fh:
        for n, (a, b, c, _) in enumerate(subs, 1): fh.write(f"{n}\n{tsrt(a)} --> {tsrt(b)}\n{c}\n\n")
    ass = f"{work}/s.ass"
    with open(ass, "w") as fh:
        fh.write(f"[Script Info]\nScriptType: v4.00+\nPlayResX: {cine.W}\nPlayResY: {cine.H}\nWrapStyle: 0\n"
                 "\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n"
                 f"Style: D,{STYLE['font']},{STYLE['size']},{STYLE['primary']},{STYLE['primary']},{STYLE['outline']},{STYLE.get('back','&H96000000')},{STYLE.get('bold',0)},0,0,0,100,100,{STYLE.get('spacing',0.5)},0,{STYLE.get('border_style',1)},{STYLE.get('outline_w',1.6)},{STYLE.get('shadow',2.5)},{STYLE.get('align',2)},{STYLE.get('margin_lr',160)},{STYLE.get('margin_lr',160)},{STYLE['margin_v']},1\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n")
        hl = STYLE["keywords"]
        for (a, b, c, tl_), p_ in zip(subs, posic):
            if STYLE.get("karaoke"):   # a palavra acende no instante em que é falada (tempos reais quando a gravação é do Tom)
                parts = []
                for w, t0, t1 in tl_:
                    r0, r1 = int(max(0, t0 - a) * 1000), int(max(0, t1 - a) * 1000)
                    if re.search(hl, w, flags=re.I):
                        parts.append("{\\c" + STYLE["accent"] + "&}" + w + "{\\c" + STYLE["primary"] + "&}")
                    else:
                        parts.append("{\\t(" + f"{r0},{r0 + 1}" + ",\\c" + STYLE.get("active", STYLE["accent"]) + "&)\\t(" + f"{r1},{r1 + 1}" + ",\\c" + STYLE["primary"] + "&)}" + w + "{\\c" + STYLE["primary"] + "&}")
                t_ = " ".join(parts)
            else:
                t_ = re.sub(hl, lambda m: "{\\c" + STYLE["accent"] + "&}" + m.group(1) + "{\\c" + STYLE["primary"] + "&}", c, flags=re.I)
            pos = "" if p_ == "baixo" else "\\an2\\pos(" + f"{cine.W // 2},{cands['cima']}" + ")"
            fh.write(f"Dialogue: 0,{tass(a)},{tass(b)},D,,0,0,0,,{{{pos}\\fad(90,60)\\blur0.6}}{t_}\n")
    sh(["ffmpeg", "-y", "-v", "error", "-i", f"{work}/video.mp4", "-i", f"{work}/audio.m4a", "-vf", f"ass={ass}", "-map", "0:v", "-map", "1:a",
        "-c:v", "libx264", "-preset", os.environ.get("FINAL_PRESET", "medium"), "-crf", "18", "-pix_fmt", "yuv420p", "-r", str(FPS), "-c:a", "copy", "-movflags", "+faststart", "-t", f"{total:.3f}", outbase + ".mp4"])
    json.dump([{k: v for k, v in s.items() if k in ("id", "_t0", "dur", "trans", "why", "start", "insert")} for s in scenes],
              open(os.path.join(ep, "06_EDITING", f"montagem_v5{TAG}.json"), "w"), ensure_ascii=False, indent=1)
    print(json.dumps({"out": outbase + ".mp4", "dur": round(total, 2), "cenas": len(scenes)}))

if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    only = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else None
    if only: a = [x for x in a if x not in (",".join(only),)]
    assemble(a[0], a[1], a[2], only, "--preview" in sys.argv, "--skip-render" in sys.argv)
