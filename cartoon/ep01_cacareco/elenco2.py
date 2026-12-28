"""Elenco do filme: todos inventados. O jornalista é um tipo genérico, não um retrato."""
from arte import *

G, GS, GL = "#8d86b8", "#5b538f", "#b9b3da"  # couro da Cacareco
EX = dict(neutra=dict(lid=.38), pisca=dict(lid=1), raiva=dict(lid=.3, brow=(16, 24), pup=7, mouth="dentes"), grito=dict(lid=.2, brow=(10, 26), pup=7, mouth="grito", drop=100),
          riso=dict(lid=.45, brow=(-14, -6), mouth="riso", drop=24), convencido=dict(lid=.6, brow=(-12, -9), mouth="torto", look=(8, 0)), choque=dict(shock=1, brow=(-40, -10), mouth="grito", drop=120))


def olhos(a, e, xs, y, R=38, lash=0):
    k = R / 38
    for i, x in enumerate(xs):
        a.seed(70 + i); f = -1 if i == 0 else 1
        if e["shock"]:
            a.shape(ell(x, y - 4, 60 * k, 66 * k, 14), C["lilac"], 5, shades=[(ell(x - 6, y - 74 * k, 90 * k, 34 * k, 10), "#a795cf")]); a.fill(ell(x + e["look"][0], y, 8, 8, 8), INK, wob=.3)
        else:
            Q = a.fill(ell(x, y, (R + 6), (R - 4), 12), C["lilac"]); a.group(a.clip(Q)); lx, ly0 = x + e["look"][0] * k, y + 4 + e["look"][1] * k
            if e["lid"] < .95:
                a.fill(ell(lx, ly0, (e["pup"] + 7) * k, (e["pup"] + 7) * k, 10), "#5b3524"); a.fill(ell(lx, ly0, e["pup"] * k, e["pup"] * k, 10), INK); a.fill(ell(lx + 5 * k, ly0 - 5 * k, 3.6 * k, 3.6 * k, 7), "#fff", wob=0)
            ly = y - R + 2 * (R - 3) * e["lid"]; tl = e["brow"][1] * .5 * k
            a.fill([(x - 60 * k, y - 60 * k), (x + 60 * k, y - 60 * k), (x + 60 * k, ly - tl * f), (x - 60 * k, ly + tl * f)], C["skinS"], sp=False); a.end(); a.outline(Q, 3.4, 3)
            h = (R + 7) * math.sqrt(max(.12, 1 - ((ly - y) / R) ** 2)); a.ink([(x - h, ly + tl * f), (x, ly - 3), (x + h, ly - tl * f)], 11 * k)
            a.ticks([(x - h, ly - 2 + tl * f), (x + h, ly - 2 - tl * f)], 6 + lash, 10 + lash * 2, -80 if lash else 80, 3.4, INK, 1)
            for m in range(2): a.ink([(x - 38 * k, y + (38 + m * 13) * k), (x, y + (50 + m * 15) * k), (x + 40 * k, y + (36 + m * 13) * k)], 3.6 - m, FINE if m else INK)


def sobr(a, e, xs, y, w=58, h=14, color=None):
    for i, x in enumerate(xs):
        f = -1 if i == 0 else 1; by, bt = y + e["brow"][0], e["brow"][1] * f; a.seed(80 + i); k = w / 58; c = color or C["hair"]
        a.shape([(x - w, by + 8 + bt), (x - 20 * k, by - h + bt * .3), (x + 24 * k, by - h - bt * .3), (x + w, by + 8 - bt), (x + 20 * k, by + 8 - bt * .3), (x - 22 * k, by + 8 + bt * .3)], c, 0)
        a.ticks([(x - w, by + bt), (x, by - h * .5), (x + w, by - bt)], 12, h * 1.3, -80, 4, c, 1)


