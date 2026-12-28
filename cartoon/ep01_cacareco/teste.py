"""Cena de teste (~11 s). Uso: python3 teste.py [still t1 t2 ... | render]"""
import sys, json, subprocess
from multiprocessing import Pool
from arte import *
cv2.setNumThreads(1)
HERE = os.path.dirname(os.path.abspath(__file__)); D = HERE + "/teste"; FPS, W, H, DUR = 30, 1080, 1920, 11.2
S = 2.0; SB = 1.4  # escala das peças e do cenário
# (texto, início, fim) nos tempos medidos da narração
CAPS = [("SÃO PAULO,", .25, 1.10), ("1959.", 1.10, 2.72), ("O APURADOR", 2.76, 3.32), ("ABRE A URNA,", 3.32, 4.02), ("DESDOBRA", 4.02, 4.56), ("A CÉDULA...", 4.56, 5.38),
        ("E TRAVA.", 5.43, 6.26), ("O CANDIDATO", 6.30, 6.95), ("MAIS VOTADO", 6.95, 7.70), ("DA CIDADE...", 7.70, 8.74), ("É UM", 8.87, 9.12), ("RINOCERONTE.", 9.12, 10.3)]
CUTS = [2.72, 4.05, 6.27, 8.80, 10.23]  # chicotes
T_OPEN, T_SHOCK = 4.72, 5.45
PILES = [(6.45, 800, 1130, 9), (6.80, -190, 1150, 12), (7.15, 960, 1190, 13), (7.50, -20, 1230, 8), (7.85, 830, 1260, 17), (8.2, -170, 1300, 16)]
_L = {}


def L(fn, *a):
    k = (fn.__name__,) + a
    if k not in _L:
        sc = SB if fn in (bg_far, bg_wall, table, heap) else S
        _L[k] = (fn(*a).render(sc), sc)
    return _L[k]


def cam(t):
    """centro x, y e zoom; nunca parada."""
    sh = 0
    if t < CUTS[0]: u = t / CUTS[0]; c = (400 + 60 * u, 1185 - 20 * u, .80 + .09 * ease(u))
    elif t < CUTS[1]: u = (t - CUTS[0]) / 1.33; c = (410 + 25 * u, 1165, .98 + .06 * u)
    elif t < T_SHOCK: u = (t - CUTS[1]) / 1.4; c = (560 - 25 * u, 1065, 1.18 + .08 * u)
    elif t < CUTS[2]: u = t - T_SHOCK; c = (540, 1065 - 55 * spring(u, 2.2, 10), 1.26 + .20 * spring(u, 2.2, 10) + .05 * u); sh = 9 * math.exp(-7 * u)
    elif t < CUTS[3]: u = (t - CUTS[2]) / 2.53; c = (500 - 110 * u, 1175, .92 - .10 * ease(u)); sh = sum(6 * math.exp(-14 * (t - p[0] - .1)) for p in PILES if t > p[0] + .1)
    elif t < CUTS[4]: u = t - CUTS[3]; c = (540, 960, 1.0 + .16 * spring(u - .28, 2.2, 10) + .04 * u); sh = 7 * math.exp(-8 * (u - .28)) if u > .28 else 0
    else: u = t - CUTS[4]; c = (540, 1100, 1.02 + .07 * spring(u, 2.4, 9) + .05 * u)
    return c[0] + sh * math.sin(t * 95), c[1] + sh * math.cos(t * 83), c[2]


def Cm(c, d=1.0):
    """Matriz da câmera com paralaxe: d<1 = mais longe."""
    x, y = 540 + (c[0] - 540) * d, 960 + (c[1] - 960) * d; z = 1 + (c[2] - 1) * (.45 + .55 * d)
    return np.array([[z, 0, 540 - x * z], [0, z, 960 - y * z], [0, 0, 1.]])


def face(t):
    """O rosto muda a cada 0,3 a 0,8 s."""
    if t < T_SHOCK:
        for a, b, n in [(0, .7, "neutra"), (.7, .83, "piscando"), (.83, 1.5, "neutra"), (1.5, 2.1, "convencido"), (2.1, 2.22, "piscando"), (2.22, 2.9, "neutra"), (2.9, 3.4, "convencido"), (3.4, 3.52, "piscando"),
                        (3.52, 4.3, "neutra"), (4.3, 4.72, "desconfiado"), (4.72, 4.82, "piscando"), (4.82, 5.2, "desconfiado"), (5.2, 5.3, "piscando"), (5.3, 9, "neutra")]:
            if a <= t < b: return n
    if t < 6.1: return "choque"
    if t < CUTS[2]: return "choque2"
    if t < CUTS[3]:
        for p in PILES[::-1]:
            if t > p[0]: return "choque2" if p[1] > 400 else "choque3"
        return "choque"
    return ["choque", "choque2", "choque3"][int((t - 10.2) / .33) % 3]


