"""Cenas do EP03. Cada função recebe o Plano s (tempo local s.u, duração s.dur) e desenha um quadro."""
from arte3 import *
from marca import jura
S, SF = 1.7, 1.25
FUNDOS = {"ceu", "cafezal", "armazem", "santos", "bolsa", "lab", "estadio", "estrada", "frente", "onda", "montanha", "trilho"}
L = None  # preenchido pelo serie.py
CH, RA, RI, NE, CO, GR = ["choque", "raiva", "choque"], ["raiva", "neutra", "raiva", "pisca"], ["riso", "convencido", "riso", "pisca"], ["neutra", "pisca", "neutra", "raiva"], ["convencido", "riso", "convencido", "pisca"], ["grito", "raiva", "grito"]
OCRE, VERDE_, VINHO, BREU = ("#e9c98e", "#d9ab68"), ("#5fa89a", "#4b8f86"), ("#a5434a", "#8f3440"), ("#4a2a52", "#3c2146")
PAD = dict(ocre=OCRE, verde=VERDE_, vinho=VINHO, breu=BREU)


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
    def esc(s, c1="#e9c98e", c2="#d9ab68", v=40): s.A(M(-900 - (s.u * v) % 240, -500), graos, c1, c2, d=.75, border=True)
    def onda(s, k, y, t="dia", v=60, d=1.0): s.A(M(-900 + 14 * math.sin(s.t * 1.3 + k) - (s.t * v + k * 90) % 260, y + 7 * math.sin(s.t * 1.7 + k * 1.4)), onda, k, t, d=d, blur=0); k == 2 and not s.hor and y < 1300 and s.embaixo()
    def embaixo(s):  # vertical: sacas e grãos afundando no lugar da água vazia
        [s.P(120 + (j * 263) % 900 + 30 * math.sin(s.t + j), 1330 + (s.t * 55 + j * 97) % 620, .34, 20 * math.sin(s.t * .9 + j), sacam, j, d=1.05, alpha=.75) for j in range(5)]; [s.P((j * 331 + 40 * math.sin(s.t + j)) % 1100, 1300 + (s.t * 80 + j * 61) % 640, .4, 60 * s.t + j * 40, graom, j, d=1.1, alpha=.8) for j in range(11)]
    def bob(s, f=0): return 9 * math.sin(s.t * 1.9 + f), 1.1 * math.sin(s.t * 1.5 + f)
    def nav(s, x, y, k, fx, fn, *a, wl=760, w=1800, f=0, d=1.0, rot=0): b, r = s.bob(f); s.A(M(x, y + b, r + rot) @ np.diag([k * fx, k, 1.]) @ M(-w / 2, -wl), fn, *a, d=d)
    def fumo(s, x, y, k=1, v=-1):
        for j in range(6): q = (s.t * .45 + j / 6) % 1; s.P(x + v * 260 * q * k, y - 190 * q * k, k * (.3 + .8 * q), 50 * q, fumaca, alpha=.75 * (1 - q))
    def confetes(s, n=26, v=.45):
        for j in range(n): q = (s.u * v + j * .377) % 1; s.A(M(-380 + (j * 397) % 1850 + 40 * math.sin(q * 9 + j), -80 + 1700 * q, 400 * q + j * 50, .8), confete, j, d=1.1)
    def notas(s, n=8):
        for k in range(n): q = (s.u * .45 + k / n) % 1; s.A(M(-280 + k * 1650 / n + 40 * math.sin(q * 9 + k), 1120 - 950 * q, 16 * math.sin(s.u * 5 + k), .55), nota, k % 3, d=1.05, alpha=min(1, 4 * (1 - q)))
    def multidao(s, fn, y, k, n, passo=200, amp=30, v=6, d=1.15, x0=-420):
        for j in range(n): s.A(M(x0 + j * passo, y - amp * abs(math.sin(s.t * v + j * 1.7)), 4 * math.sin(s.t * v + j), k, None, 230, 600), fn, j, d=d)
    def pes(s, x, y, k, who, seq, pose="mesa", obj=None, ent=0., oy=-190):
        roupa, cor, w, t = CAST[who]; y += 900 * (1 - ap(s.u, ent, 1.9, 8)); br = math.sin(s.t * 3.2); X = ciclo(s.u + x * .001, seq, .45); base = M(x, y) @ np.diag([k, k, 1.]); bm = base @ M(-650, -190, 0, 1, 1 + .009 * br, 650, 1100); ac = "pele" if roupa == "regata" else cor
        A = lambda b, an: s.A(bm @ M(0, 0, an, px=b[1][0], py=b[1][1]), bra, *b[0], t)
        s.A(bm, corpo, roupa, cor, w, t); s.A(base @ M(-500, -860 - 5 * br, 3 * math.sin(s.u * 5 + x), 1, None, 500, 860), cab, who, X); A(B_mesa(ac, -1), 2 * math.sin(s.u * 4 + x))
        if pose == "mesa": A(B_mesa(ac, 1), 2 * math.sin(s.u * 3.6)); return
        an = 10 * math.sin(s.u * 10) if pose == "acena" else 3 * math.sin(s.u * 7); b = B_ergue(ac, 1, "grip" if pose == "alto" else "rest"); m = bm @ M(0, 0, an, px=940, py=330)
        if obj: im, sc = L(*obj); ww, hh = im.shape[1] / sc, im.shape[0] / sc; q = 500 / max(ww, hh * .9); s.A(m @ M(1155 - ww * q / 2, 190 - hh * q, 4, q), *obj)
        s.A(m, bra, *b[0], False, t)

    def fogo(s, x, y, k=1, n=1, larg=0, a=1.0):
        for j in range(n): f = int(s.t * 11 + j * 1.7) % 4; h = 1 + .16 * math.sin(s.t * 13 + j * 2.3); s.A(M(x + (j - (n - 1) / 2) * larg, y, 3 * math.sin(s.t * 7 + j)) @ np.diag([k * (1 + .06 * math.sin(s.t * 9 + j)), k * h * (1 - .18 * (j % 2)), 1.]) @ M(-200, -690), chama, f, alpha=a)
    def brasa(s, x, y, n=16, w=700, h=900):
        for j in range(n): q = (s.t * (.35 + .05 * (j % 4)) + j * .377) % 1; s.P(x + ((j * 397) % w - w / 2) * (1 + .4 * q) + 40 * math.sin(q * 9 + j), y - h * q, .32 * (1 - q * .6), 0, ponto, ("#ffc93c", "#ef7a2c")[j % 2], alpha=min(1, 3 * (1 - q)))
    def vapores(s, x, y, k=1, n=3, dx=110):
        for j in range(n): q = (s.t * .5 + j * .37) % 1; s.P(x + (j - (n - 1) / 2) * dx * k, y - 160 * k * q, k * (.7 + .4 * q), 8 * math.sin(s.t * 3 + j), vapor, j % 2, alpha=min(1, q * 5) * (1 - q) * .9)
    def chuva(s, fn, a, n, k, v=700, x0=-380, x1=1460, y0=-150, y1=1500):
        for j in range(n): q = (s.u * v + j * 613) % (y1 - y0); s.P(x0 + (j * 457) % (x1 - x0), y0 + q, k, 90 * math.sin(j) + s.u * 90 * (1 if j % 2 else -1), fn, a + j % 3)


