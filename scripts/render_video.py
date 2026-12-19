"""Renderizador da fábrica: edit_spec.json -> MP4 final (vídeo, voz, trilha com ducking, efeitos, legendas).
Uso: python3 render_video.py <episodio_dir> [spec.json] [--draft]
Cada plano ('shot') fica preso a uma frase da narração (para, sent): a imagem muda junto com a fala.
Movimentos: zoom_in, zoom_out, pan_left, pan_right, pan_up, pan_down, push:fx,fy, hold, parallax, frames.
Transições (xfade): cut, fade, dissolve, wipeleft, wiperight, slideleft, smoothleft, circleopen, fadeblack."""
import os, sys, json, subprocess, re, shutil

FPS = 30
FACT = os.path.dirname(os.path.abspath(__file__))
def sh(cmd, **kw):
    r = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, **kw)
    if r.returncode: raise SystemExit("FFMPEG ERRO:\n" + " ".join(cmd)[:600] + "\n" + r.stderr[-2500:])
    return r
def dur_of(p): return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]).decode())

E = "(1-cos(PI*on/{N}))/2"   # curva suave (ease in-out)

def motion_vf(m, N, W, H):
    e = E.format(N=N)
    cx, cy = "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"
    if m == "zoom_in": z, x, y = f"1+0.08*{e}", cx, cy
    elif m == "zoom_out": z, x, y = f"1.08-0.08*{e}", cx, cy
    elif m == "pan_right": z, x, y = "1.12", f"(iw-iw/zoom)*{e}", cy
    elif m == "pan_left": z, x, y = "1.12", f"(iw-iw/zoom)*(1-{e})", cy
    elif m == "pan_up": z, x, y = "1.12", cx, f"(ih-ih/zoom)*(1-{e})"
    elif m == "pan_down": z, x, y = "1.12", cx, f"(ih-ih/zoom)*{e}"
    elif m.startswith("push:"):
        fx, fy = [float(v) for v in m[5:].split(",")]
        z = f"1+0.30*{e}"
        x = f"max(0,min(iw-iw/zoom,(0.5+({fx}-0.5)*{e})*iw-iw/zoom/2))"
        y = f"max(0,min(ih-ih/zoom,(0.5+({fy}-0.5)*{e})*ih-ih/zoom/2))"
    elif m.startswith("detail:"):      # começa já aproximado num detalhe e recua devagar
        fx, fy = [float(v) for v in m[7:].split(",")]
        z = f"1.35-0.15*{e}"
        x = f"max(0,min(iw-iw/zoom,{fx}*iw-iw/zoom/2))"; y = f"max(0,min(ih-ih/zoom,{fy}*ih-ih/zoom/2))"
    else: z, x, y = f"1+0.02*{e}", cx, cy                      # hold
    return f"zoompan=z='{z}':x='{x}':y='{y}':d={N}:s={W}x{H}:fps={FPS}"

def to_png15(src, W, H, cache, vfit=None):
    """SVG/PNG -> PNG em 1,5x do quadro. Para vertical: 'crop' preenche a altura; 'box' encaixa a cena 16:9 num fundo vertical."""
    key = os.path.basename(src).rsplit(".", 1)[0] + f"_{W}x{H}_{vfit or 'n'}.png"
    out = os.path.join(cache, key)
    if os.path.exists(out): return out
    w15, h15 = int(W * 1.5), int(H * 1.5)
    if src.endswith(".svg"):
        if H > W and vfit == "crop":
            tmp = out + ".full.png"; sh(["rsvg-convert", "-h", str(h15), src, "-o", tmp])
            sh(["ffmpeg", "-y", "-v", "error", "-i", tmp, "-vf", f"crop={w15}:{h15}", out]); os.remove(tmp)
        elif H > W and vfit == "box":
            mid = out + ".mid.png"; sh(["rsvg-convert", "-w", str(w15), src, "-o", mid])
            bg = os.path.join(FACT, "..", "assets", "backgrounds", "vertical-fundo.png")
            sh(["ffmpeg", "-y", "-v", "error", "-i", bg, "-i", mid, "-filter_complex", f"[0]scale={w15}:{h15}[b];[b][1]overlay=0:{int(h15*0.25)}", out]); os.remove(mid)
        else:
            sh(["rsvg-convert", "-w", str(w15), "-h", str(h15), src, "-o", out])
    else:
        sh(["ffmpeg", "-y", "-v", "error", "-i", src, "-vf", f"scale={w15}:{h15}:force_original_aspect_ratio=increase,crop={w15}:{h15}", out])
    return out