def boca(a, e, x, y, w):
    """fechada | torto | dentes (cerrados) | riso | grito"""
    a.seed(50); m, d = e["mouth"], e["drop"]
    if m in ("fechada", "torto"):
        s = 18 if m == "torto" else 0
        a.ink([(x - w * .8, y + 4), (x - w * .2, y - 2 + s * .4), (x + w * .4, y - s * .2), (x + w * .95, y - s - 4)], 5.5); a.ink([(x - w * .3, y + 24), (x, y + 30), (x + w * .3, y + 22)], 3.4, FINE)
        if s: a.ink([(x + w * .85, y - s - 18), (x + w * 1.05, y - s - 4), (x + w * .98, y - s + 12)], 4)
        return
    if m == "grito": lip = [(x - w * .7, y - 6), (x, y - 14), (x + w * .7, y - 6), (x + w, y + d * .45), (x + w * .75, y + d * .92), (x, y + d * 1.05), (x - w * .75, y + d * .92), (x - w, y + d * .45)]
    elif m == "riso": lip = [(x - w * 1.25, y - 26), (x - w * .5, y - 8), (x + w * .5, y - 8), (x + w * 1.25, y - 26), (x + w * .95, y + 30), (x, y + 62), (x - w * .95, y + 30)]
    else: lip = [(x - w, y - 4), (x - w * .4, y - 16), (x + w * .4, y - 16), (x + w, y - 4), (x + w * 1.05, y + 30), (x + w * .4, y + 36), (x - w * .4, y + 36), (x - w * 1.05, y + 30)]
    ys = [p[1] for p in lip]; t, b = min(ys), max(ys); cy = (t + b) / 2
    a.shape([(x + (u - x) * 1.1, cy + (v - cy) * 1.16) for u, v in lip], "#a83c46", 4); Q = a.fill(lip, "#3a0d12"); a.group(a.clip(Q))
    if m == "grito": a.shape(ell(x, b + 6, w * .75, 44, 12), "#d9525c", 3)
    n = max(5, int(w / 14)); tw = w * 2.3 / n
    for k in range(n):
        u = x + (k - (n - 1) / 2) * tw
        if m == "dentes":
            for v0, v1 in ((t - 6, cy + 1), (cy + 3, b + 6)): a.shape([(u - tw * .47, v0), (u + tw * .47, v0), (u + tw * .45, v1), (u - tw * .45, v1)], C["cream"], 2.6, sp=False)
        else:
            a.shape([(u - tw * .47, t - 6), (u + tw * .47, t - 6), (u + tw * .43, t + (46 if m == "riso" else 26)), (u - tw * .43, t + (47 if m == "riso" else 27))], C["cream"], 2.6, sp=False)
            if m == "grito": a.shape([(u - tw * .4, b + 4), (u + tw * .4, b + 4), (u + tw * .36, b - 16), (u - tw * .36, b - 17)], C["cream"], 2.4, sp=False)
    a.end(); a.outline(Q, 4, 5)


def massa(a, H, luz=None, sombra=None, w=5.5):
    P = a.fill(H, C["skin"]); a.group(a.clip(P)); xs = [p[0] for p in H]; ys = [p[1] for p in H]; x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys); W = x1 - x0
    a.fill([(x0 - 50, y0 - 50), (x0 + W * .28, y0 - 50), (x0 + W * .2, y0 + (y1 - y0) * .5), (x0 + W * .34, y1 + 60), (x0 - 50, y1 + 60)], C["skinS"])
    a.fill([(x0, y1 - 70), ((x0 + x1) / 2, y1 - 34), (x1, y1 - 80), (x1 + 40, y1 + 80), (x0, y1 + 80)], C["skinS"])
    if sombra: a.fill(sombra, C["skinS"])
    if luz: a.fill(luz, C["skinL"])
    a.end(); a.outline(P, w, 8); return P


def orelha(a, x, y, f, k=1, sh=False):
    a.shape([(x - 8 * f, y - 60 * k), (x + 40 * f * k, y - 66 * k), (x + 60 * f * k, y - 10 * k), (x + 40 * f * k, y + 58 * k), (x, y + 74 * k), (x - 18 * f, y + 10)], C["skinS"] if sh else C["skin"], 4.5)
    a.ink([(x + 6 * f * k, y - 40 * k), (x + 36 * f * k, y - 34 * k), (x + 34 * f * k, y + 18 * k), (x + 10 * f * k, y + 40 * k)], 3, FINE)


