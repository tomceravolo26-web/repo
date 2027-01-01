"""Cenas do EP04. Cada função recebe o Plano s (tempo local s.u, duração s.dur) e desenha um quadro."""
from arte4 import *
from elenco2 import tipo
from marca import jura
S, SF = 1.7, 1.25
FUNDOS = {"ceu", "telhados", "avenida", "bosque", "patio", "oficina", "salao", "quintal", "serra", "frente4", "barriga"}
L = None  # preenchido pelo serie.py
CH, RA, RI, NE, CO, GR = ["choque", "raiva", "choque"], ["raiva", "neutra", "raiva", "pisca"], ["riso", "convencido", "riso", "pisca"], ["neutra", "pisca", "neutra", "raiva"], ["convencido", "riso", "convencido", "pisca"], ["grito", "raiva", "grito"]
OCRE, VERDE_, VINHO, BREU = ("#f6dfae", "#eccb8a"), ("#a8d4cf", "#8cc2bc"), ("#e79a8c", "#dc8377"), ("#35508a", "#2b4378")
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
    def esc(s, c1="#f6dfae", c2="#eccb8a", v=40): s.A(M(-900 - (s.u * v) % 240, -500), papel, c1, c2, d=.75, border=True)
    def onda(s, k, y, t="dia", v=60, d=1.0): s.A(M(-900 + 14 * math.sin(s.t * 1.3 + k) - (s.t * v + k * 90) % 260, y + 7 * math.sin(s.t * 1.7 + k * 1.4)), onda, k, t, d=d, blur=0); k == 2 and not s.hor and y < 1300 and s.embaixo()
    def embaixo(s): pass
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
        roupa, cor, w, t = CAST[who]; cor_ = cor; y += 900 * (1 - ap(s.u, ent, 1.9, 8)); br = math.sin(s.t * 3.2); X = ciclo(s.u + x * .001, seq, .45); base = M(x, y) @ np.diag([k, k, 1.]); bm = base @ M(-650, -190, 0, 1, 1 + .009 * br, 650, 1100); ac = "pele" if roupa == "regata" else cor
        A = lambda b, an: s.A(bm @ M(0, 0, an, px=b[1][0], py=b[1][1]), bra, *b[0], t)
        if pose == "so_dedo": s.A(bm @ M(0, -200 + 260 * (1 - ap(s.u, .05 + (x % 7) * .03, 2.4, 9))), dedo, cor, 1, t); return
        s.A(bm, corpo, roupa, cor, w, t); s.A(base @ M(-500, -860 - 5 * br, 3 * math.sin(s.u * 5 + x), 1, None, 500, 860), cab, who, X); A(B_mesa(ac, -1), 2 * math.sin(s.u * 4 + x))
        if pose == "mesa": A(B_mesa(ac, 1), 2 * math.sin(s.u * 3.6)); return
        if pose == "espera": return
        if pose == "dedo": s.A(bm @ M(0, -200 + 260 * (1 - ap(s.u, .05 + (x % 7) * .03, 2.4, 9))), dedo, cor, 1, t); return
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




def chao(s, k=0, y=1290, d=1.05): s.A(M(OX, y), frente4, k, d=d)
def balz(s, x, y, t, k=.56, t0=.3): s.P(x, y, k * ap(s.u, t0), 3 * math.sin(s.u * 2), balao, t)


# ---------- CENÁRIO POR NOME ----------
def cen(s, bg, d=.75):
    b, *r = bg.split("/"); t = r[0] if r else "dia"
    if b == "sala": s.fundo(salao, r[0] if r else "vinho", d=d)
    elif b in ("patio", "oficina"): s.fundo(globals()[b], d=d)
    else: s.fundo(ceu, t, d=.35); t != "noite" and s.nuvens(); s.fundo(globals()[b], *([t] if b in ("telhados", "avenida", "bosque") else []), d=d, dy=dict(telhados=-120, avenida=-90, bosque=-60, quintal=-60, serra=-60)[b])


# ---------- MÁQUINAS VOANDO ----------
def dirig(s, x, y, k, rot=0, st=0, fx=1, d=1.0, cord=0, hel=1):
    b, r = s.bob(x * .01); m = M(x, y + b, rot + r) @ np.diag([k * fx, k, 1.]) @ M(-1050, -480); cord and s.A(m @ M(560, 900, 4 * math.sin(s.t * 1.6), cord), corda, d=d)
    hel and s.A(m @ M(1740, 850) @ np.diag([.34, .8, 1.]) @ M(-150, -310), helice4, int(s.t * 20) % 3, d=d); s.A(m, dirigivel, st, d=d)
def ovo(s, x, y, k, rot=0, fx=1, d=1.0, cord=0, hel=1, p=1):
    b, r = s.bob(x * .01); m = M(x, y + b, rot + r) @ np.diag([k * fx, k, 1.]) @ M(-600, -440); cord and s.A(m @ M(430, 810, 5 * math.sin(s.t * 1.8), cord), corda, d=d); hel and s.A(m @ M(1000, 745) @ np.diag([.2, .46, 1.]) @ M(-150, -310), helice4, int(s.t * 20) % 3, d=d); s.A(m, nove, p, d=d)


