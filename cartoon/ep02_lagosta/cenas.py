"""Cenas do EP02. Cada função recebe o Plano s (tempo local s.u, duração s.dur) e desenha um quadro."""
from arte2 import *
from marca import jura
S, SF = 1.7, 1.25
FUNDOS = {"ceu", "fundomar", "sala", "recife", "estaleiro", "conves", "mesa", "amurada", "ondas", "onda"}
L = None  # preenchido pelo serie.py
CH, RA, RI, NE, CO, GR = ["choque", "raiva", "choque"], ["raiva", "neutra", "raiva", "pisca"], ["riso", "convencido", "riso", "pisca"], ["neutra", "pisca", "neutra", "raiva"], ["convencido", "riso", "convencido", "pisca"], ["grito", "raiva", "grito"]


def ap(u, t0=0, f=2.1, d=8): return spring(u - t0, f, d)
def ciclo(t, seq, p=.5): return seq[int(max(t, 0) / p) % len(seq)]
def arm_(b, an=0): return (b[0], an, b[1])
def B_ergue(cor, f=1, kind="rest"): X = lambda x: 650 + x * f; return (cor, ((X(290), 330), (X(470), 590), (X(500), 310)), X(505), 215, -math.pi / 2 + .1 * f, kind, -f), (X(290), 330)
def B_mesa(cor, f=1): X = lambda x: 650 + x * f; return (cor, ((X(300), 330), (X(480), 560), (X(250), 660)), X(165), 670, 0 if f < 0 else math.pi, "rest", f, f < 0), (X(300), 330)


class Plano:
    def __init__(s, c, u, dur, hor, W, H): s.c, s.u, s.t, s.dur, s.hor, s.W, s.H = c, u, u, dur, hor, W, H; s.cv = np.zeros((H, W, 3), np.float32); s.bl = max(0, (c[2] - 1.2) * 9)
    def cam(s, d):
        c = s.c; x, y = 540 + (c[0] - 540) * d, 960 + (c[1] - 960) * d; z = 1 + (c[2] - 1) * (.45 + .55 * d); return np.array([[z, 0, s.W / 2 - x * z], [0, z, s.H / 2 - y * z], [0, 0, 1.]])
    def A(s, m, fn, *a, d=1.0, **k):
        if math.hypot(m[0, 0], m[1, 0]) > .02: im, sc = L(fn, *a); draw(s.cv, im, s.cam(d) @ m, sc, **k)
    def fundo(s, fn, *a, d=.8, dx=0, dy=0): s.A(M(OX + dx, OY + dy), fn, *a, d=d, blur=s.bl, border=True)
    def P(s, x, y, k, rot, fn, *a, d=1.0, alpha=1.0, fx=1):  # peça centrada
        im, sc = L(fn, *a); h, w = im.shape[0] / sc, im.shape[1] / sc; s.A(M(x, y, rot) @ np.diag([k * fx, k, 1.]) @ M(-w / 2, -h / 2), fn, *a, d=d, alpha=alpha)
    def nuvens(s, y=140, n=3):
        y += 210 if s.hor else 0
        for k in range(n): s.A(M((k * 700 + s.t * 30) % 2300 - 800, y + (k % 2) * 150, 0, .8 - k * .12), nuv, k % 2, d=.5, blur=s.bl)
    def esc(s, c1="cob", c2="cobS", v=40): s.A(M(-900 - (s.u * v) % 240, -500), ondas, c1, c2, d=.75, border=True)
    def onda(s, k, y, t="dia", v=60, d=1.0): s.A(M(-900 + 14 * math.sin(s.t * 1.3 + k) - (s.t * v + k * 90) % 260, y + 7 * math.sin(s.t * 1.7 + k * 1.4)), onda, k, t, d=d, blur=0); k == 2 and not s.hor and y < 1300 and s.embaixo()
    def embaixo(s):  # vertical: a vida embaixo do barco, no lugar da água vazia
        [s.P((j * 610 - s.t * (70 + 20 * j)) % 1900 - 400, 1450 + 110 * j, .30 + .05 * j, 3 * math.sin(s.t * 3 + j), peixe, j, fx=-1, d=1.1, alpha=.8) for j in range(3)]; s.A(M(OX, 1790), chao, d=1.1); lagx(s, (300 + s.t * 60) % 1700 - 200, 1830, .34)
    def bob(s, f=0): return 9 * math.sin(s.t * 1.9 + f), 1.1 * math.sin(s.t * 1.5 + f)
    def nav(s, x, y, k, fx, fn, *a, wl=760, w=1800, f=0, d=1.0, rot=0): b, r = s.bob(f); s.A(M(x, y + b, r + rot) @ np.diag([k * fx, k, 1.]) @ M(-w / 2, -wl), fn, *a, d=d)
    def fumo(s, x, y, k=1, v=-1):
        for j in range(6): q = (s.t * .45 + j / 6) % 1; s.P(x + v * 260 * q * k, y - 190 * q * k, k * (.3 + .8 * q), 50 * q, fumaca, alpha=.75 * (1 - q))
    def confetes(s, n=26, v=.45):
        for j in range(n): q = (s.u * v + j * .377) % 1; s.A(M(-380 + (j * 397) % 1850 + 40 * math.sin(q * 9 + j), -80 + 1700 * q, 400 * q + j * 50, .8), confete, j, d=1.1)
    def notas(s, n=8):
        for k in range(n): q = (s.u * .45 + k / n) % 1; s.A(M(-280 + k * 1650 / n + 40 * math.sin(q * 9 + k), 1120 - 950 * q, 16 * math.sin(s.u * 5 + k), .55), nota, k % 3, d=1.05, alpha=min(1, 4 * (1 - q)))
    def bolhas(s, x, y, n=7, h=600, k=.5):
        for j in range(n): q = (s.t * .5 + j / n) % 1; s.A(M(x + (j * 67) % 130 + 22 * math.sin(q * 11 + j), y - h * q, 0, k * (.4 + .6 * ((j * 37) % 10) / 10)), bolha, alpha=min(1, 3 * (1 - q)))
    def multidao(s, fn, y, k, n, passo=200, amp=30, v=6, d=1.15, x0=-420):
        for j in range(n): s.A(M(x0 + j * passo, y - amp * abs(math.sin(s.t * v + j * 1.7)), 4 * math.sin(s.t * v + j), k, None, 230, 600), fn, j, d=d)
    def pes(s, x, y, k, who, seq, pose="mesa", obj=None, ent=0., oy=-190):
        roupa, cor, w, t = CAST[who]; y += 900 * (1 - ap(s.u, ent, 1.9, 8)); br = math.sin(s.t * 3.2); X = ciclo(s.u + x * .001, seq, .45); base = M(x, y) @ np.diag([k, k, 1.]); bm = base @ M(-650, -190, 0, 1, 1 + .009 * br, 650, 1100); ac = cor
        A = lambda b, an: s.A(bm @ M(0, 0, an, px=b[1][0], py=b[1][1]), bra, *b[0], t)
        s.A(bm, corpo, roupa, cor, w); s.A(base @ M(-500, -860 - 5 * br, 3 * math.sin(s.u * 5 + x), 1, None, 500, 860), cab, who, X); A(B_mesa(ac, -1), 2 * math.sin(s.u * 4 + x))
        if pose == "mesa": A(B_mesa(ac, 1), 2 * math.sin(s.u * 3.6)); return
        an = 10 * math.sin(s.u * 10) if pose == "acena" else 3 * math.sin(s.u * 7); b = B_ergue(ac, 1, "grip" if pose == "alto" else "rest"); m = bm @ M(0, 0, an, px=940, py=330)
        if obj: im, sc = L(*obj); ww, hh = im.shape[1] / sc, im.shape[0] / sc; q = 500 / max(ww, hh * .9); s.A(m @ M(1155 - ww * q / 2, 190 - hh * q, 4, q), *obj)
        s.A(m, bra, *b[0], t)