def cab(who, expr):
    """Cabeças: canvas 1000x1150, pescoço em (500,860)."""
    e = dict(lid=.4, brow=(0, 0), look=(0, 0), drop=0, mouth="fechada", pup=11, shock=0); e.update(EX[expr]); a = Art(1000, 1200, 40); D = e["drop"]
    J = lambda P, h=640: [(x, y + D * ease((y - h + 15) / 120)) for x, y in P]
    if who == "candidato":  # comprido, queixão, cabelo engomado
        orelha(a, 372, 470, -1, 1, True); orelha(a, 628, 470, 1, 1); a.seed(2)
        massa(a, J([(500, 150), (600, 170), (642, 280), (640, 430), (632, 560), (650, 690), (640, 800), (580, 884), (500, 900), (420, 884), (362, 800), (352, 690), (368, 560), (358, 430), (360, 280), (400, 170)]), J([(570, 560), (622, 580), (618, 680), (580, 690)]))
        a.shape([(352, 400), (340, 250), (400, 130), (520, 92), (640, 130), (668, 260), (650, 400), (630, 300), (560, 236), (440, 250), (384, 300)], C["hair"], 0)
        for k in range(6): a.ink([(400 + k * 26, 236 - k * 5), (470 + k * 22, 150 - k * 3), (590 + k * 10, 140 + k * 8)], 4, "#6d5f86", .8)
        for s in (-1, 1): a.ink(J([(500 + 44 * s, 590), (500 + 92 * s, 660), (500 + 88 * s, 760)]), 4.5); a.ink(J([(500 + 118 * s, 600), (500 + 120 * s, 700)]), 3, FINE)
        a.ink(J([(470, 838), (500, 822), (530, 838)]), 5); a.ink(J([(500, 830), (502, 870)]), 4)
        olhos(a, e, (446, 556), 420, 32); sobr(a, e, (442, 560), 356, 46, 9); boca(a, e, 502, 690, 74); a.seed(3)
        a.shape([(484, 420), (516, 420), (530, 520), (548, 600), (520, 634), (480, 632), (456, 602), (472, 520)], "#e2664f", 4.5, shades=[([(440, 400), (488, 420), (480, 660), (430, 660)], C["skinS"])])
        for s in (-1, 1): a.ink([(500 + 4 * s, 650), (500 + 44 * s, 646), (500 + 96 * s, 626)], 11, C["hair"])
    elif who == "dona":  # baixinha, cabeça larga, lenço e bobes
        a.seed(4); massa(a, J([(500, 340), (660, 356), (760, 460), (790, 600), (752, 740), (640, 836), (500, 858), (360, 836), (248, 740), (212, 600), (240, 460), (340, 356)]), J([(640, 610), (730, 600), (726, 690), (650, 700)]))
        for s in (-1, 1): a.fill(J(ell(500 + 180 * s, 672, 52, 40, 12)), "#e2664f", .8); a.ink(J([(500 + 86 * s, 640), (500 + 122 * s, 700), (500 + 104 * s, 764)]), 4.2)
        a.ink(J([(400, 800), (500, 818), (604, 798)]), 4)
        a.fill([(236, 440), (300, 330), (500, 270), (700, 330), (764, 440), (640, 400), (500, 380), (360, 400)], C["hair"])
        for k in range(6): x = 290 + k * 84; a.shape(ell(x, 396 - 22 * math.sin(k / 5 * 3.14), 44, 34, 11), C["gold"], 4.5, shades=[(ell(x - 24, 400, 24, 40, 8), C["goldS"])]); a.ticks([(x - 34, 388), (x + 34, 388)], 6, 18, 90, 3, C["hair"], 1)
        a.shape([(214, 470), (232, 330), (330, 220), (500, 180), (670, 220), (770, 330), (790, 470), (720, 380), (600, 330), (500, 320), (400, 330), (280, 380)], C["red"], 5.5, shades=[([(180, 160), (380, 160), (330, 500), (180, 500)], C["redS"])])
        for x, y in [(300, 300), (390, 250), (500, 230), (610, 250), (700, 310), (450, 292), (560, 290), (740, 390), (256, 390)]: a.fill(ell(x, y, 13, 13, 8), C["cream"])
        a.shape([(500, 200), (420, 110), (440, 80), (510, 150), (580, 76), (606, 104)], C["red"], 5)
        olhos(a, e, (414, 588), 540, 36, 3); sobr(a, e, (412, 590), 476, 50, 10); boca(a, e, 500, 716, 66); a.seed(5); a.shape(ell(500, 620, 44, 36, 12), "#e2664f", 4.5, shades=[(ell(514, 608, 12, 9, 8), C["skinL"])]); a.dots(610, 770, 6, 6, 3, 6, INK, 1)
    elif who == "jornalista":  # triângulo, nariz de gancho, chapéu
        orelha(a, 316, 500, -1, 1.05, True); orelha(a, 684, 500, 1, 1.05); a.seed(6)
        massa(a, J([(500, 260), (660, 280), (704, 400), (690, 540), (640, 690), (576, 830), (506, 872), (436, 836), (360, 690), (310, 540), (296, 400), (340, 280)]), J([(600, 590), (660, 560), (640, 660), (590, 690)]), [(280, 340), (720, 340), (716, 440), (500, 462), (284, 440)])
        P = J([(500, 760)]); a.dots(P[0][0], P[0][1] + 10, 110, 80, 110, 2.6, INK, .55)
        for s in (-1, 1): a.ink(J([(500 + 60 * s, 600), (500 + 108 * s, 670), (500 + 86 * s, 744)]), 4.5)
        olhos(a, e, (418, 582), 500, 36); sobr(a, e, (416, 588), 440, 58, 12); boca(a, e, 506, 726, 60); a.seed(7)
        a.shape([(480, 480), (524, 482), (570, 560), (580, 630), (540, 690), (510, 660), (470, 640), (450, 600)], "#e2664f", 4.8, shades=[([(430, 460), (486, 480), (490, 660), (430, 660)], C["skinS"]), (ell(552, 580, 11, 18, 8), C["skinL"])])
        a.shape([(150, 360), (330, 300), (500, 290), (680, 300), (856, 356), (700, 396), (500, 404), (310, 398)], C["cobL"], 5.5, segs=7, shades=[([(120, 280), (430, 280), (400, 420), (120, 420)], C["cobS"])])
        a.shape([(318, 330), (330, 160), (410, 96), (500, 124), (590, 92), (672, 160), (690, 330), (500, 350)], C["cobL"], 5.5, shades=[([(290, 80), (440, 80), (420, 360), (290, 360)], C["cob"])])
        a.shape([(316, 300), (500, 318), (692, 300), (692, 340), (500, 360), (316, 338)], C["red"], 4.5); a.shape([(610, 180), (720, 160), (734, 300), (624, 316)], C["cream"], 4.5, sp=False)
        a.raw(f'<text x="672" y="256" transform="rotate(-8 672 240)" font-family="Fredoka" font-weight="700" font-size="30" text-anchor="middle" fill="{C["red"]}">PRENSA</text>'.replace("PRENSA", "JORNAL").replace('font-size="30"', 'font-size="24"'))
        if expr != "choque": a.shape([(562, 716), (676, 742), (672, 760), (560, 736)], C["cream"], 3.6, sp=False); a.fill(ell(676, 751, 10, 10, 8), C["red"])
    elif who == "juiz":  # enorme, papadas empilhadas, monóculo
        orelha(a, 150, 520, -1, 1.1, True); orelha(a, 850, 520, 1, 1.1); a.seed(8)
        massa(a, J([(500, 190), (650, 210), (760, 320), (810, 470), (880, 620), (900, 760), (820, 860), (660, 905), (500, 915), (340, 905), (180, 860), (100, 760), (120, 620), (190, 470), (240, 320), (350, 210)]), J([(700, 620), (820, 600), (840, 710), (740, 730)]))
        a.fill([(560, 226), (650, 244), (716, 320), (680, 330), (600, 280)], C["skinL"])
        for s in (-1, 1):
            a.shape([(500 + 262 * s, 330), (500 + 350 * s, 340), (500 + 400 * s, 430), (500 + 372 * s, 520), (500 + 326 * s, 560), (500 + 306 * s, 440)], C["cream"], 5); a.ticks([(500 + 300 * s, 340), (500 + 386 * s, 420), (500 + 350 * s, 540)], 16, 26, -80 * s, 4.5, C["cream"], 1); a.ticks([(500 + 310 * s, 380), (500 + 350 * s, 520)], 8, 22, 60, 2.6)
            a.ink(J([(500 + 80 * s, 610), (500 + 150 * s, 690), (500 + 140 * s, 790)]), 5); a.ink(J([(500 + 250 * s, 640), (500 + 280 * s, 730), (500 + 220 * s, 810)]), 4)
        for y, w in ((800, 200), (846, 260), (886, 200)): a.ink(J([(500 - w, y - 26), (500, y + 6), (500 + w, y - 28)]), 4.6)
        for k in range(3): a.ink([(400, 300 + k * 26), (500, 292 + k * 26), (604, 302 + k * 26)], 3.4, FINE)
        olhos(a, e, (408, 596), 500, 36); sobr(a, e, (404, 600), 430, 66, 18, C["cream"]); boca(a, e, 500, 724, 78); a.seed(9)
        a.outline(ell(596, 502, 64, 64, 60), 9, 5, C["gold"]); a.ink([(652, 534), (700, 640), (690, 800), (720, 900)], 4, C["gold"])
        a.shape([(470, 500), (530, 500), (560, 570), (600, 620), (560, 660), (500, 650), (436, 662), (398, 620), (438, 570)], "#e2664f", 5, shades=[([(390, 480), (474, 500), (470, 680), (390, 680)], C["skinS"]), (ell(548, 600, 15, 12, 8), C["skinL"])])
    elif who == "velha":  # magra, coque, óculos gatinho
        a.seed(10); a.shape(ell(500, 170, 100, 92, 14), "#a99fc4", 5, shades=[(ell(450, 180, 60, 110, 10), "#7f78a8")]); a.ticks([(430, 130), (500, 100), (570, 130)], 10, 30, 80, 3, INK, .7)
        orelha(a, 366, 520, -1, .8, True); orelha(a, 634, 520, 1, .8); a.seed(11)
        massa(a, J([(500, 260), (590, 280), (642, 380), (640, 520), (610, 660), (580, 780), (540, 868), (500, 884), (456, 866), (418, 780), (388, 660), (358, 520), (360, 380), (410, 280)]), J([(570, 580), (616, 570), (600, 660), (566, 664)]))
        a.shape([(350, 460), (346, 330), (420, 244), (500, 226), (584, 244), (654, 330), (652, 460), (616, 360), (500, 312), (386, 360)], "#a99fc4", 5, shades=[([(330, 220), (440, 220), (400, 480), (330, 480)], "#7f78a8")])
        for s in (-1, 1): a.ink(J([(500 + 40 * s, 610), (500 + 78 * s, 680), (500 + 60 * s, 760)]), 4.4); a.ink(J([(500 + 96 * s, 600), (500 + 88 * s, 700)]), 3, FINE); a.ink(J([(500 + 26 * s, 830), (500 + 20 * s, 880)]), 3.4, FINE)
        olhos(a, e, (440, 562), 480, 32, 2); sobr(a, e, (438, 566), 410, 40, 7, "#7f78a8"); boca(a, e, 500, 712, 48); a.seed(12)
        for s in (-1, 1): a.outline(spline([(500 + 14 * s, 476), (500 + 40 * s, 440), (500 + 136 * s, 416), (500 + 116 * s, 500), (500 + 70 * s, 536), (500 + 24 * s, 516)], True), 9, 5, C["red"])
        a.ink([(486, 474), (500, 466), (514, 474)], 8, C["red"]); a.shape([(486, 500), (514, 500), (532, 600), (512, 640), (484, 636), (466, 602)], "#e2664f", 4.4); a.dots(558, 730, 3, 3, 2, 7, INK, 1)
    else:  # jovem: cabecinha redonda, orelhas enormes, sardas
        orelha(a, 318, 560, -1, 1.9, True); orelha(a, 682, 560, 1, 1.9); a.seed(13)
        massa(a, J([(500, 350), (620, 372), (692, 480), (700, 620), (660, 760), (590, 846), (500, 864), (410, 846), (340, 760), (300, 620), (308, 480), (380, 372)]), J([(600, 620), (676, 600), (664, 700), (606, 710)]))
        a.shape([(312, 470), (330, 360), (430, 300), (470, 210), (520, 290), (590, 230), (590, 310), (680, 370), (690, 470), (600, 400), (500, 420), (400, 396)], "#a5651f", 5); a.ticks([(350, 380), (500, 330), (650, 390)], 16, 34, 100, 3.4, INK, .7)
        for x in (412, 588): a.dots(x, 650, 40, 22, 14, 4, "#a5431f", .9)
        olhos(a, e, (432, 568), 550, 36); sobr(a, e, (430, 570), 476, 40, 8, "#a5651f"); boca(a, e, 500, 724, 62); a.seed(14); a.shape(ell(500, 630, 30, 26, 11), "#e2664f", 4.4)
        if e["mouth"] == "riso": a.shape([(474, 700), (526, 700), (524, 762), (502, 764), (500, 716), (498, 764), (476, 762)], C["cream"], 3.4, sp=False)
    return a