def voo(s, bg="telhados", seq=None, bal="", quem="alberto", torre_=0, pose="mesa"):
    """Plano médio: o piloto na cesta, com a barriga do balão em cima e a cidade passando."""
    cen(s, bg); torre_ and s.A(M(V_(s, 760, 980) - s.u * 26, V_(s, 250, 240), 0, .62), torre, d=.55); b, r = s.bob(); X, Y, k = V_(s, 480, 470), V_(s, 830, 850), V_(s, .66, .62); m = M(0, b, r, px=X, py=300)
    s.A(m @ M(X - 1300 * .8, V_(s, 20, 210), 0, .8), barriga, d=1.05); c = s.cam; s.cam = lambda d: c(d) @ m; s.pes(X, Y, k, quem, seq or CO, pose, None, -2); s.A(M(X - 650 * .8, Y + 205, 0, .8), cesta); s.cam = c
    bal and balz(s, V_(s, 770, 1010), V_(s, 420, 530), bal, V_(s, .56, .58))


def volta(s, t="dia", dur=3.2, ini=-.15):
    """O dirigível contorna a torre: some atrás, volta pela frente."""
    cen(s, "telhados/" + t, .6); q = ini + s.u / dur; an = q * math.pi * 1.5; x = 540 + V_(s, 430, 620) * math.cos(an + math.pi); z = math.sin(an); X = s.hor
    f = -1 if math.sin(an + math.pi) < 0 else 1; A_ = lambda: dirig(s, x, V_(s, 500, 560) + 50 * z, V_(s, .36, .34) * (1 + .18 * z), 0, 0, -1 if z < 0 else 1, .9, .5)
    z < 0 and A_(); s.A(M(540 - 450 * .78, V_(s, 130, 130), 0, V_(s, .74, .68)), torre, d=.9); z >= 0 and A_(); s.A(M(OX, V_(s, 1300, 1215)), frente4, 5, d=1.05)


def passa(s, bg="telhados", de=1, k=.5, y=0, torre_=0, cord=.6, rot=0, mult=0):
    """Travessia do quadro. de=1 vai para a esquerda."""
    cen(s, bg, .6); torre_ and s.A(M(V_(s, 560, 820), V_(s, 190, 190), 0, .6), torre, d=.6); q = s.u / max(s.dur, 1.2); x = 540 + de * V_(s, 330, 520) * (1 - 2 * q); dirig(s, x, V_(s, 600, 620) + y, k * V_(s, .86, 1), rot + 1.5 * math.sin(s.u * 2), 0, de, 1, cord)
    if mult: s.multidao(tipo, V_(s, 950, 900), .8, 10, 180, 26); s.A(M(OX, V_(s, 1290, 1210)), frente4, 2, d=1.1)
    elif not s.hor: chao(s, 2 if bg.startswith("bosque") else 5)


def juizes(s, bal="", n=5, seq=None):
    """O dirigível passa por cima da cabeça dos juízes."""
    cen(s, "bosque"); q = s.u / max(s.dur, 1.5); dirig(s, 540 + V_(s, 420, 800) * (1 - 2 * q), V_(s, 300, 440), V_(s, .42, .4), 0, 0, 1, .9, .3)
    for j, (w, x) in enumerate(zip(("juiz", "milionario", "juiz"), V_(s, (200, 560, 900), (-60, 540, 1120)))): s.pes(x, 960 - 16 * abs(math.sin(s.u * 4 + j)), V_(s, .5, .56), w, seq or CH, "acena" if j == 1 else "mesa", None, -2)
    s.A(M(OX, 1300), frente4, 2, d=1.05); bal and balz(s, 540, V_(s, 470, 560), bal, .5)


def empina(s):
    """O motor volta com tudo e o balão aponta para o céu, com a multidão embaixo."""
    cen(s, "bosque", .6); e = ease(s.u / 1.1); dirig(s, V_(s, 560, 560) - 90 * e, 660 - 170 * e, V_(s, .46, .44), 30 * e, 0, 1, 1, .7); [s.A(M(-420 + j * 190, 900 - 40 * abs(math.sin(s.t * 7 + j * 1.7)), 0, .85, None, 230, 600), tipo, j, "grito", d=1.1) for j in range(11)]; s.A(M(OX, V_(s, 1290, 1210)), frente4, 2, d=1.1)


def murcha(s, fase=0):
    """O balão perde gás. fase 0 vazando, 1 caindo."""
    cen(s, "telhados", .6); s.A(M(V_(s, 640, 900), V_(s, 190, 190), 0, .62), torre, d=.6); q = ease(s.u / max(s.dur, 1)); st = (0 if s.u < .5 else 1) if not fase else 2; X, Y = (540 - 60 * q, 600) if not fase else (500 + 130 * q, 420 + 380 * q); dirig(s, X, Y, V_(s, .46, .5), (-5 if not fase else -16 - 10 * q), st, 1, 1, .6, 0 if fase else 1)
    for j in range(7): p = (s.t * .9 + j / 7) % 1; s.P(X + 260 + 210 * p, Y - 150 - 130 * p + 24 * math.sin(j), .35 + .5 * p, 60 * p, fumaca, alpha=.7 * (1 - p))
    s.hor or chao(s, 5)


