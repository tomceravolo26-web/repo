"""Elenco, cenários e objetos do EP04 (Santos-Dumont). Tudo desenhado em código; ninguém é retrato."""
import sys, os
_A = os.path.dirname(os.path.abspath(__file__)); sys.path += [_A + "/../ep03_cafe", _A + "/../ep02_lagosta"]
import arte3
from arte3 import *
MA.update(dia=("#a8d4e6", "#7fb0cc", "#4f86a8", "#2f5a80"), tarde=("#f6c9a0", "#e8a08a", "#b56a86", "#6a3f6e"), noite=("#1d2150", "#333a78", "#262c60", "#14173c"))
SD, SDS, SDL = "#f0c24a", "#c48a2a", "#fbe08e"     # seda do balão
FE, FES, FEL = "#7a5a52", "#4e3836", "#a98474"     # ferro da torre
ZN, ZNS = "#7f8fae", "#56648a"                     # telhado de zinco
PD, PDS, PDL = "#f0dfc0", "#cdb08e", "#fff3dc"     # pedra de Paris
VD, VDS, VDL = "#5f9e62", "#356b4c", "#93c274"     # bosque
AZ, AZS = "#1f4f8f", "#12315f"                     # esmalte das placas
W_, CQ = "#fff6e6", "#8a5a3a"


# ---------- FUNDOS ----------
def papel(c1="#f6dfae", c2="#eccb8a"):
    """Papel de parede com dirigíveis miúdos. Período 240 x 240."""
    a = Art(2640, 2640, 4000); a.fill(R4(0, 0, 2640, 2640), c1, sp=False, wob=0)
    for r in range(23):
        for k in range(-1, 12): x, y = k * 240 + (r % 2) * 120, r * 120; a.raw(f'<g transform="translate({x},{y}) rotate({-6 if r % 2 else 6})" fill="{c2}"><ellipse rx="66" ry="21"/><path d="M-20,20 L-14,44 L14,44 L20,20" fill="none" stroke="{c2}" stroke-width="5"/><rect x="-15" y="40" width="30" height="12" rx="4"/><circle cx="92" cy="-34" r="7"/></g>')
    return a


def _predio(a, x, w, y, b, c, s, n=3, luz=None, seed=0):
    """Prédio de Paris: corpo claro, sacadas, mansarda de zinco com lucarnas e chaminés."""
    a.seed(4100 + seed); [a.shape(R4(x + w * q, y - 236, x + w * q + 46, y - 120), "#c4714f", 4, sp=False) for q in (.12, .7)]
    a.shape([(x - 6, y), (x + 26, y - 150), (x + w - 26, y - 150), (x + w + 6, y)], ZN, 6, sp=False, shades=[(R4(x - 10, y - 160, x + w * .25, y + 4), ZNS)])
    for q in range(n): u = x + w * (q + .5) / n; a.shape([(u - 26, y - 20), (u - 26, y - 90), (u, y - 114), (u + 26, y - 90), (u + 26, y - 20)], PDL, 4, sp=False); a.shape(R4(u - 15, y - 84, u + 15, y - 24), luz or "#3a4a72", 3, sp=False)
    a.shape(R4(x, y, x + w, b), c, 6, sp=False, shades=[(R4(x, y, x + w * .2, b), s)]); a.shape(R4(x - 10, y - 8, x + w + 10, y + 18), PDL, 4, sp=False); v = y + 50
    while v < b - 100:
        for q in range(n): u = x + w * (q + .5) / n; a.shape(R4(u - 24, v, u + 24, v + 104), (luz if (q * 3 + int(v)) % 4 else "#3a4a72") if luz else "#5a78a0", 4, sp=False); a.ink([(u, v + 4), (u, v + 100)], 4, PDL); a.ink([(u - 32, v + 82), (u + 32, v + 82)], 6); [a.ink([(u + d, v + 82), (u + d, v + 106)], 4) for d in range(-28, 30, 14)]
        a.ink([(x + 4, v + 124), (x + w - 4, v + 124)], 4, s); v += 156


def telhados(t="dia"):
    """Paris vista na altura das chaminés, com a cidade miúda ao fundo."""
    n = t == "noite"; a = Art(W0, H0, 4010); a.fill([(0, 1130), (300, 1060), (620, 1110), (980, 1050), (1400, 1100), (1800, 1050), (1800, H0), (0, H0)], "#8fa6c8" if not n else "#2a3068")
    for j in range(34): x = j * 56 - 20; h = 1130 + (j * 37) % 60; a.shape(R4(x, h, x + 62, 1500), ("#c9c4d4", "#b9b8d0", "#d8cdd2")[j % 3] if not n else ("#333a78", "#3d4488")[j % 2], 3, sp=False); a.shape([(x - 3, h), (x + 8, h - 26), (x + 54, h - 26), (x + 65, h)], "#7f88b0" if not n else "#20265a", 3, sp=False)
    cs = [(PD, PDS), ("#f6d7b8", "#d8a888"), ("#e9d3c8", "#c0a0a0"), ("#f3e4c6", "#cbb296")]
    for i, (x, w, y) in enumerate([(-30, 300, 1380), (262, 250, 1330), (504, 330, 1400), (826, 270, 1340), (1088, 320, 1410), (1400, 240, 1330), (1632, 260, 1390)]): c, s = cs[i % 4] if not n else ("#4a4a80", "#333a78"); _predio(a, x, w, y, 2620, c, s, 3, "#ffd97a" if n else None, i)
    return a


def avenida(t="dia"):
    """Avenida larga em perspectiva, vazia ao amanhecer, arco ao fundo."""
    a = Art(W0, H0, 4020); a.fill(R4(0, 1180, W0, H0), "#c4cfa0", sp=False); a.fill([(700, 1180), (1100, 1180), (2100, 2640), (-300, 2640)], "#d9c6b0", sp=False); [a.ink([(900 + d * .1, 1200), (900 + d * 1.2, 2600)], 7, "#b9a08c", .8) for d in (-420, -210, 0, 210, 420)]
    a.shape([(780, 1190), (780, 960), (1020, 960), (1020, 1190), (950, 1190), (950, 1070), (900, 1026), (850, 1070), (850, 1190)], PD, 6, sp=False, shades=[(R4(780, 950, 812, 1200), PDS)]); a.shape(R4(768, 940, 1032, 978), PDL, 5, sp=False); a.ink([(796, 1006), (1004, 1006)], 5, PDS)
    for f in (-1, 1):
        for k, (d, w, y, b) in enumerate(((150, 130, 980, 1210), (270, 230, 860, 1300), (490, 420, 640, 1480))): x = 900 + (d if f > 0 else -d - w); _predio(a, x, w, y, b, *((PD, PDS), ("#f6d7b8", "#d8a888"), ("#e9d3c8", "#c0a0a0"))[k], 2 + (k > 1), None, 20 + k + f)
        for k, (d, y, r) in enumerate(((170, 1230, 50), (290, 1330, 86), (500, 1520, 150), (880, 1860, 230))): x = 900 + f * d; a.ink([(x, y + r * .4), (x + 4, y + r * 1.9)], r * .28, FES, taper=.2); a.shape(ell(x, y - r * .3, r, r * 1.05, 13), VD if k % 2 else VDL, 6, shades=[(ell(x - r * .4, y + r * .2, r, r * .8, 11), VDS)])
    return a


def bosque(t="dia"):
    """Parque: linha de árvores e gramado aberto."""
    a = Art(W0, H0, 4030); p = (VD, VDS, VDL) if t == "dia" else ("#6a5a7a", "#4a3a62", "#9a7a88")
    for r, (y, k) in enumerate(((1090, 120), (1180, 150))): [a.shape(ell(j * k * 1.35 - 40 + r * 60, y - (j * 37) % 50, k, k * .95, 12), (p[0], p[2])[(j + r) % 2], 5, shades=[(ell(j * k * 1.35 - 90 + r * 60, y + 50, k, k * .8, 10), p[1])]) for j in range(int(1950 / (k * 1.35)) + 1)]
    a.fill([(0, 1290), (600, 1260), (1200, 1290), (1800, 1255), (1800, H0), (0, H0)], "#a8cf7a" if t == "dia" else "#8f8a70"); a.fill([(0, 1420), (700, 1370), (1800, 1440), (1800, 1520), (900, 1470), (0, 1530)], "#c2de92" if t == "dia" else "#a89a78")
    for _ in range(90): x, y = a.r.uniform(0, W0), a.r.uniform(1330, 2500); a.ink([(x, y), (x + 8, y - 24), (x + 20, y - 34)], 6, p[0], .8)
    return a


def patio():
    """Pátio interno de hotel: paredes altas, venezianas, um pedaço de céu."""
    a = Art(W0, H0, 4040); a.fill(R4(0, 0, W0, H0), "#e9d3b4", sp=False); a.fill([(0, 0), (430, 0), (430, H0), (0, H0)], "#c9a48a", sp=False); a.fill([(1380, 0), (1800, 0), (1800, H0), (1380, H0)], "#d9b898", sp=False); a.shape(R4(430, -20, 1380, 560), MA["dia"][0], 6, sp=False); a.shape(R4(400, 540, 1410, 600), ZN, 6, sp=False)
    for x in (-10, 200, 500, 700, 900, 1100, 1270, 1470, 1670):
        for y in range(660, 2500, 330): L = x in (-10, 200, 1470, 1670); a.shape(R4(x + 20, y, x + 120, y + 190), "#46567e", 6, sp=False); [a.shape(R4(u, y - 4, u + 46, y + 194), "#4b8f86" if not L else "#3a7068", 5, sp=False) for u in (x - 28, x + 122)]; [a.ink([(u, y + v), (u + 38, y + v)], 4, "#2c5a5c") for u in (x - 24, x + 126) for v in range(20, 190, 28)]; a.shape(R4(x + 4, y + 192, x + 136, y + 214), PDL, 4, sp=False)
    [a.ink([(x, 600), (x, 2600)], 9, "#a5806a") for x in (430, 1380)]; return a


