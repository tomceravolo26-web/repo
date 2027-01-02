"""Montador do EP05 (série "E se...?") (longo 16:9, Shorts 9:16). Cada plano é preso a uma frase da narração (planos.py).
Uso: python3 serie.py ID still saida.jpg [t...] | ID seg [blocos] | ID som | ID junta | ID lista"""
import sys, os, re, json, subprocess, hashlib
from multiprocessing import Pool
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); R1 = HERE + "/../ep01_cacareco"; sys.path[:0] = [HERE, HERE + "/..", HERE + "/../canal/branding"]; sys.path[1:1] = []; sys.path += [R1, HERE + "/../ep04_santos_dumont", HERE + "/../ep03_cafe", HERE + "/../ep02_lagosta"]
ID = sys.argv[1] if len(sys.argv) > 1 else "longo"; HOR = ID == "longo"
import kit, cenas5 as cenas
from cenas5 import *
FPS = 30; _M = {}; W, H = (1920, 1080) if HOR else (1080, 1920); OUT = HERE + "/filme/" + ID
VER = str(max(os.path.getmtime(HERE + "/arte5.py"), os.path.getmtime(HERE + "/cenas5.py"), os.path.getmtime(HERE + "/../ep03_cafe/arte3.py")))
B = dict(n=((540, 960, 1.0), (540, 790, 1.075)), p=((540, 900, 1.14), (540, 780, 1.2)))


def L(fn, *a):
    """Peça renderizada, guardada em disco e lida por mmap: os 4 processos dividem a mesma memória."""
    k = (fn.__name__,) + a
    if k not in _M:
        sc = .5 if fn is papel else SF if fn.__name__ in FUNDOS else S; p = kit.CACHE + "/m5_" + hashlib.md5(repr((k, sc, VER)).encode()).hexdigest() + ".npy"
        if not os.path.exists(p): tmp = f"{p}.{os.getpid()}.tmp.npy"; np.save(tmp, np.ascontiguousarray(fn(*a).render(sc), np.float32)); os.replace(tmp, p)
        _M[k] = (np.load(p, mmap_mode="r"), sc)
    return _M[k]
cenas.L = cenas.C4.L = L


def timing():
    T = json.load(open(OUT + "/audio/timing.json"))["sentences"]; txt_, tm = "", []
    for q in T:
        s_ = q["text"] + " "; n = len(s_)
        for j in range(n): tm.append(q["start"] + (q["end"] - q["start"]) * min(j / max(n - 2, 1), 1))
        txt_ += s_
    return T, txt_.lower(), tm


sys.path.insert(0, HERE); import planos
T_, TXT, TM = timing(); DUR = T_[-1]["end"] + 1.0
def monta():
    out, p = [], 0
    for q in planos.V[ID]:
        a = TXT.find(q[0].lower(), p); assert a >= 0, ("frase não achada", q[0]); p = a + 1; out.append((max(0, TM[a] - .06) if out else 0., q[1], q[2], q[2:]))
    return out
SH = monta(); TS = [q[0] for q in SH]; assert all(b - a > .55 for a, b in zip(TS, TS[1:])), [(round(a, 2), round(b - a, 2), SH[i + 1][2]) for i, (a, b) in enumerate(zip(TS, TS[1:])) if b - a <= .55]
def fim(k): return TS[k + 1] if k + 1 < len(TS) else DUR


def camera(k, u):
    b = B[SH[k][1]][int(HOR)]; d = fim(k) - TS[k]; q = u / d; mv = "in out e in d out c".split()[k % 7]; dx = 22 if HOR else 46; amp = .055 + .012 * min(d, 5)
    x, y, z = b; z0 = {"in": 1 + amp * q, "out": 1 + amp * (1 - q)}.get(mv, 1.03 + .03 * q); x += {"e": dx * (1 - 2 * q), "d": -dx * (1 - 2 * q)}.get(mv, 0); y += {"c": 40 * (1 - 2 * q)}.get(mv, 0)
    z *= z0 * (1 - (.02 if HOR else .045) * (1 - spring(u, 2.0, 9))); return x, y + 3 * math.sin(u * 1.9), max(z, 1.075) if HOR else z