def bate(s):
    """A ponta cheia bate no telhado do hotel e estoura."""
    cen(s, "telhados", .6); t0 = min(.75, s.dur * .35); q = ease(s.u / t0); k = V_(s, .78, .82); s.u < t0 + .12 and dirig(s, 560, V_(s, 240, 330) + 230 * q, V_(s, .5, .56), -24, 2, 1, 1, 0, 0); s.P(540 + (7 * math.sin(s.u * 60) if s.u > t0 else 0), V_(s, 1210, 1210), k, 0, telhado)
    if s.u > t0:
        v = s.u - t0; s.P(560, V_(s, 560, 590), V_(s, 1.0, .92) * ap(v, 0, 2.2, 7), 5 * math.sin(v * 9), saco, 1)
        for j in range(12): w = j * .52; s.P(560 + 620 * v * math.cos(w), 560 + 560 * v * math.sin(w) + 420 * v * v, .5, 200 * v + j * 40, pano, j)
def pano(k=0): a = Art(160, 120, 4840 + k % 4); a.shape([(20, 30), (90, 14), (146, 50), (110, 104), (40, 96)], (SD, SDS, SDL, SD)[k % 4], 6, sp=False); return a


def pendura(s, seq=None, bal="", res=0, pl=0):
    """A cesta pendurada no pátio, com trapos de seda. res=1 os bombeiros puxam."""
    s.fundo(patio, d=.7, dy=-60 + (60 * ease(s.u / s.dur) if res else 0)); X = V_(s, 500, 480); up = 150 * ease((s.u - .6) / 2.2) if res else 0; Y = V_(s, 840, 850) - up; an = 3.2 * math.sin(s.u * 1.9); m = M(0, 0, an, px=X, py=60); c = s.cam; s.cam = lambda d: c(d) @ m
    s.A(M(X - 950 * .86, V_(s, -60, 120) - up, 0, .86), trapos); s.pes(X, Y, V_(s, .66, .62), "alberto", seq or NE, "alto" if res else "mesa", None, -2); s.A(M(X - 520, Y + 205, 0, .8), cesta); s.cam = c
    if res: s.A(M(X + V_(s, 318, 300), Y - 1290), corda); s.pes(V_(s, 860, 1180), V_(s, 320, 560), V_(s, .34, .4), "bombeiro", CO, "mesa", None, .1); s.A(M(V_(s, 640, 930), V_(s, 430, 690)) @ np.diag([V_(s, .8, .9), V_(s, 1.2, .9), 1.]), beiral)
    bal and balz(s, V_(s, 790, 1060), V_(s, 380, 530), bal)
    pl and s.P(V_(s, 820, 1110), V_(s, 300, 560), .42 * ap(s.u, .05), 3 * math.sin(s.u * 2), placa, "1901", "PARIS")


def corta(s):
    """A hélice mastiga os cabos frouxos."""
    s.fundo(ceu, d=.4); s.nuvens(); s.A(M(-20 + 12 * math.sin(s.u * 20), OYY(s) - 660), cabo2); s.P(540, OYY(s), 2.1, s.u * 900, helice4, 0); [s.P(540 + 300 * math.cos(j * 2.4) + 200 * p * math.cos(j * 2.4), OYY(s) + 300 * math.sin(j * 2.4) + 500 * p * p, .5, 300 * p + j * 50, pano, j) for j, p in ((j, (s.u * 1.3 + j * .2) % 1) for j in range(7))]; s.hor or chao(s, 5)


def arvorez(s, seq=None, bal="", almoco=0, corre=0):
    """Ele de pé na cesta, no alto da castanheira. almoco=1 a cesta de comida sobe na corda."""
    cen(s, "bosque", .6); X, Y = V_(s, 500, 480), V_(s, 560, 690); s.A(M(X - 850 * 1.02, V_(s, 300, 330), 0, 1.02), castanheira); s.A(M(X - 700, V_(s, 190, 300) + 14 * math.sin(s.u * 2), 5, .68), dirigivel, 2, d=.98); s.pes(X, Y, V_(s, .54, .5), "alberto", seq or NE, "acena" if not almoco else "mesa", None, -2); s.A(M(X - 430, Y + 160, 0, .66), cesta); s.A(M(X - 850, Y + V_(s, 300, 260)), castanheira, 1)
    if almoco: e = ease(s.u / min(2.2, s.dur)); x = V_(s, 850, 1000); y = V_(s, 1120, 1180) - V_(s, 440, 420) * e; s.A(M(x - 12, y - 1480), corda); s.P(x, y, .44, 7 * math.sin(s.u * 4), cestinha)
    if corre: [s.pes(x, 1120 - 30 * abs(math.sin(s.u * 7 + j)), .42, w, CH, "acena", None, .05 * j) for j, (w, x) in enumerate(zip(("mecanico", "mae"), V_(s, (190, 890), (-130, 1120))))]
    s.A(M(OX, V_(s, 1330, 1240)), frente4, 2, d=1.05); bal and balz(s, V_(s, 800, 1000), V_(s, 330, 480), bal)


def cai(s):
    """O vento leva o dirigível para a árvore."""
    cen(s, "bosque", .6); q = ease(s.u / max(s.dur * .8, 1)); dirig(s, V_(s, 900, 1150) - V_(s, 380, 620) * q, 330 + 210 * q, .5, -14 - 10 * q, 0, 1, 1, .5, 0); s.A(M(V_(s, -330, -330), 620, 0, .9), castanheira); [s.P((j * 300 + s.t * 500) % 1900 - 400, 380 + j * 90, .5, 0, pano, 2, alpha=.7) for j in range(5)]; s.hor or chao(s, 2, 1330)