def V_(s, a, b): return b if s.hor else a
def OYY(s): return 780 if s.hor else 740


# ---------- FOGO ----------
def fogueira(s, cidade=1, perto=0):
    """A montanha de café queimando à noite, com a cidade atrás."""
    s.fundo(ceu, "noite", d=.4); cidade and s.fundo(santos, "noite", d=.6, dy=-160); X, Y, k = 540, V_(s, 1330, 1290), V_(s, .78, .82) * (1.25 if perto else 1)
    for j in range(5): q = (s.t * .28 + j / 5) % 1; s.P(X + 60 * math.sin(j) + 260 * q, Y - 700 * k - 520 * q, 1.0 + 1.7 * q, 60 * q + j * 40, fumaca, alpha=.8 * (1 - q))
    s.fogo(X, Y - 330 * k, 1.05 * k, 3, 260 * k); s.A(M(X, Y) @ np.diag([k, k, 1.]) @ M(-900, -960), montanha); s.fogo(X, Y + 30, .85 * k, 6, 270 * k); s.fogo(X - 60, Y + 120, .55 * k, 8, 215 * k); s.brasa(X, Y - 60, 22, 1300)
    s.A(M(OX, Y + 70), frente, 0, d=1.12)


def chamas(s, mood="choque", *seq):
    """O grão com cara, no meio do fogo."""
    s.esc(*VINHO); e = ap(s.u); Y = V_(s, 740, 790); s.fogo(540, Y + 520, 1.2, 5, 300, .95); s.P(540 + 8 * math.sin(s.u * 31), Y + 60 + 900 * (1 - e), V_(s, .78, .74), 4 * math.sin(s.u * 9), grao, ciclo(s.u, [mood, *seq], .5), 2); s.fogo(540, Y + V_(s, 610, 560), .95, 7, 240); s.brasa(540, Y + 400, 18, 1500, 1000); s.hor or s.A(M(OX, Y + 590), frente, 0, d=1.08)


