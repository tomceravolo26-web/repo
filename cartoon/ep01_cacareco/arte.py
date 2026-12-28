"""Elenco e cenário originais do episódio Cacareco (São Paulo, 1959). Só código, sem imagem externa."""
import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from kit import *

# paleta travada: cobalto, salmão, creme, ouro, vermelho (cada uma com sombra e luz)
C = dict(cob="#3a50ad", cobS="#26337e", cobL="#6f86d6", skin="#ef8468", skinS="#c4544f", skinL="#ffb294",
         cream="#f3e4c6", creamS="#a99fc4", gold="#e2a534", goldS="#a5651f", red="#c2352c", redS="#7f1f2c",
         lilac="#dccff0", hair="#1d100e", sky="#a9cdea")


# ---------- MÃOS ----------
def tube(a, pts, ws, color, shade, w=4.5):
    """Membro/dedo com largura variável."""
    P = spline(pts, step=9)
    T = np.gradient(P, axis=0); T /= np.maximum(np.hypot(T[:, 0], T[:, 1]), 1e-6)[:, None]
    N = np.stack([-T[:, 1], T[:, 0]], 1)
    h = np.interp(np.linspace(0, 1, len(P)), np.linspace(0, 1, len(ws)), ws)[:, None] / 2
    L, R = P + N * h, P - N * h
    e = P[-1]; ang = math.atan2(T[-1][1], T[-1][0]); r = h[-1][0]
    cap = np.array([[e[0] + r * math.cos(ang + k) * .95, e[1] + r * math.sin(ang + k) * .95] for k in np.linspace(1.35, -1.35, 7)])
    b, h0, a0 = P[0], h[0][0], math.atan2(T[0][1], T[0][0]) + math.pi
    cap0 = np.array([[b[0] + h0 * math.cos(a0 + k) * .8, b[1] + h0 * math.sin(a0 + k) * .8] for k in np.linspace(1.2, -1.2, 6)])
    B = np.vstack([L[::3], cap, R[::-1][::3], cap0])
    return a.shape(B, color, w, shades=[(np.vstack([P - N * h * -.25, (P + N * h * 1.4)[::-1]])[::3], shade)] if shade else (), wob=.7)


def finger(a, x, y, ang, L, w, col, sh, bend=0, nail=True):
    c, s = math.cos(ang), math.sin(ang); c2, s2 = math.cos(ang + bend), math.sin(ang + bend)
    m = (x + c * L * .5, y + s * L * .5); e = (m[0] + c2 * L * .5, m[1] + s2 * L * .5)
    tube(a, [(x, y), m, e], [w, w * 1.12, w * .92, w * 1.06, w * .8], col, sh, 3.8)
    px, py = -s2, c2
    for k in (-3, 3):  # vincos do nó
        a.ink([(m[0] + px * w * .3 + c * k, m[1] + py * w * .3 + s * k), (m[0] + c * k * 1.8, m[1] + s * k * 1.8), (m[0] - px * w * .3 + c * k, m[1] - py * w * .3 + s * k)], 2.4, FINE, .8)
    if nail:  # termina antes da ponta
        n = (e[0] - c2 * 1, e[1] - s2 * 1)
        a.shape(ell(n[0], n[1], w * .27, w * .24, 8, ang + bend), C["skinS"] if col != C["skinS"] else "#8d3340", 2.2, segs=2)


def hand(a, x, y, ang, k=1, flip=1, shade=False, kind="rest", ring=False):
    """kind: rest (dorso, dedos esticados) | grip (4 dedos dobrados sobre o papel) | thumb (polegar sobre o papel)"""
    a.seed(int(abs(x * 3 + y)) + 7)
    col, sh = (C["skinS"], "#9c3a48") if shade else (C["skin"], C["skinS"])
    c, s = math.cos(ang), math.sin(ang)
    T = lambda u, v: (x + (u * c - v * flip * s) * k, y + (u * s + v * flip * c) * k)
    palm = [T(*p) for p in [(-62, -40), (0, -58), (52, -52), (66, 0), (54, 50), (0, 60), (-60, 42)]]
    if kind == "thumb":
        a.shape(palm, col, 4.5, shades=[([T(*p) for p in [(-70, 15), (70, 25), (60, 90), (-70, 90)]], sh)])
        finger(a, *T(10, -30), ang - .35 * flip, 125 * k, 50 * k, col, sh, .3 * flip)
    else:
        finger(a, *T(-18, -40), ang - 1.0 * flip, 78 * k, 38 * k, col, sh, .5 * flip)
        a.shape(palm, col, 4.5, shades=[([T(*p) for p in [(-70, 15), (70, 25), (60, 90), (-70, 90)]], sh)])
        for i, L in enumerate([88, 98, 92, 74]):
            if kind == "grip": L *= .8
            finger(a, *T(46, -39 + i * 27), ang + (-.16 + i * .1) * flip, L * k, 32 * k, col, sh, (.12 if kind == "rest" else .3) * flip)
        for i in range(4):  # saliência dos nós
            a.ink([T(38, -46 + i * 27), T(47, -39 + i * 27), T(38, -31 + i * 27)], 3, FINE, .8)
        if ring:
            p = T(66, 16)
            a.shape(ell(*p, 10 * k, 18 * k, 10, ang), C["gold"], 3, segs=2)
            a.fill(ell(p[0] - 2, p[1] - 6, 3, 4, 6), "#fff6d8", wob=0)
    a.dots(*T(-20, 0), 30 * k, 30 * k, 7, 2)