def oficina():
    """Galpão do dirigível: costelas de madeira, lona listrada, claraboia."""
    a = Art(W0, H0, 4050); a.fill(R4(0, 0, W0, H0), "#f3e0bb", sp=False); [a.fill(R4(x, 0, x + 90, 1500), "#e6c48e", sp=False) for x in range(0, 1800, 180)]
    for x0, y0 in ((60, 420), (330, 560), (600, 680)): a.ink([(x0, 1540), (x0, y0 + 260), (x0 + 140, y0 + 40), (900, y0 - 60), (1660 - x0, y0 + 40), (1800 - x0, y0 + 260), (1800 - x0, 1540)], 30, CQ, taper=.12)
    for y in (700, 960, 1220): a.ink([(-20, y), (900, y - 10), (1820, y)], 12, CQ, .8)
    a.fill(R4(-20, 1500, 1820, 2640), "#c98f5a", sp=False); [a.ink([((x - 900) * .9 + 900, 1510), ((x - 900) * 2 + 900, 2600)], 7, "#a06a3c") for x in range(0, 1850, 130)]
    a.shape(R4(70, 1180, 430, 1220), CQ, 6, sp=False); [a.shape(R4(x, 1060 - h, x + 30, 1180), c, 5, sp=False) for x, h, c in ((110, 20, ZN), (180, -20, FEL), (250, 40, "#c2352c"), (330, 0, ZN))]; a.shape(ell(1500, 1340, 150, 150, 22), "#d9b26a", 8); a.shape(ell(1500, 1340, 100, 100, 18), "#f3e0bb", 7); return a


def salao(t="vinho"):
    """Sala de jantar belle époque: lambri, espelho, lustre, teto com friso."""
    c, s, l = {"vinho": ("#a5485a", "#7f2f46", "#c46a72"), "verde": ("#4f8a86", "#356864", "#74aaa0"), "azul": ("#4f6fa8", "#35508a", "#7a96c4")}[t]; a = Art(W0, H0, 4060); a.fill(R4(0, 0, W0, H0), c, sp=False)
    for r in range(13): [a.raw(f'<path d="M{x},{y - 40} C{x + 44},{y - 10} {x + 30},{y + 30} {x},{y + 46} C{x - 30},{y + 30} {x - 44},{y - 10} {x},{y - 40}Z" fill="{l}" opacity=".55"/>') for x, y in ((j * 150 + (r % 2) * 75, 260 + r * 110) for j in range(13))]
    a.fill([(0, 0), (420, 0), (120, 1600), (0, 1600)], s, .6, sp=False); a.shape(R4(-20, 200, 1820, 290), PDL, 6, sp=False, shades=[(R4(-20, 250, 1820, 290), PDS)]); [a.shape(ell(x, 250, 26, 22, 10), SD, 4) for x in range(40, 1800, 120)]
    a.shape(R4(660, 480, 1140, 1080), SD, 8, sp=False); a.shape(R4(700, 520, 1100, 1040), "#bcd8e4", 6, sp=False, shades=[([(740, 1060), (960, 500), (1040, 500), (820, 1060)], "#e2f0f4")])
    a.shape(R4(-20, 1290, 1820, 1560), PD, 6, sp=False); [a.shape(R4(x, 1330, x + 200, 1520), PDL, 5, sp=False) for x in range(10, 1800, 240)]; a.fill(R4(-20, 1560, 1820, 2640), "#8a5a3a", sp=False)
    for r in range(8): [a.shape([(x + (r % 2) * 90, 1600 + r * 110), (x + 88 + (r % 2) * 90, 1560 + r * 110), (x + 176 + (r % 2) * 90, 1600 + r * 110), (x + 88 + (r % 2) * 90, 1650 + r * 110)], "#a87048", 3, sp=False) for x in range(-90, 1800, 180)]
    return a


def quintal():
    """Quintal de fazenda no Brasil: casa de varanda, mangueira, varal de bandeirinhas."""
    a = Art(W0, H0, 4070); a.fill([(0, 1060), (420, 960), (900, 1030), (1400, 930), (1800, 1010), (1800, 1400), (0, 1400)], "#7fae6a"); a.fill(R4(0, 1300, W0, H0), "#d98f5a", sp=False); a.fill([(0, 1300), (900, 1270), (1800, 1310), (1800, 1360), (0, 1370)], VDL)
    a.shape(R4(820, 820, 1700, 1320), W_, 7, sp=False, shades=[(R4(820, 820, 980, 1320), "#dccbb4")]); a.shape([(740, 830), (900, 650), (1640, 650), (1800, 830)], "#c2603c", 7, sp=False, shades=[([(740, 830), (900, 650), (1040, 650), (900, 830)], "#8f3f2c")]); [a.ink([(x, 660), (x + (x - 1270) * .12, 826)], 6, "#8f3f2c") for x in range(930, 1640, 70)]
    for x in (900, 1120, 1480): a.shape(R4(x, 960, x + 110, 1140), "#2f6fa8", 6, sp=False); a.ink([(x + 55, 964), (x + 55, 1136)], 5, W_)
    a.shape(R4(1290, 960, 1420, 1320), "#2f6fa8", 6, sp=False); [a.shape(R4(x, 830, x + 26, 1320), W_, 5, sp=False) for x in (830, 1060, 1262, 1440, 1670)]
    a.ink([(330, 1420), (350, 1100), (310, 860)], 90, FES, taper=.15); [a.shape(ell(x, y, r, r * .85, 13), c, 7, shades=[(ell(x - 50, y + 60, r, r * .7, 11), VDS)]) for x, y, r, c in ((120, 800, 210, VD), (500, 780, 220, VD), (310, 640, 260, VDL))]; a.dots(320, 720, 330, 170, 16, 24, "#f2a03c", 1)
    for _ in range(50): x, y = a.r.uniform(0, W0), a.r.uniform(1420, 2500); a.ink([(x, y), (x + 34, y - 6), (x + 70, y)], 6, "#b5683a", .7)
    return a


def serra():
    """Petrópolis: morros verdes, hortênsias e a casinha branca no barranco."""
    a = Art(W0, H0, 4080); a.fill([(0, 900), (260, 640), (520, 860), (800, 560), (1120, 860), (1460, 620), (1800, 880), (1800, 1700), (0, 1700)], "#6fa0a0"); a.fill([(0, 1060), (400, 880), (900, 1080), (1500, 900), (1800, 1040), (1800, 1900), (0, 1900)], VD); a.fill([(0, 1500), (500, 1400), (900, 1120), (1400, 1060), (1800, 1000), (1800, H0), (0, H0)], VDS); a.fill([(0, 1660), (900, 1560), (1800, 1620), (1800, H0), (0, H0)], VDL)
    for _ in range(26): x, y = a.r.uniform(0, W0), a.r.uniform(1640, 2000); a.shape(ell(x, y, 46, 40, 11), ("#8fa0e0", "#c0a0e0", "#a8c4f0")[_ % 3], 4); a.dots(x, y, 34, 28, 9, 7, "#fff6e6", .8)
    return a


# ---------- PRIMEIRO PLANO ----------
def frente4(k=0):
    """Esconde o fim dos corpos: 0 balaustrada de pedra, 1 grade de ferro, 2 cerca viva, 3 bancada, 4 mesa de toalha, 5 telhado de zinco."""
    a = Art(W0, 1300, 4090 + k)
    if k == 0: a.shape(R4(-40, 40, 1840, 130), PDL, 7, sp=False, shades=[(R4(-40, 96, 1840, 130), PDS)]); a.fill(R4(-40, 130, 1840, 640), "#b99a8a", sp=False); [a.shape([(x + 30, 134), (x + 100, 134), (x + 92, 230), (x + 124, 350), (x + 100, 470), (x + 104, 540), (x + 26, 540), (x + 30, 470), (x + 6, 350), (x + 38, 230)], PD, 6, shades=[(R4(x, 130, x + 46, 560), PDS)]) for x in range(-20, 1800, 168)]; a.shape(R4(-40, 536, 1840, 680), PDL, 7, sp=False, shades=[(R4(-40, 620, 1840, 690), PDS)]); a.shape(R4(-40, 676, 1840, 1290), PD, 6, sp=False); [a.shape(R4(x, 760, x + 400, 1290), PDL, 6, sp=False) for x in range(20, 1800, 460)]
    elif k == 1:
        a.fill(R4(-40, 90, 1840, 1300), "#2f5a5c", sp=False); a.shape(R4(-40, 40, 1840, 100), "#33434a", 6, sp=False)
        for x in range(0, 1800, 300): a.ink([(x, 90), (x, 1290)], 22, "#16282c", taper=.1); [(a.ink([(x + 30, y + 20), (x + 150, y + 60), (x + 210, y + 170), (x + 150, y + 250), (x + 90, y + 190), (x + 140, y + 150)], 17, SD), a.ink([(x + 280, y + 380), (x + 170, y + 360), (x + 90, y + 290), (x + 150, y + 240)], 17, SD), a.shape(ell(x + 142, y + 150, 24, 24, 10), SD, 5)) for y in (110, 520, 930)]
    elif k == 2: a.fill(R4(-40, 120, 1840, 1300), VDS, sp=False); [[a.shape(ell(x + (r % 2) * 90, 110 + r * 165, 120, 104, 12), (VD, VDL)[(r + j) % 2], 6, shades=[(ell(x - 40 + (r % 2) * 90, 170 + r * 165, 120, 80, 10), VDS)] + [(ell(x + d + (r % 2) * 90, 90 + e + r * 165, 20, 18, 9), ("#f2a0b0", "#fff6e6")[(j + r) % 2]) for d, e in ((-50, 0), (30, -30), (50, 40))]) for j, x in enumerate(range(-20, 1850, 180))] for r in range(8)]
    elif k == 3: a.shape([(-40, 50), (1840, 40), (1850, 130), (-50, 140)], "#d9a25e", 7, sp=False); a.shape(R4(-40, 136, 1840, 1290), "#b5703c", 6, sp=False); [(a.shape(R4(x, 200, x + 500, 1290), "#c98a4e", 6, sp=False), a.ink([(x + 30, 230), (x + 470, 1260)], 30, "#9a5c30", taper=.1)) for x in (20, 620, 1220)]
    elif k == 4: a.shape([(-40, 50), (1840, 40), (1850, 220), (-50, 230)], W_, 7, sp=False); a.shape(R4(-40, 216, 1840, 1290), "#f0dfd0", 6, sp=False); [a.shape([(x, 210), (x + 75, 300), (x + 150, 210)], W_, 5, sp=False) for x in range(-30, 1830, 150)]; [a.ink([(x, 330), (x + 20, 800), (x, 1280)], 12, "#d0b0a8", .8) for x in range(60, 1800, 210)]
    else: a.shape([(-40, 50), (1840, 40), (1840, 1290), (-40, 1290)], ZN, 7, sp=False); [a.ink([(x, 50), ((x - 900) * 1.5 + 900, 1290)], 12, ZNS) for x in range(0, 1850, 150)]; a.shape(R4(-40, 30, 1840, 76), ZNS, 6, sp=False)
    return a