def V_(s, a, b): return b if s.hor else a
def OYY(s): return 780 if s.hor else 740


# ---------- MAR ----------
def duelo(s, t="dia", perto=0, tiro=0):
    s.fundo(ceu, t, d=.4); s.nuvens(); s.onda(0, 860, t, 40, .8); q = perto * 90 * ease(s.u / max(s.dur, .5))
    if s.hor: s.nav(-40 + q, 1000, .50, 1, destroier, "fr"); s.nav(1120 - q, 1010, .50, -1, destroier, "br", "D 27", 1, f=2)
    else: s.nav(300 + q, 900, .40, 1, destroier, "fr"); s.onda(1, 915, t, 60, .9); s.nav(800 - q, 1110, .50, -1, destroier, "br", "D 27", 1, f=2)
    s.onda(1, 975 if s.hor else 1085, t, 60); s.onda(2, 1100 if s.hor else 1230, t, 90, 1.1)


def navio(s, p="fr", t="dia", av=0, fx=1, n=1):
    s.fundo(ceu, t, d=.4); s.nuvens(); s.onda(0, 880, t, 60, .8); x = 540 + fx * (-60 + 120 * s.u / max(s.dur, .5)); a = ("fr", "D 636", int(fx < 0)) if p == "fr" else ("br", "D 27", int(fx < 0))
    if n > 1:
        for j in range(n - 1, 0, -1): s.nav(x - fx * j * 420, 960 - j * 40, .62 - .13 * j, fx, destroier, "br", ("D 27", "D 29", "D 30", "D 21")[j], int(fx < 0), f=j)
    k = V_(s, .60, .70) * (1 if n == 1 else .85); s.fumo(x - fx * 330 * k, 1030 - 480 * k, .8, -fx); s.nav(x, 1040, k, fx, destroier, *a)
    if av: s.nuvens(40, 2); aviaoz(s, 540 - 500 + 420 * s.u, V_(s, 330, 470), V_(s, .42, .36))
    s.onda(1, 1000, t, 110); s.onda(2, 1140, t, 170, 1.1)


def aviaoz(s, x, y, k):
    b = 12 * math.sin(s.t * 2.2); m = M(x, y + b, -3 + 1.5 * math.sin(s.t * 1.7)) @ np.diag([k, k, 1.]) @ M(-750, -310); s.A(m, aviao)
    for hx, hy in ((990, 398), (850, 488)): s.A(m @ M(hx - 30, hy - 130) @ M(0, 0, 0, 1, max(.12, abs(math.cos(s.t * 47))), 30, 130), helice)


