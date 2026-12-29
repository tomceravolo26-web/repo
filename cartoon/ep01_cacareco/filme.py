"""Filme completo (63,5 s). Uso: python3 filme.py still saida.jpg t1 t2 ... | seg k | som"""
import sys, json, subprocess, types
from multiprocessing import Pool
from cenarios import *
import teste
from teste import steam
cv2.setNumThreads(1)
HERE = os.path.dirname(os.path.abspath(__file__)); D = HERE + "/filme"; FPS, W, H, DUR = 30, 1080, 1920, 63.5
S = 1.7; FUNDOS = {ceu, morros, recinto, grade, estrada, portao, muro, fachada, redacao, mesa2, predios, trilho, cabine, parede, tribunal, neve, heap}
_L = {}


def L(fn, *a):
    k = (fn.__name__,) + a
    if k not in _L:
        sc = 1.25 if fn in FUNDOS else S; im = fn(*a).render(sc)
        if k == ("urnona",): _L[("corte",)] = im
        _L[k] = (im, sc)
    return _L[k]


# (início, câmera inicial, câmera final) = x, y, zoom
SHOTS = [(10.20, (500, 1000, .84), (560, 990, .93)), (11.84, (760, 830, 1.35), (775, 815, 1.52)),
         (12.72, (420, 1000, .84), (600, 990, .92)), (15.25, (570, 800, 1.36), (600, 780, 1.5)),
         (16.45, (540, 1060, .84), (540, 1020, .92)), (18.58, (560, 930, 1.22), (580, 900, 1.36)),
         (19.75, (380, 960, .84), (640, 980, .9)), (21.75, (540, 900, 1.16), (560, 880, 1.26)),
         (23.38, (540, 980, .98), (540, 960, 1.06)), (24.42, (540, 890, 1.24), (540, 880, 1.32)),
         (25.63, (540, 1000, 1.0), (540, 960, 1.08)), (27.55, (520, 960, 1.0), (560, 940, 1.1)),
         (30.02, (620, 1010, .84), (480, 1000, .9)), (31.75, (560, 960, 1.2), (440, 960, 1.28)),
         (33.35, (620, 1000, .84), (460, 1000, .9)), (36.78, (640, 800, 1.36), (680, 780, 1.52)),
         (38.50, (540, 960, .95), (550, 940, 1.1)),
         (40.93, (540, 1000, .86), (540, 990, .92)), (42.22, (540, 930, 1.08), (540, 910, 1.14)), (43.18, (540, 930, 1.12), (540, 910, 1.18)), (44.14, (540, 930, 1.1), (540, 915, 1.18)),
         (45.12, (540, 1080, .84), (540, 880, .92)), (46.85, (520, 1000, .92), (560, 960, 1.0)), (48.35, (640, 930, 1.18), (655, 920, 1.26)),
         (49.72, (540, 960, .92), (540, 950, .98)),
         (51.34, (540, 1000, .84), (540, 980, .9)), (54.05, (540, 900, 1.16), (540, 880, 1.28)),
         (56.68, (440, 1000, .84), (580, 990, .92)), (58.85, (820, 860, 1.24), (830, 850, 1.34)), (60.92, (740, 830, 1.36), (780, 815, 1.6))]
CUTS = [s[0] for s in SHOTS]; CENAS = [0, 10.20, 12.72, 16.45, 19.75, 23.38, 25.63, 30.02, 33.35, 38.50, 40.93, 45.12, 49.72, 51.34, 56.68, DUR]
AVALANCHE, GOLPE, SELO = 48.5, 50.28, 50.72


def shot(t): return max(i for i, s in enumerate(SHOTS) if t >= s[0] - 1e-6)


def cam(t):
    i = shot(t); t0, a, b = SHOTS[i]; t1 = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else DUR; u = (t - t0) / (t1 - t0)
    c = [p + (q - p) * u for p, q in zip(a, b)]; c[2] *= 1 - .05 * (1 - spring(t - t0, 2.0, 9)); sh = 0
    for h, g in ((GOLPE, 20), (SELO, 16), (AVALANCHE + .25, 22)):
        if 0 <= t - h < .8: sh += g * math.exp(-8 * (t - h))
    return c[0] + sh * math.sin(t * 95), c[1] + sh * math.cos(t * 83) + 3 * math.sin(t * 1.9), c[2]