def frame(t, c=None, clean=False):
    c = c or cam(t); cv = np.zeros((H, W, 3), np.float32)
    ins = CUTS[3] <= t < CUTS[4]; bl = 9 if ins else max(0, (c[2] - 1.12) * 13)
    A = lambda fn, m, *a, **k: draw(cv, *(lambda l: (l[0], m, l[1]))(L(fn, *a)), **k)
    F, B1, B2 = Cm(c), Cm(c, .82), Cm(c, .6)
    A(bg_far, B2 @ M(OX, OY), blur=bl, border=True)
    for k in range(3): A(bird, B2 @ M(1240 - ((t * 95 + k * 190) % 620), 190 + k * 44 + 14 * math.sin(t * 3 + k), sx=.42, sy=.42 * math.sin(t * 13 + k * 2)), blur=bl)
    A(bg_wall, B1 @ M(OX, OY), blur=bl)
    A(lamp, B1 @ M(80, -640, 3.2 * math.sin(t * 2.1), 1, None, 250, 0), blur=bl)
    if not ins:
        sh = t >= T_SHOCK; br = math.sin(t * (11 if sh else 2.6)); u = t - T_SHOCK
        rec = spring(u, 2.4, 8) if sh else 0  # corpo recua
        end = t >= CUTS[4]
        base = F @ M(540, 900) @ np.diag([.8, .8, 1.]) @ M(0, -14 * rec)
        bm = base @ M(-650, -190, 0, 1 + .004 * br, 1 + (.011 if sh else .008) * br, 650, 1100)
        A(body, bm)
        hold = CUTS[1] <= t < CUTS[3]; up = CUTS[0] <= t < CUTS[1]
        if hold or up or end:  # braços erguidos ficam atrás da mesa
            jt = 1.6 * math.sin(t * 60) if sh and not end else 0
            if hold:
                for s in (-1, 1): A(arm, bm @ M(0, 0, s * (br * .5 + jt * .4), px=650 + 330 * s, py=330), s, "segura")
            elif end:
                e = spring(t - CUTS[4] + .1, 2.6, 8)
                for s in (-1, 1): A(arm, bm @ M(0, 0, s * (38 * (1 - e) + 3 * math.sin(t * 40)), px=650 + 330 * s, py=330), s, "larga")
        # cabeça + viseira que pula no susto
        n = face(t); tilt = {"convencido": -5, "desconfiado": 4}.get(n, 0) + 1.2 * math.sin(t * 1.7)
        if sh: tilt = -5 * rec + 1.1 * math.sin(t * 47) * (.4 + math.exp(-3 * u))
        hm = base @ M(-500, -860 - 5 * br - (26 * rec if sh else 0) + (10 if n == "desconfiado" else 0), tilt, 1 + .05 * (rec - 1 if sh and u < .5 else 0), 1 + (.09 * math.exp(-6 * u) * math.cos(16 * u) if sh else 0), *HP)
        A(head, hm, n)
        vy = -78 * spring(u, 2.0, 5) - 90 * math.exp(-5 * u) * math.sin(min(u * 7, 3.14)) if sh else 0
        A(visor, hm @ M(0, vy, (-9 * rec if sh else 0), px=500, py=400))
        if sh:  # gotas de suor
            for k, (x, y, v) in enumerate([(250, 330, -1), (770, 350, 1), (210, 520, -1), (800, 500, 1)]):
                q = (u * 1.7 + k * .27) % 1
                A(drop, hm @ M(x - 40 + v * 110 * q, y - 70 * math.sin(q * 3.1) + 130 * q * q, -30 * v, .95), alpha=min(1, (1 - q) * 3))
        A(table, F @ M(OX, 1105))
        if not (hold or end):
            A(arm, bm @ M(0, 3 * br, px=320, py=330), -1, "mesa")
            if up:
                e = spring(t - CUTS[0] - .12, 1.9, 8)
                m = bm @ M(0, 0, -52 * (1 - e), px=980, py=330)
                A(arm, m, 1, "ergue"); A(sheet_paper, m @ M(1045 - 100, 95, 8 + 5 * math.sin(t * 9), 1.25, None, 100, 80)); A(grip_front, m)
            else:
                A(arm, bm @ M(0, 7 * abs(math.sin(t * 7)) * (1.5 < t < 2.2), px=980, py=330), 1, "mesa")
        if hold:
            fold = t < T_OPEN; e = spring(t - T_OPEN, 2.6, 9); jt = 5 * math.sin(t * 71) if sh else 0
            pm = base @ M(-500 + jt, -385 + 4 * br + jt * .5, .8 * jt * .5, .775, None, 500, 560)
            A(paper_back, pm @ (M(0, 0, 0, 1, .55 + .45 * e, 500, 806) if not fold else M()), fold)
            A(grip_hands, pm, "grip")
        # objetos na frente
        A(urn, F @ M(-185, 1010, 0, .62), t > CUTS[0] - .4)
        for k in range(4):  # fumacinha do café
            q = (t * .55 + k / 4) % 1; A(steam, F @ M(905 + 14 * math.sin(q * 7 + k), 1120 - 130 * q, 20 * math.sin(t + k), .5 + .7 * q), alpha=.55 * math.sin(math.pi * q))
        A(cup, F @ M(880, 1165, 0, .72))
        for i, (t0, x, y, n) in enumerate(PILES):
            if t0 < t and t < CUTS[3] or end:
                q = t - t0; fall = -1500 * max(0, 1 - q / .1) ** 1 if q < .1 else 0; sq = 1 - .16 * math.exp(-11 * max(q - .1, 0)) * math.cos(26 * (q - .1))
                A(pile, F @ M(x, y - 420 + fall, 0, .72, .72 * sq, 170, 676), 800 + i, n)
        if up:  # cédulas saltando da urna
            for k in range(6):
                q = (t - CUTS[0]) * 1.1 - k * .09
                if 0 < q < 1.4: A(sheet_paper, F @ M(-90 + (k - 2) * 75 * q, 960 - 620 * q + 640 * q * q, 260 * q * (1 if k % 2 else -1), .62, None, 100, 80))
        if end:
            q = t - CUTS[4]; A(paper_back, F @ M(110 + 130 * math.sin(q * 5), 520 + 230 * q, 18 * math.sin(q * 6), .42, .42 * (.55 + .45 * abs(math.cos(q * 5))), 500, 560), False)
        rise = sum(26 * spring(t - p[0] - .1, 2, 9) for p in PILES) if t < CUTS[3] or end else 0  # o mar de votos sobe
        A(heap, Cm(c, 1.25) @ M(-440 + 10 * math.sin(t * 1.3), 1190 - rise, 0, 1), blur=1.5)
    else:
        u = t - CUTS[3]; e = spring(u - .28, 2.2, 10)
        pm = F @ M(40, 95 + 4 * math.sin(t * 5), -7 * (1 - e) + 1.2 * math.sin(t * 9), .9, None, 500, 560)
        A(ballot, pm, u > 1.0 and u < 1.25 and not clean); A(grip_hands, pm @ M(0, 262), "thumb")
        A(heap, F @ M(-440, 1240 + 60 * (1 - e)), blur=7)
    for k in range(26):  # poeira no feixe de sol
        r = np.random.default_rng(k); x, y = r.uniform(120, 960), r.uniform(200, 1200); z = r.uniform(.5, 1.6)
        p = (int((x + 40 * math.sin(t * .8 + k)) % W), int((y - t * 26 * z) % 1500)); cv2.circle(cv, p, int(2 + 2 * z), (1, .86, .66), -1, cv2.LINE_AA)
    return cv