def muitas(s):
    """Xícaras enchendo a tela."""
    s.esc(*VERDE_); c = V_(s, 4, 7); [(e := ap(s.u, .03 * i, 2.4, 9)) > .03 and s.P(540 + (i % c - (c - 1) / 2) * 262, V_(s, 60, 360) + (i // c) * 235, .23 * e, 4 * math.sin(s.u * 4 + i), xicara, 1) for i in range(c * V_(s, 7, 4))]


def graoz(s, *seq, pad="verde", torra=1):
    if seq and "/" in seq[-1]: pad, torra = seq[-1].split("/"); torra = int(torra); seq = seq[:-1]
    s.esc(*PAD[pad]); s.P(540, OYY(s) + 60 + 900 * (1 - ap(s.u)), V_(s, .86, .76), 4 * math.sin(s.u * 4.2), grao, ciclo(s.u, list(seq) or RI, .5), torra)


def fosforo(s):
    """Taxa, compra e fósforo: a mão acende a pilha."""
    t0 = min(.9, s.dur * .4); s.esc(*BREU); q = ap(s.u, .05, 2.2, 6); y = OYY(s); s.u > t0 and s.fogo(540, y + 270, 1.15 * ease((s.u - t0) / .7), 3, 240); [s.P(540 + (j - 1) * 250, y + 240, .95, 0, sacam, j) for j in range(3)]; [s.P(540 + (j - .5) * 250, y + 100, .95, 0, sacam, j + 1) for j in range(2)]
    x, z = 980 - 330 * q, y - 330 + 280 * q; s.A(M(x, z, 28) @ np.diag([.9, .22, 1.]) @ M(0, -190), colhercabo); s.fogo(x - 10, z + 40, .32); s.u > t0 and s.fogo(540, y + 335, .42 * ease((s.u - t0) / .6), 6, 150); s.brasa(540, y + 200, 12); s.A(M(OX, y + 312), frente, 0, d=1.05)
def colhercabo(): a = Art(700, 400, 3500); a.shape(R4(20, 120, 660, 260), "#d9934e", 8, sp=False); a.shape(ell(30, 190, 44, 110, 14), C["red"], 8); return a


# ---------- CAFEZAL E ARMAZÉM ----------
def data(s, num, sub="", pad="ocre"): s.esc(*PAD[pad]); q = ap(s.u, 0, 1.7, 7); s.P(540, OYY(s) + 20 - 900 * (1 - q), V_(s, 1.06, .92), 5 * math.sin(s.u * 2.4), saca, num, sub)


def quadro(s, *L, pad="ocre"): s.esc(*PAD[pad]); s.P(540, OYY(s) + 10, V_(s, .92, .92) * ap(s.u), 1.4 * math.sin(s.u * 2), lousa, *L)


def planta(s, vai=1):
    """Pés de café brotando em fila, cada vez mais."""
    s.fundo(ceu, d=.4); s.nuvens(); s.fundo(cafezal, d=.7, dy=-90); n = 0
    for r in range(3):
        for j in range(5 + r): t0 = .1 + .09 * ((j * 3 + r * 4) % 11); e = ap(s.u, t0, 2.2, 7); s.A(M(-260 + j * (1650 / (4 + r)), 1190 + r * V_(s, 200, 110), 3 * math.sin(s.t * 2 + j)) @ np.diag([(.5 + .13 * r) * e, (.5 + .13 * r) * e, 1.]) @ M(-250, -680), pe_cafe, 1 + (j + r) % 2) if e > .03 else None
    not s.hor and s.A(M(OX, 1600), frente, 2, d=1.15)


def fazenda(s, quem="fazendeiro", seq=None, bal=None, t="dia"):
    s.fundo(ceu, t, d=.4); s.nuvens(); s.fundo(cafezal, t, d=.7, dy=-120); N = quem.split(); X = [V_(s, 480, 500)] if len(N) == 1 else V_(s, (230, 830), (130, 930))
    for j, q in enumerate(N): s.pes(X[j], 890, V_(s, .78 if len(N) == 1 else .62, .74), q, seq or RI, "acena" if j == len(N) - 1 else "mesa", None, .02 + j * .1)
    s.A(M(OX, 1260), frente, 2, d=1.05); bal and s.P(*((V_(s, 780, 1040), V_(s, 330, 480)) if len(N) == 1 else (540, V_(s, 260, 420))), V_(s, .56, .56) * ap(s.u, .3), 3, balao, bal)


def pilha(s, ini=2, vel=9, quem=""):
    """Sacas caindo e enchendo o armazém até o teto."""
    s.fundo(armazem, d=.8); n = min(60, ini + s.u * vel); quem and s.pes(540, 1000, .6, quem, CH, "mesa", None, -2)
    for i in range(int(n) + 1): r, c = divmod(i, 8); c = (c * 3) % 8; q = ease(min(1, (n - i) / 1.4)); s.P(-250 + c * 226 + (r % 2) * 60, V_(s, 1290, 1150) - r * 106 - 900 * (1 - q), .84, 0, sacam, (i * 5) % 3, d=1.05)
    s.A(M(OX, V_(s, 1300, 1190)), frente, 0, d=1.1)


def teto(s):
    """Café até o teto: só a cara do fazendeiro escapa."""
    s.fundo(armazem, d=.8); s.pes(540, 800 - 60 * ease(s.u), V_(s, .7, .66), "fazendeiro", CH, "acena", None, -2)
    for i in range(48): r, c = divmod(i, 8); s.P(-250 + c * 226 + (r % 2) * 60, 1500 - r * 106, .84, 1.2 * math.sin(s.u * 5 + i), sacam, (i * 5) % 3, d=1.05)
    s.A(M(OX, 1440), frente, 0, d=1.1)


# ---------- GENTE ----------
def turma(s, bg, nomes, seq=None, bal=None, pose="mesa", fr=1):
    b, *r = bg.split("/"); r = [int(q) if q.isdigit() else q for q in r]; b in ("santos", "cafezal", "estadio", "estrada") and (s.fundo(ceu, "noite" if "noite" in r else "tarde" if b == "estrada" else "dia", d=.4), s.nuvens()); s.fundo(globals()[b], *r, d=.8, dy=dict(santos=-130, cafezal=-120, estadio=-60, estrada=-60).get(b, 0)); N = nomes.split(); N = N if s.hor else N[:2]; seq = seq or NE
    xs = {1: [(V_(s, 480, 520), 900, .8)], 2: [(150, 900, .74), (900, 910, .74)] if s.hor else [(230, 830, .62), (810, 900, .68)], 3: [(-60, 900, .68), (540, 910, .74), (1130, 900, .68)]}[len(N)]
    for j, (q, (x, y, k)) in enumerate(zip(N, xs)): s.pes(x, y, k, q, seq, pose if j == len(N) - 1 else "mesa", None, .02 + j * .09)
    s.A(M(OX, 1290), frente, fr)
    if bal: x, y = (V_(s, 780, 1040), V_(s, 330, 500)) if len(N) == 1 else (540, V_(s, 260, 430)); s.P(x, y, V_(s, .56, .62 if len(N) == 1 else .5) * ap(s.u, .3), 3 * math.sin(s.u * 2), balao, bal)
def cara(s, bg, who, bal="", seq=None, fr=1): turma(s, bg, who, seq or CO, bal, "acena", fr)


def acorda(s):
    """A cidade sente o cheiro: gente farejando a fumaça."""
    s.fundo(ceu, "tarde", d=.4); s.fundo(santos, d=.7, dy=-130); [s.P((j * 420 + s.t * 170) % 2300 - 600, 520 + 90 * math.sin(s.t * 1.4 + j), 1.5, 8 * math.sin(s.t + j), fumaca, alpha=.5) for j in range(6)]
    for j, (n, x) in enumerate(zip(("americana", "colono", "estivador"), V_(s, (170, 560, 940), (-100, 530, 1160)))): s.pes(x, 930 - 26 * abs(math.sin(s.u * 3 + j)), V_(s, .52, .66), n, ["pisca", "convencido", "pisca", "riso"], "mesa", None, .05 * j)
    s.A(M(OX, 1300), frente, 0); s.vapores(V_(s, 540, 540), 640, 1.2, 4, 330)


# ---------- PREÇO ----------
def preco(s, modo="cai", ini=.2, *t):
    """Gráfico animado; o grão escorrega pela linha."""
    s.esc(*(VERDE_ if modo != "cai" else VINHO)); k = V_(s, .80, .82); X, Y = 540, OYY(s) + 20; s.P(X, Y, k, 0, grafico, *t); f = {"cai": lambda t: 230 + 540 * ease((t - .12) / .8) + 26 * math.sin(t * 19) * (1 - t), "sobe": lambda t: 780 - 400 * ease(t / .9) - 24 * math.sin(t * 15), "lado": lambda t: 720 + 34 * math.sin(t * 14) - 60 * t}[modo]
    q = ease((s.u - ini) / max(.7, min(2.4, s.dur - ini - .5))); p = lambda t: (X + (210 + 960 * t - 650) * k, Y + (f(t) - 500) * k); n = int(64 * q); [s.P(*p(j / 64), .62 * k, 0, ponto, "#c2352c" if modo == "cai" else "#2f7f7c") for j in range(n + 1)]
    x, y = p(q); s.P(x, y - 120 * k, .24 * k, 24 * math.sin(s.u * 9) if modo == "cai" else 6 * math.sin(s.u * 5), grao, {"cai": "choque", "sobe": "riso", "lado": "neutra"}[modo], 1)
    modo == "cai" and q > .93 and s.P(X + 210 * k, Y - 230 * k, .95 * k * ap(s.u, ini + max(.7, min(2.4, s.dur - ini - .5)) * .9), -7, balao, "QUASE/UM TERÇO", "red")


def gangorra(s, dir_=1):
    """Muita saca de um lado, preço do outro."""
    s.esc(*VERDE_); q = ap(s.u, .5, 1.1, 4) * 13 * dir_; X, Y = 540, OYY(s) + V_(s, 260, 230); R = V_(s, 320, 560); s.A(M(X - 120, Y) @ np.diag([1, 1, 1.]), apoio); s.A(M(X, Y, -q) @ M(-R - 60, -26) @ np.diag([(2 * R + 120) / 1300, .24, 1.]), tabuao)
    c, z = math.cos(math.radians(q)), math.sin(math.radians(q)); e = (X - R * c, Y + R * z); d = (X + R * c, Y - R * z); n = int(min(6, 1 + s.u * 5)) if dir_ > 0 else max(1, int(6 - s.u * 4))
    [s.P(e[0] + ((i % 3) - 1) * V_(s, 104, 130) * (1 if i < 3 else .5) + (0 if i < 3 else 20) + V_(s, 40, 0), e[1] - 70 - (i // 3) * V_(s, 72, 88), V_(s, .44, .55), -q, sacam, i) for i in range(n)]; s.P(d[0], d[1] - 175, .42 + .06 * dir_ * -1, -q + 4 * math.sin(s.u * 6), moeda, "$", "PREÇO")
def apoio(): a = Art(240, 300, 3510); a.shape([(120, 6), (232, 290), (8, 290)], C["red"], 8, sp=False, shades=[(R4(0, 0, 90, 300), C["redS"])]); return a
def tabuao(): a = Art(1300, 220, 3511); a.shape(R4(10, 40, 1290, 190), "#d9934e", 9, sp=False, shades=[(R4(0, 130, 1300, 200), "#a5613a")]); return a


def emprestimo(s):
    """Três estados juntam o bolo de moedas e compram a sobra."""
    s.fundo(bolsa, "ocre", d=.8); [s.pes(x, 900, V_(s, .54, .68), n, CO, "mesa", None, .08 * j) for j, (n, x) in enumerate(zip(("fazendeiro", "ministro", "economista"), V_(s, (170, 540, 910), (-80, 540, 1160))))]; s.A(M(OX, 1290), frente, 1)
    [s.P(540 + (j - 3) * V_(s, 130, 210), 1235 - 420 * abs(math.sin(min(s.u * 3 + j * .5, 3.14 + j * .5))) * math.exp(-.5 * s.u), .2, 200 * s.u + j * 40, moeda, "$", "") for j in range(7)]


def bolsaq(s):
    """1929: a Bolsa quebra."""
    s.fundo(bolsa, "vinho", d=.8); j = 10 * math.sin(s.u * 40) * math.exp(-2 * s.u); s.pes(V_(s, 230, 140) + j, 900, V_(s, .62, .72), "ministro", CH); s.pes(V_(s, 820, 930) - j, 900, V_(s, .62, .72), "americana", CH, "mesa", None, .1); s.A(M(OX, 1290), frente, 1); s.chuva(papelz, 0, 16, .5, 420)
def papelz(k=0): a = Art(260, 180, 3520 + k); a.shape([(14, 20), (240, 12), (246, 160), (10, 166)], "#fff6e6", 6, sp=False); txt(a, "AÇÃO", 130, 90, 60, C["red"], 0, 0); a.ink([(40, 124), (210, 120)], 7, "#c9a878"); return a


# ---------- MAR ----------
def jogamar(s):
    """Sacas rolando do navio para o mar."""
    s.fundo(ceu, "tarde", d=.4); s.nuvens(); s.onda(0, 830, "tarde", 40, .8); k = V_(s, .62, .72); s.fumo(540 - 60 * k, 960 - 640 * k, .7); s.nav(540, 960, k, 1, cargueiro, wl=800, w=1800)
    for j in range(7): q = (s.u * .62 + j / 7) % 1; X = 540 + (j % 2 * 2 - 1) * (120 + 60 * (j % 3)) * k + 90 * q * (j % 2 * 2 - 1); s.P(X, 960 - 330 * k - 260 * math.sin(q * 2.2) + 560 * q * q, .55, 260 * q + j * 50, sacam, j, alpha=min(1, 5 * (1 - q)))
    s.onda(1, 970, "tarde", 60); s.onda(2, 1130, "tarde", 90, 1.1)


def pescacafe(s):
    """Pescando café: bote, balde e grãos boiando."""
    s.fundo(ceu, d=.4); s.nuvens(); s.fundo(santos, d=.6, dy=-420); s.onda(0, 900, "dia", 40, .8); b, r = s.bob(); b -= V_(s, 90, 0); x = V_(s, 520, 460); s.pes(x - 110, 850 + b, V_(s, .5, .56), "colono", RI, "mesa", None, -2); s.pes(x + V_(s, 260, 330), 860 + b, V_(s, .48, .54), "estivador", CO, "mesa", None, -2)
    s.P(x + 60, 1120 + b, V_(s, 1.0, 1.15), r, bote); q = .5 + .5 * math.sin(s.u * 2.6); X = x + V_(s, 440, 640); s.P(X, 1130 + b - 260 * q, .55, 6 * math.sin(s.u * 5), balde); [s.P(X + (j - 2) * 34, 1060 + b - 260 * q - (j % 2) * 16, .5, j * 40, graom, j) for j in range(5)]
    s.onda(1, V_(s, 1010, 1100), "dia", 60); [s.P((j * 211 + s.t * 40) % 1900 - 420, V_(s, 1050, 1130) + (j % 3) * 34 + 8 * math.sin(s.t * 3 + j), .5, 20 * math.sin(s.t * 2 + j), graom, j) for j in range(12)]; s.onda(2, V_(s, 1140, 1220), "dia", 90, 1.1)


def varal(s):
    """Café secando no varal, de volta à venda."""
    s.fundo(ceu, d=.4); s.nuvens(); s.fundo(santos, d=.7, dy=-130); s.A(M(OX, 480 if not s.hor else 520), corda_); [s.A(M(x, (500 if not s.hor else 540) + 10, 7 * math.sin(s.t * 2.4 + j)) @ np.diag([.36, .36, 1.]) @ M(-350, -60), saca, "CAFÉ", "SECANDO") for j, x in enumerate(V_(s, (150, 540, 930), (-160, 190, 540, 890, 1240)))]
    s.pes(V_(s, 520, 540), 1060, .52, "colono", CO, "acena", None, .1); s.A(M(OX, 1330), frente, 0, d=1.05)
def corda_(): a = Art(W0, 120, 3530); a.ink([(-20, 10), (900, 50), (1820, 10)], 13, taper=.1); return a


def navioz(s, t="dia", modo=0, vai=1):
    s.fundo(ceu, t, d=.4); s.nuvens(); s.onda(0, 860, t, 50, .8); k = V_(s, .60, .74); x = 540 + vai * (-70 + 140 * s.u / max(s.dur, .5)); s.fumo(x - 70 * k, 1000 - 660 * k, .8, -1); s.nav(x, 1000, k, 1, cargueiro, modo, wl=800, w=1800); s.onda(1, 990, t, 100); s.onda(2, 1150, t, 150, 1.1)


def rotaz(s, ate=1.0):
    s.esc(*VERDE_); k = V_(s, .78, .74); X, Y = 540, OYY(s) + 20; s.P(X, Y, k * ap(s.u), 0, rota); P_ = np.array([(1200, 940), (1180, 760), (1010, 610), (830, 590), (740, 640), (650, 760), (470, 640), (300, 460), (180, 260)], float); cv = spline(P_, step=26); q = ease((s.u - .4) / max(1, s.dur - .9)) * ate; n = max(1, int(q * (len(cv) - 1)))
    for j in range(0, n, 2): s.P(X + (cv[j][0] - 650) * k, Y + (cv[j][1] - 650) * k, .34, 0, ponto, "#fff6e6")
    x, y = X + (cv[n][0] - 650) * k, Y + (cv[n][1] - 650) * k; s.P(x, y - 26, .15, 3 * math.sin(s.u * 5), cargueiro, 2, fx=-1)


def canalp(s):
    """Navio fantasiado passa pelo fiscal do canal, que não acredita."""
    s.fundo(ceu, d=.4); s.nuvens(); s.fundo(cafezal, d=.6, dy=-330); s.onda(0, 900, "dia", 40, .8); s.nav(V_(s, 330, 240) + 40 * s.u, 1010, V_(s, .5, .6), 1, cargueiro, 1, wl=800, w=1800); s.onda(1, 1000, "dia", 60); s.pes(V_(s, 810, 1080), 1010, V_(s, .56, .62), "economista", ["raiva", "convencido", "raiva"], "mesa", None, .15); s.A(M(OX, V_(s, 1340, 1300)), frente, 1, d=1.05); s.P(V_(s, 800, 1130), V_(s, 330, 440), .5 * ap(s.u, .9), 4, balao, "SEI...", "red")


# ---------- TREM ----------
def trem(s, t="dia", perto=0):
    s.fundo(ceu, t, d=.4); s.nuvens(); s.A(M(OX - (s.t * 90) % 400 + 100, OY - 60), cafezal, "tarde" if t == "tarde" else "dia", d=.7, border=True); k = V_(s, .60, .74) * (1.35 if perto else 1); Y = V_(s, 1180, 1190); x = V_(s, 560, 700) + 30 * math.sin(s.u * 1.3); b = 4 * abs(math.sin(s.t * 17)); lx = x - 850 * k
    s.A(M(-900 - (s.t * 620) % 130, Y - 12), trilho)
    for j in range(8): q = (s.t * .6 + j / 8) % 1; s.P(lx + 1280 * k - 900 * q, Y - 830 * k - 170 * q, k * (.7 + 1.9 * q), 70 * q + j * 30, fumaca, alpha=.85 * (1 - q))
    [s.A(M(lx - (j + 1) * 880 * k, Y - 672 * k - b * (j % 2)) @ np.diag([k, k, 1.]), vagao, j) for j in range(3)]; s.A(M(lx, Y - 900 * k - b) @ np.diag([k, k, 1.]), loco); [s.P(lx + X_ * k, Y - 118 * k * z, .86 * z * k, s.t * 520, roda) for X_, z in ((290, 1.0), (620, 1.0), (940, 1.0), (1230, .72))]; s.P(lx + 390 * k, Y - 545 * k - b, .17 * k, 4 * math.sin(s.t * 6), cab, "maquinista", ciclo(s.u, RI, .5))
    not s.hor and s.A(M(OX, 1500), frente, 2, d=1.2)


def caldeira(s):
    """A pá joga café na fornalha, sem parar."""
    s.esc(*BREU); k = V_(s, .78, .74); Y = OYY(s) + 20; s.P(540, Y, k, 0, fornalha); s.fogo(540, Y + 330 * k, .72 * k, 3, 210 * k); q = (s.u * 1.15) % 1; m = 300 * (1 - math.sin(math.pi * min(1, q * 1.4))); s.P(V_(s, 160, 60) - m, Y + 170, .8, -14 + 24 * q, pa)
    for j in range(12): z = q * 1.3 - .35 - j * .02; 0 < z < 1 and s.P(330 + 260 * z + j * 9, Y + 60 - 230 * math.sin(math.pi * z) + (j % 4) * 16 + 80 * z, .5, 400 * z + j * 30, graom, 1)
    s.brasa(540, Y + 100, 16, 600, 700)


def estacao(s, bal=""):
    """Alguém olha a fogueira e tem uma ideia."""
    s.fundo(ceu, "noite", d=.4); s.fundo(santos, "noite", d=.6, dy=-160); s.fogo(V_(s, 860, 1080), 1300, 1.15, 3, 170); s.brasa(V_(s, 860, 1080), 1200, 12, 500); s.pes(V_(s, 380, 340), 900, V_(s, .7, .74), "maquinista", ["neutra", "convencido", "riso"], "acena"); s.A(M(OX, 1290), frente, 0); bal and s.P(V_(s, 700, 760), V_(s, 330, 470), .56 * ap(s.u, .5), 4, balao, bal)


# ---------- XÍCARA, PÓ E PÃO ----------
def xic(s, n=1, pad="ocre"):
    s.esc(*PAD[pad]); y = OYY(s) + 60
    if n == 1: s.vapores(500, y - 330, 1.3, 3, 130); s.P(540, y + 900 * (1 - ap(s.u)), V_(s, .88, .84), 2 * math.sin(s.u * 3), xicara, 1); return
    for j in range(3): e = ap(s.u, .15 + j * min(.55, s.dur / 5)); x, z, k = (540, y - 390 + j * 300, .36) if not s.hor else (-60 + j * 600, y, .56); e > .02 and (s.vapores(x - 20, z - 210 * k / .5, .6), s.P(x, z, k * e, 2 * math.sin(s.u * 3 + j), calice, f"ANO {j + 1}"))


def lar(s):
    """O trem passa e a casa inteira sente fome."""
    s.fundo(lab, 1, d=.8); s.pes(V_(s, 500, 520), 900 - 22 * abs(math.sin(s.u * 3)), V_(s, .74, .76), "americana", ["pisca", "riso", "convencido"], "mesa"); [s.P((j * 380 + s.t * 240) % 2000 - 500, 640 + 60 * math.sin(s.t * 2 + j), 1.2, 0, fumaca, alpha=.45) for j in range(5)]; s.A(M(OX, 1260), frente, 3); s.P(V_(s, 760, 1010), 1215, .5 * ap(s.u, .3), 0, pao)


def objeto(s, pad, k, peca, giro=0): fn, *a = peca; s.esc(*PAD[pad]); e = ap(s.u, .02); s.P(540, OYY(s) + 14 * math.sin(s.u * 2.4), k * max(.05, e) * (.86 if s.hor else 1), 14 * (1 - e) + 2.4 * math.sin(s.u * 2.1), globals()[fn], *a)


def labz(s, casa=0, seq=None, bal=None):
    s.fundo(lab, casa, d=.8); s.pes(V_(s, 420, 400), 900, V_(s, .74, .76), "quimico", seq or NE, "mesa"); s.A(M(OX, 1260), frente, 3)
    for j, x in enumerate(V_(s, (700, 940), (860, 1090, 1300))): y = 1060; s.P(x, y, .5, 2 * math.sin(s.u * 6 + j), frasco, j); s.vapores(x, y - 200, .55, 2); s.fogo(x, y + 185, .13)
    bal and s.P(V_(s, 760, 960), V_(s, 330, 490), V_(s, .54, .58) * ap(s.u, .35), 4, balao, bal, "red" if casa == 0 else "cream")


def noites(s):
    """Dois anos na cozinha: lua e sol passam pela janela, xícaras se acumulam."""
    s.fundo(lab, 1, d=.8); n = int(min(9, 1 + s.u * 4)); s.pes(V_(s, 420, 380), 900, V_(s, .7, .74), "quimico", ciclo(s.u, [["pisca"], ["neutra"], ["raiva"], ["convencido"]], .5), "mesa", None, -2); s.A(M(OX, 1260), frente, 3); [s.P(V_(s, 690, 800) + (i % 3) * 150 + (i // 3) * 40, 1220 - (i // 3) * 108, .16 * ap(s.u, i / 4), 4 * math.sin(s.u * 4 + i), xicara, i % 2) for i in range(n)]


def soluvel(s):
    s.esc(*OCRE); y = OYY(s) + 130; s.vapores(V_(s, 640, 800), y - 220, 1.0); s.P(V_(s, 640, 800), y, V_(s, .62, .66), 0, xicara, 1); s.P(V_(s, 250, 190), y - 110, V_(s, .62, .68) * ap(s.u), 3 * math.sin(s.u * 2), lata); q = (s.u * .8) % 1; x = V_(s, 330, 330) + V_(s, 330, 480) * ease(q * 1.4); s.P(x + 100, y - 330 - 60 * math.sin(math.pi * q), .42, -30 * max(0, q - .55), colher); [s.P(x + 10 + (j * 37) % 90, y - 330 + 400 * (q - .6) + j * 14, .3, 0, ponto, CF) for j in range(9) if q > .62 and q < .9]


# ---------- OLIMPÍADA ----------
def embarque(s, quem="atleta nadadora", bal=None, t="dia", seq=None):
    """No convés, entre as sacas."""
    s.fundo(ceu, t, d=.4); s.nuvens(); s.onda(0, 800, t, 40, .8); s.onda(1, 890, t, 60, .9); N = quem.split(); X = V_(s, (230, 820), (130, 950)) if len(N) > 1 else (V_(s, 480, 520),); [s.pes(x, 890, V_(s, .64, .74), n, seq or RI, "acena" if j else "mesa", None, .08 * j) for j, (x, n) in enumerate(zip(X, N))]; s.A(M(OX, 1220), frente, 0, d=1.05); bal and s.P(V_(s, 540, 540) if len(N) > 1 else V_(s, 780, 1040), V_(s, 280, 440), .54 * ap(s.u, .3), 3, balao, bal)


def dolar(s, n=1):
    s.esc(*VERDE_); q = ap(s.u, 0, 1.3, 6); s.P(540, OYY(s), V_(s, .98, .9) * max(.04, q), 0, moeda, fx=math.cos(min(s.u, 1.0) * 2 * math.pi) or .02)


def corrida(s, k=1.0, x=0, bal=None):
    s.fundo(ceu, d=.4); s.nuvens(); s.A(M(OX - 80 * math.sin(s.u * .5), OY - 60), estadio, d=.8, border=True); f = int(s.t * 11) % 4; y = V_(s, 1330, 1290); s.A(M(540 + x + 70 * math.sin(s.u * .9), y - 26 * abs(math.sin(s.t * 17)), 3) @ np.diag([k * .82, k * .82, 1.]) @ M(-430, -1240), corredor, f)
    for j in range(5): q = (s.t * 1.6 + j / 5) % 1; s.P(540 + x - 120 - 260 * q, y - 10 - 40 * q, .14 + .3 * q, 0, fumaca, alpha=.6 * (1 - q))
    bal and s.P(V_(s, 300, 60), V_(s, 300, 470), .54 * ap(s.u, .3), -4, balao, bal)


def pes_(s):
    """Close dos pés descalços na pista."""
    s.fundo(estadio, d=1.0, dy=-420); f = int(s.t * 11) % 4; s.A(M(V_(s, 540, 540), V_(s, 1420, 1240) - 40 * abs(math.sin(s.t * 17))) @ np.diag([1.9, 1.9, 1.]) @ M(-420, -1260), corredor, f); [s.P(540 - 200 - 500 * ((s.t * 1.6 + j / 6) % 1), V_(s, 1420, 1230), .3 + .5 * ((s.t * 1.6 + j / 6) % 1), 0, fumaca, alpha=.6 * (1 - (s.t * 1.6 + j / 6) % 1)) for j in range(6)]


def carona(s, vai=1):
    s.fundo(ceu, "tarde", d=.4); s.nuvens(); s.A(M(OX - (s.t * 200) % 600 + 200, OY - 60), estrada, d=.8, border=True); b = 7 * abs(math.sin(s.t * 14)); k = V_(s, .68, .74); x = V_(s, 540, 560) + 40 * math.sin(s.u); y = 1300; s.A(M(x - 60 * k, y - 640 * k - b) @ np.diag([k, k, 1.]) @ M(-60, -120), dummy_); s.P(x + 100 * k, y - 640 * k - b, .33 * k * 1.3, 4 * math.sin(s.t * 7), cab, "atleta", ciclo(s.u, NE, .5)); s.A(M(x - 650 * k, y - 660 * k - b) @ np.diag([k, k, 1.]), carro); [s.P(x - 600 * k - 420 * ((s.t + j / 5) % 1), y - 60 * k - 60 * ((s.t + j / 5) % 1), .3 + .8 * ((s.t + j / 5) % 1), 0, fumaca, alpha=.7 * (1 - (s.t + j / 5) % 1)) for j in range(5)]
def dummy_(): return Art(10, 10, 3540)


def beira(s, txt_="LOS/ANGELES"):
    """Pedindo carona na estrada, com a placa."""
    s.fundo(ceu, "tarde", d=.4); s.nuvens(); s.fundo(estrada, d=.8, dy=-60); q = (s.u * .5) % 1; s.P(-900 + 3000 * q, 1130, .5, 0, carro); s.pes(V_(s, 420, 420), 940, V_(s, .7, .74), "atleta", ["riso", "neutra", "convencido"], "acena"); s.P(V_(s, 790, 1080), V_(s, 860, 830), .56, 5 * math.sin(s.u * 4), cartaz, txt_); s.A(M(OX, 1300), frente, 0)
def cartaz(t): a = Art(800, 1000, 3541); a.shape(R4(370, 480, 430, 990), "#a5613a", 7, sp=False); a.shape(R4(30, 30, 770, 520), ES, 9, sp=False, shades=[(R4(30, 420, 770, 520), ESS)]); L = t.split("/"); [txt(a, q, 400, 250 + k * 160 + (60 if len(L) == 1 else 0), min(170, int(640 / (.62 * len(q)))), CFS, -2, 0) for k, q in enumerate(L)]; return a


def aplausol(s): s.fundo(ceu, d=.4); s.fundo(estadio, d=.7, dy=60); s.confetes(34, .6); s.pes(V_(s, 500, 520), 900 - 20 * abs(math.sin(s.u * 6)), .78, "nadadora", RI, "acena"); s.A(M(OX, 1290), frente, 1)
def aplauso(s, bal="HOMEM/DE FERRO!"):
    s.fundo(ceu, d=.4); s.fundo(estadio, d=.7, dy=60); s.confetes(34, .6); s.pes(V_(s, 500, 520), 900 - 20 * abs(math.sin(s.u * 6)), .78, "atleta", RI, "acena"); s.A(M(OX, 1290), frente, 1); bal and s.P(V_(s, 760, 1050), V_(s, 330, 480), .6 * ap(s.u, .3), 4, balao, bal, "red")


# ---------- TROCA ----------
def trocaz(s):
    """Café para lá, trigo para cá."""
    s.esc(*VERDE_); Y = OYY(s) + 40; R = V_(s, 270, 480); q = ease((s.u - .4) / max(.8, min(1.6, s.dur - .8))) * math.pi
    for f, a in ((1, ("CAFÉ",)), (-1, ("TRIGO", "", 1))): s.P(540 - f * R * math.cos(q), Y - f * V_(s, 330, 250) * math.sin(q), V_(s, .6, .66), 12 * math.sin(q * 2) * f, saca, *a)
    [s.P(540 + R * math.cos(q) + (j - 1) * 80, Y - V_(s, 330, 250) * -math.sin(q) - 300, .34, (j - 1) * 14 + 5 * math.sin(s.u * 4), trigo, j) for j in range(3)]


def trigoz(s, quem="americana", bal=None, seq=None):
    s.fundo(ceu, "tarde", d=.4); s.nuvens(); s.fundo(estrada, d=.8, dy=300) if 0 else None; [s.A(M(-420 + j * 74, 1400 + (j % 3) * 20, 5 * math.sin(s.t * 2 + j * .5), .9, None, 130, 690) @ M(0, -690), trigo, j % 3) for j in range(27)]; s.pes(V_(s, 480, 520), 900, V_(s, .74, .76), quem, seq or NE, "acena"); [s.A(M(-460 + j * 90, 1600 + (j % 3) * 30, 6 * math.sin(s.t * 2.3 + j * .6), 1.05, None, 130, 690) @ M(0, -690), trigo, j % 3, d=1.1) for j in range(22)]; [s.A(M(-460 + j * 90, 1880 + (j % 3) * 30, 6 * math.sin(s.t * 2.1 + j * .6), 1.2, None, 130, 690) @ M(0, -690), trigo, j % 3, d=1.2) for j in range(22) if not s.hor]; [s.A(M(-460 + j * 90, 2330 + (j % 3) * 30, 6 * math.sin(s.t * 2.2 + j * .6), 1.2, None, 130, 690) @ M(0, -690), trigo, j % 3, d=1.2) for j in range(22) if not s.hor]
    bal and s.P(V_(s, 780, 1040), V_(s, 330, 480), .56 * ap(s.u, .3), 3, balao, bal)


def contagota(s):
    """Pouquinho por mês: um grão de cada vez cai da saca."""
    s.esc(*OCRE); y = OYY(s); s.P(540, y - 130, V_(s, .72, .62), 178 + 3 * math.sin(s.u * 3), saca, " "); [0 < z < 1 and s.P(540, y + 180 + 330 * z * z, .7, 300 * z, graom, 0) for z in (((s.u * 1.1 + j * .5) % 1) for j in range(2))]; s.P(540, y + V_(s, 640, 400), .4, 0, xicara, 0)


def figs(s, muitas=0):
    s.esc(*VERDE_)
    if not muitas: s.P(540, OYY(s), V_(s, 1.05, .98) * ap(s.u), 5 * math.sin(s.u * 2.4), figurinha, 0); return
    for j in range(V_(s, 15, 18)): e = ap(s.u, .05 + j * .06, 2.4, 9); c = 3 if not s.hor else 6; e > .03 and s.P((540 + (j % c - (c - 1) / 2) * V_(s, 330, 310)), V_(s, 170, 330) + (j // c) * V_(s, 330, 400), .52 * e, 9 * math.sin(j * 2.1) + 3 * math.sin(s.u * 4 + j), figurinha, 1)


def piramide(s, n0=0):
    """Pirâmide de sacas; gente carregando."""
    s.fundo(ceu, "tarde", d=.4); s.fundo(estrada, d=.7, dy=420) if 0 else None; s.A(M(OX, V_(s, 1240, 1090)), areia, d=.8); T_ = 8 if s.hor else 6; tot = T_ * (T_ + 1) // 2; n = min(tot, 8 + n0 + int(s.u * 5)); i = 0
    for r in range(T_):
        for c in range(T_ - r):
            if i < n: s.P(540 + (c - (T_ - r - 1) / 2) * V_(s, 168, 172), V_(s, 1230, 1090) - r * V_(s, 92, 90), .6, 0, sacam, i % 3)
            i += 1
    for j in range(4): x = (j * 480 + s.u * 170) % 1950 - 440; y = V_(s, 1330, 1235) - 14 * abs(math.sin(s.t * 8 + j)); s.A(M(x, y, 2 * math.sin(s.t * 8)) @ np.diag([.27, .27, 1.]) @ M(-430, -1240), corredor2, int(s.t * 7 + j) % 4, 1 + j % 3); s.P(x + 14, y - 340, .42, 4 * math.sin(s.t * 8 + j), sacam, j)
def areia(): a = Art(W0, 1400, 3550); a.fill(R4(0, 0, W0, 1400), "#e2a95e", sp=False); [a.ink([(x, y), (x + 60, y - 8), (x + 130, y)], 7, "#b9824a", .7) for x, y in zip(a.r.uniform(0, W0, 50), a.r.uniform(60, 1300, 50))]; return a
def corredor2(f, v): return corredor(f, v)


def concorre(s, bal="OBRIGADO!", quem="americana", nome="CAFÉ DE FORA", fogo=1):
    """Enquanto aqui queima, a barraca do vizinho vende."""
    x = V_(s, 600, 700); s.fundo(ceu, d=.4); s.nuvens(); s.fundo(santos, d=.7, dy=-130); s.pes(x, 1010, .5, quem, RI if fogo else CH, "acena"); s.P(x, V_(s, 850, 870), .92, 0, barraca, nome); [s.P(x + (j - 1) * 200, 1010 - 40 * abs(math.sin(s.u * 5 + j)), .22, 0, xicara, 1) for j in range(3)]
    fogo and s.fogo(V_(s, 60, -80), 1340, .8, 3, 130); s.A(M(OX, V_(s, 1330, 1290)), frente, 0, d=1.05); s.P(V_(s, 830, 1240), V_(s, 270, 560), .46 * ap(s.u, .4), 4, balao, bal)


def saidas(s, n=2):
    """Duas portas ruins e a terceira."""
    s.fundo(bolsa, "verde", d=.8); [(e := ap(s.u, .1 + j * .12)) > .02 and j < n and s.P(x, V_(s, y, 760), V_(s, .5, .5) * e, 0, lousa, *l) for j, (x, y, l) in enumerate(((V_(s, 540, 200), 480, ("VENDER|170|w", "PREÇO CAI|130|r")), (V_(s, 540, 880), 960, ("GUARDAR|160|w", "CONTA SOBE|130|r"))))]; s.A(M(OX, 1290), frente, 1)


def mao(s): s.esc(*BREU); s.A(M(V_(s, 210, 140), OYY(s) - 420 + 1100 * (1 - ap(s.u, 0, 1.8, 7)), 5 * math.sin(s.u * 5), V_(s, 1.12, 1.0), None, 400, 850), jura); s.vapores(V_(s, 860, 1100), V_(s, 960, 880), .7, 2); s.P(V_(s, 860, 1100), V_(s, 1120, 1040) + 700 * (1 - ap(s.u, .3)), .36, 3 * math.sin(s.u * 4), xicara, 1); s.A(M(OX, V_(s, 1290, 1200)), frente, 0, d=1.05)