def voo(s): navio(s, "fr", "dia", 1)
def frota(s): navio(s, "br", "dia", 0, -1, 4)


def canhaoz(s, t="tarde"):
    s.fundo(ceu, t, d=.4); s.onda(0, 900, t, 50, .8); s.P(540, OYY(s) + 120 + 8 * math.sin(s.t * 2), V_(s, .92, .8) * (1 + .05 * s.u / s.dur), 1.2 * math.sin(s.t * 1.5), canhao); s.onda(1, 1130, t, 70); s.onda(2, 1240, t, 100, 1.1)


def recuo(s):
    q = ease(s.u / max(s.dur, .5)); s.fundo(ceu, "tarde", d=.4); s.onda(0, 860, "tarde", 40, .8); k = .5 - .24 * q; s.fumo(560 - 260 * q, 900 - 300 * k, .5, 1); s.nav(620 - 380 * q, 930 - 30 * q, k, -1, destroier, "fr", "D 636", 1); s.onda(1, 960, "tarde", 60); s.onda(2, 1130, "tarde", 90, 1.1)


def troca(s):
    s.fundo(ceu, d=.4); s.nuvens(); s.onda(0, 880, "dia", 50, .8); u = s.u; s.nav(420 - 900 * ease((u - .3) / 1.6), 1000, .55, -1, destroier, "fr", "D 636", 1); s.nav(1500 - 860 * ease((u - .9) / 1.2), 1010, .27, -1, destroier, "fr", "A 1", 1, f=1); s.onda(1, 975, "dia", 70); s.onda(2, 1130, "dia", 100, 1.1)


def pesca(s, t="dia", vai=0):
    s.fundo(ceu, t, d=.4); s.nuvens(); s.onda(0, 780, t, 40, .8); x = 480 + vai * 160 * s.u / s.dur
    s.nav(x, 860, V_(s, .78, .72), 1, pesqueiro, "", wl=660, w=1000); s.onda(1, 860, t, 60)
    for j in range(3):
        q = (s.u * .42 + j / 3) % 1; X = x + 330 + j * 8; y = 1330 - 720 * ease(q); s.A(M(X - 3, 560) @ np.diag([1, (y - 560) / 600, 1.]), corda, alpha=.9) if j == 0 else None; s.P(X, y, .55, 8 * math.sin(s.t * 3 + j), gaiola, alpha=min(1, 6 * (1 - q))); [s.P(X - 40 + r * 60, y + 8, .32, 20 * math.sin(s.t * 6 + r), lagm, r, alpha=min(1, 6 * (1 - q))) for r in range(2)]
    s.onda(2, 1180, t, 90, 1.1)
def corda(): a = Art(12, 600, 2700); a.fill(R4(2, 0, 10, 600), INK, sp=False); return a


def prende(s):
    s.fundo(ceu, d=.4); s.nuvens(); s.onda(0, 860, "dia", 40, .8); q = ap(s.u, .15, 1.2, 5); s.nav(V_(s, 760, 900) + 260 * (1 - q), 980, V_(s, .56, .62), -1, destroier, "br", "V 17", 1, f=1); s.onda(1, 960, "dia", 60); s.nav(V_(s, 270, 60), 1090, .55, 1, pesqueiro, "CASSIOPÉE", wl=660, w=1000); s.onda(1, 1085, "dia", 80, 1.05); s.onda(2, 1200, "dia", 100, 1.1)
    e = ap(s.u, .7); s.P(V_(s, 300, 120), V_(s, 560, 560), .62 * e, -6, balao, "PRESO!")


def mapaz(s, modo="vem"):
    s.esc("cob", "cobS"); k = V_(s, .74, .60); X, Y = 540, OYY(s) + V_(s, -10, 0); e = ap(s.u)
    if modo == "faixa0": s.P(X, Y, k * e, 0, mapa, round(ease((s.u - .3) / 1.2) * 3) / 8); return
    if modo == "faixa": q = round(ease((s.u - .5) / 1.6) * 8) / 8; s.P(X, Y, k * e, 0, mapa, q); s.P(X + 60, Y + 1500 * k * .5 - V_(s, 60, 170) + 300 * (1 - ap(s.u, .6)), .62, -2, regua); return
    s.P(X, Y, k * e, 0, mapa, 0); q = ease((s.u - .3) / max(1, s.dur - .8)); pt = lambda t: (X + (1330 - 330 * t - 750) * k, Y + (180 + 420 * t + 120 * math.sin(t * 3) - 750) * k)
    for j in range(12): j / 11 <= q and s.P(*pt(j / 11), .34, 0, confete, 0)
    x, y = pt(q); s.nav(x, y + 20, .16, -1, destroier if modo == "vem" else pesqueiro, *(("fr", "D 636", 1) if modo == "vem" else ("",)), wl=760 if modo == "vem" else 660, w=1800 if modo == "vem" else 1000)


# ---------- FUNDO DO MAR ----------
def fmar(s, v=0): s.fundo(fundomar, d=.7); [s.A(M((x - v * s.u) % 2300 - 700, y, 2 * math.sin(s.t + x), k, None, 250, 620), coral, c, d=1.0) for x, y, k, c in ((160, 760, .8, 0), (900, 720, .9, 1), (1650, 780, .75, 2))]
def lagx(s, x, y, k, v=9, pisca=None, susto=False): s.A(M(x, y - 5 * abs(math.sin(s.t * v)), 1.2 * math.sin(s.t * v)) @ np.diag([k, k, 1.]) @ M(-650, -720), lagl, int(s.t * v) % 4, (s.t % 2.1) < .14 if pisca is None else pisca, susto)


