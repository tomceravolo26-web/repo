"""Cenários e objetos das cenas 2 a 15. Camadas 1800x2600, origem (OX, OY)."""
from elenco2 import *

DIA = dict(ceu=C["sky"], longe=C["cobL"], meio=C["cob"], chao=C["skinL"], chaoS=C["skin"], sol="#fff3cf")
NOITE = dict(ceu=C["cobS"], longe="#33449a", meio="#1b2560", chao=C["cob"], chaoS="#2b3b8f", sol=C["cream"])
TARDE = dict(ceu=C["gold"], longe=C["skin"], meio=C["skinS"], chao=C["skinL"], chaoS=C["skinS"], sol="#fff3cf")
TEMA = dict(dia=DIA, noite=NOITE, tarde=TARDE)
R4 = lambda x0, y0, x1, y1: [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def txt(a, s, x, y, size, color, rot=0, sp=2):
    a.raw(f'<text x="{x}" y="{y}" transform="rotate({rot} {x} {y})" font-family="Fredoka" font-weight="700" font-size="{size}" letter-spacing="{sp}" text-anchor="middle" fill="{color}">{s}</text>')


def ceu(tema="dia"):
    p = TEMA[tema]; a = Art(W0, H0, 1000); a.fill(R4(0, 0, W0, H0), p["ceu"], sp=False)
    if tema == "noite":
        a.fill(ell(1240, 640, 190, 190, 20), "#4a5fb8", .5); a.shape(ell(1240, 640, 120, 120, 18), p["sol"], 4.5, shades=[(ell(1180, 660, 100, 130, 14), C["creamS"], .5), (ell(1270, 600, 18, 14, 9), C["creamS"]), (ell(1220, 700, 24, 16, 9), C["creamS"])])
        for _ in range(60): x, y = a.r.uniform(0, W0), a.r.uniform(200, 1300); a.fill(ell(x, y, 4, 4, 5), C["cream"], .9)
    else:
        a.shape(ell(1230 if tema == "dia" else 900, 560 if tema == "dia" else 900, 110 if tema == "dia" else 240, 110 if tema == "dia" else 240, 20), p["sol"], 4)
        a.fill([(0, 0), (700, 0), (0, 1500)], "#ffffff", .13, sp=False)
    return a


def nuvem():
    a = Art(560, 240, 1010); a.shape([(30, 190), (60, 120), (140, 110), (190, 50), (290, 40), (350, 90), (430, 80), (490, 130), (530, 190), (280, 206)], C["cream"], 4.5, shades=[([(0, 150), (300, 170), (560, 150), (560, 240), (0, 240)], C["creamS"])]); return a


def morros(tema="dia"):
    """Pão de Açúcar estilizado e serra."""
    p = TEMA[tema]; a = Art(W0, H0, 1020)
    a.shape([(-30, 1500), (0, 1240), (200, 1130), (420, 1210), (600, 1170), (760, 1240), (860, 1180), (930, 960), (1010, 850), (1110, 850), (1180, 980), (1230, 1190), (1400, 1140), (1600, 1220), (1840, 1150), (1840, 1500)], p["longe"], 5, shades=[([(840, 1500), (900, 1000), (1000, 830), (1060, 850), (1020, 1100), (1060, 1500)], p["meio"]), ([(0, 1500), (0, 1240), (160, 1140), (200, 1500)], p["meio"])])
    a.ticks([(950, 1000), (1000, 1150), (1000, 1230)], 12, 30, 20, 3, INK, .5); return a


def palmeira():
    a = Art(700, 1000, 1030); a.shape([(330, 980), (340, 640), (320, 330), (352, 326), (384, 640), (396, 980)], C["goldS"], 5, sp=False, shades=[([(300, 300), (346, 300), (356, 1000), (300, 1000)], "#6b3626")])
    for k in range(9): a.ink([(334, 400 + k * 62), (356, 410 + k * 62), (380, 398 + k * 62)], 4.5)
    for an, L in [(-170, 270), (-140, 260), (-110, 240), (-75, 240), (-42, 260), (-12, 280), (20, 230), (160, 230)]:
        r = math.radians(an); c, s = math.cos(r), math.sin(r); T = lambda u, v: (338 + u * c, 320 + u * s + v + (u / L) ** 2 * 120)
        a.shape([T(0, -8), T(L * .5, -34), T(L, 0), T(L * .5, 26), T(0, 8)], C["cob"] if an % 3 else C["cobL"], 4.5, segs=3); a.ink([T(0, 0), T(L * .5, -4), T(L * .95, 0)], 3)
    return a


def recinto(tema="dia"):
    """Cercado do zoológico: muro de pedra e chão."""
    p = TEMA[tema]; a = Art(W0, H0, 1040)
    a.shape([(-30, 1130), (900, 1118), (1840, 1130), (1840, 1420), (-30, 1420)], C["creamS"], 5.5, sp=False, shades=[([(0, 1100), (760, 1100), (560, 1430), (0, 1430)], "#7f78a8")])
    for r in range(4):
        x = -a.r.uniform(0, 80)
        while x < W0:
            w = a.r.uniform(90, 170); y = 1140 + r * 68
            if a.r.uniform() > .12: a.ink([(x, y + 6), (x + w * .5, y + a.r.uniform(-3, 3)), (x + w - 8, y + 5)], 4); a.ink([(x + w, y), (x + w + a.r.uniform(-6, 6), y + 34), (x + w, y + 62)], 4)
            if a.r.uniform() > .7: a.dots(x + w / 2, y + 34, 30, 16, 8, 3)
            x += w
    a.shape([(-30, 1412), (900, 1398), (1840, 1412), (1840, 2620), (-30, 2620)], p["chao"], 5.5, sp=False, shades=[([(0, 1390), (700, 1390), (1300, 1620), (300, 2620), (0, 2620)], p["chaoS"])])
    for _ in range(60): x, y = a.r.uniform(0, W0), a.r.uniform(1460, 2500); a.ticks([(x, y), (x + 50, y + 3)], 5, 26, -90, 4, C["goldS"], .9)
    return a


def grade():
    a = Art(W0, 900, 1050)
    for x in range(10, W0, 150): a.shape([(x, 40), (x + 17, 6), (x + 34, 40), (x + 34, 900), (x, 900)], C["goldS"], 5, sp=False, shades=[([(x, 0), (x + 12, 0), (x + 12, 900), (x, 900)], "#6b3626")])
    for y in (150, 420): a.shape(R4(-20, y, W0 + 20, y + 40), C["gold"], 5, sp=False)
    a.shape([(620, 180), (1180, 174), (1184, 390), (616, 396)], C["cream"], 6, sp=False, shades=[([(600, 160), (760, 160), (720, 400), (600, 400)], C["creamS"])]); txt(a, "CACARECO", 900, 318, 92, C["red"]); return a


def estrada(tema="dia"):
    p = TEMA[tema]; a = Art(W0, H0, 1060); a.shape([(-30, 1420), (900, 1404), (1840, 1420), (1840, 2620), (-30, 2620)], p["meio"], 5.5, sp=False)
    a.shape([(-30, 1560), (1840, 1550), (1840, 2100), (-30, 2100)], "#5b538f" if tema == "dia" else "#141b48", 5.5, sp=False); a.fill(R4(-30, 2100, 1840, 2620), p["chaoS"], sp=False); a.ink([(0, 2102), (900, 2094), (1800, 2104)], 6)
    for _ in range(40): x = a.r.uniform(0, W0); a.ticks([(x, 2140 + a.r.uniform(0, 300)), (x + 60, 2150 + a.r.uniform(0, 300))], 5, 26, -90, 4, INK, .6)
    return a


def faixa():
    a = Art(300, 60, 1070); a.shape(R4(20, 14, 280, 44), C["gold"], 4, sp=False); return a


def caminhao(parte):
    """1500x900. tras = fundo do engradado; frente = cabine, carroceria e ripas."""
    a = Art(1500, 900, 1080)
    if parte == "tras": a.shape(R4(60, 180, 960, 620), "#6b3626", 5.5, sp=False); [a.ink([(60, y), (500, y + 4), (960, y)], 5) for y in range(250, 620, 74)]; return a
    a.shape([(1000, 300), (1060, 230), (1240, 226), (1310, 400), (1440, 440), (1456, 690), (1000, 700)], C["red"], 6.5, shades=[([(980, 200), (1090, 200), (1080, 560), (1300, 620), (1470, 600), (1470, 720), (980, 720)], C["redS"])])
    a.shape([(1070, 270), (1220, 266), (1276, 400), (1070, 408)], C["sky"], 5, sp=False, shades=[([(1130, 260), (1180, 260), (1120, 420), (1070, 420)], "#ffffff", .6)])
    a.shape(ell(1150, 366, 40, 46, 11), C["skin"], 4.5); a.shape([(1100, 336), (1150, 316), (1204, 336), (1150, 346)], C["cobS"], 4); a.ink([(1140, 380), (1166, 388), (1186, 378)], 5); a.fill(ell(1168, 358, 5, 5, 6), INK)
    a.shape(ell(1438, 520, 26, 34, 11), C["gold"], 5); a.fill(ell(1430, 506, 8, 9, 7), "#fff6d8", wob=0); a.ink([(1300, 470), (1310, 560), (1300, 660)], 4); a.ink([(1330, 480), (1332, 640)], 5); a.ink([(1370, 480), (1372, 640)], 5)
    a.shape(R4(30, 610, 1010, 700), C["goldS"], 6, sp=False, shades=[(R4(30, 660, 1010, 700), "#6b3626")]); a.grain(50, 625, 900, 690, 24, op=.5)
    for x in (60, 260, 460, 660, 880): a.shape(R4(x, 170, x + 62, 640), C["gold"], 5.5, sp=False, shades=[(R4(x, 170, x + 20, 640), C["goldS"])]); a.grain(x + 24, 200, x + 30, 560, 5, True)
    for y in (170, 400): a.shape(R4(40, y, 970, y + 52), C["gold"], 5.5, sp=False); a.grain(60, y + 10, 860, y + 44, 18, op=.5)
    return a


def letreiro():
    a = Art(440, 160, 1085); a.shape([(20, 20), (420, 12), (426, 134), (16, 140)], C["cream"], 5, sp=False); txt(a, "ZOOLÓGICO", 220, 98, 60, C["cobS"]); return a


def roda():
    a = Art(260, 260, 1090); a.shape(ell(130, 130, 116, 116, 20), "#1d100e", 5); a.shape(ell(130, 130, 62, 62, 14), C["cream"], 5); [a.fill(ell(130 + 38 * math.cos(q), 130 + 38 * math.sin(q), 9, 9, 7), INK) for q in np.arange(5) * 1.257]; a.shape(ell(130, 130, 18, 18, 9), C["red"], 4); return a


def portao():
    a = Art(W0, H0, 1100)
    for x in (330, 1290): a.shape(R4(x, 760, x + 180, 1700), C["skinL"], 6, sp=False, shades=[(R4(x, 760, x + 66, 1700), C["creamS"])]); [a.ink([(x, y), (x + 90, y + 3), (x + 180, y)], 4) for y in range(840, 1700, 86)]; a.shape(ell(x + 90, 720, 62, 58, 14), C["gold"], 5.5, shades=[(ell(x + 60, 740, 40, 60, 9), C["goldS"])])
    a.shape([(300, 800), (500, 660), (900, 600), (1300, 660), (1500, 800), (1500, 920), (1300, 790), (900, 736), (500, 790), (300, 920)], C["red"], 6.5, shades=[([(280, 640), (640, 640), (520, 900), (280, 940)], C["redS"])])
    L = "ZOOLÓGICO"
    for i, ch in enumerate(L): u = (i - 4) / 4.4; txt(a, ch, 900 + u * 500, 712 + 92 * u * u, 92, C["cream"], u * 20)
    return a


def bandeirinhas(cores=0):
    a = Art(W0, 420, 1110 + cores); P = spline([(0, 40), (450, 210), (900, 60), (1350, 210), (1800, 40)]); a.ink(P[::8], 5)
    for i in range(6, len(P) - 8, 11): x, y = P[i]; k = i // 11; a.shape([(x - 34, y), (x + 34, y), (x + 34, y + 84), (x, y + 54), (x - 34, y + 84)], [C["red"], C["gold"], C["cream"], C["cobL"]][k % 4], 4, sp=False)
    return a


def pedestal():
    a = Art(1300, 420, 1120); a.shape([(60, 60), (1240, 50), (1260, 130), (40, 140)], C["gold"], 6, sp=False, shades=[(R4(40, 40, 400, 150), C["goldS"])]); a.shape(R4(110, 136, 1190, 410), C["red"], 6, sp=False, shades=[(R4(110, 136, 460, 410), C["redS"])]); [a.shape([(650 + 130 * k + 46 * math.cos(q) * (1 if j % 2 else .45), 260 + 46 * math.sin(q) * (1 if j % 2 else .45)) for j, q in enumerate(np.arange(10) * .6283 + .3)], C["gold"], 4, sp=False) for k in (-2, -1, 0, 1, 2)]; return a


def muro():
    a = Art(W0, H0, 1130); a.fill(R4(0, 0, W0, H0), C["cob"], sp=False); a.fill([(0, 0), (800, 0), (300, H0), (0, H0)], C["cobS"], sp=False)
    for y in range(120, 2500, 74):
        x = -a.r.uniform(0, 120)
        while x < W0:
            if a.r.uniform() > .45: a.ink([(x, y), (x + 60, y + a.r.uniform(-3, 3)), (x + 120, y)], 4, op=.7); a.ink([(x + 124, y), (x + 124, y + 70)], 3.4, op=.6)
            x += 130
    n = 0
    for r in range(5):
        for c in range(6):
            x, y = 110 + c * 275 + a.r.uniform(-18, 18), 260 + r * 350 + a.r.uniform(-18, 18); an = a.r.uniform(-.09, .09); cc, ss = math.cos(an), math.sin(an); T = lambda u, v: (x + u * cc - v * ss, y + u * ss + v * cc); n += 1
            bg = [C["cream"], C["gold"], C["skinL"], C["sky"]][(n * 7) % 4]
            a.shape([T(0, 0), T(236, 0), T(236, 316), T(0, 316)], bg, 5, sp=False, shades=[([T(0, 0), T(50, 0), T(30, 316), T(0, 316)], C["goldS"], .35)])
            a.shape([T(30, 230), T(60, 188), T(176, 188), T(206, 230)], C["cobS"], 4); w, h = a.r.uniform(38, 62), a.r.uniform(50, 74); a.shape([T(118 + w * math.cos(q), 120 + h * math.sin(q)) for q in np.linspace(0, 6.28, 12, False)], C["skin"], 4)
            for s in (-1, 1): a.fill([T(118 + s * w * .4 + 7 * math.cos(q), 108 + 7 * math.sin(q)) for q in np.linspace(0, 6.28, 7, False)], INK); a.ink([T(118 + s * w * .4 - 14, 90), T(118 + s * w * .4 + 14, 88)], 6)
            a.fill([T(118 - w * .5, 144), T(118 + w * .5, 144), T(118 + w * .3, 166), T(118 - w * .3, 166)], "#fff"); a.ink([T(118 - w * .5, 144), T(118, 150), T(118 + w * .5, 144)], 4)
            if n % 3 == 0: a.shape([T(118 - w, 96), T(118 - w * .8, 50), T(118 + w * .8, 50), T(118 + w, 96), T(118, 78)], C["hair"], 0)
            if n % 3 == 1: a.shape([T(118 - 34, 138), T(118, 128), T(118 + 34, 138)], C["hair"], 4)
            q = T(118, 288); txt(a, ["VOTE", "Nº " + str(100 + n * 13), "VOTE EM MIM", "HONESTO"][n % 4], q[0], q[1], [56, 48, 32, 42][n % 4], C["red"] if n % 2 else C["cobS"], math.degrees(an))
    return a


def fachada():
    a = Art(W0, H0, 1140); a.fill(R4(0, 0, W0, H0), C["skinL"], sp=False); a.fill([(0, 0), (900, 0), (380, H0), (0, H0)], C["creamS"], sp=False)
    a.dots(900, 900, 800, 900, 160, 3.4, INK, .35)
    for cx, cy in [(200, 700), (1500, 500)]: a.shape([(cx, cy), (cx + 90, cy - 20), (cx + 120, cy + 50), (cx + 60, cy + 90), (cx - 20, cy + 60)], C["goldS"], 4, sp=False); [a.ink([(cx + 5, cy + 14 + k * 22), (cx + 100, cy + 10 + k * 22)], 3) for k in range(3)]
    a.shape(R4(620, 420, 1180, 1900), C["cobS"], 7, sp=False); a.shape(R4(660, 460, 1140, 1900), C["cob"], 5, sp=False, shades=[(R4(660, 460, 820, 1900), C["cobS"])]); a.shape(R4(1130, 460, 1330, 1900), C["cobL"], 6, sp=False); a.ink([(1160, 520), (1160, 1100), (1300, 1100), (1300, 520), (1160, 520)], 5, sp=False)
    a.shape(R4(130, 640, 480, 1130), C["cobS"], 6, sp=False); a.fill(R4(156, 668, 454, 1104), "#1b2560", sp=False); a.shape([(156, 668), (300, 668), (240, 900), (156, 1000)], C["cream"], 4.5, sp=False); a.shape([(454, 668), (320, 668), (370, 900), (454, 1000)], C["cream"], 4.5, sp=False)
    a.shape(R4(100, 1120, 510, 1180), C["goldS"], 6, sp=False)
    for k in range(4): x = 160 + k * 96; a.shape([(x - 34, 1060), (x + 34, 1060), (x + 24, 1124), (x - 24, 1124)], C["red"], 4.5, sp=False); [a.shape(ell(x + 26 * math.cos(q), 1010 + 26 * math.sin(q), 17, 17, 8), C["gold"] if k % 2 else C["cream"], 3.4, segs=2) for q in np.arange(5) * 1.257]; a.fill(ell(x, 1010, 12, 12, 8), C["red"])
    return a


def papelote(lado):
    a = Art(400, 460, 1150 + lado); z = [(200, 20), (180, 90), (214, 150), (184, 230), (212, 310), (190, 440)]
    a.shape(([(30, 30)] + z + [(24, 430)]) if lado == 0 else (z[::-1] + [(372, 26), (376, 432)]), C["cream"], 5, sp=False); txt(a, "VO" if lado == 0 else "TE", 112 if lado == 0 else 288, 150, 84, C["red"])
    x = 112 if lado == 0 else 288; a.shape(ell(x, 280, 54, 70, 12), C["skin"], 4.5); a.fill(ell(x + 4, 264, 8, 8, 7), INK); a.ink([(x - 30, 310), (x, 320), (x + 30, 306)], 6); return a


def redacao():
    a = Art(W0, H0, 1160); wx = (960, 420, 1500, 1060); hole = f"M0,0H{W0}V{H0}H0ZM{wx[0]},{wx[1]}V{wx[3]}H{wx[2]}V{wx[1]}Z"
    a.raw(f'<path fill-rule="evenodd" d="{hole}" fill="{C["cobS"]}"/>'); a.fill([(0, 300), (560, 420), (820, 1500), (820, 2600), (0, 2600)], "#1b2560", sp=False)
    for r in [(930, 390, 1530, 424), (930, 420, 964, 1060), (1496, 420, 1530, 1060), (1214, 420, 1244, 1060), (900, 1050, 1560, 1100), (960, 730, 1500, 756)]: a.shape(R4(*r), C["goldS"], 5, sp=False)
    a.shape(R4(90, 460, 700, 1200), "#6b3626", 6, sp=False)
    for r in range(3):
        y = 480 + r * 240; a.fill(R4(112, y, 678, y + 205), "#1b1440", sp=False); x = 124
        while x < 630: w, h = a.r.uniform(22, 48), a.r.uniform(120, 185); a.shape(R4(x, y + 205 - h, x + w, y + 205), [C["red"], C["gold"], C["cobL"], C["creamS"], C["skinS"]][int(x) % 5], 4, sp=False); x += w + 3
    a.shape([(700, 1200), (900, 1130), (980, 1160)], C["skin"], 0); return a


def mesa2(cor="goldS"):
    a = Art(W0, 1500, 1170); a.shape([(-40, 60), (1840, 50), (1860, 170), (-60, 182)], C["gold"], 6, sp=False, segs=8, shades=[([(-60, 40), (700, 40), (500, 200), (-60, 200)], C["goldS"])]); a.grain(20, 76, 1700, 160, 60, op=.55)
    a.shape(R4(-40, 176, 1840, 1490), C[cor] if cor in C else cor, 6, sp=False, segs=8); [a.shape(R4(x, 260, x + 300, 900), "#6b3626", 5, sp=False) for x in range(40, 1800, 360)]; return a


def maquina():
    a = Art(1100, 700, 1180); a.shape([(110, 660), (150, 380), (230, 250), (870, 250), (950, 380), (990, 660)], C["red"], 7, shades=[([(80, 200), (380, 200), (300, 700), (80, 700)], C["redS"])]); a.shape(R4(120, 170, 980, 262), "#33222a", 6, sp=False); [a.shape(ell(x, 216, 42, 50, 12), C["gold"], 5) for x in (92, 1008)]
    a.shape(R4(300, 290, 800, 352), C["cream"], 5, sp=False); txt(a, "GAZETA", 550, 340, 48, C["cobS"])
    for r in range(4):
        for k in range(10): x, y = 238 + k * 68 + r * 12 - 18, 404 + r * 62; a.shape(ell(x, y, 25, 21, 10), C["cream"], 4, segs=2, shades=[(ell(x - 10, y + 8, 20, 18, 8), C["creamS"])]); txt(a, "QWERTYUIOPASDFGHJKLÇZXCVBNM.,?!123456789"[r * 10 + k], x, y + 9, 24, INK, 0, 0)
    return a


def folha():
    a = Art(760, 900, 1190); a.shape([(40, 30), (716, 22), (722, 890), (36, 890)], C["cream"], 5.5, sp=False, shades=[(R4(0, 0, 130, 900), C["creamS"])]); txt(a, "VOTE NO", 380, 130, 92, C["cobS"]); txt(a, "RINOCERONTE", 382, 232, 86, C["red"], 0, 0)
    a.raw('<g transform="translate(170,330) scale(.66)">'); rhino(a); a.raw("</g>"); return a


def predios(tema="dia"):
    a = Art(W0, H0, 1200); n = tema == "noite"
    for i, (x, w, y) in enumerate([(-20, 240, 760), (215, 200, 560), (410, 260, 880), (660, 210, 640), (865, 250, 800), (1110, 220, 520), (1325, 260, 760), (1580, 250, 620)]):
        a.seed(1201 + i); f, s = [(C["skinL"], C["creamS"]), (C["cobL"], C["cob"]), (C["cream"], C["creamS"]), (C["gold"], C["goldS"])][i % 4]
        a.shape(R4(x, y, x + w, 1700), f, 5.5, sp=False, shades=[(R4(x, y, x + w * .36, 1700), s)]); a.shape(R4(x - 10, y - 26, x + w + 10, y + 10), s, 5, sp=False)
        for yy in range(y + 50, 1560, 96):
            for xx in range(x + 26, x + w - 40, 62): a.shape(R4(xx, yy, xx + 34, yy + 56), C["cobS"], 3.4, sp=False, segs=2); a.fill([(xx + 6, yy + 6), (xx + 18, yy + 6), (xx + 8, yy + 40)], C["sky"], .8, sp=False)
    return a


def trilho():
    a = Art(W0, 900, 1210); a.fill(R4(0, 0, W0, 900), C["creamS"], sp=False); a.ink([(0, 4), (900, -2), (1800, 5)], 7)
    for r in range(9):
        for k in range(22): a.shape(ell(k * 86 + (r % 2) * 43, 50 + r * 96, 38, 32, 9), "#7f78a8" if (k * 3 + r) % 4 == 0 else C["creamS"], 3.4, segs=2)
    for y in (70, 130): a.shape(R4(-20, y, W0 + 20, y + 18), C["goldS"], 5, sp=False)
    return a


def bonde(parte):
    a = Art(1700, 1000, 1220)
    if parte == "tras": a.shape(R4(90, 210, 1610, 640), "#6b3626", 5, sp=False); return a
    a.shape([(40, 210), (120, 90), (850, 60), (1580, 90), (1660, 210)], C["gold"], 7, segs=8, shades=[([(0, 40), (600, 40), (480, 240), (0, 240)], C["goldS"])])
    for x in range(90, 1640, 252): a.shape(R4(x, 206, x + 30, 640), C["goldS"], 5, sp=False)
    a.shape(R4(50, 600, 1650, 830), C["red"], 7, sp=False, segs=8, shades=[(R4(50, 600, 560, 830), C["redS"])]); a.shape(R4(20, 820, 1680, 880), "#6b3626", 6, sp=False)
    a.shape([(330, 560), (1390, 548), (1396, 760), (326, 772)], C["cream"], 6.5, sp=False, shades=[([(320, 540), (520, 540), (470, 780), (320, 780)], C["creamS"])]); txt(a, "CACARECO", 860, 706, 150, C["red"], -.6, 6); txt(a, "PRAÇA DA SÉ", 850, 172, 64, C["cobS"])
    for x in (1560,): a.shape(ell(x, 710, 40, 40, 12), "#ffe9a8", 5.5)
    return a


def cabine():
    a = Art(W0, H0, 1230); a.fill(R4(0, 0, W0, H0), C["cob"], sp=False); a.fill([(980, 0), (1500, 0), (760, H0), (240, H0)], C["skin"], sp=False); a.fill([(1100, 0), (1300, 0), (600, H0), (440, H0)], C["skinL"], sp=False)
    for x in range(0, W0, 130): a.ink([(x, 0), (x + 4, 1300), (x, 2600)], 4.5, op=.6)
    a.shape([(0, 0), (330, 0), (300, 700), (360, 1400), (280, 2600), (0, 2600)], C["red"], 6, shades=[([(0, 0), (150, 0), (120, 2600), (0, 2600)], C["redS"])]); [a.ink([(x, 0), (x + 16, 900), (x - 8, 1800), (x + 6, 2600)], 6) for x in (70, 190, 260)]; return a


def urnona():
    a = Art(1200, 1300, 1240); a.shape([(120, 260), (300, 90), (1010, 80), (1090, 250)], C["cream"], 7, sp=False, shades=[([(100, 60), (420, 60), (360, 280), (100, 280)], C["creamS"])]); a.shape([(400, 196), (430, 150), (840, 146), (860, 192)], INK, 5, sp=False)
    a.shape([(90, 256), (1110, 244), (1070, 1290), (130, 1290)], C["cream"], 7, sp=False, segs=6, shades=[([(80, 240), (420, 240), (340, 1300), (80, 1300)], C["creamS"])]); [a.shape([(96, y), (1104, y - 10), (1100, y + 66), (100, y + 76)], C["red"], 5.5, sp=False) for y in (330, 1000)]; txt(a, "URNA", 604, 780, 270, C["cobS"], -1, 8)
    a.shape([(540, 350), (540, 290), (604, 256), (668, 290), (668, 350)], C["cobL"], 6); a.shape(R4(510, 330, 696, 466), C["gold"], 6, sp=False); a.fill(ell(603, 390, 15, 19, 9), INK); return a


def cedula(nome="CACARECO"):
    a = Art(520, 420, 1250); a.shape([(30, 30), (490, 22), (496, 390), (26, 396)], C["cream"], 5.5, sp=False, shades=[(R4(0, 0, 130, 420), C["creamS"])]); txt(a, nome, 262, 236, 78 if len(nome) > 5 else 116, C["red"], -2, 0); a.ink([(70, 90), (260, 84), (450, 92)], 6, C["cobS"]); a.ink([(70, 310), (260, 304), (450, 312)], 6, C["cobS"]); return a


def parede(cor):
    a = Art(W0, H0, 1260); k, s, l = dict(gold=(C["gold"], C["goldS"], "#ffd980"), cobL=(C["cobL"], C["cob"], C["sky"]), creamS=(C["creamS"], "#7f78a8", C["cream"]), red=(C["red"], C["redS"], "#e0604a"))[cor]; a.fill(R4(0, 0, W0, H0), k, sp=False)
    for x in range(20, W0, 170): a.fill(R4(x, 0, x + 80, H0), l, .35, sp=False); [(a.shape([(x + 40, y - 30), (x + 58, y), (x + 40, y + 30), (x + 22, y)], s, 3, sp=False, segs=2), a.ink([(x + 40, y + 34), (x + 66, y + 60), (x + 50, y + 80)], 4, s), a.ink([(x + 40, y + 34), (x + 14, y + 60), (x + 30, y + 80)], 4, s)) for y in range(160, 1700, 190)]
    a.fill([(0, 0), (640, 0), (160, H0), (0, H0)], s, .75, sp=False); return a


def montanha():
    a = Art(1700, 1700, 1270); a.fill([(850, 60), (1040, 330), (1240, 760), (1680, 1700), (20, 1700), (460, 760), (660, 330)], C["creamS"])
    for r in range(24):
        y = 110 + r * 68; hw = 60 + r * 33
        for k in range(int(hw * 2 / 104) + 1):
            x = 850 - hw + k * 104 + a.r.uniform(-24, 24); an = a.r.uniform(-.7, .7); c, s = math.cos(an), math.sin(an); T = lambda u, v: (x + u * c - v * s, y + a.r.uniform(-8, 8) + u * s + v * c)
            a.shape([T(-72, -46), T(72, -48), T(74, 48), T(-70, 50)], C["cream"] if a.r.uniform() > .2 else C["skinL"], 4, sp=False, shades=[([T(-90, -60), T(-24, -60), T(-40, 60), T(-90, 60)], C["creamS"])] if x > 700 else [([T(-90, -60), T(30, -60), T(10, 60), T(-90, 60)], C["creamS"])]); a.ink([T(-10, -14), T(50, -16)], 4, C["red"] if a.r.uniform() > .5 else C["cobS"])
    return a


def placa(s, cor="red"):
    a = Art(700, 640, 1280); a.shape(R4(326, 250, 372, 636), C["goldS"], 5.5, sp=False); a.shape([(30, 40), (664, 28), (672, 280), (24, 292)], C[cor], 6.5, sp=False, shades=[(R4(20, 20, 190, 300), C[cor + "S"])]); a.outline(poly([(54, 64), (640, 54), (646, 256), (50, 266)]), 4, 4, C["cream"]); txt(a, s, 350, 204, 128 if len(s) < 8 else 104, C["cream"], -1); return a


def tribunal():
    a = Art(W0, H0, 1290); a.fill(R4(0, 0, W0, H0), C["redS"], sp=False); a.fill([(800, 0), (1300, 0), (1000, H0), (400, H0)], C["red"], sp=False)
    for x in (150, 1410): a.shape(R4(x, 300, x + 240, 2600), C["cream"], 6, sp=False, shades=[(R4(x, 300, x + 90, 2600), C["creamS"])]); [a.ink([(q, 330), (q + 3, 1300), (q, 2600)], 5) for q in (x + 60, x + 120, x + 180)]; a.shape(R4(x - 40, 230, x + 280, 320), C["cream"], 6, sp=False); [a.shape(ell(x + s, 280, 46, 46, 12), C["cream"], 5) for s in (0, 240)]
    a.shape([(620, 420), (900, 300), (1180, 420), (1180, 460), (620, 460)], C["gold"], 6, sp=False); a.ink([(900, 470), (902, 640)], 10); a.ink([(720, 520), (900, 500), (1080, 520)], 12, C["gold"]); [(a.ink([(x, 520), (x - 50, 620)], 4), a.ink([(x, 520), (x + 50, 620)], 4), a.shape([(x - 66, 618), (x + 66, 618), (x, 664)], C["gold"], 5)) for x in (720, 1080)]; return a


def martelo():
    a = Art(700, 520, 1300); a.shape([(300, 236), (680, 300), (674, 344), (296, 288)], C["gold"], 6, sp=False); a.shape([(90, 120), (300, 90), (330, 390), (120, 420)], C["goldS"], 6.5, sp=False, shades=[([(80, 90), (180, 80), (210, 430), (90, 430)], "#6b3626")]); [a.shape([(p[0], p[1]), (p[0] + 214, p[1] - 30), (p[0] + 218, p[1] + 10), (p[0] + 4, p[1] + 42)], C["gold"], 4.5, sp=False) for p in ((92, 150), (114, 350))]; return a


def carimbo():
    a = Art(900, 420, 1310); a.fill(poly([(40, 60), (860, 40), (866, 350), (34, 372)]), C["cream"], .95, sp=False); a.outline(poly([(40, 60), (860, 40), (866, 350), (34, 372)]), 20, 4, C["red"]); a.outline(poly([(70, 90), (830, 72), (836, 322), (64, 342)]), 7, 4, C["red"]); txt(a, "ANULADO", 450, 266, 164, C["red"], -1.4, 4); return a


def neve():
    a = Art(W0, H0, 1320); a.shape([(-30, 1300), (300, 1180), (700, 1260), (1100, 1160), (1500, 1250), (1840, 1190), (1840, 2620), (-30, 2620)], C["cream"], 5.5, shades=[([(0, 1200), (500, 1240), (300, 1500), (900, 1700), (0, 2000)], C["creamS"])])
    for i, (x, k) in enumerate([(120, 1.1), (330, .8), (560, .6), (1230, .65), (1450, .9), (1680, 1.2)]):
        y = 1400
        for m in range(4): w = (230 - m * 46) * k; b = y - m * 130 * k; a.shape([(x, b - 230 * k), (x + w * .5, b - 90 * k), (x + w, b), (x + w * .4, b + 18), (x, b - 4), (x - w * .4, b + 18), (x - w, b), (x - w * .5, b - 90 * k)], C["cob"] if m % 2 else C["cobL"], 5, sp=False); a.shape([(x, b - 232 * k), (x + w * .32, b - 130 * k), (x + 10, b - 150 * k), (x - w * .3, b - 126 * k)], "#fff8e6", 3.4, sp=False)
    return a


def palco(l1="PARTIDO", l2="RINOCERONTE"):
    a = Art(1500, 1300, 1330); [a.shape(R4(x, 120, x + 46, 1100), C["goldS"], 6, sp=False) for x in (90, 1364)]
    a.shape([(60, 110), (1440, 96), (1446, 400), (54, 416)], C["red"], 7, sp=False, shades=[(R4(40, 80, 460, 430), C["redS"])]); txt(a, l1, 750, 226, 122, C["cream"], -.5, 8); txt(a, l2, 752, 364, 142, C["gold"], -.5, 4); a.shape(R4(20, 1060, 1480, 1290), C["goldS"], 7, sp=False); [a.ink([(x, 1062), (x + 3, 1290)], 5) for x in range(140, 1480, 130)]; return a


def palanque():
    a = Art(760, 900, 1340); a.shape([(110, 240), (650, 232), (610, 890), (150, 890)], C["goldS"], 7, sp=False, shades=[(R4(100, 220, 290, 900), "#6b3626")]); a.shape([(70, 190), (690, 180), (704, 250), (56, 262)], C["gold"], 6.5, sp=False); a.shape(ell(380, 520, 120, 120, 18), C["cream"], 6); txt(a, "VOTO", 380, 548, 80, C["red"])
    for k, x in enumerate((210, 330, 450, 560)): a.ink([(x, 200), (x + (k - 1.5) * 10, 130), (x + (k - 1.5) * 26, 80)], 10); u = x + (k - 1.5) * 30; a.shape(ell(u, 54, 27, 38, 12, .1 * (k - 1.5)), [C["cobL"], C["red"], C["cream"], C["cobL"]][k], 5); a.ticks([(u - 18, 40), (u + 18, 66)], 5, 26, 90, 3)
    return a