def corpo(roupa, cor, w=1.0):
    """Troncos 1300x1150; pescoço em (650,180)."""
    a = Art(1300, 1150, 230); k = C[cor] if cor in C else cor; s = {"cobL": C["cob"], "cob": C["cobS"], "red": C["redS"], "gold": C["goldS"], "cream": C["creamS"], "hair": "#0b0606"}.get(cor, C["cobS"]); X = lambda x: 650 + (x - 650) * w
    a.shape([(X(420), 220), (X(560), 160), (X(650), 146), (X(745), 160), (X(880), 220), (X(980), 350), (X(1030), 640), (X(1050), 1140), (X(250), 1140), (X(270), 640), (X(320), 350)], k, 5.5, segs=7, shades=[([(0, 100), (X(500), 100), (X(450), 560), (X(560), 1160), (0, 1160)], s)])
    if roupa == "terno":
        a.shape([(X(560), 160), (650, 640), (X(745), 160)], C["cream"], 4.5, sp=False)
        for f in (-1, 1): a.shape([(650 + 92 * w * f, 160), (650 + 200 * w * f, 330), (650 + 150 * w * f, 380), (650 + 180 * w * f, 420), (652, 700)], k if f > 0 else s, 5, sp=False)
        a.shape([(630, 200), (670, 200), (690, 250), (706, 520), (652, 600), (600, 520), (612, 250)], C["red"], 4.5, sp=False, shades=[([(560, 180), (640, 180), (640, 620), (560, 620)], C["redS"])])
        a.shape(ell(X(860), 420, 38, 38, 12), C["gold"], 4.5); a.ink([(X(850), 460), (X(836), 540)], 9, C["red"]); a.ink([(X(870), 460), (X(884), 540)], 9, C["red"])
    elif roupa == "avental":
        for i in range(34): x, y = X(a.r.uniform(320, 980)), a.r.uniform(260, 1120); [a.fill(ell(x + 13 * math.cos(q), y + 13 * math.sin(q), 8, 8, 6), C["cream"], .95) for q in np.arange(5) * 1.257]; a.fill(ell(x, y, 6, 6, 6), C["gold"])
        a.shape([(X(500), 330), (X(800), 330), (X(860), 640), (X(940), 1140), (X(360), 1140), (X(440), 640)], C["cream"], 5, sp=False, shades=[([(X(330), 300), (X(560), 300), (X(520), 1150), (X(330), 1150)], C["creamS"])]); a.shape([(X(540), 760), (X(760), 756), (X(750), 920), (X(552), 926)], C["cream"], 4.5, sp=False); a.ticks([(X(450), 1110), (X(860), 1110)], 34, 16, 90, 4, C["red"], 1)
    elif roupa == "suspensorio":
        for f in (-1, 1): a.shape([(650 + 120 * f, 180), (650 + 164 * f, 200), (650 + 190 * f, 1140), (650 + 136 * f, 1140)], C["gold"] if f > 0 else C["goldS"], 4.5, sp=False)
        a.shape([(632, 220), (672, 220), (690, 270), (740, 600), (668, 690), (610, 600), (616, 270)], C["cobL"], 4.5, sp=False); [a.ink([(620 - k * 2, 330 + k * 90), (720 + k * 4, 290 + k * 90)], 12, C["cobS"]) for k in range(4)]
        for f in (-1, 1): a.shape([(650, 230), (650 + 110 * f, 160), (650 + 140 * f, 220), (650 + 60 * f, 310)], C["cream"] if f > 0 else C["creamS"], 4.5, sp=False)
    elif roupa == "toga":
        for x in (400, 480, 820, 900): a.ink([(X(x), 330), (X(x) - 8, 700), (X(x) + 6, 1130)], 7, "#6d5f86", .8)
        for k in range(4): a.shape([(600 - k * 14, 200 + k * 86), (700 + k * 14, 200 + k * 86), (730 + k * 16, 300 + k * 90), (690, 284 + k * 90), (650, 306 + k * 90), (610, 284 + k * 90), (570 - k * 16, 300 + k * 90)], C["cream"], 4.5, shades=[([(500, 180), (620, 180), (610, 700), (480, 700)], C["creamS"])])
    else:  # camisa simples com gola
        for f in (-1, 1): a.shape([(650, 240), (650 + 110 * f, 160), (650 + 150 * f, 220), (650 + 70 * f, 320)], C["cream"], 4.5, sp=False)
        for k in range(4): a.shape(ell(650, 420 + k * 170, 14, 14, 9), C["gold"], 3.4, segs=2)
        a.ink([(650, 320), (653, 700), (650, 1140)], 4.5)
    return a