# ---------- MÁQUINAS ----------
def helice4(f=0):
    a = Art(300, 620, 4200 + f % 3); q = (1, .55, .2)[f % 3]; [a.shape([(150 - 30 * q, 310), (150 - 74 * q, 300 - s * 190), (150, 310 - s * 296), (150 + 74 * q, 300 - s * 180), (150 + 30 * q, 310)], "#b5703c", 7, shades=[(R4(60, 0, 140, 620), "#8a4a28")]) for s in (-1, 1)]; a.shape(ell(150, 310, 34, 34, 12), SD, 6); return a


def _miudo(a, x, y, k=1.0, cor=C["cobS"]):
    """Piloto miúdo: chapéu mole, bigode, gola alta."""
    P = lambda L: [(x + u * k, y + v * k) for u, v in L]; a.shape(P([(-34, 90), (-40, 30), (-20, 4), (20, 4), (40, 30), (34, 90)]), cor, 5); a.shape(P([(-15, 10), (15, 10), (15, -12), (-15, -12)]), W_, 3, sp=False); a.shape([(x + u * k, y + v * k) for u, v in ell(0, -40, 27, 32, 12)], C["skin"], 5); a.ink(P([(-16, -28), (0, -33), (16, -28)]), 7 * k, INK); [a.fill([(x + u * k, y + v * k) for u, v in ell(d, -46, 4, 5, 7)], INK) for d in (-10, 10)]; a.shape(P([(-46, -58), (-20, -66), (-16, -92), (16, -92), (20, -66), (46, -58), (0, -50)]), W_, 5); a.shape(P([(-20, -68), (20, -68), (20, -60), (-20, -60)]), C["red"], 2, sp=False)


def _miuda(a, x, y, k=1.0):
    """Moça miúda: vestido claro, chapéu de flores."""
    P = lambda L: [(x + u * k, y + v * k) for u, v in L]; a.shape(P([(-30, 90), (-36, 34), (-16, 6), (16, 6), (36, 34), (30, 90)]), W_, 5); a.shape(P(ell(0, -46, 36, 38, 12)), C["hair"], 4); a.shape(P(ell(0, -36, 25, 30, 12)), C["skin"], 5); [a.fill(P(ell(d, -42, 4, 5, 7)), INK) for d in (-10, 10)]; a.ink(P([(-9, -22), (0, -19), (9, -23)]), 5, C["red"]); a.shape(P([(-56, -62), (-22, -76), (0, -86), (22, -76), (56, -66), (0, -54)]), PDL, 5); [a.shape(P(ell(d, -76, 9, 9, 8)), c, 3) for d, c in ((-16, "#e0607a"), (2, SD), (18, "#e0607a"))]


def dirigivel(st=0):
    """Dirigível de perfil, bico para a esquerda, 2100x1100. st: 0 cheio, 1 murchando, 2 murcho."""
    a = Art(2100, 1100, 4210 + st); d = (0, 46, 130)[st]; e = (0, 20, 90)[st]
    T = [(50, 310 - e * .4), (240, 190), (560, 104), (1000, 80 + d), (1440, 104 + d * .3), (1800, 190 - e * .6), (2050, 300 - e)]; B = [(1800, 420 - e * .3), (1440, 506 + d * .5), (1000, 530 + d * 1.2), (560, 506 + d * .3), (240, 424)]; top = lambda x: np.interp(x, [p[0] for p in T], [p[1] for p in T]); bot = lambda x: np.interp(x, [p[0] for p in B[::-1]], [p[1] for p in B[::-1]])
    for x0, x1 in ((430, 520), (640, 680), (860, 840), (1080, 1010), (1300, 1180), (1520, 1360), (1680, 1560)): a.ink([(x0, bot(x0) - 20), ((x0 + x1) / 2 + d * .4, (bot(x0) + 800) / 2 + d * .2), (x1, 800)], 5, INK, .9, taper=.1)
    a.shape(T + B, SD, 9, segs=10, shades=[([(40, 360), (600, 400 + d * .4), (1400, 410 + d * .4), (2060, 330), (2060, 800), (40, 800)], SDS), ([(260, 220), (700, 130), (1200, 120 + d), (1100, 190 + d), (600, 200), (300, 270)], SDL, .9)])
    for x in range(300, 1900, 200): t, b = top(x), bot(x); a.ink([(x, t + 8), (x - 26, (t + b) / 2), (x, b - 8)], 5, SDS)
    if st: [a.ink([(x, bot(x) - 40), (x + 40, bot(x) - 110), (x + 20, bot(x) - 190)], 8, SDS) for x in (700, 840, 980, 1120, 1260)]
    a.ink([(330, 800), (1000, 786), (1720, 800)], 12, CQ, taper=.1); a.ink([(330, 804), (560, 900), (1480, 900), (1720, 804)], 12, CQ, taper=.1)
    for j in range(11): x = 420 + j * 118; a.ink([(x, 798), (x + 59, 896)], 7, CQ, taper=.1); a.ink([(x + 118, 798), (x + 59, 896)], 7, CQ, taper=.1)
    a.shape(R4(980, 800, 1140, 900), ZN, 6, sp=False, shades=[(R4(980, 800, 1020, 900), ZNS)]); [a.shape(R4(x, 760, x + 26, 806), FEL, 4, sp=False) for x in (1000, 1044, 1088)]
    a.shape([(1740, 640), (1960, 600), (1980, 860), (1750, 830)], W_, 7, sp=False, shades=[(R4(1730, 760, 2000, 880), PDS)]); a.ink([(1860, 420), (1850, 860)], 8); _miudo(a, 690, 770, 1.05); a.shape([(610, 800), (770, 800), (752, 930), (628, 930)], "#c98a4e", 7, sp=False, shades=[(R4(600, 790, 660, 940), "#8a5a3a")]); [a.ink([(616, y), (764, y)], 5, "#8a5a3a") for y in (830, 862, 894)]
    return a


def nove(p=1):
    """O dirigível pequeno, em forma de ovo. 1200x1000, hélice à parte em (1010,700)."""
    a = Art(1200, 1000, 4220 + p); [a.ink([(x0, 470), (x1, 720)], 5, taper=.1) for x0, x1 in ((260, 360), (420, 470), (600, 620), (780, 800), (930, 900))]; a.shape([(40, 290), (110, 130), (330, 46), (640, 60), (930, 160), (1150, 300), (930, 430), (640, 510), (330, 520), (110, 440)], SD, 9, segs=9, shades=[([(30, 330), (600, 400), (1170, 310), (1170, 600), (30, 600)], SDS), (ell(360, 150, 190, 60, 14, -.1), SDL, .9)]); [a.ink([(x, t), (x - 22, 290), (x, b)], 5, SDS) for x, t, b in ((250, 80, 490), (450, 54, 510), (650, 70, 500), (850, 140, 450))]
    a.ink([(300, 720), (640, 712), (980, 720)], 11, CQ, taper=.1); a.ink([(300, 722), (420, 800), (860, 800), (980, 722)], 11, CQ, taper=.1); [(a.ink([(x, 720), (x + 50, 798)], 6, CQ, taper=.1), a.ink([(x + 100, 720), (x + 50, 798)], 6, CQ, taper=.1)) for x in range(360, 900, 100)]; a.shape([(940, 500), (1100, 470), (1110, 660), (950, 640)], W_, 6, sp=False); a.shape(R4(700, 712, 790, 796), ZN, 5, sp=False)
    p and (_miudo if p == 1 else _miuda)(a, 470, 690, 1.0); a.shape([(396, 716), (544, 716), (528, 830), (412, 830)], "#c98a4e", 7, sp=False, shades=[(R4(390, 700, 440, 840), "#8a5a3a")]); [a.ink([(402, y), (538, y)], 5, "#8a5a3a") for y in (744, 772, 800)]; return a


def bis14():
    """Avião de caixas, nariz para a direita. 1900x1000."""
    a = Art(1900, 1000, 4230)
    def caixa(x, y, w, h, dz=70): a.shape([(x, y), (x + w, y), (x + w + dz, y - 46), (x + dz, y - 46)], W_, 6, sp=False, shades=[(R4(x, y - 30, x + w * .4, y + 4), PD)]); a.shape([(x, y + h), (x + w, y + h), (x + w + dz, y + h - 46), (x + dz, y + h - 46)], W_, 6, sp=False, shades=[(R4(x, y + h - 30, x + w, y + h + 4), PDS)]); [a.ink([(u, y), (u, y + h)], 9, CQ, taper=.1) for u in (x + 6, x + w - 6)]; [a.ink([(u + dz, y - 46), (u + dz, y + h - 46)], 7, CQ, taper=.1) for u in (x + 6, x + w - 6)]
    caixa(160, 300, 360, 260, 90); caixa(430, 250, 300, 260, 60); a.shape([(480, 520), (1500, 470), (1500, 540), (520, 620)], W_, 7, sp=False, shades=[([(480, 580), (1500, 510), (1500, 560), (500, 640)], PDS)]); [a.ink([(x, 510), (x + 60, 600)], 5, CQ) for x in range(760, 1460, 110)]; caixa(1450, 380, 190, 200, 60)
    a.shape([(560, 560), (680, 556), (670, 690), (572, 690)], "#c98a4e", 7, sp=False); _miudo(a, 620, 530, 1.0); [a.ink([(x, 620), (x + d, 800)], 10, CQ, taper=.1) for x, d in ((520, 20), (700, -60))]; a.outline(ell(580, 830, 92, 92, 26), 16, 5); [a.ink([(580, 830), (580 + 84 * math.cos(q), 830 + 84 * math.sin(q))], 5) for q in np.arange(8) * .785]; return a


def libelula():
    """Aviãozinho de bambu, piloto sentado embaixo da asa. 1500x900."""
    a = Art(1500, 900, 4240); a.ink([(480, 470), (1280, 400)], 16, SDS, taper=.1); a.ink([(520, 640), (1280, 410)], 12, SDS, taper=.1); [a.ink([(x, 480 - (x - 480) * .085), (x + 50, 630 - (x - 480) * .29)], 7, SDS) for x in range(600, 1150, 110)]; a.shape([(1160, 300), (1420, 260), (1440, 470), (1180, 480)], W_, 7, sp=False, shades=[(R4(1160, 400, 1450, 490), PDS)]); a.shape([(1230, 180), (1380, 160), (1390, 540), (1260, 560)], W_, 7, sp=False)
    a.shape([(150, 330), (420, 240), (860, 250), (900, 330), (500, 340), (200, 400)], W_, 8, shades=[([(140, 350), (900, 300), (900, 420), (140, 420)], PDS)]); [a.ink([(x, 262 + abs(x - 560) * .05), (x - 30, 350)], 6, SDS) for x in range(280, 860, 90)]; a.shape(R4(440, 370, 560, 440), ZN, 6, sp=False); [a.ink([p, q], 9, CQ, taper=.1) for p, q in (((420, 340), (420, 700)), ((620, 340), (640, 690)), ((420, 640), (640, 640)))]; _miudo(a, 530, 560, 1.0); [(a.outline(ell(x, 740, 76, 76, 24), 15, 5), [a.ink([(x, 740), (x + 70 * math.cos(q), 740 + 70 * math.sin(q))], 5) for q in np.arange(7) * .9]) for x in (430, 650)]; return a