class Cena:
    def __init__(s, t):
        s.t = t; s.c = cam(t); s.cv = np.zeros((H, W, 3), np.float32); s.i = shot(t); s.u = t - SHOTS[s.i][0]; s.bl = max(0, (s.c[2] - 1.12) * 13)

    def A(s, m, fn, *a, d=1.0, **k):
        im, sc = L(fn, *a); draw(s.cv, im, teste.Cm(s.c, d) @ m, sc, **k)

    def fundo(s, fn, *a, d=.8, dx=0, dy=0): s.A(M(OX + dx, OY + dy), fn, *a, d=d, blur=s.bl, border=fn in (ceu, muro, fachada, cabine, parede, tribunal))

    def nuvens(s):
        for k in range(3): s.A(M((k * 620 + s.t * 34) % 1900 - 480, 120 + k * 130, 0, .9 - k * .16), nuvem, d=.5, blur=s.bl)

    def passaros(s):
        for k in range(3): s.A(M(1240 - (s.t * 95 + k * 190) % 1500, 250 + k * 44 + 14 * math.sin(s.t * 3 + k), sx=.42, sy=.42 * math.sin(s.t * 13 + k * 2)), bird, d=.6, blur=s.bl)

    def rino(s, x, y, k, mood="normal", rot=0, corpo_=True, dy=0):
        b = M(x, y, 0, k); r = 1 + .010 * math.sin(s.t * 2.6)
        if corpo_: s.A(b @ M(0, 0, 0, 1, r, 750, 1010), rcorpo)
        s.A(b @ M(1080 - 250, 430 - 480 + dy - 6 * math.sin(s.t * 2.6), rot + 1.6 * math.sin(s.t * 1.8), 1, None, 250, 480), rcabeca, mood)

    def gente(s, y, k, passo=170, n=8, amp=24, boca="riso", inv=False, d=1.12, seed=0, x0=-200, v=5.2):
        for j in range(n):
            q = (j * 5 + seed) % 6; ph = j * 1.7 + seed; s.A(M(x0 + j * passo, y - amp * abs(math.sin(s.t * v + ph)) + (j % 3) * 22, 3 * math.sin(s.t * v + ph), k, None, 210, 640), tipo, q, boca, inv, d=d, blur=.8 if d > 1 else 0)

    def pessoa(s, x, y, k, who, expr, roupa, cor, w=1.0, tilt=0, dy=0, bracos=(), sy=1.0, frente=()):
        """bracos: [(args de bra, ângulo, pivô)]; devolve a matriz do corpo."""
        br = math.sin(s.t * 3.2); base = M(x, y) @ np.diag([k, k, 1.]); bm = base @ M(-650, -190, 0, 1, 1 + .009 * br, 650, 1100)
        s.A(bm, corpo, roupa, cor, w)
        for ar, an, pv in bracos: s.A(bm @ M(0, 0, an, px=pv[0], py=pv[1]), bra, *ar)
        hm = base @ M(-500, -860 - 5 * br + dy, tilt + 1.3 * math.sin(s.t * 1.9), 1, sy, *HP)
        if who == "anacleto": s.A(hm, head, expr); s.A(hm @ M(0, -30, -4, px=500, py=400), visor)
        else: s.A(hm, cab, who, expr)
        for ar, an, pv in frente: s.A(bm @ M(0, 0, an, px=pv[0], py=pv[1]), bra, *ar)
        return bm


def ciclo(t, seq, p=.55):
    """Alterna expressões a cada p segundos com piscadas."""
    return seq[int(t / p) % len(seq)]


ALTO = ("rest", 1)
def B_ergue(cor, f=1, kind="rest", dark=False): X = lambda x: 650 + x * f; return (cor, ((X(290), 330), (X(470), 590), (X(500), 310)), X(505), 215, -math.pi / 2 + .1 * f, kind, -f, dark), (X(290), 330)
def B_mesa(cor, f=1): X = lambda x: 650 + x * f; return (cor, ((X(300), 330), (X(480), 560), (X(250), 660)), X(165), 670, 0 if f < 0 else math.pi, "rest", f, f < 0), (X(300), 330)
def arm_(b, an=0): return (b[0], an, b[1])