# ---------- APURADOR: seu Anacleto (personagem inventado) ----------
HP = (500, 860)
EXPR = dict(
    neutra=dict(lid=.42, brow=(0, 0)), piscando=dict(lid=1, brow=(4, 0)),
    desconfiado=dict(lid=.62, brow=(12, 9), look=(3, 9)),
    choque=dict(shock=1, drop=135, brow=(-44, -10)), choque2=dict(shock=1, drop=112, brow=(-38, -12), look=(15, 0)),
    choque3=dict(shock=1, drop=122, brow=(-40, -8), look=(-15, 2)),
    raiva=dict(lid=.34, brow=(20, 26), pup=7, mouth="raiva", drop=26), convencido=dict(lid=.6, brow=(-14, -9), mouth="riso", drop=20, look=(8, 0)))


def head(name):
    e = dict(lid=.4, brow=(0, 0), look=(0, 0), drop=0, mouth="fechada", pup=11, shock=0); e.update(EXPR[name])
    a, D = Art(1000, 1150), e["drop"]
    def J(P):
        return [(x + (x - 500) * .05 * D / 130 * min(max((y - 640) / 120, 0), 1), y + D * ease((y - 625) / 120)) for x, y in P]
    # orelhas
    for i, (x, f) in enumerate([(238, -1), (764, 1)]):
        a.seed(10 + i); sh = i == 0
        a.shape([(x - 8 * f, 440), (x + 40 * f, 436), (x + 58 * f, 490), (x + 40 * f, 560), (x + 6 * f, 580), (x - 18 * f, 520)], C["skinS"] if sh else C["skin"], 4.5)
        a.ink([(x + 6 * f, 462), (x + 36 * f, 470), (x + 34 * f, 520), (x + 12 * f, 545)], 3, FINE)
        a.ticks([(x + 10 * f, 500), (x + 14 * f, 540)], 5, 16, 90 - 60 * f, 2.6, INK)
    # massa da cabeça: pera torta
    a.seed(20)
    H = J([(488, 182), (610, 196), (700, 268), (742, 385), (752, 480), (806, 590), (812, 700), (742, 800), (622, 842), (505, 852), (380, 846), (262, 806), (190, 704), (196, 590), (252, 480), (258, 372), (296, 262), (380, 200)])
    P = a.fill(H, C["skin"]); cid = a.clip(P)
    a.group(cid)
    a.fill(J([(150, 150), (360, 150), (318, 300), (322, 470), (268, 600), (300, 720), (400, 900), (100, 1100)]), C["skinS"])
    a.fill(J([(330, 772), (500, 800), (690, 770), (800, 700), (860, 900), (500, 1100), (200, 900)]), C["skinS"])
    a.fill([(250, 330), (500, 372), (760, 330), (760, 420), (640, 448), (500, 456), (360, 448), (250, 425)], C["skinS"])  # sombra da viseira
    a.fill(J([(640, 610), (720, 590), (772, 640), (752, 712), (680, 716), (636, 670)]), C["skinL"])
    a.fill([(520, 212), (600, 222), (662, 276), (640, 296), (560, 262)], C["skinL"])
    a.end(); a.outline(P, 5.5, 8)
    # cabelo penteado por cima da careca
    a.seed(30)
    for k in range(9):
        a.ink([(268 + k * 5, 330 - k * 11), (360 + k * 12, 214 - k * 3), (520 + k * 12, 186 + k * 3), (640 + k * 7, 236 + k * 7)], 5 if k % 3 else 8, C["hair"])
    for x, f in ((262, -1), (742, 1)):
        a.shape([(x, 350), (x + 22 * f, 392), (x + 16 * f, 440), (x + 2 * f, 478), (x - 20 * f, 420)], C["hair"], 0)
        a.ticks([(x + 16 * f, 360), (x + 20 * f, 400), (x + 8 * f, 470)], 14, 17, 90 if f < 0 else -90, 4, C["hair"], 1)
    # rugas, papada e sulcos
    a.seed(40)
    for p, w in [([(392, 600), (346, 650), (330, 720), (352, 770)], 4.5), ([(610, 600), (660, 650), (676, 720), (652, 772)], 4.5),
                 ([(392, 618), (368, 652), (358, 700)], 2.6), ([(612, 618), (634, 652), (646, 700)], 2.6),
                 ([(318, 792), (400, 826), (500, 836), (610, 824), (690, 786)], 4.2), ([(232, 640), (222, 690), (242, 742)], 3), ([(778, 640), (784, 690), (764, 742)], 3),
                 ([(420, 776), (500, 792), (586, 774)], 3.4)]:
        a.ink(J(p), w, INK if w > 4 else FINE)
    a.ticks(J([(300, 640), (280, 700), (330, 790)]), 13, 9, 80, 2.4, op=.75, spread=9)
    a.ticks(J([(706, 640), (730, 710), (680, 786)]), 13, 9, 80, 2.4, op=.75, spread=9)
    P2 = J([(500, 806), (300, 740), (700, 740)])
    a.dots(P2[0][0], P2[0][1], 120, 18, 34, 2.4, INK, .55); a.dots(P2[1][0], P2[1][1], 46, 46, 24, 2.3, INK, .5); a.dots(P2[2][0], P2[2][1], 46, 46, 24, 2.3, INK, .5)
    # boca
    a.seed(50); yb = 694
    if e["shock"] or e["mouth"] != "fechada":
        d = D
        if e["shock"]:
            lip = [(436, yb - 8), (500, yb - 14), (566, yb - 8), (598, yb + d * .45), (578, yb + d * .92), (502, yb + d * 1.04), (424, yb + d * .92), (404, yb + d * .45)]
        else:
            ex = 62 if e["mouth"] == "riso" else 8
            lip = [(392 - ex, yb - 14 - (26 if ex > 20 else 0)), (500, yb - 8), (610 + ex, yb - 22 - (34 if ex > 20 else 0)), (592, yb + 32), (502, yb + 50), (410, yb + 36)]
        big = [(500 + (x - 500) * 1.12, yb + 40 + (y - yb - 40) * 1.12) for x, y in lip]
        a.shape(big, "#a83c46", 4)
        Q = a.fill(lip, "#3a0d12"); a.group(a.clip(Q))
        ys = [p[1] for p in lip]; top, bot = min(ys), max(ys)
        a.shape(ell(500, bot + (6 if e["shock"] else 30), 74, 48 if e["shock"] else 34, 12), "#d9525c", 3, shades=[([(496, bot - 60), (504, bot - 60), (503, bot + 40), (497, bot + 40)], "#a83c46")])
        if not e["shock"]: a.fill([(340, top - 20), (680, top - 20), (680, top + 20), (340, top + 20)], "#d9525c", sp=False)
        nT, tw = (7, 27) if e["shock"] else (9, 28)
        for k in range(nT):
            x = 500 + (k - (nT - 1) / 2) * tw; gold = k == nT - 3
            a.shape([(x - tw * .47, top - 6), (x + tw * .47, top - 6), (x + tw * .42, top + 27 + (k % 2) * 4), (x - tw * .42, top + 28)], C["gold"] if gold else C["cream"], 2.6, segs=3, wob=.5)
        for k in range(6):
            x = 500 + (k - 2.5) * 24; a.shape([(x - 11, bot + 4), (x + 11, bot + 4), (x + 9, bot - 17 + (k % 2) * 3), (x - 9, bot - 18)], C["cream"], 2.4, segs=3, wob=.5)
        a.end(); a.outline(Q, 4, 5)
    else:
        a.ink([(424, 716), (470, 706), (510, 714), (578, 700)], 5)
        a.ink([(462, 734), (506, 742), (548, 730)], 3.4, FINE)
    # nariz batata
    a.seed(60)
    a.shape([(478, 500), (520, 498), (548, 545), (588, 580), (590, 628), (548, 648), (502, 640), (452, 650), (412, 626), (416, 580), (454, 548)], "#e2664f", 0,
            shades=[([(400, 480), (470, 500), (462, 570), (476, 660), (400, 680)], C["skinS"]), (ell(540, 580, 17, 12, 9, .5), C["skinL"])])
    a.ink([(462, 536), (452, 552), (418, 580), (411, 626), (452, 650), (502, 641), (548, 648), (590, 628), (588, 580), (550, 550), (540, 532)], 5.4, taper=.3)
    nst = 1.5 if e["mouth"] == "raiva" or e["shock"] else 1
    for x in (456, 546): a.fill(ell(x, 632, 14 * nst, 8 * nst, 9), INK)
    a.ink([(420, 606), (430, 592), (444, 598)], 3.2, FINE); a.ink([(582, 604), (572, 590), (560, 596)], 3.2, FINE)
    a.dots(500, 598, 58, 30, 22, 2.3)
    # olhos
    for i, x in enumerate((412, 590)):
        a.seed(70 + i); f = -1 if i == 0 else 1; y = 505
        if e["shock"]:
            a.shape(ell(x, y - 4, 66, 70, 14), C["lilac"], 5, shades=[(ell(x - 6, y - 78, 90, 34, 10), "#a795cf")])
            a.fill(ell(x + e["look"][0], y + e["look"][1], 8, 8, 8), INK, wob=.3)
            for k in range(3): a.ink([(x + f * 66, y - 18 + k * 16), (x + f * (76 + k), y - 20 + k * 18)], 2.6, "#b93a45")
            a.ticks([(x - 52, y - 50), (x, y - 74), (x + 52, y - 50)], 9, 15, -90, 4, INK, 1)
            a.ink([(x - 58, y + 58), (x, y + 84), (x + 58, y + 56)], 3.6, FINE)
        else:
            R = 38
            Q = a.fill(ell(x, y, R + 6, R - 4, 12), C["lilac"]); a.group(a.clip(Q))
            if e["lid"] < .95:
                a.fill(ell(x + e["look"][0], y + 4 + e["look"][1], e["pup"] + 7, e["pup"] + 7, 10), "#5b3524"); a.fill(ell(x + e["look"][0], y + 4 + e["look"][1], e["pup"], e["pup"], 10), INK)
                a.fill(ell(x + 5 + e["look"][0], y - 1 + e["look"][1], 3.6, 3.6, 7), "#fff", wob=0)
            ly = y - R + 2 * (R - 3) * e["lid"]; tl = e["brow"][1] * .5
            a.fill([(x - 60, y - 60), (x + 60, y - 60), (x + 60, ly - tl * f), (x - 60, ly + tl * f)], C["skinS"], sp=False)
            a.end(); a.outline(Q, 3.4, 3)
            half = (R + 7) * math.sqrt(max(.12, 1 - ((ly - y) / R) ** 2))
            a.ink([(x - half, ly + tl * f), (x, ly - (3 if e["lid"] < .9 else -6)), (x + half, ly - tl * f)], 11)
            a.ticks([(x - half, ly + 2 + tl * f), (x + half, ly + 2 - tl * f)], 6, 10, 80, 3, INK, 1)
            for k in range(3): a.ink([(x - 40 + k * 6, y + 38 + k * 13), (x, y + 50 + k * 16), (x + 42 - k * 6, y + 36 + k * 13)], 3.8 - k * .7, FINE if k else INK)
        # sobrancelha farpada
        by, bt = 432 + e["brow"][0], e["brow"][1] * f
        a.seed(80 + i)
        a.shape([(x - 58, by + 8 + bt), (x - 20, by - 14 + bt * .3), (x + 24, by - 14 - bt * .3), (x + 60, by + 8 - bt), (x + 20, by + 10 - bt * .3), (x - 22, by + 10 + bt * .3)], C["hair"], 0)
        a.ticks([(x - 54, by + bt), (x, by - 8), (x + 56, by - bt)], 15, 20, -70 if f > 0 else -110, 4.5, C["hair"], 1)
    # bigode farpado
    a.seed(90); m = -10 if e["shock"] else (-8 if e["mouth"] == "riso" else 0)
    a.shape([(500, 644 + m), (556, 640 + m), (624, 664 + m), (672, 706 + m * 2), (640, 712 + m), (570, 700 + m), (502, 688 + m), (432, 702 + m), (362, 714 + m), (330, 708 + m * 2), (378, 664 + m), (446, 640 + m)], C["hair"], 0)
    a.ticks([(338, 706 + m), (430, 698 + m), (500, 684 + m), (572, 696 + m), (664, 706 + m)], 40, 21, 90, 5, C["hair"], 1)
    a.ticks([(400, 664 + m), (460, 656 + m)], 7, 22, 150, 2.4, "#6d5f86", .9); a.ticks([(540, 656 + m), (610, 670 + m)], 8, 22, 30, 2.4, "#6d5f86", .9)
    return a