# ---------- A BRINCADEIRA ----------
def jogo(s, bicho="", quem="todos", bal="", seq=None):
    """Crianças em volta da mesa: bicho passa em cima, dedos sobem. Alberto é o de chapéu."""
    cen(s, "quintal"); N = ("moleque", "menino", "ruivo") if not s.hor else ("menina", "moleque", "menino", "ruivo"); X = V_(s, (130, 465, 810), (-190, 250, 700, 1150)); k = V_(s, .44, .5); up = []
    for w, x in zip(N, X):
        al = w == "menino"; d = quem == "todos" or (quem == "alberto" and al); s.pes(x, 935, k, w, (["convencido", "pisca", "convencido"] if al and quem == "alberto" else (seq or ["riso", "riso", "pisca", "riso"])), "espera" if d else "mesa", None, -2); d and up.append((w, x))
    [s.pes(x - V_(s, 62, 78), 925, k * 1.12, w, NE, "so_dedo", None, -2) for w, x in up]; chao(s, 4, 1240)
    if bicho and bicho != "homem": x = V_(s, 1000, 1350) - s.u * V_(s, 190, 260); s.P(x, V_(s, 470, 450) + 26 * math.sin(s.u * 5), V_(s, .52, .5), 4 * math.sin(s.u * 6), dict(pomba=pomba, abelha=abelha, cao=cao)[bicho], int(s.u * 7) % 2, fx=-1)
    bal and balz(s, V_(s, 330, 160), V_(s, 310, 440), bal, V_(s, .68, .54), .1)


# ---------- GENTE E OBJETOS ----------
def data(s, num, sub="", pad="ocre"): s.esc(*PAD[pad]); q = ap(s.u, 0, 1.7, 7); s.P(540, OYY(s) + 10 - 900 * (1 - q), V_(s, .84, .92), 4 * math.sin(s.u * 2.4), placa, num, sub)
def quadro(s, *L, pad="verde"): s.esc(*PAD[pad]); s.P(540, OYY(s) + 10, V_(s, .84, .84) * ap(s.u), 1.4 * math.sin(s.u * 2), cartaz, *L)


def turma(s, bg, nomes, seq=None, bal=None, pose="mesa", fr=0, obj=None):
    cen(s, bg); N = nomes.split(); N = N if s.hor else N[:2]; seq = seq or NE; xs = {1: [(V_(s, 480, 520), 900, .8)], 2: [(150, 900, .74), (900, 910, .74)] if s.hor else [(230, 830, .6), (810, 900, .64)], 3: [(-60, 900, .68), (540, 910, .74), (1130, 900, .68)]}[len(N)]
    for j, (q, (x, y, k)) in enumerate(zip(N, xs)): (y, k) = (y + 60, k * .88) if s.hor and q in ("juiz", "menino") else (y, k); u = j == len(N) - 1; s.pes(x, y, k, q, seq, pose if u else "mesa", obj if u else None, .02 + j * .09)
    s.A(M(OX, 1290), frente4, fr, d=1.05)
    if bal: x, y = (V_(s, 780, 1040), V_(s, 330, 500)) if len(N) == 1 else (540, V_(s, 260, 515)); balz(s, x, y, bal, V_(s, .56, .62 if len(N) == 1 else .5))
def cara(s, bg, who, bal="", seq=None, fr=0, pose="acena", obj=None): turma(s, bg, who, seq or CO, bal, pose, fr, obj)


def objeto(s, pad, k, *itens):
    """Um a três objetos entrando com mola."""
    s.esc(*PAD[pad]); n = len(itens)
    for j, it in enumerate(itens): e = ap(s.u, .06 + j * .22); e > .03 and s.P(540 + (j - (n - 1) / 2) * V_(s, 330, 560) * (n > 1), OYY(s) + 20, V_(s, k, k * .92) * e, 3.5 * math.sin(s.u * 2.6 + j), *it)


def cronoz(s, de=0, ate=1771, t="29:31", pad="verde", dur=1.1):
    s.esc(*PAD[pad]); q = ease(s.u / dur); s.P(540, OYY(s), V_(s, .9, .88) * ap(s.u), 2 * math.sin(s.u * 3), crono, int((de + (ate - de) * q) / 30) * 30 if q < 1 else ate, t if q > .9 else "")


def motorz(s, chap=0, falha=0):
    """Motor cuspindo fogo; chap=1 o chapéu abafa."""
    s.esc(*VINHO); Y = OYY(s) + 60; X = V_(s, 400, 480); t0 = min(.8, s.dur * .35); q = ease((s.u - t0) / .25) if chap else 0; s.P(X + (5 * math.sin(s.u * 50) if not falha or int(s.u * 4) % 2 else 0), Y, V_(s, .8, .9), 0, motor4); k = (1 - q) * (1 if not falha else max(0, math.sin(s.u * 9)))
    k > .05 and [s.A(M(X + V_(s, 300, 340), Y + 20, 78 + 8 * math.sin(s.u * 13 + j)) @ np.diag([.62 * k, .6 * k * (1 + .2 * math.sin(s.u * 17)), 1.]) @ M(-200, -690), chama, (int(s.t * 11) + j) % 4) for j in range(2)]
    if chap: s.P(X + 430 - 30 * q, Y - 420 + 440 * q + 20 * math.sin(s.u * 22) * (1 - q), .62, 30 + 50 * q, chapeu4); q > .9 and s.vapores(X + 420, Y - 140, .8, 3)
    else: s.brasa(X + 420, Y, 14, 500, 700)
    falha and s.vapores(X, Y - 300, .9, 3); s.hor or chao(s, 3, 1330)