def c2(s):
    t = s.t; s.fundo(ceu, d=.4); s.nuvens(); s.passaros(); s.fundo(morros, d=.55); s.A(M(-180, 430, 2 * math.sin(t), .9, None, 350, 980), palmeira, d=.75, blur=s.bl); s.A(M(720, 380, -2 * math.sin(t * 1.1), .95, None, 350, 980), palmeira, d=.75, blur=s.bl); s.fundo(recinto)
    p = t > 12.12 and t < 12.42; s.rino(-10, 590, .72, "pisca" if p else "normal", -4 * spring(t - 11.95, 2, 8) if t > 11.95 else 3 * math.sin(t * 2.4)); s.A(M(OX, 1370), grade, d=1.2, blur=1.2)


def comboio(s, tema, dirc):
    t = s.t; s.fundo(ceu, tema, d=.4)
    if tema == "dia": s.nuvens(); s.passaros()
    s.fundo(morros, tema, d=.55, dx=-dirc * ((t - 12) * 26 % 200) + 60 * dirc); s.fundo(estrada, tema, d=.9)
    for k in range(4): s.A(M((k * 560 - dirc * t * 420) % 2240 - 760, 420, 0, .85), palmeira, d=.85, blur=s.bl + 1)
    for k in range(6): s.A(M((k * 330 - dirc * t * 900) % 1980 - 500, 1455), faixa)
    y = 745 + 7 * abs(math.sin(t * 9)); m = M(40, y, .7 * math.sin(t * 9)) @ np.diag([.68, .68, 1.])
    if dirc < 0: m = M(1040, y, -.7 * math.sin(t * 9)) @ np.diag([-.68, .68, 1.])
    hx = 40 + (500 if dirc > 0 else 1500 - 500 - 260) * .68
    s.A(m, caminhao, "tras"); s.A(M(hx - 330 + (150 if dirc < 0 else 40), y + 24, 0, .42), rcorpo); mood = "triste" if tema == "noite" else ("pisca" if 15.9 < t < 16.1 else "normal")
    s.A(M(hx - 130, y - 420 + 5 * math.sin(t * 9 + 1), (4 if tema == "noite" else -3) + 3 * math.sin(t * 2.6), .62, None, 250, 480), rcabeca, mood); s.A(m, caminhao, "frente"); s.A(M(40 + (300 if dirc > 0 else 790) * .68, y + 300, 0, .66), letreiro)
    for wx in (240, 1200): X = 40 + (wx if dirc > 0 else 1500 - wx) * .68; s.A(M(X - 130, y + 380, dirc * t * 560, .72, None, 130, 130), roda)
    for k in range(5): q = (t * 1.6 + k / 5) % 1; s.A(M((60 if dirc > 0 else 1010) - dirc * 260 * q - 90, y + 440 - 60 * q, 0, .2 + .35 * q), nuvem, alpha=.7 * (1 - q))
    if tema == "noite":
        for k in range(14): q = (t * .5 + k * .071) % 1; s.A(M(k * 97 - 60 + 200 * q, 1750 - 300 * q, 200 * q + k * 40, .22), sheet_paper, alpha=.8)


def c3(s): comboio(s, "dia", 1)
def c9(s): comboio(s, "noite", -1)


def c4(s):
    t = s.t; s.fundo(ceu, d=.4); s.nuvens(); s.passaros(); s.A(M(-240, 420, 2 * math.sin(t), .9, None, 350, 980), palmeira, d=.7); s.A(M(760, 420, 2 * math.cos(t), .9, None, 350, 980), palmeira, d=.7); s.fundo(portao, d=.85); s.A(M(OX, 420 + 8 * math.sin(t * 2)), bandeirinhas, d=.9, blur=s.bl)
    j = -26 * abs(math.sin(t * 5)) if t > 18.6 else 0; s.A(M(135, 1060, 0, .62), pedestal); s.rino(165, 568 + j, .5, "pisca" if 19.1 < t < 19.35 else "normal", -8 * spring(t - 18.62, 2, 7) if t > 18.62 else 2 * math.sin(t * 3))
    s.gente(1150, .74, 165, 9, 26, d=1.05, seed=2); 
    for k in range(7):
        q = (t * .85 + k * .143) % 1; s.A(M(k * 170 - 60, 1330 - 900 * q * (1 - q) * 2.6, 360 * q * (1 if k % 2 else -1), .75, None, 130, 90), chapeu, d=1.08)
    s.gente(1350, 1.0, 200, 8, 34, d=1.2, seed=1)