def cesta(w=1):
    """Cesta de vime em primeiro plano, 1300x700, para o piloto em tamanho grande."""
    a = Art(1300, 700, 4250); a.shape([(110, 70), (1190, 60), (1110, 690), (190, 690)], "#c98a4e", 9, sp=False, shades=[(R4(100, 50, 360, 700), "#9a6236")])
    for r in range(7): [a.shape(R4(x + (r % 2) * 62, 130 + r * 82, x + 62 + (r % 2) * 62, 200 + r * 82), "#e0a866" if x > 400 else "#b5783e", 4, sp=False) for x in range(190 + r * 8, 1040 - r * 8, 124)]
    a.shape([(70, 40), (1230, 30), (1240, 120), (60, 130)], "#a86a3a", 9, sp=False); [a.ink([(x, 44), (x + 40, 122)], 9, "#7a4a28") for x in range(100, 1200, 74)]; return a


def torre():
    """Torre de ferro, 900x1800, base em 1780."""
    a = Art(900, 1800, 4260)
    for f in (-1, 1): X = lambda d: 450 + f * d; a.shape([(X(30), 300), (X(60), 800), (X(110), 1160), (X(230), 1480), (X(420), 1780), (X(250), 1780), (X(150), 1560), (X(60), 1240), (X(14), 1000), (X(0), 300)], FE if f > 0 else FES, 7, sp=False); [a.ink([(X(20 + k * 3), 420 + k * 100), (X(58 + k * 4), 490 + k * 100)], 7, FEL if f > 0 else FE) for k in range(7)]; [a.ink([(X(110 + k * 48), 1270 + k * 92), (X(190 + k * 54), 1310 + k * 92)], 8, FEL if f > 0 else FE) for k in range(5)]
    a.ink([(210, 1700), (290, 1560), (450, 1490), (610, 1560), (690, 1700)], 22, FE, taper=.1); [a.shape(R4(450 - w, y, 450 + w, y + h), FEL, 7, sp=False, shades=[(R4(450 - w, y, 450 - w * .5, y + h), FES)]) for w, y, h in ((250, 1440, 56), (140, 1130, 46), (52, 270, 40))]; a.shape([(420, 272), (430, 200), (450, 180), (470, 200), (480, 272)], FE, 6, sp=False); a.ink([(450, 190), (450, 40)], 12); a.shape([(454, 50), (560, 74), (454, 104)], C["red"], 5, sp=False); return a


def telhado():
    """Hotel visto de lado, com o telhado que fura o balão. 1500x1300."""
    a = Art(1500, 1300, 4270); _predio(a, 60, 1380, 420, 1290, "#f6d7b8", "#d8a888", 7, None, 40); a.shape(R4(420, 440, 1080, 540), AZ, 7, sp=False); txt(a, "HOTEL", 750, 520, 88, W_, 0, 24); return a


def castanheira(l=0):
    """Árvore enorme; l=1 só a copa da frente, para esconder a cesta. 1700x1700."""
    a = Art(1700, 1700 if not l else 800, 4280 + l)
    if not l: a.shape([(740, 1700), (780, 1200), (700, 900), (860, 1000), (900, 860), (960, 1010), (1080, 920), (970, 1200), (1000, 1700)], FES, 9, shades=[(R4(880, 800, 1100, 1700), FE)]); L = ((300, 760, 260), (1400, 760, 270), (500, 480, 280), (1220, 480, 280), (850, 340, 320), (850, 760, 330), (560, 860, 250), (1150, 870, 250))
    else: L = ((260, 480, 250), (1440, 470, 260), (640, 520, 270), (1080, 520, 270))
    for j, (x, y, r) in enumerate(L): a.shape(ell(x, y, r, r * .86, 15), (VD, VDL)[j % 2], 9, shades=[(ell(x - r * .3, y + r * .5, r, r * .7, 12), VDS)]); [a.shape(ell(x + r * .6 * math.cos(q), y + r * .45 * math.sin(q), 26, 26, 9), "#a8c43c", 5) for q in (.4, 2.3, 4.4)]
    return a


# ---------- OBJETOS ----------
def placa(t="1901", sub="PARIS"):
    """Placa de rua esmaltada, 1100x760: a data do episódio."""
    a = Art(1100, 760, 4300); a.shape([(30, 60), (1070, 40), (1080, 720), (24, 730)], "#2f7a5a", 10, sp=False); a.shape([(70, 100), (1030, 84), (1040, 680), (64, 690)], AZ, 7, sp=False, shades=[(R4(40, 80, 260, 700), AZS)]); [a.shape(ell(x, y, 15, 15, 9), W_, 4) for x, y in ((106, 134), (996, 124), (1004, 642), (104, 650))]
    z = min((320 if t != t.replace("Í", "") else 400) if sub else 440, int(880 / (.6 * len(t)))); txt(a, t, 550, 420 if sub else 500, z, W_, -1, 0); sub and txt(a, sub, 552, 590, min(130, int(860 / (.68 * len(sub)))), SDL, -1, 4); return a


def cartaz(*L):
    """Cartaz de rua belle époque. Linhas: TEXTO|corpo|cor (v vermelho, a azul, o ouro)."""
    a = Art(1200, 1100, 4310); a.shape([(40, 40), (1150, 26), (1164, 1060), (30, 1074)], W_, 9, sp=False, shades=[(R4(20, 20, 140, 1080), "#ead9c0")]); a.shape(R4(90, 90, 1110, 1010), "#fbe9c4", 7, sp=False); [a.shape(ell(x, y, 54, 54, 14), SD, 6) for x in (100, 1100) for y in (100, 1000)]; Q = [q.split("|") for q in L]; tot = sum(int(q[1]) for q in Q) * 1.12; y = 540 - tot / 2
    for t, z, c in Q: z = int(z); z2 = min(z, int(920 / (.62 * len(t)))); y += z * 1.12; txt(a, t, 600, y - z * .2, z2, dict(v=C["red"], a=AZ, o=SDS)[c], -1, 0)
    return a


def crono(seg=0, txt_=""):
    """Cronômetro de bolso de 30 minutos, 900x1060. seg = segundos corridos."""
    a = Art(900, 1060, 4320); a.outline(ell(450, 84, 66, 60, 20), 18, 5, SDS); a.shape(R4(410, 120, 490, 200), SD, 7, sp=False); a.shape(ell(450, 610, 400, 400, 40), SD, 10, shades=[(ell(330, 700, 400, 400, 30), SDS)]); a.shape(ell(450, 610, 340, 340, 40), W_, 8)
    for k in range(30): q = k * math.tau / 30 - math.pi / 2; r = 280 if k % 5 == 0 else 304; a.ink([(450 + r * math.cos(q), 610 + r * math.sin(q)), (450 + 326 * math.cos(q), 610 + 326 * math.sin(q))], 11 if k % 5 == 0 else 6); k % 5 == 0 and txt(a, str(k or 30), 450 + 236 * math.cos(q), 636 + 236 * math.sin(q), 74, INK, 0, 0)
    q = seg / 1800 * math.tau; a.shape([(450, 610)] + [(450 + 190 * math.cos(u - math.pi / 2), 610 + 190 * math.sin(u - math.pi / 2)) for u in np.linspace(0, min(q, 6.28), 40)], "#f2a08a" if seg <= 1800 else C["red"], 0, sp=False); q -= math.pi / 2; a.ink([(450, 610), (450 + 270 * math.cos(q), 610 + 270 * math.sin(q))], 24, C["red"], taper=.2); a.shape(ell(450, 610, 32, 32, 12), SD, 6)
    if txt_: a.shape([(150, 760), (750, 752), (756, 900), (146, 908)], AZ, 7, sp=False); txt(a, txt_, 450, 872, 112, W_, -1, 2)
    return a


def notas4(k=0):
    """Maço de francos, 520x360."""
    a = Art(520, 360, 4330 + k)
    for r in range(5): a.shape([(40 + r * 6, 300 - r * 44), (400 + r * 6, 290 - r * 44), (480 - r * 4, 220 - r * 40), (120 + r * 6, 230 - r * 42)], ("#a8c8b0", "#8fb4a0")[r % 2], 6, sp=False)
    a.shape([(200, 290), (262, 288), (350, 62), (292, 64)], W_, 5, sp=False); txt(a, "100", 210, 112, 62, AZ, -4, 0); return a


def carta():
    """Carta do Brasil, 1000x900."""
    a = Art(1000, 900, 4340); a.shape([(80, 40), (900, 20), (930, 850), (60, 870)], W_, 8, sp=False, shades=[(R4(60, 20, 190, 880), "#ead9c0")]); txt(a, "MEU CARO ALBERTO,", 490, 170, 74, AZ, -1, 0)
    for r in range(4): a.ink([(170, 260 + r * 64), (380, 250 + r * 64), (620, 268 + r * 64), (820 - 50 * (r % 2), 254 + r * 64)], 9, "#5b6a9a", .8)
    txt(a, "HOMEM VOA!", 490, 640, 128, C["red"], -3, 0); txt(a, "PEDRO", 680, 790, 84, AZ, -6, 0); a.shape(ell(230, 760, 62, 62, 14), C["red"], 6); return a


def envelope():
    a = Art(900, 600, 4345); a.shape([(30, 50), (870, 40), (880, 560), (24, 566)], "#f6e6c4", 9, sp=False, shades=[(R4(20, 420, 890, 580), "#e0c89a")]); a.ink([(36, 56), (450, 330), (866, 48)], 9); a.shape(R4(680, 90, 820, 250), "#5f9e62", 6, sp=False); a.shape(ell(750, 170, 40, 40, 13), SD, 5); txt(a, "BRASIL", 300, 500, 96, AZ, -2, 4); return a


def medalha():
    a = Art(700, 900, 4350); a.ink([(90, 30), (350, 330), (610, 30)], 24, SD, taper=.1); a.shape(ell(350, 590, 260, 260, 34), SD, 10, shades=[(ell(260, 660, 260, 260, 26), SDS)]); a.shape(ell(350, 590, 196, 196, 30), SDL, 7); a.shape([(322, 440), (378, 440), (378, 540), (470, 540), (470, 596), (378, 596), (378, 740), (322, 740), (322, 596), (230, 596), (230, 540), (322, 540)], SDS, 6, sp=False); return a