def legendas():
    lim = 19 if HOR else 13; out = []; fraca = set("a o e é de da do das dos no na nos nas um uma que com em por para se mais ao à os as não nem foi".split())
    for q in T_:
        w = q["text"].rstrip(",").replace("Torre Eiffel", "Torre\u00a0Eiffel").split(" "); P_ = [[]]
        for x in w:
            if P_[-1] and (len(" ".join(P_[-1] + [x])) > lim or P_[-1][-1][-1] in ",:." and len(" ".join(P_[-1])) > 6):
                nova = [x]
                while len(P_[-1]) > 1 and P_[-1][-1].lower() in fraca: nova.insert(0, P_[-1].pop())
                P_.append(nova)
            else: P_[-1].append(x)
        L_ = [" ".join(z) for z in P_ if z]; g = [len(z) + (3 if z[-1] in ",:." else 0) for z in L_]; a, b, ac = q["start"], q["end"], 0
        for z, n in zip(L_, g): out.append((z.upper(), a + (b - a) * ac / sum(g), a + (b - a) * (ac + n) / sum(g) + (.1 if ac + n == sum(g) else 0))); ac += n
    return out
CAPS = legendas()


def legenda(g, x, on):
    size = 78 if HOR else (104 if len(x) < 14 else 88 if len(x) < 17 else 74); ft = ImageFont.truetype(HERE + "/../fonts/Fredoka.ttf", size); ft.set_variation_by_axes([700, 100]); y = 1010 if HOR else 1232; h = size + 40; im = Image.fromarray(g[y - size - 10:y - size - 10 + h + 20]).convert("RGBA"); lay = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(lay).text((W / 2, size + 10), x, font=ft, anchor="ms", fill="#ffe21a" if on else "#a08d2a", stroke_width=9 if HOR else 11, stroke_fill="#170b08")
    if not on: lay.putalpha(lay.getchannel("A").point(lambda v: int(v * .72)))
    g = g.copy(); g[y - size - 10:y - size - 10 + h + 20] = np.asarray(Image.alpha_composite(im, lay).convert("RGB")); return g


def out(i):
    t = i / FPS; k = max(j for j, a in enumerate(TS) if t >= a - 1e-6); u = t - TS[k]; d = fim(k) - TS[k]; s = Plano(camera(k, u), u, d, HOR, W, H); fn, *a = SH[k][3]; getattr(cenas, fn)(s, *a); f = np.clip(s.cv, 0, 1); g_ = .55 if HOR else 1
    for c in TS[1:]:
        d = i - math.ceil(c * FPS - 1e-6)
        if -2 <= d <= 2: f = zoom_blur(f, g_ * {-2: .16, -1: .42, 0: .46, 1: .22, 2: .08}[d])
    g = (finish(f, i) * 255 + .5).astype(np.uint8)
    for x, a, b in CAPS:
        if a <= t < b: g = legenda(g, x, (t - a) * FPS >= min(3, (b - a) * FPS * .3)); break
    return g


NF = int(DUR * FPS); NB = max(4, round(NF / 85)); BL = [int(x) for x in np.linspace(0, NF, NB + 1)]


def seg(k):
    f = f"{OUT}/p{k:03d}.mp4"; p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-threads", "1", "-f", "mp4", f + ".tmp"], stdin=subprocess.PIPE)
    for i in range(BL[k], BL[k + 1]): p.stdin.write(out(i).tobytes())
    p.stdin.close(); assert p.wait() == 0; os.replace(f + ".tmp", f); print(ID, "bloco", k, "de", NB, flush=True)


def miudo(i): f = out(i); return cv2.resize(f, (960, 540) if HOR and len(sys.argv) < 12 else (480, 270) if HOR else (270, 480), interpolation=cv2.INTER_AREA)