def anda(s, k=.85): fmar(s, 130); lagx(s, 520, 1310 if not s.hor else 1230, V_(s, .78, k)); s.bolhas(900, 1000, 6, 700); s.P((1400 - s.u * 150) % 1900 - 400, 500, .5, 0, peixe, 0, fx=-1, d=.8)


def fila(s, n=9):
    fmar(s, 150)
    for j in range(n + 4): lagx(s, -420 + j * 330 + 0 * s.u + 60 * math.sin(s.u * .7), 1180 + 20 * (j % 2), .42, 9 + (j % 3) * .4)
    s.bolhas(300, 1000, 5, 700)


def susto(s, t0=.7, lento=1.0):
    fmar(s, 0); q = s.u - t0
    if q < 0: lagx(s, 620, V_(s, 1290, 1220), .74, 9, susto=q > -.25)
    else: x = 620 - 1500 * ease(q / (1.5 * lento)) ** .8; s.A(M(x, V_(s, 1050, 1000) - 160 * ease(q / 1.2), -6 + 10 * math.sin(q * 20) * math.exp(-3 * q)) @ np.diag([.8, .8, 1.]) @ M(-650, -400), lagf); [s.A(M(x + 420 + j * 90 * q, V_(s, 1040, 990) + (j % 3 - 1) * 60, 0, .3 + .12 * (j % 3)), bolha, alpha=max(0, 1 - q * .5)) for j in range(9)]
    s.P(1500 - 560 * ap(s.u, t0 - .35, 1.6, 7), 720, 1.3, 3 * math.sin(s.u * 9), peixe, 1, fx=-1)


def salta(s):
    fmar(s, 60); [s.P((j * 520 + s.u * 130) % 1900 - 400, 420 + j * 150, .42, 0, peixe, j, d=.8) for j in range(3)]
    q = (s.u * .8) % 1; x = -120 + 1300 * q; y = V_(s, 1150, 1130) - 640 * math.sin(math.pi * q); s.A(M(x, y, -38 + 76 * q) @ np.diag([.55, .55, 1.]) @ M(-650, -400), lagl, 1, False, True); [s.A(M(-120 + 1300 * j / 12, V_(s, 1150, 1130) - 640 * math.sin(math.pi * j / 12), 0, .8), confete, 1, alpha=.9) for j in range(13) if j / 12 < q]; s.bolhas(int(x), int(y), 5, 260)


def corte(s, foco=""):
    """Corte do mar: água em cima, chão embaixo."""
    s.fundo(fundomar, d=1.0, dy=-150); u = s.u; [s.P((j * 430 + u * (110 + 20 * j)) % 2000 - 450, 470 + (j % 3) * 170, .55, 3 * math.sin(u * 3 + j), peixe, j) for j in range(5)]; lagx(s, 330 + 40 * u, 1190, .46)
    if foco == "agua": s.P(540, 640, V_(s, .72, .62) * ap(u, .2), -2, tabua, "PEIXE|150|cream", "DE QUEM PESCAR|100|#ffe21a")
    if foco == "chao": s.P(V_(s, 560, 760), V_(s, 860, 880), V_(s, .72, .62) * ap(u, .2), 2, tabua, "CHÃO DO MAR|120|cream", "DO BRASIL|150|#ffe21a")


def duvida(s, a="ANDA?", b="NADA?"):
    fmar(s); s.A(M(V_(s, 540, 540) - 500 * .84, V_(s, 560, 480) + 700 * (1 - ap(s.u)), 3 * math.sin(s.u * 4)) @ np.diag([.84, .84, 1.]), lagr, ciclo(s.u, ["neutra", "convencido", "neutra", "pisca"], .5)); s.P(V_(s, 270, -20), V_(s, 470, 560), V_(s, .62, .78) * ap(s.u, .15), -5, balao, a); s.P(V_(s, 830, 1110), V_(s, 390, 500), V_(s, .62, .78) * ap(s.u, .5), 5, balao, b, "red", fx=1)


def lagc(s, *seq): s.esc("cobL", "cob"); s.A(M(540 - 500 * .98, V_(s, 420, 330) + 900 * (1 - ap(s.u)), 3 * math.sin(s.u * 4.4)) @ np.diag([.98, .98, 1.]), lagr, ciclo(s.u, list(seq) or RI, .5))


# ---------- TERRA ----------
def objeto(s, fundo_, k, peca, giro=0, monte_=0):
    fn, *a = peca; s.esc(*fundo_.split("/")); e = ap(s.u, .02); s.P(540, OYY(s) + 14 * math.sin(s.u * 2.4), k * max(.05, ease(s.u / .45) if giro else e) * (.88 if s.hor else .86 if fn == "tabua" else 1), (1 - ease(s.u / .5)) * -540 if giro else 6 * (1 - e) + 1.8 * math.sin(s.u * 2.1), globals()[fn], *a)