def c5(s):
    t = s.t; s.fundo(muro, d=.85); e = spring(t - 20.75, 1.9, 7); y = 910 + 900 * (1 - e)
    if t > 20.75:
        ac = 13 * math.sin(t * 11); s.pessoa(540, y, .8, "candidato", ciclo(t, ["riso", "riso", "convencido", "riso", "pisca"], .42), "terno", "cob", .86, 4 * math.sin(t * 5.5), 0, [arm_(B_ergue("cob", 1), ac)], frente=[arm_(B_mesa("cob", -1), 3 * math.sin(t * 4))])
    for k in range(9): q = (t * .55 + k * .111) % 1; s.A(M(k * 140 - 120 + 60 * math.sin(q * 9 + k), 1500 * q - 100, 90 * math.sin(q * 8 + k), .5, None, 100, 80), sheet_paper, d=1.1)
    s.gente(1330, .95, 200, 8, 7, "fechada", d=1.15, seed=4, v=2.2)


def c6(s):
    t = s.t; s.fundo(fachada, d=.85); r = t - 24.45; ra = spring(r, 2.4, 8); tr = 3 * math.sin(t * 50) if -.5 < r < .2 else 0
    f = lambda q: ("cobL", ((650 + 290 * q, 330), (650 + 470 * q, 570), (650 + 300 * q, 350)), 650 + 225 * q, 325, math.pi if q > 0 else 0, "grip", -1 if q > 0 else 1, q < 0)
    X = ciclo(t, ["neutra", "raiva", "pisca", "raiva"], .32) if r < 0 else ("grito" if r < .75 else "raiva")
    if r < 0: s.A(M(0, 0), corpo, "avental", "cobL", 1.1, alpha=0)
    hold = [arm_((f(-1), (360, 330)), 20 * ra), arm_((f(1), (940, 330)), -20 * ra)]
    s.pessoa(540, 880, .82, "dona", X, "avental", "cobL", 1.1, -3 * math.sin(t * 6) + tr, 12 * abs(math.sin(t * 6)))
    for q, sg in ((0, -1), (1, 1)): s.A(M(540 - 200 + sg * 135 * ra, 755 - 62 * ra + tr, sg * 26 * ra, .72, None, 200, 230), papelote, q)
    bm = M(540, 880) @ np.diag([.82, .82, 1.]) @ M(-650, -190)
    for ar, an, pv in hold: s.A(bm @ M(0, 0, an, px=pv[0], py=pv[1]), bra, *ar)
    if r > 0:
        for k in range(10): q = r * 1.1; s.A(M(500 + (k - 4.5) * 190 * q, 1000 - 620 * q + 900 * q * q + (k % 3) * 40, 400 * q * (1 if k % 2 else -1), .26), sheet_paper)
    s.A(M(OX, 1350), mesa2, "red", d=1.1); 


def c7(s):
    t = s.t
    if t < CUTS[11]:
        u = s.u; s.fundo(ceu, "noite", d=.4); s.fundo(redacao, d=.7); tq = int(u * 9); s.A(M(140 - (tq % 7) * 5, 560 - 400 * ease(u / 1.5) - 8 * (tq % 2), .4 * math.sin(t * 20), 1.05), folha); s.A(M(-10, 1170 + 4 * (tq % 2), 0, .98), maquina, d=1.05)
        for q in (-1, 1):
            hit = abs(math.sin(u * 14 + (q > 0) * 1.6)); s.A(M(540 - 650 + 230 * q, 1060 - 46 * hit + 30, 3 * q * hit), bra, "cream", ((650 + 260 * q, 1150), (650 + 190 * q, 900), (650 + 40 * q, 640)), 650 + 10 * q, 570, -math.pi / 2 - .22 * q, "rest", -q, q < 0, d=1.1)
    else:
        s.fundo(ceu, "noite", d=.4); s.fundo(redacao, d=.75); s.A(M(60, -560, 3 * math.sin(t * 2), .95, None, 250, 0), lamp, d=.8, blur=s.bl)
        u = s.u; e = spring(t - 28.7, 2, 8); X = ciclo(t, ["convencido", "riso", "convencido", "pisca"], .5) if t > 28 else "convencido"; b = B_ergue("cream", 1, "grip")
        bm = s.pessoa(470, 900, .82, "jornalista", X, "suspensorio", "cream", .92, -5 + 3 * math.sin(t * 7) * (t > 28), 6 * abs(math.sin(t * 9)) * (t > 28), frente=[arm_(B_mesa("cream", -1), 0)])
        an = 48 * (1 - e); m = bm @ M(0, 0, an, px=940, py=330); s.A(m @ M(920, -330, 5 + 2 * math.sin(t * 6), .62), folha); s.A(m, bra, *b[0])
        for k in range(4): q = (t * .5 + k / 4) % 1; s.A(M(585 + 24 * math.sin(q * 7 + k), 720 - 300 * q, 20 * math.sin(t + k), .7 + q), steam, alpha=.6 * math.sin(math.pi * q))
        s.A(M(OX, 1310), mesa2); s.A(M(330, 1130, 0, .42), maquina)
        for k in range(5): s.A(M(60 + k * 210, 1420 + (k % 2) * 90, k * 37, .8), sheet_paper, d=1.1)