def visor():
    a = Art(1000, 1150, 100)
    a.shape([(250, 392), (330, 366), (500, 356), (680, 364), (752, 390), (742, 440), (640, 470), (500, 480), (356, 470), (258, 440)], C["gold"], 5.5, segs=7,
            shades=[([(240, 340), (380, 340), (350, 490), (240, 490)], C["goldS"]), ([(560, 382), (640, 384), (610, 462), (530, 466)], "#ffd980")])
    a.shape([(250, 340), (380, 322), (500, 316), (640, 322), (752, 340), (754, 392), (640, 372), (500, 366), (370, 372), (250, 394)], C["redS"], 5, segs=6)
    a.ticks([(264, 384), (380, 364), (500, 358), (640, 364), (742, 382)], 40, 9, -8, 2.6, C["gold"], .9)
    a.ticks([(264, 352), (380, 334), (500, 328), (640, 334), (742, 352)], 40, 9, 8, 2.6, C["gold"], .9)
    return a


BP = (650, 180)  # pescoço no espaço do corpo


def body():
    a = Art(1300, 1150, 200)
    V = [(420, 210), (560, 150), (650, 140), (745, 150), (880, 210), (1010, 330), (1090, 620), (1110, 1140), (190, 1140), (210, 620), (290, 330)]
    a.shape(V, C["cream"], 5.5, segs=7, shades=[([(100, 100), (470, 100), (420, 500), (520, 1150), (100, 1150)], C["creamS"])])
    # colete vermelho com brocado
    def brocade():
        a.seed(210)
        for yy in range(300, 1130, 105):
            for k, xx in enumerate(range(330, 1010, 115)):
                x, y = xx + (55 if (yy // 105) % 2 else 0), yy
                a.fill([(x, y - 24), (x + 13, y), (x, y + 24), (x - 13, y)], C["gold"], .95, sp=False); a.fill(ell(x, y, 5, 7, 7), C["redS"])
                for f in (-1, 1):  # volutas de brocado
                    for v in (-1, 1): a.ink([(x + 4 * f, y + 26 * v), (x + 26 * f, y + 34 * v), (x + 42 * f, y + 18 * v), (x + 32 * f, y + 6 * v), (x + 24 * f, y + 16 * v)], 5, C["gold"], .9)
                a.fill(ell(x, y + 50, 4, 4, 6), C["gold"], .9)
    vest = [(455, 205), (520, 330), (640, 640), (662, 640), (770, 330), (840, 205), (915, 330), (965, 640), (985, 1140), (320, 1140), (340, 640), (385, 330)]
    a.shape(vest, C["red"], 5.5, segs=8, shades=[(brocade,), ([(300, 150), (540, 150), (500, 560), (600, 1150), (280, 1150)], C["redS"], .72)])
    for y in (700, 830, 960): a.shape(ell(655, y, 17, 17, 9), C["gold"], 3.5, segs=3, shades=[(ell(650, y - 5, 5, 4, 7), "#fff0c0")])
    a.ink([(652, 640), (654, 880), (652, 1140)], 4.5)
    a.ink([(385, 760), (470, 772), (560, 764)], 5); a.ink([(470, 770), (520, 850), (590, 860), (652, 836)], 5, C["gold"])
    # colarinho e gravata
    a.seed(220)
    for f in (-1, 1):
        a.shape([(650, 215), (650 + 120 * f, 150), (650 + 150 * f, 210), (650 + 78 * f, 300)], C["cream"] if f > 0 else C["creamS"], 4.5, sp=False)
        a.shape([(650, 252), (650 + 60 * f, 212), (650 + 128 * f, 206), (650 + 132 * f, 262), (650 + 122 * f, 306), (650 + 56 * f, 288)], C["gold"] if f > 0 else C["goldS"], 4.8)
        for k in range(3): a.fill(ell(650 + (56 + 26 * k) * f, 252 + (k % 2) * 16 - 6, 6, 6, 7), C["red"])
        a.ink([(650 + 14 * f, 250), (650 + 50 * f, 246)], 3.4)
    a.shape(ell(650, 252, 23, 27, 10), C["gold"], 4.5)
    return a


def arm(side, pose):
    """side -1 = esquerda da tela (sombra), 1 = direita (luz). Mesmo espaço do corpo; pivô no ombro."""
    a = Art(1300, 1150, 300 + side); f = side; X = lambda x: 650 + x * f
    col, sh = (C["cream"], C["creamS"]) if f > 0 else (C["creamS"], "#7f78a8")
    if pose == "mesa":
        pts, hnd = [(X(330), 330), (X(470), 520), (X(400), 640), (X(215), 640)], (X(130), 640, 0 if f < 0 else math.pi, "rest")
    elif pose == "ergue":
        pts, hnd = [(X(330), 330), (X(500), 590), (X(520), 540), (X(425), 330)], (X(395), 245, -math.pi / 2 - .3 * f, "grip")
    elif pose == "larga":
        pts, hnd = [(X(330), 330), (X(530), 560), (X(560), 510), (X(560), 330)], (X(565), 240, -math.pi / 2 + .12 * f, "rest")
    else:  # segura (papel na frente do peito)
        pts, hnd = [(X(330), 330), (X(480), 600), (X(440), 610), (X(285), 415)], None
    if pose == "mesa":
        tube(a, pts, [190, 172, 158, 120, 108], col, sh, 5.5)
    else:  # braço e antebraço separados, para o cotovelo dobrar sem amassar
        tube(a, pts[:2], [190, 176, 160], col, sh, 5.5)
        tube(a, pts[2:], [158, 138, 110], col, sh, 5.5)
    e = np.array(pts[1]);
    for k in range(4): a.ink([(e[0] - 50 * f + k * 9 * f, e[1] - 30 + k * 26), (e[0] - 8 * f, e[1] - 18 + k * 24), (e[0] + 40 * f, e[1] - 34 + k * 20)], 3.4, FINE)
    p0, p1 = np.array(pts[0]), np.array(pts[1]); m = p0 * .5 + p1 * .5; d = (p1 - p0) / np.hypot(*(p1 - p0)); n = np.array([-d[1], d[0]])
    a.shape([m + n * 94 - d * 17, m + d * -10, m - n * 94 - d * 17, m - n * 94 + d * 17, m + d * 24, m + n * 94 + d * 17], C["red"] if f > 0 else C["redS"], 4.5)
    if hnd:
        w = np.array(pts[-1]); d = np.array([math.cos(hnd[2]), math.sin(hnd[2])]); n = np.array([-d[1], d[0]])
        hand(a, hnd[0], hnd[1], hnd[2], 1.0, -f if pose != "mesa" else f, f < 0, hnd[3], ring=f > 0)
        c0 = w - d * 6
        a.shape([c0 + n * 60, c0 + d * 34 + n * 56, c0 + d * 34 - n * 56, c0 - n * 60], col, 4.5, sp=False)
        a.shape(ell(*(c0 + d * 14 + n * 24), 7, 7, 7), C["gold"], 2.6, segs=2)
    return a


def grip_hands(kind):
    """Duas mãos segurando o papel (1000x1000, papel entre x=190 e x=810)."""
    a = Art(1000, 1100, 400)
    hand(a, 165, 560, -.12, 1.25, 1, True, kind); hand(a, 835, 545, math.pi + .12, 1.25, -1, False, kind, ring=True)
    return a


def paper_back(folded=False):
    a = Art(1000, 1100, 410)
    P = [(215, 330 if not folded else 520), (790, 318 if not folded else 510), (802, 800), (204, 812)]
    a.shape(P, C["cream"], 5, sp=False, segs=6, shades=[([(200, 300), (330, 300), (300, 560), (380, 830), (190, 830)], C["creamS"])])
    a.ink([(212, 566), (500, 572), (796, 560)], 3.4, FINE); a.ticks([(230, 800), (780, 790)], 26, 8, 90, 2, op=.5)
    return a


# ---------- RINOCERONTE CACARECO ----------
def rhino(a, wink=False, seed=500):
    """Busto virado para a direita, desenhado em torno de (0..620, 0..560)."""
    a.seed(seed); G, S, L = "#8d86b8", "#5b538f", "#b9b3da"
    a.shape([(-40, 600), (-30, 330), (60, 170), (190, 110), (300, 160), (360, 330), (380, 470), (430, 600)], G, 6, segs=6,
            shades=[([(-60, 640), (-60, 420), (120, 400), (330, 360), (440, 640)], S)])
    for p in [[(60, 200), (110, 330), (96, 470), (130, 590)], [(150, 150), (205, 290), (190, 440), (230, 580)], [(-20, 380), (30, 420), (30, 520)]]: a.ink(p, 5)
    for p in [[(72, 230), (120, 350), (110, 460)], [(164, 180), (214, 300), (206, 430)]]: a.ticks(p, 16, 14, 20, 2.8, INK, .7)
    for x, y, r in [(170, 70, -.35), (270, 52, .15)]:  # orelhas
        c, s = math.cos(r), math.sin(r); T = lambda u, v: (x + u * c - v * s, y + u * s + v * c)
        a.shape([T(-26, 62), T(-36, 0), T(-10, -56), T(26, -14), T(24, 60)], G, 5, shades=[([T(-14, 60), T(-18, 4), T(-6, -34), T(10, 0), T(8, 60)], "#c4544f")])
        a.ticks([T(-30, -6), T(-10, -54), T(20, -20)], 9, 17, -90, 3.4, INK, 1)
    a.seed(seed + 1)  # cabeça comprida
    a.shape([(150, 140), (250, 92), (350, 128), (430, 200), (505, 232), (580, 236), (622, 290), (616, 372), (560, 420), (470, 420), (400, 440), (320, 448), (230, 420), (160, 330), (130, 220)], G, 6, segs=8,
            shades=[([(120, 330), (260, 360), (400, 372), (520, 366), (640, 330), (640, 480), (200, 480)], S), ([(260, 110), (340, 134), (420, 206), (390, 216), (310, 170)], L), ([(540, 246), (590, 256), (606, 300), (570, 290)], L)])
    for pts, sh in [([(500, 240), (512, 150), (560, 50), (618, -40), (622, 60), (606, 160), (590, 244)], [(490, 260), (520, 140), (610, -40), (560, 110), (545, 260)]), ([(392, 184), (398, 120), (436, 70), (462, 130), (468, 216)], [(385, 200), (400, 110), (436, 66), (426, 140), (428, 220)])]:
        a.shape(pts, C["cream"], 5.5, segs=5, shades=[(sh, C["creamS"])])
        b, t = np.array(pts[0], float), np.array(pts[3 if len(pts) > 5 else 2], float); w = np.array(pts[-1], float) - b
        for k in range(1, 5): q = b + (t - b) * k * .13 + 6; a.ink([q, q + w * .5 * (1 - k * .12) + [0, 7], q + w * (1 - k * .16)], 2.8, FINE)
    # olho, rugas, narina, boca convencida
    if wink:
        a.ink([(296, 236), (326, 250), (360, 232)], 10); a.ticks([(300, 240), (358, 238)], 6, 13, 80, 3.4, INK, 1)
    else:
        a.shape(ell(328, 234, 32, 26, 12), C["lilac"], 4.5, shades=[(ell(338, 238, 13, 14, 9), INK), (ell(326, 204, 60, 24, 9), S)]); a.fill(ell(343, 233, 4, 4, 6), "#fff", wob=0)
        a.ink([(290, 232), (326, 220), (364, 230)], 9); a.ticks([(296, 228), (326, 216), (360, 226)], 7, 14, -80, 3.6, INK, 1)
    for k in range(3): a.ink([(288 - k * 5, 262 + k * 12), (328, 276 + k * 14), (372 + k * 4, 256 + k * 12)], 4 - k * .7, INK if k == 0 else FINE)
    a.ink([(276, 200), (310, 176), (356, 190)], 5)
    a.fill(ell(580, 296, 17, 11, 9, .5), INK); a.ink([(556, 282), (580, 272), (602, 288)], 3.6)
    a.ink([(616, 356), (540, 366), (470, 352), (410, 318), (398, 292)], 7); a.ink([(388, 304), (398, 288), (414, 286)], 4.5)
    for k in range(4): a.ink([(500 + k * 24, 392 - k * 3), (504 + k * 24, 404 - k * 3), (500 + k * 24, 414 - k * 4)], 3, FINE)
    a.dots(230, 300, 60, 70, 40, 3, INK, .5); a.dots(480, 310, 70, 30, 26, 2.6, INK, .5)
    for k in range(3): a.ink([(180 + k * 16, 380 - k * 14), (220 + k * 20, 330 - k * 10), (232 + k * 20, 260)], 3.2, FINE)


def ballot(wink=False):
    a = Art(1000, 1100, 420)
    a.shape([(205, 60), (796, 48), (806, 985), (196, 996)], C["cream"], 5.5, sp=False, segs=6, shades=[([(190, 30), (270, 30), (240, 500), (300, 1010), (180, 1010)], C["creamS"], .75)])
    a.ink([(200, 520), (500, 526), (802, 516)], 3, FINE, .5)
    for q in ([(232, 92), (768, 82)], [(768, 82), (776, 952)], [(776, 952), (228, 962)], [(228, 962), (232, 92)]): a.ink(q, 6, C["cobS"], sp=True)
    P = a.fill(ell(500, 480, 236, 252, 18), C["gold"]); a.group(a.clip(P))
    a.fill([(200, 200), (420, 200), (300, 760), (200, 760)], C["goldS"]); a.raw('<g transform="translate(312,372) scale(.62)">'); rhino(a, wink); a.raw("</g>"); a.end()
    a.outline(P, 7, 7); a.outline(ell(500, 480, 250, 266, 90), 3.5, 6, FINE)
    f = 'font-family="Fredoka" font-weight="700" text-anchor="middle"'
    a.raw(f'<text x="500" y="162" {f} font-size="52" letter-spacing="3" fill="{C["cobS"]}">PARA VEREADOR</text><text x="502" y="876" {f} font-size="76" letter-spacing="2" fill="{C["red"]}">CACARECO</text>')
    a.ink([(340, 900), (500, 908), (662, 897)], 6, C["red"])
    return a


# ---------- CENÁRIO: sala de apuração ----------
W0, H0, OX, OY = 1800, 2600, -360, -340  # mundo coberto e origem


def bg_far():
    """Céu de dia e prédios vistos pela janela."""
    a = Art(W0, H0, 600); a.fill([(0, 0), (W0, 0), (W0, H0), (0, H0)], C["sky"], sp=False)
    for i, (x, w, y) in enumerate([(780, 150, 760), (930, 120, 590), (1050, 170, 820), (1215, 130, 500), (1340, 180, 700), (1520, 140, 860)]):
        a.seed(610 + i); a.shape([(x, y), (x + w, y - 6), (x + w, 1500), (x, 1500)], C["skinL"], 4.5, sp=False, shades=[([(x, y), (x + w * .42, y), (x + w * .42, 1500), (x, 1500)], C["cobL"])])
        for yy in range(y + 40, 1300, 58):
            for xx in range(int(x + 18), int(x + w - 26), 34): a.fill([(xx, yy), (xx + 15, yy), (xx + 15, yy + 26), (xx, yy + 26)], C["cobS"], .75, sp=False, wob=.8)
    return a


def bg_wall():
    a = Art(W0, H0, 620); wx0, wy0, wx1, wy1 = 960, 470, 1500, 1190
    hole = f"M0,0H{W0}V{H0}H0ZM{wx0},{wy0}V{wy1}H{wx1}V{wy0}Z"
    a.raw(f'<path fill-rule="evenodd" d="{hole}" fill="{C["cob"]}"/><clipPath id="wall"><path clip-rule="evenodd" d="{hole}"/></clipPath>'); a.group("wall")
    a.fill([(0, 0), (1150, 0), (520, H0), (0, H0)], C["cobS"], sp=False)
    # feixe único de sol: mancha quente em borda dura
    a.fill([(880, 640), (960, 560), (960, 1190), (520, 1760), (240, 1760)], C["skin"], .92, sp=False)
    a.fill([(905, 760), (960, 700), (960, 1040), (560, 1580), (430, 1580)], C["skinL"], .95, sp=False)
    a.seed(630)  # lambril de tábuas
    for x in range(0, W0, 118):
        a.ink([(x, 1330), (x + 3, 1700), (x, 2600)], 5); a.grain(x + 10, 1360, x + 100, 2100, 7, True, op=.4)
    a.ink([(0, 1320), (900, 1326), (1800, 1318)], 8); a.ink([(0, 1346), (900, 1350), (1800, 1344)], 4, FINE)
    for cx, cy in [(300, 420), (800, 330), (1640, 420), (160, 1050)]:  # rachaduras ramificadas
        p = [(cx, cy)]
        for _ in range(5): p.append((p[-1][0] + a.r.uniform(-32, 36), p[-1][1] + a.r.uniform(22, 48)))
        a.ink(p, 4, sp=False); q = p[2]; a.ink([q, (q[0] + 34, q[1] + 18), (q[0] + 50, q[1] + 52)], 3, FINE, sp=False)
    a.dots(400, 700, 380, 480, 120, 3, INK, .3); a.dots(1660, 800, 120, 500, 40, 3, INK, .3)
    a.end()
    # janela
    a.seed(640); fr = C["goldS"]
    for r in [(wx0 - 34, wy0 - 34, wx1 + 34, wy0 + 6), (wx0 - 34, wy0, wx0 + 6, wy1), (wx1 - 6, wy0, wx1 + 34, wy1), (wx0, 815, wx1, 841), ((wx0 + wx1) / 2 - 13, wy0, (wx0 + wx1) / 2 + 13, wy1), (wx0 - 60, wy1 - 6, wx1 + 60, wy1 + 44)]:
        a.shape([(r[0], r[1]), (r[2], r[1]), (r[2], r[3]), (r[0], r[3])], fr, 5, sp=False, shades=[([(r[0], r[1]), (r[2], r[1]), (r[2], r[1] + 10), (r[0], r[1] + 10)], C["gold"])])
    # quadro de contagem
    a.seed(650); a.shape([(110, 500), (640, 490), (646, 1010), (104, 1018)], C["goldS"], 6, sp=False); a.shape([(138, 528), (612, 518), (618, 982), (132, 990)], "#1f2a5c", 4, sp=False)
    for r in range(5):
        for g in range(5 - (r * 2) % 4):
            x, y = 180 + g * 82, 590 + r * 80
            for k in range(4): a.ink([(x + k * 12, y - 24), (x + k * 12 + 2, y + 22)], 5, C["cream"], .9)
            a.ink([(x - 8, y + 16), (x + 46, y - 18)], 5, C["cream"], .9)
    return a


def lamp():
    a = Art(500, 900, 660); a.ink([(250, 0), (252, 300), (250, 610)], 7)
    a.shape([(205, 640), (225, 600), (275, 600), (295, 640), (420, 740), (80, 740)], C["red"], 5.5, sp=False, shades=[([(60, 600), (215, 600), (190, 760), (60, 760)], C["redS"])])
    a.shape(ell(250, 752, 46, 34, 12), "#ffe9a8", 4.5); a.fill(ell(262, 744, 10, 7, 7), "#fff", wob=0); return a


def fan():
    """Pá de ventilador: gira na tela."""
    a = Art(600, 600, 670)
    for k in range(4):
        r = k * math.pi / 2; c, s = math.cos(r), math.sin(r); T = lambda u, v: (300 + u * c - v * s, 300 + u * s + v * c)
        a.shape([T(30, -16), T(150, -46), T(262, -34), T(270, 26), T(150, 34), T(30, 14)], C["gold"], 5, shades=[([T(20, 0), T(280, -4), T(280, 60), T(20, 60)], C["goldS"])])
    a.shape(ell(300, 300, 42, 42, 12), C["redS"], 5); a.fill(ell(290, 288, 9, 8, 7), C["skinL"]); return a


def bird():
    a = Art(200, 120, 680); a.ink([(10, 40), (50, 20), (100, 62), (150, 18), (190, 42)], 13); return a


def table():
    a = Art(W0, 1500, 700)
    a.shape([(-40, 130), (1840, 122), (1860, 250), (-60, 262)], C["gold"], 6, sp=False, segs=8, shades=[([(-60, 120), (700, 120), (500, 270), (-60, 270)], C["goldS"])])
    a.grain(20, 145, 1700, 240, 60, op=.55)
    a.shape([(-40, 256), (1840, 246), (1840, 1490), (-40, 1490)], C["goldS"], 6, sp=False, segs=8, shades=[([(-60, 250), (1840, 250), (1840, 330), (-60, 380)], "#6b3626"), ([(-60, 250), (620, 250), (300, 1500), (-60, 1500)], "#6b3626")])
    for x in range(60, 1800, 210): a.ink([(x, 262), (x + 3, 800), (x, 1490)], 5.5); a.grain(x + 15, 300, x + 150, 1300, 12, True, op=.5)
    return a


def urn(open_=True):
    a = Art(500, 520, 720)
    if open_: a.shape([(60, 130), (90, 8), (430, 0), (440, 128)], C["goldS"], 5.5, sp=False); a.grain(110, 25, 330, 110, 9)
    a.shape([(48, 130), (452, 122), (440, 500), (64, 504)], C["cream"], 6, sp=False, segs=6, shades=[([(40, 110), (190, 110), (150, 510), (40, 510)], C["creamS"])])
    for y in (178, 452): a.shape([(50, y), (450, y - 6), (448, y + 28), (54, y + 34)], C["red"], 4.5, sp=False)
    a.raw(f'<text x="252" y="352" font-family="Fredoka" font-weight="700" font-size="106" text-anchor="middle" fill="{C["cobS"]}">URNA</text>')
    a.ticks([(70, 230), (100, 430)], 14, 11, 80, op=.7, spread=6); a.ticks([(420, 230), (415, 430)], 14, 11, 80, op=.7, spread=6)
    a.shape([(222, 186), (222, 158), (252, 140), (282, 158), (282, 186)], C["cobL"], 4.5); a.shape([(208, 178), (296, 176), (294, 236), (210, 238)], C["gold"], 4.5, sp=False); a.fill(ell(252, 204, 7, 9, 7), INK); a.fill(ell(224, 190, 5, 4, 6), "#fff", wob=0)
    return a


def pile(seed, n=16):
    """Pilha de cédulas."""
    a = Art(340, 700, seed)
    for k in range(n):
        x, y = a.r.uniform(-14, 14), 650 - k * 24; r = a.r.uniform(-7, 7)
        a.shape([(46 + x, y - r), (292 + x, y + r), (300 + x, y + 24 + r), (40 + x, y + 26 - r)], C["cream"] if k % 5 else C["skinL"], 3.8, sp=False, segs=4, shades=[([(20, y - 20), (130, y - 20), (110, y + 50), (20, y + 50)], C["creamS"])])
    y = 650 - n * 24; a.shape([(60, y + 22), (110, y - 14), (320, y - 8), (296, y + 28)], C["cream"], 4.5, sp=False)
    for k in range(3): a.ink([(120 - k * 8, y - 2 + k * 9), (270 - k * 6, y + 1 + k * 9)], 3, C["cobS"])
    return a


def sheet_paper():
    a = Art(200, 160, 740); a.shape([(20, 30), (170, 18), (182, 128), (30, 140)], C["cream"], 4.5, sp=False, shades=[([(0, 0), (70, 0), (60, 160), (0, 160)], C["creamS"])])
    for k in range(3): a.ink([(50, 56 + k * 22), (150, 50 + k * 22)], 3.4, C["cobS"])
    return a


def cup():
    a = Art(260, 220, 750); a.shape(ell(120, 190, 108, 20, 14), C["cream"], 4.5); a.shape([(196, 80), (244, 84), (240, 140), (186, 146), (188, 128), (222, 122), (222, 102), (194, 100)], C["cream"], 4.5)
    a.shape([(48, 62), (200, 60), (186, 160), (150, 186), (92, 186), (62, 160)], C["cream"], 5, shades=[([(30, 50), (100, 50), (96, 190), (30, 190)], C["creamS"])]); a.shape(ell(124, 62, 76, 16, 14), "#4a2418", 4.5); a.ink([(60, 110), (120, 118), (192, 108)], 7, C["red"]); return a


def drop():
    a = Art(80, 110, 760); a.shape([(40, 8), (62, 56), (58, 88), (40, 100), (22, 88), (18, 56)], C["sky"], 4, segs=3); a.fill(ell(48, 72, 6, 9, 7), "#fff"); return a


def heap(seed=780):
    """Mar de cédulas em primeiro plano."""
    a = Art(2000, 1900, seed)
    a.fill([(0, 420), (400, 330), (900, 380), (1400, 300), (2000, 400), (2000, 1900), (0, 1900)], C["cobS"])
    for row in range(14):
        for k in range(15):
            x, y = k * 145 + a.r.uniform(-50, 50) - 40, 330 + row * 112 + a.r.uniform(-45, 45) + 55 * math.sin(k * .9 + row); an = a.r.uniform(-.9, .9); c, q = math.cos(an), math.sin(an)
            T = lambda u, v: (x + u * c - v * q, y + u * q + v * c)
            a.shape([T(-100, -66), T(100, -70), T(104, 68), T(-98, 72)], C["cream"] if (k * 3 + row) % 7 else C["skinL"], 4.5, sp=False, shades=[([T(-110, -90), T(-30, -90), T(-60, 90), T(-110, 90)], C["creamS"])])
            for m in range(3): a.ink([T(-20, -32 + m * 30), T(76, -34 + m * 30)], 4, C["cobS"] if (k + row) % 4 else C["red"])
    return a