def bra(cor, pts, hx, hy, ang, kind="rest", flip=1, dark=False, w=150):
    """Braço livre (1300x1150): ombro, cotovelo, punho + mão."""
    a = Art(1300, 1600, 330 + int(hx) % 50); k = C[cor]; s = {"cobL": C["cob"], "cob": C["cobS"], "red": C["redS"], "gold": C["goldS"], "cream": C["creamS"], "hair": "#0b0606"}[cor]
    hand(a, hx, hy, ang, 1.0, flip, dark, kind, True)
    tube(a, pts[:2], [w * 1.1, w, w * .95], k, s, 5.5); tube(a, pts[1:], [w * .95, w * .85, w * .72], k, s, 5.5); return a


# ---------- CACARECO DE CORPO INTEIRO ----------
def rcabeca(mood="normal"):
    """Cabeça solta; pivô do pescoço em (250,480). Vira para a direita."""
    a = Art(820, 720, 505); a.raw('<g transform="translate(70,150)">'); mast = mood == "mastiga"
    for x, y, r in [(170, 70, -.35 if mood != "triste" else -.95), (270, 52, .15 if mood != "triste" else -.6)]:
        c, s = math.cos(r), math.sin(r); T = lambda u, v: (x + u * c - v * s, y + u * s + v * c)
        a.shape([T(-26, 62), T(-36, 0), T(-10, -56), T(26, -14), T(24, 60)], G, 5, shades=[([T(-14, 60), T(-18, 4), T(-6, -34), T(10, 0), T(8, 60)], "#c4544f")]); a.ticks([T(-30, -6), T(-10, -54), T(20, -20)], 9, 17, -90, 3.4, INK, 1)
    a.seed(501); q = 22 if mast else 0
    a.shape([(150, 140), (250, 92), (350, 128), (430, 200), (505, 232), (580, 236), (622, 290), (616, 372 + q), (560, 420 + q), (470, 420 + q), (400, 440), (320, 448), (230, 440), (150, 390), (110, 260)], G, 6, segs=8,
            shades=[([(80, 340), (260, 370), (400, 372), (520, 366), (640, 330), (640, 500), (100, 500)], GS), ([(260, 110), (340, 134), (420, 206), (390, 216), (310, 170)], GL), ([(540, 246), (590, 256), (606, 300), (570, 290)], GL)])
    for pts, sh in [([(500, 240), (512, 150), (560, 50), (618, -40), (622, 60), (606, 160), (590, 244)], [(490, 260), (520, 140), (610, -40), (560, 110), (545, 260)]), ([(392, 184), (398, 120), (436, 70), (462, 130), (468, 216)], [(385, 200), (400, 110), (436, 66), (426, 140), (428, 220)])]:
        a.shape(pts, C["cream"], 5.5, segs=5, shades=[(sh, C["creamS"])]); b, t = np.array(pts[0], float), np.array(pts[3 if len(pts) > 5 else 2], float); w = np.array(pts[-1], float) - b
        for k in range(1, 5): z = b + (t - b) * k * .13 + 6; a.ink([z, z + w * .5 * (1 - k * .12) + [0, 7], z + w * (1 - k * .16)], 2.8, FINE)
    if mood == "pisca": a.ink([(292, 234), (326, 252), (364, 230)], 11); a.ticks([(298, 242), (358, 238)], 7, 14, 80, 3.6, INK, 1)
    else:
        big = 1.25 if mood == "triste" else 1
        a.shape(ell(328, 236, 32 * big, 28 * big, 12), C["lilac"], 4.5, shades=[(ell(338 if mood != "triste" else 326, 242, 14, 15, 9), INK), (ell(326, 202, 60, 24 if mood != "triste" else 18, 9), GS)]); a.fill(ell(343, 234, 5, 5, 6), "#fff", wob=0)
        if mood == "triste": a.ink([(284, 216), (330, 196), (372, 212)], 9); a.ink([(278, 188), (320, 158), (350, 156)], 7); a.shape([(300, 268), (314, 306), (302, 330), (288, 306)], C["sky"], 3.4)
        else: a.ink([(290, 232), (326, 220), (364, 230)], 9); a.ticks([(296, 228), (326, 216), (360, 226)], 7, 14, -80, 3.6, INK, 1); a.ink([(276, 200), (310, 176), (356, 190)], 5)
    for k in range(3): a.ink([(288 - k * 5, 272 + k * 12), (328, 286 + k * 13), (372 + k * 4, 264 + k * 12)], 4 - k * .7, INK if k == 0 else FINE)
    a.fill(ell(580, 296, 17, 11, 9, .5), INK); a.ink([(556, 282), (580, 272), (602, 288)], 3.6)
    if mood == "triste": a.ink([(616, 346), (540, 350), (470, 362), (420, 396)], 7)
    else: a.ink([(616, 356), (540, 366 + q * .4), (470, 352 + q * .5), (410, 318), (398, 292)], 7); a.ink([(388, 304), (398, 288), (414, 286)], 4.5)
    if mast or mood == "pisca_feno":
        for k in range(9): a.ink([(560 + k * 5, 372 + q * .5), (640 + k * 4, 340 + k * 16), (690 + k * 3, 356 + k * 20)], 6, C["gold"] if k % 2 else C["goldS"])
    a.dots(230, 300, 60, 70, 40, 3, INK, .5); a.dots(480, 310, 70, 30, 26, 2.6, INK, .5)
    a.raw("</g>"); return a