def c8(s):
    t = s.t; s.fundo(ceu, d=.4); s.nuvens(); s.fundo(predios, d=.7, dx=((t - 30) * -40)); s.A(M(OX, 330 + 8 * math.sin(t * 2)), bandeirinhas, 1, d=.8, blur=s.bl); s.A(M(OX, 1240), trilho)
    x = -90 + 1400 * (1 - ease((t - 29.7) / .9)) ** 2 - 26 * (t - 30.6); y = 545 + 6 * math.sin(t * 13); m = M(x, y, .5 * math.sin(t * 6.5)) @ np.diag([.8, .8, 1.]); s.A(m, bonde, "tras")
    tmp = s.cv.copy()
    for k in range(6): s.A(m @ M(110 + k * 250, 130 - 34 * abs(math.sin(t * 6.4 + k)), 5 * math.sin(t * 6.4 + k * 2), .8, None, 210, 640), tipo, (k * 5 + 2) % 6)
    yl = int((y + 720 * .8 - s.c[1]) * s.c[2] + 960); s.cv[yl:] = tmp[yl:]
    s.A(m, bonde, "frente")
    for wx in (300, 1330): s.A(M(x + wx * .8 - 130, y + 575, -t * 300, .72, None, 130, 130), roda)
    for k in range(12): q = (t * .6 + k * .083) % 1; s.A(M(k * 105 - 60 + 40 * math.sin(q * 9 + k), 1300 * q - 60, 300 * q + k * 50, .3, None, 100, 80), sheet_paper, d=1.1)
    s.gente(1370, .95, 200, 8, 46, d=1.2, seed=3, v=6.4)


def c10(s):
    t = s.t; s.fundo(cabine, d=.7); s.gente(560, .8, 210, 6, 6, "fechada", d=.8, seed=1, x0=170, v=2); p = .82; n = min(int(s.u / p), 2); v = s.u - n * p if s.u < 3 * p else p
    y = -520 + 560 * ease(v / .22) + 330 * ease((v - .3) / .22) - 700 * ease((v - .6) / .2); drop = ease((v - .3) / .24); cor = ["cobL", "red", "cream"][n]
    s.A(M(-30, 700, 0, .95, .95 - .02 * math.exp(-12 * abs(v - .52)), 570, 1240), urnona)
    ty = 240 + 560 * ease(v / .22) - 560 + 330 * drop; m = M(568 - 260 * .9, ty + 330 - (0 if v < .6 else 0), 2 * math.sin(t * 9), .9)
    if v < .62:
        tmp = s.cv.copy(); s.A(m, cedula); yl = int((861 - s.c[1]) * s.c[2] + 960); s.cv[max(yl, 0):] = tmp[max(yl, 0):]
    s.A(M(568 - 650, y + 70 - 830), bra, cor, ((760, 30), (790, 640), (690, 1040)), 660, 1130, math.pi / 2 + .1, "grip", 1, n == 1)