def data(s, num, sub="", bg="cobL/cob"): s.esc(*bg.split("/")); e = ap(s.u); s.P(540 - 900 * (1 - e), OYY(s) + 10 * math.sin(s.u * 2), V_(s, .98, .86), -260 * (1 - e) + 3 * math.sin(s.u * 2), boia, num, sub)


def pratoz(s):
    s.esc("gold", "goldS"); e = ap(s.u); y = OYY(s) + 90; k = V_(s, .78, .82); s.P(540, y + 700 * (1 - e), k, 0, prato); [s.P(540 + f * 610 * k, y - 20 + 700 * (1 - e), k * .8, 4 * f, talher, int(f > 0)) for f in (-1, 1)]
    s.A(M(540, y + 60 + 700 * (1 - e) - 8 * abs(math.sin(s.u * 6)), 1.5 * math.sin(s.u * 6)) @ np.diag([k * .72, k * .72, 1.]) @ M(-650, -720), lagl, int(s.u * 6) % 4, 1.1 < s.u < 1.3, s.u < .8)


def turma(s, bg, nomes, seq, pose="mesa", obj=None, bal=None, cor="red"):
    if bg == "mar": s.fundo(ceu, d=.4); s.nuvens(); s.onda(0, 800, "dia", 40, .8); s.onda(1, 900, "dia", 60, .9); s.A(M(OX, 960), conves)
    elif bg == "recife": s.fundo(ceu, d=.4); s.nuvens(); s.fundo(recife, d=.7)
    elif bg == "noite": s.fundo(ceu, "noite", d=.4); s.fundo(recife, d=.7)
    else: s.fundo(sala, bg, d=.8)
    obj = obj and (globals()[obj[0]], *obj[1:]); N = nomes.split(); N = N if s.hor else N[:2]
    xs = {1: [(V_(s, 480, 520), 900, .8)], 2: [(150, 900, .74), (900, 910, .74)] if s.hor else [(230, 830, .62), (810, 900, .68)], 3: [(-60, 900, .68), (540, 910, .74), (1130, 900, .68)]}[len(N)]
    for j, (q, (x, y, k)) in enumerate(zip(N, xs)): s.pes(x, y, k, q, seq, pose if j == len(N) - 1 else "mesa", obj, .02 + j * .09)
    s.A(M(OX, 1240 if bg == "mar" else 1290), *((amurada,) if bg == "mar" else (mesa, cor)))
    if bal: x, y = (V_(s, 760, 1020), V_(s, 330, 510)) if len(N) == 1 else (540, V_(s, 260, 430)); s.P(x, y, V_(s, .56, .62 if len(N) == 1 else .5) * ap(s.u, .3), 3 * math.sin(s.u * 2), balao, bal)


def porto(s):
    s.fundo(ceu, d=.4); s.nuvens(); s.fundo(recife, d=.7, dy=-120); s.onda(1, 1120, "dia", 50); s.nav(V_(s, 800, 1050) + 400 * (1 - ease(s.u / 2)), 1170, .52, -1, pesqueiro, "", wl=660, w=1000); s.onda(2, 1200, "dia", 70, 1.05); s.pes(V_(s, 300, 160), V_(s, 1010, 930), .7, "delegado", RI, "acena", None, .3); s.A(M(OX, V_(s, 1390, 1280)), amurada, 1, d=1.1)


def lic(s, passo=.55, ini=.4): s.esc("gold", "goldS"); n = int(np.clip((s.u - ini) / passo + 1, 0, 3)); e = ap(s.u); s.P(540, OYY(s) + 30 + 1000 * (1 - e), V_(s, .92, .78), 1.4 * math.sin(s.u * 2), licenca, n)


def cancela(s): s.esc("gold", "goldS"); s.P(540, OYY(s) + 30, V_(s, .92, .78), 1.4 * math.sin(s.u * 2), licenca, 3); q = s.u - .35; q > 0 and s.P(540, OYY(s) + 20, 1.15 * (1 + 1.4 * math.exp(-20 * q)), 0, xis, alpha=min(1, q * 12))


def fiscal(s, n0=3, seq="NE", vira=1.2):
    s.fundo(ceu, d=.4); s.nuvens(); s.onda(0, 800, "dia", 40, .8); s.onda(1, 900, "dia", 60, .9); s.A(M(OX, 960), conves); n = int(min(26, n0 + s.u * 9)); s.pes(V_(s, 270, 120), 890, .66, "almirante", (NE if s.u < vira else CH), "mesa", None, -2)
    s.P(V_(s, 720, 900), V_(s, 1010, 960), V_(s, .82, .95), 0, monte, 1, n, d=1.05); s.A(M(OX, V_(s, 1330, 1250)), amurada, d=1.1)