def rcorpo():
    """Corpo de lado, 1500x1050; encaixe do pescoço em (1080,430)."""
    a = Art(1500, 1050, 520)
    a.ink([(130, 380), (60, 450), (70, 560)], 16, G); a.ticks([(60, 540), (80, 570)], 9, 40, 0, 6, INK, 1)
    leg = lambda x, c, s: a.shape([(x - 82, 600), (x + 86, 600), (x + 66, 820), (x + 84, 980), (x + 70, 1010), (x - 76, 1010), (x - 88, 980), (x - 60, 820)], c, 6, shades=[([(x - 100, 580), (x - 10, 580), (x - 16, 1030), (x - 100, 1030)], s)])
    leg(400, GS, "#443d78"); leg(960, GS, "#443d78")
    a.shape([(110, 520), (150, 360), (290, 250), (480, 230), (680, 270), (860, 220), (1040, 210), (1180, 300), (1200, 470), (1120, 640), (960, 740), (700, 800), (420, 790), (200, 720)], G, 6.5, segs=10, shades=[([(60, 560), (400, 640), (800, 640), (1240, 500), (1240, 860), (60, 860)], GS), ([(300, 262), (480, 246), (640, 286), (560, 320), (380, 306)], GL), ([(880, 236), (1030, 228), (1100, 280), (980, 290)], GL)])
    leg(250, G, GS); leg(1090, G, GS)
    for x in (250, 1090):
        for k in range(3): a.shape(ell(x - 44 + k * 44, 996, 20, 17, 9), C["cream"], 3.6, segs=2)
        for k in range(3): a.ink([(x - 60, 700 + k * 44), (x, 714 + k * 44), (x + 60, 698 + k * 44)], 4, INK if k == 0 else FINE)
    for p in [[(420, 250), (380, 420), (430, 600), (380, 770)], [(860, 230), (820, 400), (880, 580), (850, 750)], [(1010, 220), (980, 380), (1040, 540)]]: a.ink(p, 6); a.ticks([(x + 18, y) for x, y in p], 18, 15, 20, 3, INK, .7)
    for x, y in [(280, 460), (600, 420), (700, 600), (980, 600), (520, 660)]: a.dots(x, y, 90, 70, 26, 3.4, INK, .45)
    return a