def som():
    import soundfile as sf; from scipy.signal import resample_poly; sys.path.insert(0, HERE + "/../../scripts"); import music
    sys.path.insert(0, HERE); from sons import whoosh, thud, paper, bell, sting, boing, tecla, motor, povo, bumbo, vento, mar, apito, bolhas, pulo, nao, passo, fogo_, risco, vapor_, tchu, graos_, moeda_, lp, sr
    n = int(DUR * sr); x = np.zeros(n)
    def put(z, t, g): i = int(t * sr); z = z[max(0, -i):]; i = max(i, 0); z = z[:max(0, n - i)]; x[i:i + len(z)] += g * z
    seg_ = lambda d, p, z, g, t0=0.: [(t0 + j * p, z() if callable(z) else z, g) for j in range(max(0, int((d - t0) / p)))]
    BUM = lambda t0: [(t0, thud(52), .34), (t0, paper(), .22), (t0 + .02, risco(), .18)]
    for k, (t, _, _, (fn, *a)) in enumerate(SH):
        d = fim(k) - t; k and put(whoosh(), t - .17, .13); A_ = str(a); V = [(0, vento(d), .05), (0, motor(d), .05)]
        if fn in ("voo", "soltem"): E = V + ([(.02, sting(), .05)] if "['choque'" in A_ else []) + ([(.3, pulo(), .08)] if "!" in A_ or "?" in A_ else [])
        elif fn in ("volta", "passa", "passa9", "rasante", "aviao"): E = V + ([(.3, whoosh(), .10)] if fn != "passa" else []) + ([(0, povo(d), .05)] if fn == "aviao" else [])
        elif fn == "segue": E = V + [(.2, bell(2093), .05), (.5, bell(2093), .04)]
        elif fn == "juizes": E = V + [(0, povo(d), .05), (.1, sting(), .05)]
        elif fn == "empina": E = V + [(0, povo(d), .10), (.1, sting(), .07)]
        elif fn == "murcha": E = [(0, vento(d), .07), (0, vapor_(d), .07)] + ([(.02, sting(), .07)] if a else [])
        elif fn == "bate": E = [(0, vento(d), .06)] + BUM(min(.75, d * .35))
        elif fn == "cai": E = [(0, vento(d), .10), (.1, sting(), .07), (max(.4, d * .75), thud(70), .22)]
        elif fn == "corta": E = [(0, motor(d), .09)] + seg_(d, .24, risco, .09)
        elif fn == "pendura": E = [(0, vento(d), .05), (.1, boing(200), .05)] + (seg_(d, .45, passo, .10) if len(a) > 2 else [])
        elif fn == "arvorez": E = [(.05, paper(), .12), (.1, boing(220), .06)] + ([(.4, bell(1568), .06)] if len(a) > 2 and a[2] else []) + (seg_(min(d, 1.4), .15, passo, .10) if len(a) > 3 else [])
        elif fn == "jogo": E = ([(.1, pulo(), .12), (.18, pulo(), .08)] if len(a) < 2 or a[1] != "nenhum" else []) + ([(.05, boing(260), .05)] if a and a[0] else [(.05, bell(1568), .04)]) + ([(0, nao(), .05)] if "cao" in A_ else []) + ([(0, povo(d), .03)] if "nenhum" not in A_ else [])
        elif fn == "motorz": E = [(0, motor(d), .10), (0, fogo_(d), .07)] + ([(min(.8, d * .35) + .2, thud(90), .16), (min(.8, d * .35) + .25, vapor_(.8), .08)] if a[:1] == [1] else [(.3, risco(), .06)] if len(a) > 1 else [])
        elif fn == "cronoz": E = seg_(min(d, 1.15), .09, tecla, .09) + [(1.1, bell(1760) if "vinho" not in A_ else nao(), .09)]
        elif fn == "data": E = [(.02, whoosh(), .10), (.22, thud(120), .2), (.24, bell(880), .05)]
        elif fn == "quadro": E = [(.05, paper(), .14), (.2, thud(110), .12)]
        elif fn == "dinheiro": E = seg_(min(d, .8), .07, paper, .07) + ([(.5, moeda_(), .10)] if a[:1] != [0] else [(.1, nao(), .07)])
        elif fn == "reparte": E = [(.1, moeda_(), .10), (.35, moeda_(), .07), (0, povo(d), .05)]
        elif fn == "multi": E = [(0, povo(d), .14), (.05, bell(1568), .06)]
        elif fn == "constroi": E = seg_(d, .36, lambda: thud(130), .10, .1) + [(0, vapor_(d), .05)]
        elif fn == "estaciona": E = [(0, motor(min(d, 1.6)), .05), (1.3 if d > 1.6 else .3, thud(80), .14)]
        elif fn == "cafe": E = [(.1, bell(2093), .07), (.15, vapor_(d), .03)]
        elif fn == "muro": E = [(.05, pulo(), .12), (.7, thud(85), .16)]
        elif fn == "acordaz": E = [(.3, sting(), .08), (.35, bell(1318), .08)]
        elif fn == "dorme": E = [(.1, bolhas(d), .03)]
        elif fn == "mesaz": E = [(.05, bell(1760), .05), (.3, bell(2093), .04)] + (seg_(d, .35, passo, .12, .1) if a else [])
        elif fn == "casaz": E = [(.1, thud(70), .18), (0, vento(d), .04)]
        elif fn == "degraus": E = seg_(min(d, 2.1), .42, lambda: thud(105), .18, .2) if not a else [(.1, nao(), .09), (.3, boing(180), .07)]
        elif fn == "banho": E = [(0, bolhas(d), .07), (.1, vapor_(d), .06)]
        elif fn == "trilhoz": E = [(0, tchu(d), .12), (.3, apito(), .09)]
        elif fn == "ruas": E = V + [(.2, pulo(), .07), (.4, pulo(), .07)]
        elif fn == "objeto": E = [(.02, paper(), .10), (.18, bell(1760) if "medalha" in A_ or "panela" in A_ else moeda_() if "notas4" in A_ else thud(110), .12)]
        elif fn in ("turma", "cara"): E = [(.05, boing(230), .06)] + ([(.02, sting(), .06)] if "['choque" in A_ else []) + ([(.2, nao(), .07)] if any(z in A_ for z in ("NÃO!", "NINGUÉM", "VERGONHA")) else [])
        elif fn == "mao": E = [(.12, thud(80), .2), (.3, bell(1318), .11), (.42, bell(1760), .08)]
        elif fn == "chove": E = [(.02, sting(), .05)] + seg_(min(d, 1.4), .11, paper, .06) + [(.1, moeda_(), .08)]
        elif fn == "fone": E = [(.05, bell(1760), .08), (.18, bell(2093), .08), (.3, moeda_(), .11)]
        elif fn == "carros": E = [(0, motor(d), .09), (.1, whoosh(), .14), (.5, whoosh(), .12), (.9, whoosh(), .10)]
        elif fn == "saldoz": E = seg_(min(d, .5), .07, tecla, .09) + [(.5, moeda_() if a[-1] == 1 else bell(880), .11)]
        elif fn == "casa": E = [(.05, whoosh(), .14), (.42, thud(46), .40), (.45, paper(), .14)]
        elif fn == "churrasco": E = [(0, povo(d), .14), (0, fogo_(d), .09)]
        elif fn == "poupa": E = seg_(min(d, 1.5), .22, moeda_, .07) + [(.1, boing(200), .05)]
        elif fn == "sono": E = [(.1, bolhas(d), .03)] + ([(.15 + .25 * j, pulo(), .10) for j in range(3)] if a[:1] == [3] else [])
        elif fn == "persegue": E = [(.02, sting(), .09)] + seg_(d, .17, passo, .13)
        elif fn == "estufa": E = [(.05, boing(170), .09), (.4, boing(240), .07)]
        elif fn == "pratoz": E = [(.3, thud(95), .2), (.33, bell(1568), .07)]
        elif fn == "dia": E = [(.02, paper(), .14), (.1, thud(120), .16)] + ([(.34, moeda_() if "METADE" not in A_ else nao(), .11)] if len(a) > 1 and a[1] else [])
        elif fn == "queda": E = [(0, vento(d), .14), (.05, whoosh(), .14), (min(.9, d * .6), whoosh(), .10)]
        elif fn == "planeta": E = [(0, bolhas(d), .03)] + seg_(d, .7, whoosh, .11, .1)
        elif fn == "abre": E = [(.02, sting(), .09), (.05, thud(60), .2), (.3, whoosh(), .12)]
        elif fn == "japao": E = [(0, mar(d), .10), (.05, pulo(), .12), (.15, bolhas(min(d, 1)), .07)]
        elif fn == "vitrine": E = [(.05, bell(1760), .06), (.25, thud(90), .12)] + ([(0, motor(d), .05)] if "None, 0" in A_ else [])
        elif fn == "gente": E = [(0, povo(d), .16)] + (seg_(d, .16, passo, .10) if a[-1:] == [1] and len(a) > 4 else []) + (seg_(min(d, 1.4), .13, paper, .05) if len(a) > 1 and a[1] else [])
        elif fn == "caravz": E = [(0, mar(d), .11), (0, vento(d), .05), (.2, bell(880), .07)]
        elif fn == "dupla": E = [(.05, boing(230), .06), (.25, pulo(), .07)]
        elif fn == "briga": E = [(.05, nao(), .08), (.3, boing(150), .08)]
        elif fn == "zonzo": E = [(.05, boing(140), .08), (.6, boing(120), .07), (0, vento(d), .03)]
        elif fn == "relogio": E = seg_(min(d, .9), .09, tecla, .09) + [(.9, bell(1760), .09)]
        elif fn == "vira": E = [(.05, whoosh(), .11), (d * .42, pulo(), .12), (d * .42 + .05, bell(1568), .08)]
        elif fn == "noite": E = [(0, vento(d), .05)] + ([(d * .5, pulo(), .13), (d * .5 + .05, bell(1568), .07)] if a[:1] == [1] else [(.1, boing(180), .05)])
        elif fn == "tropeca": E = [(.02, boing(150), .10), (.3, whoosh(), .10), (min(d * .8, .9), thud(80), .16)]
        elif fn == "mare": E = [(0, mar(d), .11), (.25, boing(260), .05)]
        elif fn == "tarta": E = [(0, mar(d), .07)] + seg_(d, .45, passo, .06)
        elif fn == "bamba": E = seg_(d, .87, whoosh, .11, .1) + [(.05, boing(130), .07)]
        elif fn == "globoz": E = [(.02, thud(70), .13), (.25, boing(210), .07)]
        elif fn == "luavai": E = [(.02, whoosh(), .10), (.2, bell(1318), .06)] + seg_(d, .5, passo, .05)
        elif fn == "mercado": E = [(.02, bell(1760), .05), (.15, pulo(), .07)]
        elif fn == "corre": E = seg_(d, .16, passo, .12) + [(.1, whoosh(), .10)]
        elif fn == "tecz": E = seg_(d, .42, tecla, .20) + seg_(d, .42, paper, .08, .06)
        elif fn == "leitez": E = [(.02, paper(), .08), (.22, tecla(), .16), (.24, thud(110), .12)]
        elif fn == "pulo5": n_ = a[1] if len(a) > 1 else 1; E = [(0, povo(d), .12)] + [(d / n_ * k + .03, whoosh(), .12) for k in range(n_)] + [(d / n_ * (k + .87), thud(55), .24) for k in range(n_)]
        elif fn == "aperta": E = [(0, povo(d), .16)] + seg_(min(d, 1), .12, passo, .10)
        elif fn == "conta3": E = [(d / 3 * k + .02, bell(880 + 220 * k), .10) for k in range(3)]
        elif fn == "transito": E = [(0, motor(d), .09)] + [(.05 + .3 * k, boing(330), .10) for k in range(3) if .05 + .3 * k < d]
        elif fn == "fat": E = [(.02, paper(), .14)] + ([(.1, sting(), .07)] if a[1] == 2 else [(.15, boing(190), .05)])
        elif fn == "gaveta": E = [(.1, paper(), .12), (min(d * .7, 1.2), thud(95), .15)]
        elif fn == "teto": E = [(.02, whoosh(), .10), (.35, thud(65), .24), (.45, nao(), .06)]
        elif fn == "diaclaro": E = [(.05, pulo(), .08), (.2, nao(), .05)]
        elif fn == "duelo": E = [(.02, thud(110), .10)] + ([(.1, whoosh(), .12), (.35, thud(60), .2)] if a[:1] == [1] else [])
        else: raise SystemExit("cena sem som: " + fn)
        for q, z, g in E: put(z, t + max(q, 0), g)
    v, sv = sf.read(OUT + "/audio/narracao.wav"); v = v.mean(1); assert sv == sr; voz = np.zeros(n); voz[:min(n, len(v))] = v[:n]
    tr = music.score(DUR + 1, 47 + ord(ID[-1]), "ciencia"); tr = resample_poly(tr, sr, music.SR) if music.SR != sr else tr; tr = tr[:n]; env = np.sqrt(np.maximum(lp(voz ** 2, 8821), 0)); duck = 1 - .55 * np.clip(env / .05, 0, 1)
    sf.write(OUT + "/audio/mix.wav", np.tanh(np.stack([voz + x] * 2, 1) + tr * (.19 * duck)[:, None]), sr); db = lambda a: 20 * np.log10(np.sqrt(np.mean(a ** 2)) + 1e-9); fala = env > .03; print(ID, "voz %.1f | efeitos %.1f | trilha %.1f dB" % (db(voz[fala]), db(x[fala]), db((tr[:, 0] * .19 * duck)[fala])))