def c11(s):
    t = s.t; i = s.i - 17
    if i == 0:
        s.fundo(parede, "gold", d=.8); s.A(M(60, -520, 3 * math.sin(t * 2), .95, None, 250, 0), lamp, d=.85); s.A(M(OX, 1140), mesa2)
        for k in range(3): t0 = 41.05 + k * .28; q = t - t0; s.A(M(-30 + k * 390, 700 - 26 * math.exp(-6 * max(q, 0)) * (q > 0), 0, .78, .78 * (1 + .1 * math.exp(-7 * q) * math.cos(20 * q) if q > 0 else 1), 250, 504), urn, q > 0); [s.A(M(110 + k * 390 + (j - 3.5) * 100 * q, 720 - (1500 - (j * 5 % 4) * 230) * q + 1300 * q * q, 420 * q * (1 if j % 2 else -1), .62, None, 100, 80), sheet_paper) for j in range(8) if q > 0]
        s.A(M(-440, 1420), heap, d=1.2, blur=1.2); return
    who, cor, rp, seq, fundo_, wd = [("anacleto", "red", None, ["choque", "raiva", "choque"], "gold", 1), ("velha", "cobL", "camisa", ["grito", "raiva", "grito"], "creamS", .72), ("jovem", "gold", "camisa", ["riso", "choque", "riso"], "cobL", .82)][i - 1]
    s.fundo(parede, fundo_, d=.8); e = spring(s.u - .02, 2.3, 8); X = ciclo(s.u, seq, .32); an = 60 * (1 - e) + 5 * math.sin(t * 30)
    if i == 1:
        bm = M(440, 900) @ np.diag([.8, .8, 1.]) @ M(-650, -190); s.A(bm, body); s.A(bm, arm, -1, "mesa"); hm = M(440, 900) @ np.diag([.8, .8, 1.]) @ M(-500, -870, 5 * math.sin(t * 24), 1, None, *HP); s.A(hm, head, X); s.A(hm @ M(0, -60, -8, px=500, py=400), visor); b = B_ergue("cream", 1, "grip")
    else: b = B_ergue(cor, 1, "grip"); bm = s.pessoa(440, 900, .8, who, X, rp, cor, wd, 5 * math.sin(t * 22), 0, frente=[arm_(B_mesa(cor, -1), 0)])
    m = bm @ M(0, 0, an, px=940, py=330); s.A(m @ M(920, -160, 6, .82), cedula); s.A(m, bra, *b[0]); s.A(M(OX, 1330), mesa2)
    for q, x in ((0, -90), (1, 900)): s.A(M(x, 990, 0, .72, .72 * (1 + .05 * math.exp(-5 * s.u) * math.cos(25 * s.u)), 170, 676), pile, 840 + i * 2 + q, 13 + 3 * q)
    s.A(M(-440, 1480), heap, d=1.2, blur=1.2)


def c12(s):
    t = s.t; s.fundo(ceu, d=.4); s.nuvens(); s.passaros()
    if s.i == 21:
        s.fundo(predios, d=.6, dy=460); e = ease(s.u / 1.1); y = 1500 - 900 * e; s.A(M(-310, y), montanha); s.A(M(540 - 250, y - 372 + 6 * math.sin(t * 9), 4 * math.sin(t * 3), .74, None, 250, 480), rcabeca, "pisca" if t > 46.45 else "normal"); s.A(M(490, y - 40, 5 * math.sin(t * 6), .64, None, 350, 620), placa, "~100 MIL")
        for k in range(16): q = (t * 1.1 + k * .0625) % 1; s.A(M(k * 78 - 60, 1700 * q - 200, 300 * q + k * 40, .42, None, 100, 80), sheet_paper, d=1.1)
        return
    s.fundo(predios, d=.7); s.A(M(OX, 1290), trilho); a = t - AVALANCHE; e = ease(a / .35); X = ciclo(t, ["riso", "convencido", "riso", "pisca"], .4) if a < -.25 else "choque"
    s.pessoa(470, 900, .8, "candidato", X, "terno", "cob", .86, 5 * math.sin(t * (5 if a < 0 else 30)), 0, [arm_(B_ergue("cob", -1), 8 * math.sin(t * 9))], frente=[arm_(B_ergue("cob", 1, "grip"), 0)])
    s.A(M(662, 634, 3 * math.sin(t * 5), .6), placa, "10 MIL"); s.A(M(-160, 800, 0, .9), pile, 861, 7); s.A(M(OX, 1360), mesa2)
    if a > 0:
        s.A(M(-440, 940 - 1500 * (1 - e) + 50 * (1 - spring(a - .3, 2, 7))), heap, d=1.05)
        for k in range(12): q = min(a * 1.3, 1.3); s.A(M(540 + (k - 5.5) * 150 * q, 900 - (k * 5 % 4) * 90 * q - 900 * q + 1000 * q * q, 420 * q * (1 if k % 2 else -1), .5), sheet_paper)