def grip_front():
    a = Art(1300, 1150, 390); f = 1; hand(a, 650 + 395, 245, -math.pi / 2 - .3, 1.0, -1, False, "grip", ring=True); return a


def steam():
    a = Art(80, 120, 770); a.ink([(40, 112), (22, 84), (54, 56), (30, 30), (44, 8)], 11, C["cream"]); return a


def out(i):
    t = i / FPS; f = np.clip(frame(t), 0, 1)
    for c in CUTS:  # 2 quadros antes, 3 depois
        d = i - round(c * FPS)
        if -2 <= d <= 2: f = zoom_blur(f, {-2: .16, -1: .42, 0: .46, 1: .22, 2: .08}[d])
    g = (finish(f, i) * 255 + .5).astype(np.uint8)
    for s, a, b in CAPS:
        if a <= t < b: g = caption(g, s, (t - a) * FPS >= 3, 1232, HERE + "/../fonts/Fredoka.ttf", 104)
    return g


def sound():
    """Efeitos sintetizados, cada pico no quadro do impacto, por baixo da voz."""
    import soundfile as sf
    sr = 44100; n = int(DUR * sr); x = np.zeros(n); r = np.random.default_rng(3)
    def put(s, t, g):
        i = int(t * sr); s = s[max(0, -i):]; i = max(i, 0); s = s[:n - i]; x[i:i + len(s)] += g * s
    T = lambda d: np.arange(int(d * sr)) / sr
    def lp(s, k): return np.convolve(s, np.ones(k) / k, "same")
    def whoosh(): t = T(.34); s = r.normal(0, 1, len(t)); return (lp(s, 14) - lp(s, 90)) * np.exp(-((t - .17) / .06) ** 2) * 3
    def thud(f=70): t = T(.4); return np.sin(2 * np.pi * (f * t + 18 * (1 - np.exp(-t * 30)) / 3)) * np.exp(-t * 13) + lp(r.normal(0, 1, len(t)), 20) * np.exp(-t * 45) * 1.6
    def paper(): t = T(.3); return (lambda s: s - lp(s, 8))(r.normal(0, 1, len(t))) * np.exp(-t * 11) * (.4 + .6 * np.abs(np.sin(t * 90)))
    def bell(): t = T(1.4); return sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t * d) for f, a, d in [(1318, 1, 4), (1976, .5, 5), (2637, .35, 7), (3520, .15, 9)])
    def sting(): t = T(.8); return sum(np.sign(np.sin(2 * np.pi * f * t)) * .3 for f in (233, 277, 330, 392)) * np.exp(-t * 6)
    def boing(): t = T(.5); return np.sin(2 * np.pi * (260 * t + 9 * np.sin(2 * np.pi * 9 * t) * np.exp(-t * 5))) * np.exp(-t * 7)
    x += lp(r.normal(0, 1, n), 60) * .010 * (1 + .5 * np.sin(np.arange(n) / sr * 31))  # ventilador
    for c in CUTS: put(whoosh(), c - .17, .20)
    for t, s, g in [(1.5, thud(160), .06), (1.72, thud(160), .06), (2.9, thud(110), .16), (3.05, paper(), .14), (3.3, paper(), .10), (T_OPEN, paper(), .24), (T_SHOCK, sting(), .13), (T_SHOCK, thud(60), .30), (T_SHOCK + .05, boing(), .12),
                    (CUTS[3] + .28, thud(55), .30), (CUTS[3] + .36, bell(), .11), (CUTS[4] + .05, paper(), .2), (CUTS[4] + .05, boing(), .10)]: put(s, t, g)
    for k, p in enumerate(PILES): put(thud(85 + 9 * k), p[0] + .1, .22); put(paper(), p[0] + .1, .08)
    v, sv = sf.read(D + "/audio/narracao.wav"); v = v.mean(1) if v.ndim > 1 else v
    assert sv == sr; x[:len(v)] += v[:n]
    sf.write(D + "/audio/mix.wav", np.tanh(np.stack([x, x], 1) * 1.02), sr)