def clean(t, table):
    for k, v in table.items(): t = t.replace(k, v)
    return t

def chunks(s, maxw):
    out, cur = [], []
    for w in s.split():
        cur.append(w)
        if len(cur) >= maxw or (re.search(r"[,:;]$", w) and len(cur) >= 3): out.append(" ".join(cur)); cur = []
    if cur: out.append(" ".join(cur))
    return out

def ts(t, srt=True):
    h, r = divmod(max(0, t), 3600); m, s = divmod(r, 60)
    return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int(round((s-int(s))*1000)) % 1000:03d}" if srt else f"{int(h)}:{int(m):02d}:{s:05.2f}"

def render(ep, specname="06_EDITING/edit_spec.json", draft=False):
    S = json.load(open(os.path.join(ep, specname)))
    W, H = S["w"], S["h"]; vertical = H > W
    T = json.load(open(os.path.join(ep, S["timing"])))
    sent = {(x["para"], x["sent"]): x for x in T["sentences"]}
    narr = os.path.join(ep, S["audio"]); narr_dur = dur_of(narr)
    cache = os.path.join(ep, "06_EDITING", "_cache" + ("_v" if vertical else "")); os.makedirs(cache, exist_ok=True)
    work = f"/tmp/fab_{os.path.basename(ep)}_{W}"; shutil.rmtree(work, ignore_errors=True); os.makedirs(work)
    # 1) linha do tempo: inserts (cartões de capítulo) empurram a narração seguinte
    shots, shift, cuts = [], 0.0, []          # cuts: (tempo na narração, duração do silêncio)
    for s in S["shots"]:
        if "insert" in s:
            nxt = next(x for x in S["shots"][S["shots"].index(s) + 1:] if "at" in x)
            nt = sent[tuple(nxt["at"])]["start"] - 0.2
            cuts.append((nt, s["insert"])); s["_start"] = nt + shift; shift += s["insert"]; shots.append(s)
        else:
            s["_start"] = 0.0 if not shots else sent[tuple(s["at"])]["start"] + s.get("offset", 0) + shift - 0.12; shots.append(s)
    total = narr_dur + shift + S.get("tail", 1.5)
    for i, s in enumerate(shots):
        s["_dur"] = (shots[i + 1]["_start"] if i + 1 < len(shots) else total) - s["_start"]
    # 2) clipes individuais
    TR = {"cut": 0.06, "fade": 0.45, "dissolve": 0.6, "fadeblack": 0.7}
    clips = []
    for i, s in enumerate(shots):
        tnext = shots[i + 1].get("trans", "cut") if i + 1 < len(shots) else "cut"
        td = TR.get(tnext, 0.55)
        N = max(3, round((s["_dur"] + td + 1.0) * FPS)); out = f"{work}/c{i:03d}.mp4"   # +1 s de folga: a próxima transição corta o excesso
        enc = ["-c:v", "libx264", "-preset", "ultrafast" if draft else "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-r", str(FPS)]
        m = s.get("motion", "zoom_in")
        if m == "frames":
            fr = os.path.join(ep, s["img"])
            sh(["ffmpeg", "-y", "-v", "error", "-framerate", str(FPS), "-i", f"{fr}/%03d.png", "-vf",
                f"scale={W}:{H},tpad=stop_mode=clone:stop_duration={N/FPS},trim=end_frame={N},zoompan=z='1+0.05*on/{N}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={W}x{H}:fps={FPS},setsar=1"] + enc + [out])
        elif m == "parallax":
            bg = to_png15(os.path.join(ep, s["bg"]), W, H, cache); fg = os.path.join(ep, s["fg"])
            fgp = os.path.join(cache, os.path.basename(fg)[:-4] + f"_fg{W}.png")
            if not os.path.exists(fgp): sh(["rsvg-convert", "-w", str(W), "-h", str(H), fg, "-o", fgp])
            d = N / FPS; dirn = s.get("dir", 1)
            sh(["ffmpeg", "-y", "-v", "error", "-loop", "1", "-i", bg, "-loop", "1", "-i", fgp, "-filter_complex",
                f"[0]{motion_vf('zoom_in', N, W, H)}[b];[1]scale=iw*1.06:ih*1.06,format=rgba[f];"
                f"[b][f]overlay=x='(W-w)/2+{dirn}*70*(t/{d:.3f}-0.5)':y='(H-h)/2-12*(t/{d:.3f})',setsar=1", "-frames:v", str(N)] + enc + [out])
        else:
            src = to_png15(os.path.join(ep, s["img"]), W, H, cache, s.get("vfit"))
            sh(["ffmpeg", "-y", "-v", "error", "-loop", "1", "-i", src, "-vf", motion_vf(m, N, W, H) + ",setsar=1", "-frames:v", str(N)] + enc + [out])
        s["_clipdur"] = N / FPS; s["_td_out"] = td; clips.append(out)
    # 3) encadeia com xfade em grupos (memória limitada): grupos quebram só em cortes secos, depois concat exato
    groups, cur = [], []
    for i in range(len(clips)):
        if cur and len(cur) >= 10 and shots[i].get("trans", "cut") == "cut": groups.append(cur); cur = []
        cur.append(i)
    if cur: groups.append(cur)
    gfiles = []
    for g, idxs in enumerate(groups):
        inputs = sum([["-i", clips[i]] for i in idxs], []); f = []; last = "[0:v]"; off = 0.0
        for k in range(1, len(idxs)):
            i = idxs[k]; prev = shots[i - 1]; off += prev["_dur"]
            tr = shots[i].get("trans", "cut"); td = prev["_td_out"]
            typ = "fade" if tr in ("cut", "dissolve") else tr
            lab = f"[x{k}]"; f.append(f"{last}[{k}:v]xfade=transition={typ}:duration={td:.3f}:offset={off - td/2 if tr != 'cut' else off - 0.03:.3f}{lab}"); last = lab
        gdur = sum(shots[i]["_dur"] for i in idxs)
        f.append(f"{last}trim=duration={gdur:.4f},setpts=PTS-STARTPTS,format=yuv420p[vout]")
        open(f"{work}/xf{g}.txt", "w").write(";".join(f)); gf = f"{work}/g{g:02d}.mp4"
        sh(["ffmpeg", "-y", "-v", "error", "-threads", "2"] + inputs + ["-filter_complex_script", f"{work}/xf{g}.txt", "-map", "[vout]",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-r", str(FPS), gf]); gfiles.append(gf)
    with open(f"{work}/groups.txt", "w") as fh: fh.writelines(f"file '{g}'\n" for g in gfiles)
    sh(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", f"{work}/groups.txt", "-c", "copy", f"{work}/video.mp4"])
    # 4) áudio: narração com silêncios dos capítulos, trilha com ducking, efeitos
    parts, prev_t = [], 0.0
    for k, (nt, d) in enumerate(cuts):
        parts.append(f"[0]atrim={prev_t:.3f}:{nt:.3f},asetpts=PTS-STARTPTS[n{k}];aevalsrc=0:c=stereo:s=44100:d={d}[z{k}]"); prev_t = nt
    parts.append(f"[0]atrim={prev_t:.3f},asetpts=PTS-STARTPTS[n{len(cuts)}]")
    seq = "".join(f"[n{k}][z{k}]" for k in range(len(cuts))) + f"[n{len(cuts)}]"
    afl = ";".join(parts) + f";{seq}concat=n={2*len(cuts)+1}:v=0:a=1,apad=whole_dur={total:.3f}[voz]"
    music = os.path.join(ep, S["music"]); sfxdir = os.path.join(ep, S["sfx_dir"])
    ain = ["-i", narr, "-i", music]; idx = 2; sfx_lab = []
    for s in shots:
        if s.get("sfx"):
            ain += ["-i", os.path.join(sfxdir, f"sfx_{s['sfx']}.wav")]; ms = int(max(0, s["_start"] - (0.35 if s["sfx"] == "whoosh" else 0)) * 1000)
            vol = {"whoosh": -16, "hit": -13, "tick": -22, "riser": -20}[s["sfx"]]
            afl += f";[{idx}]volume={vol}dB,adelay={ms}|{ms}[s{idx}]"; sfx_lab.append(f"[s{idx}]"); idx += 1
    afl += (f";[voz]asplit=2[v1][v2];[1]volume={S.get('music_db', -17)}dB,atrim=0:{total:.3f}[m0];"
            f"[m0][v2]sidechaincompress=threshold=0.03:ratio=6:attack=40:release=600[mduck];"
            f"[v1][mduck]{''.join(sfx_lab)}amix=inputs={2+len(sfx_lab)}:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[aout]")
    open(f"{work}/audio.txt", "w").write(afl)
    sh(["ffmpeg", "-y", "-v", "error"] + ain + ["-filter_complex_script", f"{work}/audio.txt", "-map", "[aout]", "-t", f"{total:.3f}", "-c:a", "aac", "-b:a", "192k", f"{work}/audio.m4a"])
    # 5) legendas (tempos exatos de cada frase)
    table = S.get("spelling", {}); subs = []
    for x in T["sentences"]:
        sh_ = sum(d for (nt, d) in cuts if nt <= x["start"]); a, b = x["start"] + sh_, x["end"] + sh_
        cs = chunks(clean(x["text"], table), 3 if vertical else 9); L = sum(len(c) for c in cs); u = a
        for c in cs:
            dd = (b - a) * len(c) / L; subs.append((u, u + dd, c)); u += dd
    base = os.path.join(ep, S["out"])
    os.makedirs(os.path.dirname(base), exist_ok=True)
    with open(base + ".srt", "w") as fh:
        for n, (a, b, c) in enumerate(subs, 1): fh.write(f"{n}\n{ts(a)} --> {ts(b)}\n{c}\n\n")
    vf = []
    if S.get("burn_subs"):
        ass = f"{work}/s.ass"; size = 76 if vertical else 48; mv = 440 if vertical else 80; al = 8 if vertical else 2
        with open(ass, "w") as fh:
            fh.write(f"[Script Info]\nScriptType: v4.00+\nPlayResX: {W}\nPlayResY: {H}\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n"
                     f"Style: D,Montserrat ExtraBold,{size},&H00EAF1F4,&H00EAF1F4,{"&H30271810" if vertical else "&H00271810"},&H78000000,-1,0,0,0,100,100,1,0,{3 if vertical else 1},{14 if vertical else 4},{0 if vertical else 2},{al},70,70,{mv},1\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n")
            hl = r"(\b(?:ALUGUEL|ROYALTIES?|BILHÕES|MILHÕES|LUCRO|McDONALD'S|MCDONALD'S|\d[\d.,]*|DOIS TERÇOS)\b)"
            for a, b, c in subs:
                txt = c.upper() if vertical else c
                txt = re.sub(hl, r"{\\c&H4BA8D6&}\1{\\c&H00EAF1F4&}", txt)
                fh.write(f"Dialogue: 0,{ts(a,False)},{ts(b,False)},D,,0,0,0,,{{\\fad(60,40)}}{txt}\n")
        vf = ["-vf", f"ass={ass}"]
    sh(["ffmpeg", "-y", "-v", "error", "-i", f"{work}/video.mp4", "-i", f"{work}/audio.m4a"] + vf +
       ["-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", "-r", str(FPS),
        "-c:a", "copy", "-movflags", "+faststart", "-t", f"{total:.3f}", base + ".mp4"])
    # registro da montagem final (tempos reais de cada plano)
    json.dump([{k: v for k, v in s.items() if not k.startswith("_td")} for s in shots], open(os.path.join(ep, "06_EDITING", f"montagem_{W}x{H}.json"), "w"), ensure_ascii=False, indent=1)
    print(json.dumps({"out": base + ".mp4", "dur": round(total, 2), "planos": len(shots)}))

if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    render(a[0], a[1] if len(a) > 1 else "06_EDITING/edit_spec.json", "--draft" in sys.argv)