def c13(s):
    t = s.t; s.fundo(tribunal, d=.8); g = t - GOLPE; bate = g >= -.04; X = "raiva" if g < -.1 else ("grito" if g < .9 else "raiva"); im = math.exp(-9 * max(g, 0)) if bate else 0
    for x in (-110, 850): s.A(M(x, 660 - 70 * im * abs(math.sin(14 * g)), 0, .7, None, 170, 676), pile, 870 + int(x > 0), 11)
    bm = s.pessoa(500, 900, .8, "juiz", X, "toga", "hair", 1.12, 3 * math.sin(t * 8), 26 * im, bracos=[] if bate else [arm_(B_mesa("hair", -1), 0)])
    s.A(M(OX, 1290 + 14 * im), mesa2)
    if not bate:  # martelo no alto
        b = B_ergue("hair", 1, "grip"); m = bm @ M(0, 0, 10 - 16 * ease((t - 49.75) / .4), px=940, py=330); s.A(m @ M(1155 - 640, 215 - 312, 74, .8, None, 640, 312), martelo); s.A(m, bra, *b[0])
    else:  # pose do golpe: troca em 1 quadro
        b = B_mesa("hair", 1); s.A(bm @ M(800 - 640, 640 - 312 - 40 * abs(math.sin(9 * g)) * im, -6 + 14 * im * abs(math.sin(9 * g)), .95, None, 640, 312), martelo); s.A(bm @ M(0, -24), bra, *b[0])
    q = t - SELO
    if q > 0: k = 1 + 1.6 * math.exp(-22 * q); s.A(M(540 - 450, 1390, -7, 1.02 * k, None, 450, 210), carimbo, alpha=min(1, q * 14))


def c14(s):
    t = s.t; s.fundo(ceu, d=.4); s.nuvens(); s.fundo(neve, d=.8); s.A(M(540 - 750 * .74, 440, 0, .74), palco); s.rino(180, 830 - 14 * abs(math.sin(t * 4)), .42, "pisca" if 55.2 < t < 55.45 else "normal", -6 + 5 * math.sin(t * 4)); s.A(M(OX, 330 + 8 * math.sin(t * 2)), bandeirinhas, 2, d=.9, blur=s.bl)
    s.gente(1140, .74, 165, 9, 24, inv=True, d=1.05, seed=2, v=4.6); s.gente(1340, 1.0, 205, 8, 32, inv=True, d=1.2, seed=5, v=4.6)
    for k in range(90): r = np.random.default_rng(k); z = r.uniform(.6, 1.6); p = (int((r.uniform(0, 1080) + 50 * math.sin(t * 1.2 + k)) % W), int((r.uniform(0, 1920) + t * 190 * z) % H)); cv2.circle(s.cv, p, int(3 + 4 * z), (1, .98, .94), -1, cv2.LINE_AA)


def c15(s):
    t = s.t; s.fundo(ceu, "tarde", d=.4); s.passaros(); s.fundo(morros, "tarde", d=.55); s.A(M(-200, 420, 2 * math.sin(t), .95, None, 350, 980), palmeira, d=.75, blur=s.bl); s.fundo(recinto, "tarde")
    mast = "mastiga" if int(t * 3.4) % 2 else "pisca_feno" if t > 58.85 else "normal"; mast = "pisca" if 62.35 < t < 62.75 else mast
    s.rino(-10, 590, .72, mast, 2.2 * math.sin(t * 4) - (5 * spring(t - 62.3, 2, 7) if t > 62.3 else 0)); s.A(M(560, 1035, 0, .8), palanque)
    if t < CUTS[29]:
        for k in range(5): f = (int(t * 3.1) + k * 2) % 7 == 0; f and s.A(M(k * 250 - 60, 1230, 0, .5), brilho, alpha=.9, d=1.1)
    s.gente(1360, .95, 200, 8, 10, "fechada", d=1.2, seed=0, v=2.6)


def brilho():
    a = Art(300, 300, 1400); a.fill([(150 + (140 if k % 2 == 0 else 46) * math.cos(k * math.pi / 8), 150 + (140 if k % 2 == 0 else 46) * math.sin(k * math.pi / 8)) for k in range(16)], "#fff6d8", sp=False); return a