def dinheiro(s, q=1, pad="ocre"):
    """Pilha de maços crescendo; q=0 a pilha vai embora."""
    s.esc(*PAD[pad]); Y = OYY(s) + 300
    for j in range(15): r = 0 if j < 5 else 1 if j < 9 else 2 if j < 12 else 3 if j < 14 else 4; c = j - (0, 5, 9, 12, 14)[r]; n = 5 - r; e = ap(s.u, .04 * j, 2.2, 9) if q else 1 - ease((s.u - .12 - .05 * (14 - j)) / .35); e > .03 and s.P(540 + (c - (n - 1) / 2) * 192, Y - r * 142 - (0 if q else 500 * (1 - e)),   .45 * (e if q else 1), 3 * math.sin(s.u * 3 + j), notas4, j % 2, alpha=1 if q else max(e, 0))


def reparte(s, quem="pobres", t="75 MIL"):
    """O dinheiro muda de mão."""
    cen(s, "telhados" if quem == "pobres" else "oficina"); N = ("ruivo", "mae", "moleque") if quem == "pobres" else ("mecanico", "bombeiro", "mecanico"); N = N if quem == "pobres" else ("mecanico", "convidado", "mecanico")
    for j, (w, x) in enumerate(zip(N, V_(s, (190, 560, 920), (-60, 540, 1120)))): s.pes(x, 940 - 24 * abs(math.sin(s.u * 5 + j)), V_(s, .5, .6), w, RI, "alto", ("notas4", j % 2) and (notas4, j % 2), .05 * j)
    s.A(M(OX, 1300), frente4, 0 if quem == "pobres" else 3, d=1.05); s.P(540, V_(s, 270, 410), V_(s, .62, .5) * ap(s.u, .2), 2 * math.sin(s.u * 3), faixa, t)
def faixa(t):
    a = Art(1100, 320, 4850); a.shape([(20, 60), (1080, 40), (1040, 160), (1084, 280), (16, 290), (60, 170)], C["red"], 9, sp=False, shades=[(R4(0, 220, 1100, 300), C["redS"])]); txt(a, t, 550, 220, min(170, int(900 / (.62 * len(t)))), W_, -1, 2); return a


# ---------- O Nº 9 NA CIDADE ----------
def muro(s):
    """Ele pula o muro de madrugada."""
    cen(s, "telhados/noite", .6); q = ease(s.u / .9); s.pes(V_(s, 520, 500), 1330 - 430 * math.sin(min(q, 1) * math.pi * .5) , V_(s, .7, .68), "alberto", ["convencido", "pisca", "convencido"], "acena", None, -2); s.A(M(OX, 1210), frente4, 2, d=1.05)
def acordaz(s, bal="ACORDA!"):
    cen(s, "oficina"); e = s.u > .7; s.pes(V_(s, 800, 1060), 900, V_(s, .64, .7), "mecanico", ["choque"] if e else ["pisca"], "mesa", None, -2); s.pes(V_(s, 230, 80), 880, V_(s, .6, .68), "alberto", ["grito", "raiva"], "acena", None, .02); s.A(M(OX, 1290), frente4, 3, d=1.05); balz(s, 500, V_(s, 270, 480), bal, .56, .35)
def dorme(s, quem="mecanico", bal="ZZZ..."): cen(s, "oficina" if quem == "mecanico" else "sala/azul"); s.pes(V_(s, 480, 500), 930 + 14 * math.sin(s.u * 2), V_(s, .78, .76), quem, ["pisca"], "mesa", None, -2); s.A(M(OX, 1290), frente4, 3 if quem == "mecanico" else 4, d=1.05); balz(s, V_(s, 790, 1030), V_(s, 330, 500), bal)


def rasante(s, t="tarde", arco=0, pula=0):
    """Voando pela avenida, abaixo dos telhados, com a corda arrastando."""
    s.fundo(ceu, t, d=.35); z = 1 + .05 * s.u + (1.5 if arco else 0); s.A(M(540, 700) @ np.diag([z, z, 1.]) @ M(-900, V_(s, -1060, -1060)), avenida, d=.8)
    q = s.u / max(s.dur, 1.3); x = 540 + V_(s, 260, 420) * (math.sin(s.u * 1.5) if not arco else 1.15 * q); y = V_(s, 640, 690) + (0 if not pula else -230 * math.sin(math.pi * min(1, s.u / 1.3))); ovo(s, x, y, V_(s, .62, .6) * (1 + (.12 * s.u if not arco else -.2 * q)), 0 if not pula else 14 * math.cos(math.pi * min(1, s.u / 1.3)), 1, 1, .7)
    if pula: s.A(M(540 - 560, V_(s, 830, 860), 0, .66), castanheira, d=1.02)
    s.hor or chao(s, 1, 1330)