def chapeu4():
    """Chapéu de palha mole, 900x520."""
    a = Art(900, 520, 4360); a.shape([(30, 350), (240, 300), (450, 300), (660, 300), (870, 340), (700, 440), (450, 470), (200, 440)], W_, 9, shades=[(R4(20, 380, 880, 480), PDS)]); a.shape([(230, 330), (240, 150), (340, 70), (450, 104), (560, 66), (660, 150), (672, 330), (450, 372)], W_, 9, shades=[(R4(220, 60, 360, 380), PDS)]); a.shape([(232, 268), (450, 308), (670, 268), (672, 330), (450, 372), (230, 330)], C["red"], 6); return a


def valvula():
    """Válvula com mola fraca, 800x800."""
    a = Art(800, 800, 4370); a.shape(ell(400, 640, 300, 110, 28), SD, 9, shades=[(ell(400, 690, 300, 80, 24), SDS)]); a.shape(ell(400, 620, 210, 70, 24), "#4a3a2a", 7); a.ink([(400, 610), (300, 560), (500, 510), (296, 452), (506, 400), (300, 346), (480, 300)], 30, ZN, taper=.12); a.shape(ell(400, 240, 240, 84, 24, -.16), FEL, 9, shades=[(ell(400, 280, 240, 60, 20, -.16), FE)]); a.shape(ell(400, 206, 50, 30, 12, -.16), SD, 6); return a


def motor4():
    """Motor com boca de fogo, 900x800; a labareda é à parte."""
    a = Art(900, 800, 4380); a.shape(R4(160, 420, 720, 700), ZN, 9, sp=False, shades=[(R4(160, 420, 320, 700), ZNS)]); [(a.shape(R4(x, 200, x + 120, 430), FEL, 8, sp=False, shades=[(R4(x, 200, x + 40, 430), FE)]), [a.ink([(x - 8, y), (x + 128, y)], 10, FES) for y in range(230, 420, 38)]) for x in (200, 380, 560)]; a.shape(ell(440, 560, 110, 110, 20), SD, 8); a.shape(ell(440, 560, 44, 44, 14), FES, 6); a.shape(R4(700, 500, 860, 570), FES, 7, sp=False); a.shape(R4(120, 690, 780, 760), CQ, 8, sp=False); return a


def mesao():
    """Mesa de pernas compridíssimas com duas cadeiras iguais. 1900x1900, tampo em 640."""
    a = Art(1900, 1900, 4390)
    for x in (560, 1290): a.shape([(x, 690), (x + 50, 690), (x + 44, 1880), (x + 6, 1880)], CQ, 7, sp=False, shades=[(R4(x, 680, x + 18, 1890), FES)])
    a.ink([(590, 1500), (1310, 1500)], 26, CQ, taper=.1)
    for f, x in ((1, 150), (-1, 1750)): X = lambda d: x + f * d; a.shape([(X(0), 300), (X(46), 300), (X(60), 860), (X(300), 860), (X(300), 920), (X(14), 920)], "#b5484f", 8, sp=False); [a.shape([(X(d), 918), (X(d + 42), 918), (X(d + 36), 1880), (X(d + 6), 1880)], CQ, 7, sp=False) for d in (20, 250)]; [a.ink([(X(40), y), (X(276), y)], 20, CQ, taper=.1) for y in (1180, 1560)]
    a.shape([(430, 610), (1470, 600), (1480, 690), (420, 700)], W_, 9, sp=False); [a.shape([(u, 690), (u + 65, 790), (u + 130, 690)], W_, 6, sp=False) for u in range(430, 1440, 130)]; return a


def escadinha(n=5):
    """Escada de armar, 700x1300."""
    a = Art(700, 1300, 4400); a.ink([(470, 60), (640, 1280)], 30, FES, taper=.1); [a.shape([(p, 1280), (p + 44, 1280), (p + 44 + q, 50), (p + q, 50)], CQ, 7, sp=False) for p, q in ((40, 260), (400, 60))]; [a.shape([(74 + k * 42, 1130 - k * 180), (434 + k * 9, 1130 - k * 180), (434 + k * 9, 1172 - k * 180), (66 + k * 42, 1172 - k * 180)], "#c98a4e", 7, sp=False) for k in range(6)]; return a


def meiodeg():
    """Escada de degraus recortados, vista de frente: um pé por vez. 1100x1400."""
    a = Art(1100, 1400, 4410)
    for k in range(6): y = 1230 - k * 200; L = k % 2; a.shape([(140 + k * 12, y + 150), (960 - k * 12, y + 150), (960 - k * 12, y), (140 + k * 12, y)], ("#b5703c", "#a5623a")[L], 7, sp=False); x = (556, 960 - k * 12) if not L else (140 + k * 12, 544); a.shape([(x[0], y), (x[1], y), (x[1] - 6, y - 52), (x[0] + 6, y - 52)], "#e6b070", 8, sp=False)
    [a.shape([(x, 1390), (x + 70, 1390), (x + 70 + d, 20), (x + d, 20)], CQ, 8, sp=False) for x, d in ((60, 74), (970, -74))]; return a


def casinha():
    """Chalé branco de telhado vermelho no barranco, escada na frente. 1300x1300."""
    a = Art(1300, 1300, 4420); a.shape([(120, 900), (1180, 860), (1240, 1290), (60, 1290)], "#a58a80", 8, sp=False); [a.ink([(x, 940), (x - 30, 1280)], 6, "#7a6260") for x in range(200, 1200, 110)]; a.shape(R4(250, 480, 1050, 900), W_, 8, sp=False, shades=[(R4(250, 480, 420, 900), "#d8cbc0")]); a.shape([(160, 500), (400, 190), (900, 190), (1140, 500)], "#b5484f", 9, sp=False, shades=[([(160, 500), (400, 190), (540, 190), (340, 500)], "#8a2f3c")]); a.shape([(540, 420), (650, 250), (760, 420)], W_, 7, sp=False); a.shape(ell(650, 372, 30, 30, 12), "#3a5a8a", 5)
    for x in (320, 520, 870): a.shape(R4(x, 600, x + 110, 760), "#3a7a8a", 6, sp=False); a.ink([(x + 55, 604), (x + 55, 756)], 6, W_); a.ink([(x + 4, 680), (x + 106, 680)], 6, W_)
    a.shape(R4(700, 590, 820, 900), "#8a3a3a", 7, sp=False); [a.shape(R4(690 - k * 6 if k % 2 else 756, 900 + k * 54, 752 if k % 2 else 832 + k * 6, 952 + k * 54), "#e6b070", 6, sp=False) for k in range(7)]; return a


def chuveiro():
    """Balde de chuveiro com fogareiro a álcool, 800x1100."""
    a = Art(800, 1100, 4430); a.ink([(400, 20), (400, 200)], 24, FES, taper=.1); a.shape([(190, 190), (610, 190), (580, 500), (220, 500)], ZN, 9, sp=False, shades=[(R4(180, 180, 320, 510), ZNS)]); a.shape(ell(400, 192, 212, 46, 22), ZNS, 7); a.shape([(330, 498), (470, 498), (540, 600), (260, 600)], SD, 8, sp=False); a.shape(ell(400, 600, 146, 30, 20), SDS, 7); a.shape(R4(640, 420, 760, 520), C["red"], 7, sp=False); a.ink([(600, 400), (700, 420)], 14, FES); return a


def gota4(): a = Art(60, 120, 4435); a.shape([(30, 6), (48, 66), (30, 112), (12, 66)], "#9fd0ea", 4); return a


def panela():
    """Bandeja de hotel com tampa, 900x560."""
    a = Art(900, 560, 4440); a.shape(ell(450, 440, 410, 76, 28), ZN, 9, shades=[(ell(450, 480, 410, 50, 24), ZNS)]); a.shape([(130, 410), (180, 220), (330, 110), (450, 90), (570, 110), (720, 220), (770, 410), (450, 460)], "#c4cce0", 9, shades=[([(100, 80), (330, 80), (250, 300), (330, 480), (100, 480)], ZN), (ell(590, 230, 40, 70, 12, -.5), W_, .9)]); a.shape(ell(450, 74, 40, 34, 12), SD, 7); return a


def cestinha():
    """Cesta de almoço com toalha xadrez, 800x760."""
    a = Art(800, 760, 4450); a.outline(ell(400, 300, 270, 270, 30), 30, 5, CQ); a.shape(R4(500, 90, 580, 380), "#356b4c", 7, sp=False); a.shape(R4(520, 40, 560, 100), "#c98a4e", 5, sp=False); a.shape([(190, 330), (240, 200), (430, 180), (470, 330)], "#e6a85a", 8, shades=[(R4(180, 280, 480, 340), "#b5703c")]); [a.ink([(260 + k * 56, 216), (290 + k * 50, 270)], 9, "#b5703c") for k in range(3)]; a.shape([(90, 340), (710, 330), (640, 720), (160, 720)], "#c98a4e", 9, sp=False, shades=[(R4(80, 320, 260, 730), "#9a6236")]); a.shape([(70, 310), (730, 300), (690, 440), (560, 400), (420, 470), (270, 400), (110, 440)], W_, 7, sp=False, shades=[(R4(x, 290, x + 44, 480), C["red"], .85) for x in range(90, 740, 92)]); return a


def bici():
    """Bicicleta com homem de bigode e chapéu acenando um lenço. 1100x1200."""
    a = Art(1100, 1200, 4460)
    for x in (250, 830): a.outline(ell(x, 940, 190, 190, 34), 20, 5); [a.ink([(x, 940), (x + 180 * math.cos(q), 940 + 180 * math.sin(q))], 4, FES) for q in np.arange(10) * .628]
    [a.ink(q, 20, C["red"], taper=.1) for q in ([(250, 940), (430, 660), (730, 660)], [(430, 660), (510, 950), (730, 660)], [(250, 940), (510, 950)], [(700, 560), (740, 680), (830, 940)])]; a.ink([(640, 566), (730, 560), (790, 600)], 18, taper=.1); a.shape(ell(420, 620, 80, 28, 12), FES, 6)
    tube(a, [(430, 580), (600, 720), (520, 900)], [110, 90, 64], C["cobS"], "#141b48", 7); a.shape([(480, 890), (610, 900), (620, 950), (480, 950)], FES, 6); a.shape([(350, 600), (370, 400), (440, 300), (560, 310), (580, 440), (510, 620)], C["cob"], 8, shades=[(R4(340, 290, 430, 640), C["cobS"])]); tube(a, [(540, 370), (640, 500), (740, 560)], [84, 70, 54], C["cob"], C["cobS"], 7); tube(a, [(470, 360), (300, 300), (250, 150)], [84, 70, 54], C["cob"], C["cobS"], 7); a.shape(ell(246, 130, 34, 34, 10), C["skin"], 6); a.shape([(240, 120), (150, 60), (60, 110), (30, 40), (150, 10), (260, 80)], W_, 7)
    a.shape(R4(470, 250, 560, 320), W_, 6, sp=False); a.shape(ell(530, 180, 84, 96, 16), C["skin"], 8, shades=[(ell(480, 200, 60, 90, 12), C["skinS"])]); a.ink([(520, 226), (570, 212), (620, 230)], 18); [a.fill(ell(x, 170, 9, 11, 8), INK) for x in (552, 592)]; a.shape([(390, 128), (470, 110), (480, 40), (590, 40), (610, 106), (690, 124), (540, 150)], W_, 8); a.shape([(476, 88), (604, 86), (608, 110), (474, 112)], C["red"], 4, sp=False); return a