def cang(s, modo="pula"):
    s.fundo(ceu, "tarde" if modo == "fio" else "dia", d=.4); s.nuvens(); u = s.u
    if modo == "pula":
        s.A(M(OX, 1160), chao, d=.9); j = abs(math.sin(u * 4.2)); x = V_(s, 200, 100) + 210 * u; s.A(M(x, 1290 - 260 * j, -6 + 12 * math.cos(u * 4.2)) @ np.diag([.68, .68 * (1 - .06 * (1 - j)), 1.]) @ M(-550, -1260), canguru, "riso" if u > .8 else "normal")
    else:
        y = V_(s, 900, 860) - (120 * ease(u / 1.2) if modo == "ave" else 0) + 26 * math.sin(u * 5); x = 600 + 30 * math.sin(u * 2); k = V_(s, .74, .64); b = M(x, y, -5 + 4 * math.sin(u * 5)) @ np.diag([k, k, 1.]) @ M(-550, -650); f = 34 * math.sin(u * 13)
        s.A(b @ M(500, 600) @ np.diag([-1.0, 1.0, 1.]) @ M(0, 0, 16 - f) @ M(-80, -420), asa); s.A(b, canguru, "pisca" if 1.3 < u < 1.5 else "riso", True); s.A(b @ M(520, 640) @ np.diag([-1.1, 1.1, 1.]) @ M(0, 0, 34 + f) @ M(-80, -420), asa)
        for j in range(4): s.A(M((j * 330 + u * 130) % 1700 - 420, 260 + (j % 2) * 150 + 20 * math.sin(u * 6 + j), 0, .42 + .1 * (j % 2)) @ np.diag([1, 1 + .06 * math.sin(u * 14 + j), 1.]), passaro, j)
        s.nuvens(1050, 3)
def chao(): a = Art(W0, 1400, 2710); a.shape([(-30, 60), (500, 30), (1100, 70), (1830, 40), (1830, 1420), (-30, 1420)], C["gold"], 7, shades=[([(-30, 260), (900, 200), (1830, 420), (1830, 1420), (-30, 1420)], C["goldS"])]); [a.ink([(x, y), (x + 14, y - 40), (x + 30, y)], 7, C["goldS"]) for x, y in zip(a.r.uniform(0, W0, 40), a.r.uniform(120, 1200, 40))]; return a


def fio(s):
    s.fundo(ceu, "tarde", d=.4); s.nuvens(); s.A(M(OX, 1150), fiopeca); e = ap(s.u, .5, 1.6, 6); [s.P(x, 1010 + 8 * math.sin(s.u * 5 + j), .62, 3 * math.sin(s.u * 4 + j), passaro, j) for j, x in enumerate((-190, 60, 960, 1200, 1430))]; s.A(M(520, 1168 - 900 * (1 - e), 2 * math.sin(s.u * 3)) @ np.diag([.6, .6, 1.]) @ M(-560, -1260), canguru, ciclo(s.u, ["normal", "pisca", "choque"], .6))
def fiopeca(): a = Art(W0, 200, 2720); a.ink([(-20, 20), (900, 40), (1820, 20)], 14, taper=.1); return a


def carna(s, modo=""):
    s.fundo(ceu, "noite", d=.4); s.fundo(recife, d=.7); [s.A(M(-330 + j * 300, 560 + (j % 2) * 120 - 70 * abs(math.sin(s.t * 6 + j)), 60 * math.sin(s.t * 4 + j), .62, None, 210, 210), sombrinha, j, d=1.0) for j in range(6)]
    s.multidao(foliao, 830, .78, 9, 190, 60, 7.4, 1.0); s.confetes()
    if modo == "chama": s.pes(V_(s, 420, 330), 900, .72, "almirante", GR, "acena", None, .15); s.P(V_(s, 800, 1010), V_(s, 380, 500), .6 * ap(s.u, .35), 4, balao, "TODOS/A BORDO!", "red")
    s.multidao(foliao, 1130, 1.0, 8, 230, 70, 7.4, 1.2, -480)


def corre(s):
    s.fundo(ceu, d=.4); s.nuvens(); s.nav(V_(s, 700, 760), 1060, .62, 1, destroier, "br", "D 27"); s.onda(1, 1010, "dia", 60); s.A(M(OX, 960), conves)
    for j in range(8): s.A(M((j * 270 + s.u * 620) % 2160 - 700, 760 - 80 * abs(math.sin(s.t * 9 + j * 1.3)), 9 + 5 * math.sin(s.t * 9 + j), .8, None, 230, 700), maruja, j, d=1.05)
    s.A(M(OX, 1240), amurada, d=1.1)


def reforma(s):
    s.fundo(estaleiro, d=.8); s.nav(540, 1180, V_(s, .56, .64), 1, destroier, "br", "D 27", rot=-4); [s.P(x, y + 14 * math.sin(s.u * 3 + x), .8, 6 * math.sin(s.u * 3 + x), remendo) for x, y in ((330, 1110), (640, 1090))]; q = (s.u * 2.4) % 1
    for j in range(8): s.A(M(790 + 180 * q * math.cos(j * .8), 1060 + 180 * q * math.sin(j * .8) + 60 * q * q, 0, .7 * (1 - q)), confete, 1)
    s.pes(V_(s, 860, 1130), 1120, .5, "jangadeiro", RA, "mesa"); s.A(M(OX, V_(s, 1390, 1280)), amurada, 1, d=1.1)
def remendo(): a = Art(200, 180, 2730); a.shape([(20, 30), (180, 14), (186, 150), (14, 166)], "#d08f3a", 7, sp=False); [a.shape(ell(x, y, 8, 8, 8), INK, 0) for x, y in ((40, 46), (160, 34), (164, 132), (36, 146))]; return a


def eixoz(s): s.esc("red", "redS"); j = 12 * math.sin(s.u * 42) * math.exp(-2.2 * s.u); s.P(540 + j, OYY(s), V_(s, .88, 1.05) * ap(s.u), -6 + 2 * math.sin(s.u * 3), eixo)