FN = [None, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13, c14, c15]
FALAS = {5: "O NOME DELA|É CACARECO.", 6: "SIM, ELA.", 7: "NASCEU NO|ZOOLÓGICO|DO RIO|E FOI EMPRESTADA|A SÃO PAULO|PARA A|INAUGURAÇÃO|DO ZOOLÓGICO|DA CIDADE.", 8: "VIROU ESTRELA!", 9: "ENQUANTO ISSO,|CENTENAS DE|CANDIDATOS|DISPUTAM UMA|VAGA NA|CÂMARA.", 10: "E MUITA GENTE|NÃO QUER|NENHUM DELES.",
         11: "AÍ UM|JORNALISTA,|ITABORAÍ|MARTINS,|SOLTA A PIADA:|VOTA NO|RINOCERONTE.", 12: "A PIADA PEGA.", 13: "A CIDADE|INTEIRA ENTRA|NA CAMPANHA.", 14: "SÓ QUE, DIAS|ANTES DA|ELEIÇÃO,|CACARECO|É DEVOLVIDA|AO RIO.", 15: "A CANDIDATA|FOI EMBORA...", 16: "E SÃO PAULO|VOTA NELA|MESMO ASSIM!", 17: "AS URNAS|SE ABREM.",
         18: "CACARECO.", 19: "CACARECO!", 20: "CACARECO!", 21: "CERCA DE|CEM MIL|VOTOS!", 22: "O HUMANO|MAIS VOTADO|FEZ POUCO|MAIS DE|DEZ MIL.", 23: "A JUSTIÇA|ANULA TUDO.", 24: "MAS A PIADA|ATRAVESSA|O CONTINENTE|E INSPIRA|UM PARTIDO|NO CANADÁ:|O PARTIDO|RINOCERONTE.", 25: "CACARECO|NUNCA FEZ|DISCURSO,|NUNCA|PROMETEU NADA|E NUNCA|PEDIU VOTO.", 26: "TALVEZ|POR ISSO|TENHA GANHADO."}


def legendas():
    T = json.load(open(D + "/audio/timing.json"))["sentences"]; out = [c for c in teste.CAPS if c[0] != "RINOCERONTE."] + [("RINOCERONTE.", 9.12, 10.16)]
    for i, f in FALAS.items():
        p = f.split("|"); w = [len(x) + (3 if x[-1] in ",:." else 0) for x in p]; a, b = T[i]["start"], T[i]["end"]; ac = 0
        for x, k in zip(p, w): out.append((x, a + (b - a) * ac / sum(w), a + (b - a) * (ac + k) / sum(w) + (.1 if ac + k == sum(w) else 0))); ac += k
    return out


CAPS = legendas()


def out(i):
    t = i / FPS
    if t < CUTS[0]: f = np.clip(teste.frame(t), 0, 1); cs = teste.CUTS[:4] + [CUTS[0]]
    else: s = Cena(t); FN[max(k for k, c in enumerate(CENAS) if t >= c - 1e-6)](s); f = np.clip(s.cv, 0, 1); cs = CUTS
    for c in cs:
        d = i - math.ceil(c * FPS - 1e-6)
        if -2 <= d <= 2: f = zoom_blur(f, {-2: .16, -1: .42, 0: .46, 1: .22, 2: .08}[d])
    g = (finish(f, i) * 255 + .5).astype(np.uint8)
    for x, a, b in CAPS:
        if a <= t < b: g = caption(g, x, (t - a) * FPS >= min(3, (b - a) * FPS * .3), 1232, HERE + "/../fonts/Fredoka.ttf", 104 if len(x) < 14 else 92)
    return g


BL = [0, 85, 170, 255] + [int(x * 30) for x in np.linspace(10.2, DUR, 21)[:-1]] + [int(DUR * 30)]


def seg(k):
    f = f"{D}/p{k:02d}.mp4"; p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-c:v", "libx264", "-crf", "17", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-threads", "1", "-f", "mp4", f + ".tmp"], stdin=subprocess.PIPE)
    for i in range(BL[k], BL[k + 1]): p.stdin.write(out(i).tobytes())
    p.stdin.close(); assert p.wait() == 0; os.replace(f + ".tmp", f); _L.clear(); teste._L.clear(); print("bloco", k, flush=True)


if __name__ == "__main__":
    if sys.argv[1] == "still":
        with Pool(4) as P: fr = P.map(out, [int(float(x) * FPS) for x in sys.argv[3:]], 1)
        n = 7; fr = [cv2.resize(f, (324, 576), interpolation=cv2.INTER_AREA) for f in fr]; fr += [np.zeros_like(fr[0])] * (-len(fr) % n)
        Image.fromarray(np.vstack([np.hstack(fr[i:i + n]) for i in range(0, len(fr), n)])).save(sys.argv[2], quality=90)
    else:
        ks = [int(x) for x in sys.argv[2:]] or [k for k in range(len(BL) - 1) if not os.path.exists(f"{D}/p{k:02d}.mp4")]
        with Pool(4, maxtasksperchild=1) as P: P.map(seg, ks, 1)