def pomba(k=0):
    a = Art(700, 560, 4470 + k); u = (-1, .5)[k % 2]; a.shape([(60, 330), (190, 270), (360, 240), (470, 210), (540, 180), (600, 210), (590, 270), (520, 360), (380, 420), (210, 400)], "#c4cce0", 8, shades=[(R4(40, 340, 620, 440), ZN)]); a.shape([(600, 210), (668, 236), (596, 250)], SD, 6, sp=False); a.fill(ell(560, 214, 10, 12, 8), INK); a.shape([(60, 330), (4, 260), (20, 380), (120, 380)], ZN, 6); a.shape([(280, 300), (240, 300 + u * 130), (330, 300 + u * 230), (420, 300 + u * 120), (440, 290)], W_, 8, shades=[(ell(290, 300 + u * 120, 50, 110, 10), "#c4cce0")]); return a


def abelha(k=0):
    a = Art(620, 520, 4480 + k); u = (0, 40)[k % 2]; [a.shape(ell(x, 150 + u, 84, 120 - u, 14, r), "#d8ecf4", 7) for x, r in ((250, -.4), (350, .4))]; Q = a.shape(ell(310, 320, 210, 130, 22), SD, 9, shades=[(R4(x, 180, x + 56, 460), INK) for x in (190, 300, 410)]); a.shape(ell(510, 310, 82, 86, 16), SDL, 8); [a.fill(ell(x, 296, 11, 14, 8), INK) for x in (500, 544)]; a.ink([(490, 340), (520, 356), (552, 338)], 8); [a.ink([(x, 236), (x + 20, 180)], 8) for x in (500, 536)]; return a


def cao(k=0):
    """Vira-lata de orelhas abertas, flutuando desconfiado. 900x700."""
    a = Art(900, 700, 4490 + k); t = "#d9934e"; [a.shape([(x, 440), (x + 60, 440), (x + 50 + 16 * (k % 2), 620), (x + 90, 650), (x, 650)], "#b5703c" if j % 2 else t, 7) for j, x in enumerate((230, 300, 480, 550))]; a.shape([(180, 300), (420, 270), (620, 300), (640, 440), (560, 500), (260, 500), (170, 420)], t, 9, shades=[(R4(160, 420, 650, 510), "#b5703c"), (ell(420, 320, 80, 50, 12), W_)]); a.ink([(190, 330), (90, 280), (70, 170 + 40 * (k % 2))], 38, t); a.ink([(190, 330), (90, 280), (70, 170 + 40 * (k % 2))], 8); a.shape([(560, 240), (640, 150), (760, 160), (820, 260), (850, 330), (770, 390), (640, 390)], t, 9, shades=[(ell(790, 330, 70, 50, 12), W_)]); u = (-60, 40)[k % 2]; a.shape([(640, 180), (560, 150 + u), (470, 190 + u), (560, 260)], "#8a4a28", 8); a.shape(ell(846, 312, 24, 20, 10), INK, 4); [(a.shape(ell(x, 236, 26, 30, 12), W_, 5), a.fill(ell(x + 5, 242, 8, 9, 8), INK)) for x in (700, 764)]; a.ink([(740, 360), (790, 352), (830, 362)], 9); return a


def livro(t="MEUS BALÕES"):
    a = Art(820, 1000, 4500); a.shape([(70, 50), (730, 30), (760, 950), (80, 970)], "#a5485a", 10, sp=False, shades=[(R4(60, 30, 180, 980), "#7f2f46")]); a.shape([(200, 130), (680, 118), (690, 400), (204, 410)], W_, 7, sp=False); [txt(a, q, 446, 250 + 110 * k, 104, "#7f2f46", -1, 0) for k, q in enumerate(t.split())]; a.shape(ell(450, 640, 190, 90, 22), SD, 8); a.shape(R4(420, 750, 480, 800), "#c98a4e", 6, sp=False); [a.ink([(x, 710), (450, 754)], 5) for x in (380, 520)]; return a


def silhueta():
    """Retrato sem nome: silhueta com interrogação, moldura oval. 800x1000."""
    a = Art(800, 1000, 4510); a.shape(ell(400, 500, 360, 460, 40), SD, 10, shades=[(ell(310, 560, 360, 460, 30), SDS)]); Q = a.shape(ell(400, 500, 290, 384, 36), "#bcd8e4", 8); a.group(a.clip(Q)); a.shape([(120, 900), (200, 700), (340, 640), (460, 640), (600, 700), (690, 900)], "#35406e", 7); a.shape(ell(400, 470, 130, 160, 18), "#35406e", 7); a.shape(ell(400, 330, 210, 90, 18), "#35406e", 7); a.end(); txt(a, "?", 400, 560, 260, W_, 0, 0); return a


def saco(k=0):
    """Saco de papel: 0 cheio, 1 estourado."""
    a = Art(700, 800, 4520 + k)
    if not k: a.shape([(180, 300), (90, 420), (110, 690), (220, 770), (480, 770), (600, 680), (610, 420), (520, 300), (440, 230), (470, 110), (350, 140), (230, 110), (260, 230)], "#d9a870", 10, shades=[([(60, 260), (260, 260), (220, 780), (60, 780)], "#b07a4a")]); a.ink([(240, 236), (350, 250), (460, 236)], 14, CQ)
    else: [a.shape([(350 + 90 * math.cos(q), 400 + 90 * math.sin(q)), (350 + 340 * math.cos(q - .22), 400 + 340 * math.sin(q - .22)), (350 + 270 * math.cos(q), 400 + 270 * math.sin(q)), (350 + 330 * math.cos(q + .22), 400 + 330 * math.sin(q + .22))], ("#d9a870", "#b07a4a", SD)[j % 3], 7, sp=False) for j, q in enumerate(np.arange(9) * .698)]; txt(a, "BUM!", 350, 460, 210, C["red"], -6, 0)
    return a


def jornal4(*L):
    a = Art(960, 1100, 4530); a.n = 50; a.shape([(40, 30), (916, 20), (926, 1070), (30, 1080)], W_, 8, sp=False, shades=[(R4(0, 0, 150, 1100), "#e0d4cc")]); txt(a, "JORNAL DO DIA", 480, 124, 84, INK, 0, 6); a.ink([(70, 158), (480, 152), (890, 158)], 6); [txt(a, p, 480, 280 + k * 116, min(118, int(1360 / len(p))), C["red"], 0, 0) for k, p in enumerate(L)]; y = 330 + 116 * (len(L) - 1); a.shape(R4(80, y, 880, y + 400), MA["dia"][0], 6, sp=False); b = dirigivel(0); a.raw(f'<g transform="translate(110,{y + 30}) scale(.35)">'); a.b += b.b; a.raw("</g>"); [a.ink([(86 + c * 272, y + 450 + r * 32), (320 + c * 272, y + 450 + r * 32)], 7, "#b9aeb8") for c in range(3) for r in range(int((1040 - y - 440) / 32))]; return a


# ---------- GENTE ----------
CAST = dict(alberto=("terno", "cob", .9, "claro"), milionario=("terno", "hair", 1.16, "claro"), juiz=("terno", "cobL", 1.0, "claro"), bombeiro=("farda", "cob", 1.06, "claro"), mecanico=("suspensorio", "red", 1.02, "moreno"), aida=("vestido", "cream", .8, "claro"), mae=("vestido", "gold", .98, "claro"),
            princesa=("vestido", "red", .92, "claro"), menino=("camisa", "cream", .76, "claro"), moleque=("listra", "cob", .8, "escuro"), ruivo=("suspensorio", "gold", .84, "claro"), menina=("vestido", "cobL", .76, "moreno"), convidado=("terno", "gold", .94, "escuro"))


def _gola(a): a.shape([(420, 800), (500, 826), (580, 800), (588, 900), (500, 924), (412, 900)], W_, 5, sp=False)


def _panama(a, y=330, w=1.0):
    X = lambda d: 500 + d * w; a.shape([(X(-360), y + 40), (X(-210), y - 26), (X(0), y - 16), (X(210), y - 26), (X(360), y + 30), (X(230), y + 84), (X(0), y + 70), (X(-230), y + 90)], W_, 7, shades=[(R4(X(-370), y + 20, X(360), y + 100), PDS)]); a.shape([(X(-200), y + 20), (X(-190), y - 150), (X(-90), y - 220), (X(0), y - 178), (X(90), y - 222), (X(190), y - 150), (X(202), y + 20), (X(0), y + 44)], W_, 7, shades=[(R4(X(-210), y - 230, X(-70), y + 50), PDS)]); a.shape([(X(-199), y - 40), (X(0), y - 14), (X(200), y - 40), (X(203), y + 22), (X(0), y + 46), (X(-202), y + 22)], C["red"], 5)