def sub_(s):
    s.fundo(ceu, d=.4); s.nuvens(); s.onda(0, 860, "dia", 25, .8); s.nav(540, 1010, V_(s, .68, .8), 1, submarino, wl=520, w=1500); [s.P(820 + 80 * j + 24 * math.sin(s.u * 2 + j), 640 - 110 * ((s.u * .5 + j / 3) % 1) - 60 * j, .13 + .07 * j, 8, interroga, "#fff6e6", "z") for j in range(3)]; s.onda(1, 980, "dia", 30); s.onda(2, 1140, "dia", 45, 1.1)


def tanq(s): s.fundo(ceu, d=.4); s.nuvens(); s.onda(0, 860, "dia", 40, .8); s.nav(540 + 700 * (1 - ap(s.u, 0, 1.2, 5)), 1010, V_(s, .56, .72), -1 if 0 else 1, tanque, wl=690, w=1800); s.onda(1, 980, "dia", 60); s.onda(2, 1140, "dia", 90, 1.1)


def muni(s):
    s.esc("cobL", "cob"); y = OYY(s) + 210; T = int(np.clip((s.u - .3) / max(.12, (s.dur - .9) / 8), 0, 7)); [s.A(M(540 + (j - 3.5) * V_(s, 104, 128) - 75, y - 420 - (900 * (s.u - .3 - (7 - j + 1) * 0) ** 2 if 0 else 0), 0, .95), bala) for j in range(8 - T)]; q = (s.u - .3) / max(.12, (s.dur - .9) / 8) - T
    if T < 7 and q > 0: j = 7 - T; s.A(M(540 + (j - 3.5) * V_(s, 104, 128) - 75, y - 420 - 1500 * q * q, 0, .95), bala, alpha=1)
    s.P(540, y, V_(s, .84, .95), 0, caixote)


def relog(s): s.esc("red", "redS"); q = round(30 * ease((s.u - .15) / max(.6, min(1.8, s.dur - .4)))); s.P(540, OYY(s) + 20, V_(s, .95, .8) * ap(s.u), 2.5 * math.sin(s.u * 14), ampulheta, int(q))


def samba(s, quem="cantor", bal=None):
    s.fundo(ceu, "noite", d=.4); s.fundo(recife, d=.7); s.notas(); s.confetes(14); b = abs(math.sin(s.u * 6.2)); s.pes(V_(s, 560, 560), 860 - 22 * b, .78, quem, ["riso", "grito", "riso", "convencido"], "acena"); s.A(M(V_(s, 250, 260), 700, 5 + 3 * math.sin(s.u * 6)) @ np.diag([.72, .72, 1.]) @ M(-200, 0), microfone); s.multidao(foliao, 1190, .95, 8, 230, 60, 6.2, 1.2, -480)
    if bal: s.P(V_(s, 760, 1050), V_(s, 330, 470), .6 * ap(s.u, .2), 5, balao, bal)


def discoz(s): s.esc("gold", "goldS"); s.P(540, OYY(s), V_(s, 1.0, .88) * ap(s.u), 200 * s.u % 360, disco); s.notas(7)


def dois(s, cert=0):
    """Os dois Moreira da Silva, lado a lado."""
    s.fundo(sala, "gold", d=.8); s.pes(V_(s, 260, 150), 900, V_(s, .66, .74), "cientista", CO, "mesa"); s.pes(V_(s, 810, 930), 900, V_(s, .66, .74), "cantor", RI, "mesa", None, .25); s.A(M(OX, 1290), mesa, "cob"); s.P(540, V_(s, 215, 440), V_(s, .58, .4) * ap(s.u, .4), 0, tabua, "MOREIRA|150|cream", "DA SILVA|150|#ffe21a")
    if cert: s.P(540, 880, .5 * ap(s.u, .5), 0, interroga, "#ffe21a", "≠")


def frase(s, tx="O BRASIL/NÃO É UM/PAÍS SÉRIO", bg="cob/cobS"): s.esc(*bg.split("/")); s.P(540, OYY(s) + 30 + 6 * math.sin(s.u * 2), V_(s, 1.22, 1.18) * ap(s.u), 1.5 * math.sin(s.u * 1.7), balao, tx)


def recado(s):
    """Telefone sem fio: a frase passa de boca em boca."""
    s.fundo(sala, "cream", d=.8); N = ("embaixador", "reporter", "delegado", "marujo"); xs = V_(s, (60, 400, 740, 1080), (-190, 300, 790, 1280)); q = int(s.u / max(.4, s.dur / 4.2)) % 4
    for j, (n, x) in enumerate(zip(N, xs)): s.pes(x, 930, .56, n, CO if j == q else NE, "mesa", None, -2)
    s.A(M(OX, 1290), mesa, "cob"); s.P(max(V_(s, 300, 0), min(xs[q] + 40, V_(s, 780, 1190))), V_(s, 330, 430), V_(s, .5, .42) * ap(s.u % max(.4, s.dur / 4.2)), 4, balao, ["DISSERAM...", "ELE DISSE?", "FOI ELE!", "DE GAULLE!"][q])