def estaciona(s, pe=0):
    """O dirigível desce na porta de casa; dois empregados seguram."""
    s.fundo(ceu, "tarde", d=.35); s.nuvens(); s.A(M(OX - 260, -380, 0, 1.15), telhados, "dia", d=.7); s.P(V_(s, 860, 1180), V_(s, 830, 850), 1.15, 0, porta, d=.95); q = ease(s.u / 1.4) if not pe else 1; ovo(s, V_(s, 400, 420), V_(s, 300, 360) + 330 * q, V_(s, .74, .74), -6 * (1 - q), 1, 1, .5, 1 if q < 1 else 0, 0 if pe else 1); [s.pes(x, 1060, .4, "mecanico" if j else "convidado", RI, "alto", None, .5) for j, x in enumerate(V_(s, (90, 700), (-120, 860)))]; chao(s, 0, V_(s, 1300, 1230))
def porta():
    a = Art(560, 900, 4860); a.shape(R4(20, 20, 540, 880), PDL, 9, sp=False, shades=[(R4(20, 20, 110, 880), PDS)]); a.shape([(110, 880), (110, 260), (180, 150), (280, 110), (380, 150), (450, 260), (450, 880)], "#2f7a5a", 9, sp=False); a.ink([(280, 130), (280, 876)], 9); [a.shape(R4(x, y, x + 110, y + 200), "#3f9470", 6, sp=False) for x in (140, 306) for y in (330, 600)]; [a.shape(ell(x, 560, 14, 14, 9), SD, 4) for x in (262, 298)]; a.shape(R4(210, 40, 350, 96), AZ, 5, sp=False); txt(a, "114", 280, 88, 54, W_, 0, 0); return a


def cafe(s, bal=""):
    """Café na janela, com o dirigível estacionado lá fora."""
    cen(s, "telhados/tarde", .55); ovo(s, V_(s, 250, 60), V_(s, 430, 470), .44, 0, 1, .7, .3, 0, 0); s.pes(V_(s, 560, 640), 910, V_(s, .74, .74), "alberto", ["convencido", "pisca", "riso", "convencido"], "alto", (xicara, 1, "red"), .02); s.vapores(V_(s, 900, 1000), V_(s, 380, 480), .7, 2); chao(s, 1, 1290); bal and balz(s, V_(s, 300, 200), V_(s, 280, 470), bal)


# ---------- MESA E CASA ----------
def mesaz(s, sobe=0, k0=1.0):
    """Jantar lá no alto: mesa gigante, convidados e escadinha."""
    s.fundo(salao, "vinho", d=.75); k = V_(s, .575, .66) * k0; X, Y = 540, V_(s, 360, 330); m = lambda x, y: (X + (x - 950) * k, Y + y * k)
    for w, x, f in (("convidado", 330, 1), ("alberto", 1570, -1))[1 if sobe else 0:]: p = m(x, 560); s.pes(p[0], p[1] - 60, V_(s, .26, .29) * k0, w, RI if f > 0 else CO, "mesa", None, -2)
    s.A(M(X, Y) @ np.diag([k, k, 1.]) @ M(-950, 0), mesao); [(lambda p: s.P(p[0], p[1], V_(s, .17, .2) * k0, 0, *o))(m(x, 560)) for x, o in ((760, (panela,)), (1120, (xicara, 1, "cream")))]
    if sobe: q = ease(s.u / max(1.4, s.dur * .8)); p = m(30, 1900); s.A(M(p[0] - 40, p[1] - 1300 * k * 1.25) @ np.diag([k * 1.25, k * 1.25, 1.]), escadinha); z = m(150, 1500 - 700 * q); s.pes(z[0] + V_(s, 85, 20), z[1] - 10 * abs(math.sin(s.u * 9)), .3 * k0, "milionario", CH, "mesa", None, -2)
    s.hor or s.A(M(OX, Y + 1900 * k - 40), frente4, 4, d=1.05)


def casaz(s, bal=""): cen(s, "serra", .6); s.P(540, V_(s, 760, 800) + 500 * (1 - ap(s.u, 0, 1.6, 7)), V_(s, .78, .74), 0, casinha); bal and balz(s, V_(s, 800, 1080), V_(s, 330, 470), bal); s.hor or chao(s, 2, 1330)
def degraus(s, trava=0):
    """Um degrau para cada pé. trava=1: começou com o esquerdo."""
    s.esc(*VERDE_); k = V_(s, .86, .74); Y = OYY(s) + 30; s.P(540, Y, k, 0, meiodeg); p = .42
    if not trava: n = min(5, int(s.u / p) + 1); [s.P(540 + (200 if L % 2 == 0 else -200) * k, Y + (1178 - L * 200 - 700 - 200) * k - 60 * k * math.sin(math.pi * min(1, (s.u - L * p) / .25)), k * .8, 0, sapato, L % 2) for L in range(max(0, n - 2), n)]
    else: s.P(540 - 200 * k, Y + (1178 - 200 - 500) * k - 60 * abs(math.sin(s.u * 6)), k * .8, 9 * math.sin(s.u * 18), sapato, 1); s.P(540 + V_(s, 260, 420), Y - 260, .8 * ap(s.u, .3), 0, interroga)