# ---------- MULTIDÃO ----------
def tipo(k, boca_="riso", inverno=False):
    """Figurante: um desenho só (420x620), chapéu e formato variam."""
    a = Art(420, 1150, 900 + k); r = a.r; w, h = [(105, 120), (80, 150), (128, 104), (92, 128), (112, 140), (74, 118)][k % 6]; cx, cy = 210, 300
    roupa = [C["cobL"], C["red"], C["cream"], C["gold"], C["cob"], GL][(k * 5 + 1) % 6]; so = [C["cob"], C["redS"], C["creamS"], C["goldS"], C["cobS"], G][(k * 5 + 1) % 6]
    a.shape([(cx - w * .7, cy + h * .8), (cx + w * .7, cy + h * .8), (cx + w * 1.35, cy + h + 60), (cx + w * 1.5, 650), (cx + w * 1.5, 1160), (cx - w * 1.5, 1160), (cx - w * 1.5, 650), (cx - w * 1.35, cy + h + 60)], roupa, 5, shades=[([(0, 300), (cx - 30, 300), (cx - 40, 1160), (0, 1160)], so)])
    for s in (-1, 1): a.shape(ell(cx + s * w, cy + 6, 20, 30, 10), C["skinS"] if s < 0 else C["skin"], 4)
    a.seed(910 + k); H = ell(cx, cy, w, h, 14); H = [(x + (12 if y > cy else 0) * np.sign(x - cx), y) for x, y in H]
    a.shape(H, C["skin"], 5, shades=[([(0, 0), (cx - w * .45, 0), (cx - w * .55, cy + 40), (cx - w * .2, 640), (0, 640)], C["skinS"]), (ell(cx + w * .55, cy + h * .25, 24, 20, 9), C["skinL"])])
    for s in (-1, 1): a.shape(ell(cx + s * w * .38, cy - 12, 17, 15, 9), C["lilac"], 3.4, segs=2); a.fill(ell(cx + s * w * .38 + 3, cy - 10, 6, 6, 7), INK); a.ink([(cx + s * w * .38 - 20, cy - 20), (cx + s * w * .38, cy - 28), (cx + s * w * .38 + 20, cy - 20)], 7); a.ink([(cx + s * w * .38 - 20, cy - 50), (cx + s * w * .38 + 20, cy - 52 + 4 * s)], 8, C["hair"])
    a.shape(ell(cx + 4, cy + 26, 20 + (k % 3) * 6, 16 + (k % 2) * 8, 10), "#e2664f", 4)
    my = cy + h * .52
    if boca_ == "riso":
        Q = a.shape([(cx - w * .5, my - 8), (cx, my), (cx + w * .5, my - 8), (cx + w * .3, my + 34), (cx, my + 42), (cx - w * .3, my + 34)], "#3a0d12", 4, shades=[([(cx - w, my - 20), (cx + w, my - 20), (cx + w, my + 12), (cx - w, my + 12)], C["cream"]), (ell(cx, my + 44, 26, 14, 9), "#d9525c")])
    else: a.ink([(cx - w * .4, my + 8), (cx, my), (cx + w * .4, my + 10)], 5)
    if k % 3 == 1: a.shape([(cx - 46, my - 10), (cx, my - 26), (cx + 46, my - 10), (cx, my - 8)], C["hair"], 0); a.ticks([(cx - 40, my - 14), (cx + 40, my - 14)], 14, 14, 90, 4, C["hair"], 1)
    t = cy - h; a.seed(930 + k)
    if inverno:
        c = [C["red"], C["cob"], C["gold"]][k % 3]; a.shape([(cx - w * .95, t + 70), (cx - w * .8, t - 10), (cx, t - 60), (cx + w * .8, t - 10), (cx + w * .95, t + 70)], c, 5); a.shape([(cx - w * 1.02, t + 46), (cx + w * 1.02, t + 46), (cx + w * 1.02, t + 86), (cx - w * 1.02, t + 86)], C["cream"], 4.5, sp=False); a.ticks([(cx - w, t + 50), (cx + w, t + 50)], 18, 30, 90, 3); a.shape(ell(cx, t - 66, 30, 28, 10), C["cream"], 4.5)
        a.shape([(cx - w * .8, cy + h * .82), (cx + w * .8, cy + h * .82), (cx + w * .86, cy + h + 26), (cx - w * .86, cy + h + 26)], c, 4.5)
    elif k % 4 == 0: a.shape([(cx - w * 1.5, t + 52), (cx, t + 34), (cx + w * 1.5, t + 52), (cx, t + 72)], C["cream"], 5); a.shape([(cx - w * .8, t + 48), (cx - w * .74, t - 30), (cx + w * .74, t - 30), (cx + w * .8, t + 48)], C["cream"], 5, sp=False); a.shape([(cx - w * .8, t + 20), (cx + w * .8, t + 20), (cx + w * .8, t + 46), (cx - w * .8, t + 46)], C["red"], 4, sp=False)
    elif k % 4 == 1: a.shape([(cx - w * 1.02, cy - 10), (cx - w * 1.1, t), (cx, t - 40), (cx + w * 1.1, t), (cx + w * 1.02, cy - 10), (cx + w * .7, t + 60), (cx, t + 44), (cx - w * .7, t + 60)], C["hair"], 0); a.ticks([(cx - w, t + 20), (cx, t - 34), (cx + w, t + 20)], 20, 20, -90, 5, C["hair"], 1)
    elif k % 4 == 2: a.shape([(cx - w * .9, t + 60), (cx - w * .8, t - 6), (cx, t - 26), (cx + w * .9, t + 4), (cx + w * 1.4, t + 56), (cx, t + 50)], C["cobS"], 5)
    else: a.shape([(cx - w * 1.06, cy + 60), (cx - w * 1.2, t + 30), (cx, t - 30), (cx + w * 1.2, t + 30), (cx + w * 1.06, cy + 60), (cx + w * .84, t + 80), (cx, t + 40), (cx - w * .84, t + 80)], C["goldS"], 5); a.shape([(cx + w * .4, t + 10), (cx + w * .9, t - 30), (cx + w * .96, t + 40)], C["red"], 4)
    return a


def chapeu():
    a = Art(260, 180, 960); a.shape([(10, 120), (130, 100), (250, 120), (130, 148)], C["cream"], 5); a.shape([(62, 116), (70, 34), (190, 34), (198, 116)], C["cream"], 5, sp=False); a.shape([(62, 86), (198, 86), (198, 114), (62, 114)], C["red"], 4, sp=False); return a