def cab(who, expr):
    """Cabeças 1000x1200, pescoço em (500,860)."""
    tom(CAST[who][3]); e = dict(lid=.4, brow=(0, 0), look=(0, 0), drop=0, mouth="fechada", pup=11, shock=0); e.update(EX[expr]); a = Art(1000, 1200, 4600 + len(who)); D = e["drop"]; J = lambda P, h=640: [(x, y + D * ease((y - h + 15) / 120)) for x, y in P]; nz = NZ[CAST[who][3]]
    if who == "alberto":  # miúdo, queixo fino, bigode aparado, gola altíssima, palha mole
        _gola(a); orelha(a, 330, 530, -1, 1.05, True); orelha(a, 670, 530, 1, 1.05); a.seed(2); massa(a, J([(500, 260), (630, 280), (684, 410), (670, 580), (620, 730), (550, 840), (500, 856), (450, 840), (380, 730), (330, 580), (316, 410), (370, 280)]), J([(600, 630), (648, 600), (626, 700), (590, 710)])); olhos(a, e, (416, 584), 520, 39); sobr(a, e, (412, 588), 442, 50, 10); boca(a, e, 500, 752, 56); a.shape([(480, 520), (520, 520), (552, 626), (500, 662), (448, 626)], nz, 5)
        [a.shape([(500, 676), (500 + 60 * s, 668), (500 + 132 * s, 700), (500 + 110 * s, 726), (500 + 40 * s, 714)], C["hair"], 4) for s in (-1, 1)]; [a.shape([(500 + 172 * s, 380), (500 + 196 * s, 380), (500 + 184 * s, 520), (500 + 162 * s, 500)], C["hair"], 3) for s in (-1, 1)]; _panama(a, 340)
    elif who == "milionario":  # balão humano: cara redonda, barba em pá, chapéu-coco
        orelha(a, 244, 540, -1, 1, True); orelha(a, 756, 540, 1, 1); a.seed(4); massa(a, J([(500, 270), (680, 290), (768, 440), (770, 640), (680, 820), (500, 870), (320, 820), (230, 640), (232, 440), (320, 290)]), J([(650, 620), (740, 600), (720, 700), (660, 710)])); a.shape(J([(232, 590), (330, 670), (500, 690), (670, 670), (768, 590), (790, 800), (680, 980), (500, 1030), (320, 980), (210, 800)]), "#6b3626", 6, shades=[(J([(200, 560), (380, 660), (380, 1040), (200, 1040)]), "#4a2418")]); olhos(a, e, (404, 596), 510, 37); sobr(a, e, (400, 600), 430, 60, 16, "#6b3626"); boca(a, e, 500, 790, 72); a.shape(ell(500, 620, 60, 50, 13), nz, 5); [a.shape([(500, 700), (500 + 90 * s, 680), (500 + 190 * s, 720), (500 + 90 * s, 750)], "#4a2418", 4) for s in (-1, 1)]
        a.shape([(220, 380), (500, 340), (780, 380), (740, 430), (500, 410), (260, 430)], "#33252a", 7); a.shape([(280, 376), (290, 230), (400, 130), (600, 130), (710, 230), (720, 376), (500, 396)], "#33252a", 7, shades=[(R4(270, 120, 430, 400), C["hair"])]); a.shape([(282, 316), (500, 340), (718, 316), (720, 376), (500, 398), (280, 376)], SD, 5)
    elif who == "juiz":  # comprido, barba branca bifurcada, pincenê, cartola clara
        orelha(a, 342, 520, -1, 1, True); orelha(a, 658, 520, 1, 1); a.seed(6); massa(a, J([(500, 260), (620, 280), (668, 400), (656, 580), (620, 740), (500, 860), (380, 740), (344, 580), (332, 400), (380, 280)])); [a.shape(J([(500, 720), (500 + 120 * s, 640), (500 + 164 * s, 720), (500 + 150 * s, 900), (500 + 90 * s, 1040), (500 + 20 * s, 860)]), "#e4e0ea", 6, shades=[(J([(500 + 90 * s, 640), (500 + 180 * s, 640), (500 + 160 * s, 1040), (500 + 90 * s, 1040)]), "#b0aac4")]) for s in (-1, 1)]; olhos(a, e, (422, 578), 500, 34); sobr(a, e, (418, 582), 420, 54, 15, "#b0aac4"); boca(a, e, 500, 760, 54); [a.outline(ell(500 + 78 * s, 504, 60, 58, 30), 9, 5, SDS) for s in (-1, 1)]; a.ink([(480, 500), (500, 490), (520, 500)], 8, SDS); a.shape([(482, 520), (518, 520), (550, 630), (500, 672), (450, 630)], nz, 5)
        a.shape([(350, 330), (330, 20), (500, -6), (670, 20), (650, 330), (500, 350)], "#a8a4bc", 7, sp=False, shades=[(R4(320, 0, 430, 350), "#7d7a98")]); a.shape([(240, 330), (500, 300), (760, 330), (710, 386), (500, 398), (290, 386)], "#a8a4bc", 7); a.shape([(346, 244), (500, 264), (654, 244), (652, 308), (500, 326), (348, 308)], "#33252a", 5)
    elif who == "bombeiro":  # quadradão, bigodes de guidão, capacete de latão com crista
        orelha(a, 262, 540, -1, 1, True); orelha(a, 738, 540, 1, 1); a.seed(8); massa(a, J([(500, 300), (680, 310), (738, 430), (736, 640), (720, 790), (610, 880), (390, 880), (280, 790), (264, 640), (262, 430), (320, 310)]), J([(640, 610), (710, 600), (696, 700), (650, 710)])); olhos(a, e, (406, 594), 530, 36); sobr(a, e, (402, 598), 456, 60, 15, "#3a2018"); boca(a, e, 500, 776, 72); a.shape([(470, 530), (530, 530), (574, 630), (500, 680), (426, 630)], nz, 5); [a.shape([(500, 690), (500 + 100 * s, 680), (500 + 200 * s, 720), (500 + 250 * s, 650), (500 + 262 * s, 740), (500 + 150 * s, 780), (500 + 30 * s, 740)], "#3a2018", 5) for s in (-1, 1)]
        a.shape([(210, 430), (500, 376), (790, 430), (810, 480), (500, 440), (190, 480)], SDS, 7); a.shape([(256, 424), (270, 270), (380, 170), (620, 170), (730, 270), (744, 424), (500, 384)], SD, 7, shades=[(R4(240, 160, 400, 430), SDS), (ell(620, 250, 50, 70, 12, -.4), SDL)]); a.shape([(460, 380), (440, 200), (470, 90), (530, 90), (560, 200), (540, 380)], SDL, 7); a.shape(ell(500, 320, 52, 56, 14), C["red"], 6)
    elif who == "mecanico":  # boné chato, cavanhaque, graxa
        orelha(a, 300, 540, -1, 1, True); orelha(a, 700, 540, 1, 1); a.seed(10); massa(a, J([(500, 280), (640, 300), (706, 430), (700, 620), (640, 780), (500, 870), (360, 780), (300, 620), (294, 430), (360, 300)]), J([(620, 630), (680, 610), (660, 710), (616, 716)])); olhos(a, e, (410, 590), 520, 37); sobr(a, e, (406, 594), 440, 58, 13); boca(a, e, 500, 760, 66); a.shape([(476, 520), (524, 520), (572, 620), (500, 670), (428, 620)], nz, 5); a.shape(J([(440, 820), (500, 800), (560, 820), (530, 910), (500, 930), (470, 910)]), C["hair"], 4); [a.fill(ell(x, y, 40, 15, 9, r), "#2a1a20", .5) for x, y, r in ((340, 620, .5), (640, 720, -.5))]; a.shape([(262, 400), (280, 260), (400, 190), (620, 190), (730, 270), (760, 390), (500, 360)], "#4f6fa8", 7, shades=[(R4(250, 180, 420, 410), "#35508a")]); a.shape([(290, 396), (500, 356), (720, 388), (790, 450), (500, 430), (250, 450)], "#35508a", 6)
    elif who == "aida":  # rosto de coração, coque alto escuro, chapéu largo com flores, sardas
        a.seed(12); a.shape([(300, 640), (260, 460), (320, 300), (500, 230), (680, 300), (740, 460), (700, 640), (620, 700), (380, 700)], C["hair"], 6); orelha(a, 330, 570, -1, .8, True); orelha(a, 670, 570, 1, .8); massa(a, J([(500, 340), (630, 350), (690, 470), (664, 620), (590, 770), (500, 850), (410, 770), (336, 620), (310, 470), (370, 350)]), J([(604, 650), (656, 620), (636, 710), (596, 716)])); a.shape([(306, 500), (330, 350), (440, 300), (500, 360), (560, 300), (670, 350), (694, 500), (600, 410), (500, 390), (400, 410)], C["hair"], 6); olhos(a, e, (420, 580), 560, 42, 6); sobr(a, e, (416, 584), 474, 46, 7); boca(a, e, 500, 740, 58); a.shape([(486, 580), (514, 580), (528, 650), (500, 668), (472, 650)], nz, 4.5)
        a.shape([(130, 350), (320, 270), (500, 300), (700, 250), (880, 290), (760, 380), (500, 380), (260, 410)], W_, 7, shades=[(R4(120, 340, 890, 420), PDS)]); a.shape([(340, 300), (360, 180), (500, 140), (640, 170), (670, 290), (500, 330)], W_, 7); [a.shape(ell(x, y, 46, 42, 11), c, 5) for x, y, c in ((370, 270, "#e0607a"), (450, 290, SD), (540, 288, "#e0607a"), (630, 262, SD))]
    elif who == "mae":  # papada, coque grisalho, camafeu, leque de indignação
        a.seed(14); a.shape([(270, 620), (230, 440), (300, 280), (420, 210), (420, 120), (500, 80), (590, 120), (590, 210), (700, 280), (770, 440), (730, 620)], "#9a8fa8", 6, shades=[(R4(220, 70, 400, 640), "#6f6484")]); orelha(a, 292, 570, -1, .9, True); orelha(a, 708, 570, 1, .9); massa(a, J([(500, 310), (660, 330), (720, 470), (720, 650), (660, 820), (500, 890), (340, 820), (280, 650), (280, 470), (340, 330)]), J([(640, 640), (700, 620), (680, 720), (630, 726)])); a.shape([(276, 500), (310, 340), (500, 280), (690, 340), (724, 500), (620, 390), (500, 360), (380, 390)], "#9a8fa8", 6); olhos(a, e, (410, 590), 550, 36, 3); sobr(a, e, (406, 594), 468, 52, 9, "#6f6484"); boca(a, e, 500, 760, 54); a.shape([(484, 560), (516, 560), (544, 650), (500, 676), (456, 650)], nz, 5); a.ink(J([(370, 850), (500, 884), (630, 850)]), 6)
    elif who == "princesa":  # rosto largo e calmo, cabelo claro repartido, tiara pequena, gola de renda
        a.seed(16); a.shape([(280, 680), (240, 480), (300, 300), (500, 210), (700, 300), (760, 480), (720, 680), (600, 740), (400, 740)], "#c99a4a", 6, shades=[(R4(230, 200, 400, 750), "#9a6e2c")]); massa(a, J([(500, 340), (640, 350), (700, 480), (690, 640), (620, 790), (500, 860), (380, 790), (310, 640), (300, 480), (360, 350)]), J([(620, 660), (676, 640), (656, 730), (610, 736)])); a.shape([(296, 520), (320, 360), (500, 290), (680, 360), (704, 520), (600, 440), (500, 330), (400, 440)], "#c99a4a", 6); olhos(a, e, (416, 584), 560, 37, 4); sobr(a, e, (412, 588), 484, 48, 7, "#9a6e2c"); boca(a, e, 500, 750, 56); a.shape([(486, 570), (514, 570), (534, 650), (500, 670), (466, 650)], nz, 4.5); a.shape([(360, 300), (380, 210), (430, 260), (500, 160), (570, 260), (620, 210), (640, 300), (500, 270)], SD, 6, sp=False); a.shape(ell(500, 240, 18, 22, 10), C["red"], 4)
    elif who == "convidado":  # careca lustroso, costeletas, guardanapo no pescoço
        orelha(a, 306, 540, -1, 1, True); orelha(a, 694, 540, 1, 1); a.seed(18); massa(a, J([(500, 170), (640, 210), (704, 370), (694, 580), (640, 740), (560, 850), (500, 870), (440, 850), (360, 740), (306, 580), (296, 370), (360, 210)]), J([(610, 650), (660, 630), (640, 720), (600, 726)]), [(560, 210), (640, 250), (670, 340), (610, 330)]); [a.shape([(500 + 176 * s, 470), (500 + 204 * s, 470), (500 + 196 * s, 680), (500 + 130 * s, 760), (500 + 150 * s, 620)], C["hair"], 5) for s in (-1, 1)]; olhos(a, e, (414, 586), 520, 37); sobr(a, e, (410, 590), 436, 52, 11); boca(a, e, 500, 748, 64); a.shape([(478, 520), (522, 520), (566, 630), (500, 664), (434, 630)], nz, 5); a.shape([(380, 870), (620, 870), (660, 1000), (500, 1120), (340, 1000)], W_, 6, sp=False)
    else:  # crianças: cara redonda, olhos grandes
        cor = dict(menino=("#3a2018", "#24120c"), moleque=("#1d100e", "#0b0606"), ruivo=("#c4502a", "#8a2f1c"), menina=("#3a2018", "#24120c"))[who]; a.seed(20 + len(who))
        if who == "menina": [a.shape(ell(500 + 300 * s, 620, 84, 130, 14), cor[0], 6) for s in (-1, 1)]; [a.shape([(500 + 250 * s, 500), (500 + 330 * s, 450), (500 + 340 * s, 530), (500 + 270 * s, 520)], C["red"], 5) for s in (-1, 1)]
        orelha(a, 262, 590, -1, 1.1, True); orelha(a, 738, 590, 1, 1.1); massa(a, J([(500, 300), (680, 330), (752, 480), (740, 650), (650, 800), (500, 860), (350, 800), (260, 650), (248, 480), (320, 330)], 680), J([(640, 680), (710, 660), (690, 750), (636, 756)], 680)); olhos(a, e, (404, 596), 570, 47, 3 if who == "menina" else 0); sobr(a, e, (400, 600), 476, 48, 9, cor[0]); boca(a, e, 500, 752, 62); a.shape(ell(500, 660, 36, 28, 11), nz, 5)
        H = dict(menino=[(244, 480), (250, 310), (390, 190), (600, 180), (740, 290), (758, 480), (690, 380), (560, 330), (520, 390), (400, 340), (310, 400)], ruivo=[(240, 470), (200, 330), (330, 300), (320, 170), (460, 240), (520, 130), (600, 240), (720, 180), (700, 300), (800, 350), (758, 470), (650, 370), (500, 390), (350, 370)], menina=[(246, 500), (260, 300), (420, 200), (600, 200), (740, 300), (754, 500), (680, 400), (500, 420), (320, 400)], moleque=[(250, 460), (262, 320), (380, 230), (620, 230), (738, 320), (750, 460), (640, 350), (500, 330), (360, 350)])[who]; a.shape(H, cor[0], 7, shades=[(R4(190, 120, 390, 520), cor[1])]); who == "ruivo" and [a.dots(x, 680, 50, 26, 9, 6, "#b5502a") for x in (370, 630)]; who == "menino" and _panama(a, 330, .92)
    tom("claro"); return a