def banho(s): s.esc(*VERDE_); Y = OYY(s); s.P(540, Y - 60, V_(s, .9, .8), 0, chuveiro); [s.P(540 - 110 + j * 37, Y + 90 + (s.u * 700 + j * 131) % V_(s, 480, 420), .8, 0, gota4) for j in range(7)]; s.fogo(V_(s, 810, 780), Y - 118, .22); s.vapores(540, Y + 60, .9, 3)


# ---------- A MOÇA E OS AVIÕES ----------
def soltem(s, bal="SOLTEM/TUDO!"): voo(s, "bosque", ["grito", "riso", "grito", "riso"], bal, "aida", 0, "acena")
def segue(s):
    """Ela voa, ele pedala atrás."""
    cen(s, "bosque", .6); q = s.u / max(s.dur, 1.5); ovo(s, 540 + V_(s, 200, 420) * (1 - 2 * q), V_(s, 420, 480), .5, 0, 1, .95, .7, 1, 2); s.P(540 + V_(s, 330, 560) * (1.15 - 2 * q), 890 + 8 * abs(math.sin(s.u * 12)), .52, 2 * math.sin(s.u * 12), bici, fx=-1); chao(s, 2, V_(s, 1160, 1180))


def aviao(s, fn="bis14", bal=""):
    """Avião subindo diante do público."""
    cen(s, "bosque", .6); q = ease(s.u / max(1.5, s.dur * .9)); f = fn == "bis14"; X = (V_(s, 150, -150) + V_(s, 520, 900) * q) if f else (V_(s, 950, 1250) - V_(s, 560, 950) * q); s.P(X, 800 - 330 * q, V_(s, .5, .66) * (1 if f else 1.15), (-7 if f else 6) * q, globals()[fn]); s.multidao(tipo, 940, .8, 11, 180, 30); s.A(M(OX, V_(s, 1290, 1230)), frente4, 2, d=1.1); bal and balz(s, V_(s, 760, 1040), V_(s, 300, 470), bal)


def constroi(s, n=0):
    """O dirigível novo enchendo no galpão."""
    s.fundo(oficina, d=.75); q = ease(s.u / max(1.2, s.dur * .7)); dirig(s, 540, V_(s, 560, 600), V_(s, .48, .62), 0, 2 if q < .4 else 1 if q < .8 else 0, 1, 1, 0, 0); [s.pes(x, 1030, V_(s, .42, .46), w, RI, "alto" if j else "mesa", None, .06 * j) for j, (w, x) in enumerate(zip(("mecanico", "alberto"), V_(s, (200, 870), (-100, 1170))))]; s.A(M(OX, 1290), frente4, 3, d=1.05)