if __name__ == "__main__":
    c = sys.argv[2]
    if c == "lista": print(ID, "%.1fs" % DUR, len(SH), "planos, média %.1fs, maior %.1fs" % (DUR / len(SH), max(fim(k) - TS[k] for k in range(len(TS))))); [print(k, round(TS[k], 2), round(fim(k) - TS[k], 2), SH[k][3]) for k in range(len(TS)) if fim(k) - TS[k] > 4.5]
    elif c == "still":
        ts = [float(x) for x in sys.argv[4:]] or [TS[k] + (fim(k) - TS[k]) * .7 for k in range(len(TS))]
        with Pool(4) as P: fr = P.map(miudo, [int(x * FPS) for x in ts], 1)
        n = 5 if HOR else 8; fr += [np.zeros_like(fr[0])] * (-len(fr) % n); Image.fromarray(np.vstack([np.hstack(fr[i:i + n]) for i in range(0, len(fr), n)])).save(sys.argv[3], quality=88)
    elif c == "seg":
        ks = [int(x) for x in sys.argv[3:]] or [k for k in range(NB) if not os.path.exists(f"{OUT}/p{k:03d}.mp4")]
        with Pool(4, maxtasksperchild=2) as P: P.map(seg, ks, 1)
    elif c == "som": som()
    elif c == "junta":
        open(OUT + "/lista.txt", "w").write("".join(f"file '{OUT}/p{k:03d}.mp4'\n" for k in range(NB)))
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", OUT + "/lista.txt", "-i", OUT + "/audio/mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", "loudnorm=I=-14:TP=-3:LRA=11,aresample=192000,alimiter=limit=0.74:level=disabled,aresample=48000", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", "-shortest", f"{OUT}/{ID}.mp4"], check=True)