def seg(k):
    N = int(DUR * FPS); a = [0] + [round(c * FPS) for c in CUTS] + [N]
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-pix_fmt", "yuv420p", "-threads", "2", f"{D}/cena{k}.mp4"], stdin=subprocess.PIPE)
    for i in range(a[k], a[k + 1]): p.stdin.write(out(i).tobytes())
    p.stdin.close(); assert p.wait() == 0; return k


if __name__ == "__main__":
    os.makedirs(D, exist_ok=True)
    if sys.argv[1] == "still":
        with Pool(4) as P: fr = P.map(out, [int(float(x) * FPS) for x in sys.argv[3:]], 1)
        n = 5; fr = [cv2.resize(f, (432, 768), interpolation=cv2.INTER_AREA) for f in fr]; fr += [np.zeros_like(fr[0])] * (-len(fr) % n)
        Image.fromarray(np.vstack([np.hstack(fr[i:i + n]) for i in range(0, len(fr), n)])).save(sys.argv[2], quality=92)
    else:
        with Pool(4) as P: list(P.imap_unordered(seg, [3, 0, 1, 2, 4, 5]))
        sound(); open(D + "/lista.txt", "w").write("".join(f"file cena{k}.mp4\n" for k in range(6)))
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-i", D + "/lista.txt", "-i", D + "/audio/mix.wav", "-c:v", "copy", "-af", "loudnorm=I=-14:TP=-1.5", "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", D + "/cacareco_teste.mp4"], check=True)