def multi(s, bal="", boca="riso"):
    cen(s, "bosque"); [s.A(M(-420 + (j % 9) * 220 + (j // 9) * 90, 660 + (j // 9) * 130 - 40 * abs(math.sin(s.t * 7 + j * 1.7)), 0, 1.0, None, 230, 600), tipo, j, boca, d=1.0 + .05 * (j // 9)) for j in range(27)]; s.A(M(OX, 1310), frente4, 2, d=1.1); bal and balz(s, 540, V_(s, 420, 480), bal, .66, .1); s.confetes(16)


def mao(s): s.esc(*OCRE); x = V_(s, 800, 1090); s.P(x + 8 * math.sin(s.t * 1.5), V_(s, 250, 480) + 14 * math.sin(s.t * 2), V_(s, .3, .42), 2 * math.sin(s.t * 1.5), dirigivel, 0); s.A(M(V_(s, 110, 60), OYY(s) - 380 + 1100 * (1 - ap(s.u, 0, 1.8, 7)), 5 * math.sin(s.u * 5), V_(s, 1.12, 1.0), None, 400, 850), jura); s.A(M(OX, V_(s, 1290, 1200)), frente4, 0, d=1.05)


# ---------- ACRÉSCIMOS ----------
def passa9(s, nota=0):
    """A moça sozinha no dirigível pequeno, sobre o parque."""
    cen(s, "bosque", .6); q = s.u / max(s.dur, 1.3); ovo(s, 540 + V_(s, 190, 460) * (1 - 2 * q), V_(s, 560, 590), V_(s, .78, .74), 2 * math.sin(s.u * 2), 1, .95, .7, 1, 2); chao(s, 2, V_(s, 1290, 1210)); nota and balz(s, V_(s, 540, 1060), V_(s, 250, 470), "DIRIGÍVEL!", .5)


def ruas(s):
    """Do alto, todas as avenidas da praça são iguais: uma estrela girando devagar."""
    s.esc("#c9d8a8", "#b8ca94"); s.P(540, OYY(s), V_(s, 1.25, 1.2), 14 * math.sin(s.u * .9), estrela); s.P(540 + V_(s, 250, 430) * math.sin(s.u * 2.2), OYY(s) - 120, .5, 10 * math.sin(s.u * 3), balaocima); [s.P(540 + V_(s, 330, 520) * math.cos(a), OYY(s) + V_(s, 400, 360) * math.sin(a), .3 * ap(s.u, .2 + .1 * j), 0, interroga) for j, a in enumerate((.6, 2.2, 3.7, 5.4))]
def estrela():
    a = Art(1700, 1700, 4870)
    for j in range(12):
        q, q2 = j * math.tau / 12 + .06, (j + 1) * math.tau / 12 - .06; P = lambda r, u: (850 + r * math.cos(u), 850 + r * math.sin(u)); a.shape([P(270, q + .06), P(840, q), P(840, (q + q2) / 2), P(840, q2), P(270, q2 - .06)], (PD, "#f6d7b8", "#e9d3c8")[j % 3], 7, sp=False); a.shape([P(320, q + .1), P(790, q + .05), P(790, q2 - .05), P(320, q2 - .1)], ZN, 5, sp=False, shades=[([P(300, q), P(800, q), P(800, (q + q2) / 2), P(300, (q + q2) / 2)], ZNS)]); [a.shape(ell(*P(r, q - .06), 24, 24, 9), VD, 4) for r in range(330, 830, 90)]
    a.shape(ell(850, 850, 250, 250, 36), "#d9c6b0", 8); a.shape(ell(850, 850, 150, 150, 30), VDL, 6); a.shape(R4(780, 800, 920, 900), PD, 7, sp=False, shades=[(R4(780, 870, 930, 910), PDS)]); return a
def balaocima(): a = Art(1000, 420, 4871); a.shape([(20, 210), (200, 70), (520, 20), (820, 90), (980, 210), (820, 330), (520, 400), (200, 350)], SD, 10, shades=[([(0, 240), (1000, 240), (1000, 430), (0, 430)], SDS)]); [a.ink([(x, 60), (x - 10, 210), (x, 370)], 6, SDS) for x in (260, 420, 580, 740)]; return a


def trilhoz(s):
    """Menino de doze anos na cabine da locomotiva da fazenda."""
    cen(s, "quintal", .55); v = 4 * abs(math.sin(s.u * 12)); X = V_(s, 500, 480); s.A(M(X - 800, V_(s, 420, 420) - v), loco); s.pes(X + V_(s, 250, 260), 800 - v, .4, "menino", RI, "acena", None, -2); s.A(M(X - 800, V_(s, 420, 420) - v), lococ); [s.P(X - 470 - 160 * q, 420 - 260 * q, .8 + q, 60 * q, fumaca, alpha=.9 * (1 - q)) for q in ((s.t * .7 + j / 4) % 1 for j in range(4))]; s.A(M(OX, 1230), trilhos, d=1.05)
def loco():
    a = Art(1500, 900, 4880); a.shape(R4(860, 60, 1360, 800), "#2f5a5c", 9, sp=False); a.shape(R4(800, 30, 1420, 90), C["red"], 8, sp=False); a.shape(R4(930, 160, 1290, 460), "#bcd8e4", 7, sp=False); return a
def lococ():
    """Frente da locomotiva e a metade de baixo da cabine, por cima do menino."""
    a = Art(1500, 900, 4881); a.shape(R4(860, 460, 1360, 800), "#3a7a70", 9, sp=False, shades=[(R4(860, 460, 960, 800), "#2f5a5c")]); txt(a, "12", 1110, 690, 170, SD, 0, 0); a.shape([(160, 360), (870, 350), (870, 680), (160, 690), (110, 520)], "#33434a", 9, sp=False, shades=[(R4(100, 560, 880, 700), "#1c2a30")]); [a.shape(R4(x, 346, x + 26, 692), SD, 5, sp=False) for x in (330, 600)]; a.shape([(240, 360), (220, 130), (200, 90), (380, 90), (360, 130), (340, 360)], "#33434a", 8, sp=False); a.shape(ell(520, 346, 76, 60, 14), SD, 7); a.shape(ell(124, 440, 44, 60, 14), SDL, 7); a.shape([(60, 840), (180, 690), (240, 690), (240, 840)], C["red"], 7, sp=False); [(a.shape(ell(x, 790, r, r, 26), C["red"], 10), a.shape(ell(x, 790, r * .3, r * .3, 12), SD, 6)) for x, r in ((330, 84), (540, 84), (980, 104), (1230, 104))]; a.ink([(330, 800), (760, 790), (1230, 800)], 24, ZN, taper=.1); return a
def trilhos(): a = Art(W0, 1300, 4882); a.fill(R4(-20, 40, W0 + 20, 1300), "#b5683a", sp=False); [a.shape(R4(x, 60, x + 70, 120), CQ, 5, sp=False) for x in range(0, 1800, 130)]; a.shape(R4(-20, 30, W0 + 20, 66), ZN, 6, sp=False); [a.ink([(x, y), (x + 60, y - 8), (x + 120, y)], 9, "#8f4a28", .8) for y in range(240, 1260, 130) for x in range((y * 7) % 200, 1800, 240)]; return a
def lei(): a = Art(1100, 900, 4883); a.shape([(60, 60), (1040, 40), (1050, 840), (50, 860)], W_, 9, sp=False, shades=[(R4(40, 30, 180, 870), "#ead9c0")]); txt(a, "LEI ÁUREA", 560, 300, 170, C["red"], -1, 0); txt(a, "1888", 560, 480, 130, AZ, -1, 0); a.ink([(220, 590), (520, 580), (880, 592)], 9, "#5b6a9a"); a.ink([(380, 740), (470, 660), (500, 740), (590, 680), (640, 750), (800, 700)], 14, AZ); return a