def corpo(roupa, cor, w=1.0, t="claro"):
    if roupa != "vestido": return arte3.corpo(roupa, cor, w, t)
    k, s = C[cor], dict(cream=C["creamS"], gold=C["goldS"], red=C["redS"], cobL=C["cob"])[cor]; a = Art(1300, 1150, 4700); X = lambda x: 650 + (x - 650) * w; tom(t); a.shape([(X(560), 200), (X(570), 110), (X(730), 110), (X(740), 200)], C["skinS"], 5, sp=False); tom("claro")
    a.shape([(X(400), 240), (X(560), 180), (X(650), 200), (X(745), 180), (X(900), 240), (X(950), 420), (X(890), 760), (X(1000), 1140), (X(300), 1140), (X(410), 760), (X(350), 420)], k, 6, segs=7, shades=[([(0, 100), (X(500), 100), (X(470), 620), (X(480), 1160), (0, 1160)], s)]); a.shape([(X(520), 170), (X(650), 150), (X(780), 170), (X(790), 236), (X(650), 262), (X(510), 236)], W_, 5); [a.ink([(X(590) + q * 40 * w, 270), (X(600) + q * 34 * w, 560)], 7, s) for q in range(4)]; a.shape([(X(420), 720), (X(650), 744), (X(880), 720), (X(886), 796), (X(650), 820), (X(414), 796)], C["red"] if cor != "red" else SD, 6); a.shape(ell(X(650), 246, 22, 26, 11), SD, 4); return a


def dedo(cor, f=1, t="claro"):
    """Braço erguido com o indicador para cima."""
    tom(t); a = Art(1300, 1000, 4710); a.raw('<g transform="translate(0,200)">'); X = lambda x: 650 + x * f; K, S_ = C["skin"], C["skinS"]; k = C[cor]; s = {"cobL": C["cob"], "cob": C["cobS"], "cobS": "#141b48", "red": C["redS"], "gold": C["goldS"], "cream": C["creamS"], "hair": "#0b0606"}[cor]
    tube(a, [(X(498), 60), (X(506), -30), (X(504), -130)], [66, 64, 50], K, S_, 7); tube(a, [(X(290), 330), (X(470), 590)], [165, 150, 142], k, s, 6); tube(a, [(X(470), 590), (X(500), 310)], [142, 128, 110], k, s, 6); a.shape([(X(440), 250), (X(450), 100), (X(520), 60), (X(590), 100), (X(596), 210), (X(560), 300), (X(460), 300)], K, 6, shades=[([(X(420), 180), (X(500), 190), (X(510), 320), (X(420), 320)], S_)]); [a.ink([(X(530 + q * 4), 110 + q * 46), (X(580), 116 + q * 46), (X(596), 140 + q * 46)], 7, INK) for q in range(3)]; tube(a, [(X(450), 230), (X(520), 190), (X(570), 200)], [54, 50, 40], K, S_, 6); a.raw("</g>"); tom("claro"); return a


def corda():
    a = Art(60, 1500, 4800); a.ink([(30, 4), (36, 500), (24, 1000), (30, 1496)], 17, "#c98a4e", taper=.05); a.ink([(30, 4), (36, 500), (24, 1000), (30, 1496)], 5, "#8a5a3a", taper=.05); return a


def barriga(k=0):
    """Ventre do balão em primeiro plano, 2600x620, com cabos até a cesta."""
    a = Art(2600, 1100, 4810 + k); [a.ink([(x0, 480), ((x0 + x1) / 2 + 40 * k, 800), (x1, 1096)], 11, INK, taper=.05) for x0, x1 in ((760, 1010), (1100, 1120), (1500, 1480), (1840, 1590))]; a.shape([(-200, -200), (2800, -200), (2700, 200), (2200, 430), (1300, 540 + 60 * k), (400, 430), (-100, 200)], SD, 12, segs=10, shades=[([(-200, 160), (700, 380), (1300, 400), (1900, 370), (2800, 120), (2800, 900), (-200, 900)], SDS)]); [a.ink([(x, -20), (x + (x - 1300) * .03, 250), (x - (x - 1300) * .05, 480 - abs(x - 1300) * .12)], 8, SDS) for x in range(200, 2500, 260)]; return a


def cabo2():
    """Cabos frouxos perto da hélice."""
    a = Art(1100, 1300, 4820); [a.ink([(x, 10), (x + b, 620), (x + 60, 1290)], 17, FES, taper=.08) for x, b in ((140, 190), (380, -150), (640, 170), (880, -60))]; return a


def sapato(k=0):
    """Sapato de verniz com perna, 300x520. k=0 direito, 1 esquerdo."""
    a = Art(300, 520, 4830 + k); a.shape([(90, 10), (210, 10), (204, 350), (96, 350)], C["cob"], 8, sp=False, shades=[(R4(80, 0, 130, 360), C["cobS"])]); a.shape([(80, 340), (220, 340), (236, 440), (214, 504), (86, 504), (64, 440)], "#3a2420", 8, shades=[(ell(180, 400, 22, 34, 10), "#8a6a60")]); txt(a, "D" if not k else "E", 150, 250, 110, W_, 0, 0); return a


def trapos():
    """O que sobrou do balão: seda rasgada escorrendo do telhado. 1900x760."""
    a = Art(1900, 760, 4890); [a.ink([(x0, 300), ((x0 + x1) / 2 - 40, 520), (x1, 756)], 11, INK, taper=.05) for x0, x1 in ((420, 560), (800, 760), (1180, 1180), (1500, 1380))]
    a.shape([(-40, -60), (1940, -60), (1900, 180), (1800, 420), (1730, 250), (1640, 300), (1560, 560), (1470, 330), (1330, 260), (1240, 420), (1120, 300), (980, 250), (900, 360), (800, 280), (690, 480), (600, 290), (460, 260), (350, 540), (260, 330), (150, 260), (60, 400), (0, 200)], SD, 10, segs=12, shades=[([(-40, 120), (400, 190), (900, 130), (1400, 190), (1940, 110), (1940, 800), (-40, 800)], SDS)]); [a.ink([(x, -20), (x + 30, 110), (x - 14, 240)], 8, SDS) for x in range(120, 1850, 190)]; [a.shape(ell(x, y, 46, 30, 9, .3), "#e9d3b4", 6) for x, y in ((520, 120), (1050, 90), (1580, 140))]; return a
def beiral():
    a = Art(860, 1500, 4891); a.shape(R4(70, 120, 880, 1520), PD, 8, sp=False, shades=[(R4(60, 110, 150, 1520), PDS)]); a.shape([(20, 20), (880, 20), (880, 130), (60, 140)], ZN, 8, sp=False, shades=[(R4(0, 80, 880, 150), ZNS)]); a.shape(R4(230, 260, 400, 560), "#3d527f", 7, sp=False); a.shape(R4(160, 250, 228, 570), "#3f9a86", 6, sp=False); a.shape(R4(402, 250, 470, 570), "#3f9a86", 6, sp=False); return a