def carica(s):
    """Caricatura no muro: balão francês genérico, não retrato."""
    s.fundo(ceu, d=.4); s.fundo(recife, d=.7); s.P(540, OYY(s) + 10, V_(s, .8, .72) * ap(s.u), -3 + 1.5 * math.sin(s.u * 2), jornal, "OLHA/O BICO!", "ave"); s.multidao(foliao, 1180, .95, 8, 230, 40, 5, 1.2, -480)


def paris(s, t="tarde"): s.fundo(ceu, t, d=.4); s.nuvens(); s.A(M(V_(s, 540, 1000) - 450, 180), torre, d=.7); s.A(M(OX, 1230), telhado, d=.9); [s.P((j * 420 + s.u * 60) % 1800 - 400, 420 + 60 * j, .3, 0, passaro, j) for j in range(3)]
def torre(): a = Art(900, 1300, 2740); a.shape([(430, 60), (470, 60), (490, 420), (540, 760), (700, 1290), (560, 1290), (450, 1040), (340, 1290), (200, 1290), (360, 760), (410, 420)], "#8a4429", 8, sp=False, shades=[(R4(190, 40, 440, 1300), "#5f2a22")]); [a.shape(R4(x0, y, x1, y + 40), "#8a4429", 6, sp=False) for x0, x1, y in ((390, 510, 420), (330, 570, 760))]; [(a.ink([(450 - w, y), (450 + w, y + 90)], 6), a.ink([(450 + w, y), (450 - w, y + 90)], 6)) for y, w in ((480, 46), (580, 60), (660, 72), (830, 100), (930, 130))]; a.ink([(450, 66), (450, 6)], 9); return a
def telhado():
    a = Art(W0, 1400, 2750); [(a.shape([(x - 10, 200 + h), (x + 40, 60 + h), (x + 250, 60 + h), (x + 300, 200 + h)], C["cob"], 6, sp=False, shades=[(R4(x - 20, 40 + h, x + 90, 210 + h), C["cobS"])]), a.shape(R4(x, 200 + h, x + 290, 1410), C["cream"], 6, sp=False, shades=[(R4(x, 200 + h, x + 90, 1410), C["creamS"])])) for x, h in zip(range(-40, 1800, 300), (0, 70, 20, 90, 10, 60, 30))]
    for x, h in zip(range(-40, 1800, 300), (0, 70, 20, 90, 10, 60, 30)): [a.shape(R4(x + 40 + c * 84, 270 + h + r * 200, x + 90 + c * 84, 390 + h + r * 200), C["cobS"], 4, sp=False) for c in range(3) for r in range(5)]
    return a


def acordo(s, barcos=0):
    if not barcos: s.esc("cobL", "cob"); s.P(540, OYY(s) + 20 + 900 * (1 - ap(s.u)), V_(s, .9, .78), 1.5 * math.sin(s.u * 2), tratado); return
    s.fundo(ceu, "tarde", d=.4); s.onda(0, 760, "tarde", 40, .8)
    for r in range(3): [s.nav(-520 + c * 330 + (r % 2) * 150 + s.u * 40, 850 + r * 130, .22 + .05 * r, 1, pesqueiro, "", wl=660, w=1000, f=c + r * 2) for c in range(8)]; s.onda(1 if r < 1 else 2, 845 + r * 130, "tarde", 50 + 20 * r)


def pesob(s):
    s.esc("cobL", "cob"); q = 12 * math.sin(s.u * 2.2) * math.exp(-.25 * s.u); X, Y = 540, OYY(s) - V_(s, 300, 330); s.P(X, Y + 450, .9, 0, balanca); R = V_(s, 360, 480); s.A(M(X, Y, q) @ M(-R - 20, -20) @ np.diag([(2 * R + 40) / 1300, .2, 1.]), regua, "")
    for f, fn, a, k in ((-1, lagl, (0,), .30), (1, destroier, ("fr",), .23)):
        x, y = X + f * R * math.cos(math.radians(q)), Y + f * R * math.sin(math.radians(q)); s.P(x, y + 200, .72, 0, pratob); s.P(x, y + 230, k, 0, fn, *a)


def bio(s, a="ANDA PARA VIVER", b=None): anda(s) if not b else susto(s, .5); w = a.split(" ", 1); s.P(540, V_(s, 420, 480), V_(s, .72, .46) * ap(s.u, .1), 0, tabua, w[0] + "|200|#ffe21a", w[1] + "|130|cream")


def pernas(s): fmar(s, 90); lagx(s, 480, V_(s, 1380, 1330), V_(s, 1.05, 1.1), 10)


def cara(s, who="cientista", bal="", seq=None, bg="cobL"): turma(s, bg, who, seq or CO, "acena", None, bal)


def mao(s): s.esc("cob", "cobS"); s.A(M(V_(s, 210, 140), OYY(s) - 420 + 1100 * (1 - ap(s.u, 0, 1.8, 7)), 5 * math.sin(s.u * 5), V_(s, 1.12, 1.0), None, 400, 850), jura); s.onda(0, V_(s, 1130, 1090), "noite", 50); s.A(M(V_(s, 250, -60), V_(s, 1200, 1170) + 500 * (1 - ap(s.u, .35))) @ np.diag([.36, .36, 1.]) @ M(-650, -720), lagl, int(s.u * 5) % 4, 1.2 < s.u < 1.4); s.onda(2, V_(s, 1300, 1170), "dia", 80)
