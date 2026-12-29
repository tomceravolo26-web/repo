"""Peças novas do longo e dos Shorts 2 a 7. Tudo desenhado em código."""
from cenarios import *
import cenarios, elenco2


def raios(c1="cob", c2="cobS"):
    a = Art(3000, 3000, 1500); a.fill(R4(0, 0, 3000, 3000), C.get(c1, c1), sp=False, wob=0); n = 18
    for k in range(n): t = 2 * math.pi * k / n; a.fill([(1500, 1500), (1500 + 2300 * math.cos(t), 1500 + 2300 * math.sin(t)), (1500 + 2300 * math.cos(t + math.pi / n), 1500 + 2300 * math.sin(t + math.pi / n))], C.get(c2, c2), sp=False, wob=0)
    return a


def cartaz(cor, *linhas):
    """Cartaz de papel 900x760. linhas = 'TEXTO|tamanho|cor'."""
    a = Art(900, 760, 1510); k, s = C[cor], C[cor + "S"]; a.shape([(36, 40), (860, 24), (872, 716), (28, 730)], k, 7, sp=False, shades=[(R4(0, 0, 210, 760), s)]); a.outline(poly([(66, 72), (832, 58), (842, 686), (58, 698)]), 5, 4, C["cream"] if cor != "cream" else C["red"])
    L = [q.split("|") for q in linhas]; L = [(q, min(int(z), int(720 / (.65 * len(q)))), c) for q, z, c in L]; tot = sum(int(q[1]) * 1.12 for q in L); y = 385 - tot / 2
    for q in L: y += int(q[1]) * 1.12; txt(a, q[0], 450, y - int(q[1]) * .22, int(q[1]), C[q[2]], -1)
    return a


def jornal(manchete="ELA CHEGOU!", foto="rino"):
    a = Art(900, 1100, 1520); a.shape([(40, 30), (856, 20), (866, 1076), (30, 1080)], C["cream"], 6.5, sp=False, shades=[(R4(0, 0, 150, 1100), C["creamS"])]); txt(a, "GAZETA", 450, 140, 116, INK, 0, 14); a.ink([(70, 172), (450, 166), (830, 170)], 6)
    txt(a, manchete, 450, 296, min(112, int(1250 / max(len(manchete), 1) * 1.05)), C["red"], -.5, 0); a.shape(R4(80, 340, 820, 800), C["sky"], 5.5, sp=False); foto == "rino" and (a.raw('<g transform="translate(230,366) scale(.70)">'), rhino(a), a.raw("</g>")); foto == "?" and txt(a, "?", 450, 740, 420, C["red"], 0, 0); a.shape(R4(80, 780, 820, 812), C["cream"], 0, sp=False); a.outline(poly(R4(80, 340, 820, 800)), 6, 4)
    for c in range(3):
        for r in range(8): a.ink([(86 + c * 252, 850 + r * 27), (190 + c * 252, 847 + r * 27), (300 + c * 252 - (90 if r == 7 else 0), 850 + r * 27)], 6, C["creamS"])
    return a


def cedula2(s, n=99, cor="cobS", cargo="PARA VEREADOR"):
    """Cédula em branco com letra de mão: mostra as n primeiras letras."""
    a = Art(1000, 640, 1530); a.shape([(30, 36), (966, 24), (974, 604), (24, 612)], C["cream"], 7, sp=False, shades=[(R4(0, 0, 200, 640), C["creamS"])]); txt(a, cargo, 500, 142, 62, C["creamS"], 0, 6); a.ink([(120, 420), (500, 414), (880, 422)], 6, C["creamS"]); a.ink([(120, 530), (500, 526), (880, 530)], 5, C["creamS"])
    sz = 150 if len(s) < 10 else 84; v = s[:n].replace(" ", "\u00a0"); a.raw(f'<text x="{500 - len(s) * sz * .33}" y="394" transform="rotate(-2.5 500 390)" font-family="Fredoka" font-style="italic" font-weight="600" font-size="{sz}" fill="{C[cor]}">{v}</text>'); return a


def lapis():
    a = Art(700, 260, 1540); a.shape([(20, 130), (120, 84), (120, 176)], C["cream"], 5, sp=False); a.fill([(20, 130), (56, 114), (56, 146)], INK, sp=False); a.shape(R4(118, 82, 600, 178), C["gold"], 6, sp=False, shades=[(R4(118, 140, 600, 178), C["goldS"])]); a.shape(R4(598, 82, 670, 178), C["red"], 6, sp=False); return a


def prensa():
    a = Art(1300, 1000, 1550); a.shape(R4(120, 420, 1180, 960), C["cob"], 7, sp=False, shades=[(R4(120, 420, 480, 960), C["cobS"])]); a.shape([(60, 380), (1240, 370), (1250, 450), (50, 460)], C["gold"], 7, sp=False, shades=[(R4(40, 360, 420, 470), C["goldS"])])
    for x in (260, 1040): a.shape(R4(x - 46, 60, x + 46, 390), C["red"], 6.5, sp=False, shades=[(R4(x - 46, 60, x - 12, 390), C["redS"])])
    a.shape([(180, 40), (1120, 30), (1128, 120), (172, 130)], C["red"], 7, sp=False, shades=[(R4(160, 20, 460, 140), C["redS"])]); txt(a, "GRÁFICA", 650, 106, 74, C["cream"], 0, 12)
    a.shape(R4(330, 560, 970, 700), INK, 6, sp=False); [a.shape(ell(x, 510, 22, 22, 10), c, 5) for x, c in ((420, C["red"]), (500, C["gold"]), (580, C["cream"]))]; return a


def rolo():
    a = Art(760, 260, 1560); a.shape(R4(40, 40, 720, 220), C["creamS"], 7, sp=False, shades=[(R4(40, 150, 720, 220), "#7f78a8")]); [a.ink([(x, 44), (x + 6, 130), (x, 216)], 5) for x in range(90, 720, 74)]; [a.shape(ell(x, 130, 28, 96, 14), C["gold"], 6) for x in (40, 720)]; return a


def calendario(topo="OUTUBRO", num="1"):
    a = Art(700, 820, 1570); a.shape([(50, 60), (650, 52), (656, 780), (44, 786)], C["cream"], 7, sp=False, shades=[(R4(0, 0, 170, 820), C["creamS"])]); a.shape([(44, 52), (656, 44), (658, 236), (42, 246)], C["red"], 7, sp=False, shades=[(R4(20, 20, 210, 260), C["redS"])]); txt(a, topo, 350, 176, 88 if len(topo) < 8 else 76, C["cream"], -.6)
    txt(a, num, 350, 630, 400 if len(num) < 3 else 230, C["cobS"], -.6); [a.shape(ell(x, 50, 18, 44, 11), C["gold"], 5) for x in (190, 510)]; return a


def oficio():
    a = Art(820, 1000, 1580); a.shape([(36, 30), (780, 22), (790, 970), (28, 976)], C["cream"], 6.5, sp=False, shades=[(R4(0, 0, 150, 1000), C["creamS"])]); txt(a, "PEDIDO DE", 410, 170, 96, C["cobS"]); txt(a, "EMPRÉSTIMO", 410, 280, 100, C["cobS"], 0, 0); a.ink([(110, 330), (410, 324), (710, 330)], 6, C["red"]); txt(a, "1 RINOCERONTE", 410, 450, 78, C["red"], 0, 0); txt(a, "(com chifre)", 410, 530, 56, C["goldS"], 0, 0); [a.ink([(110, y), (410, y - 5), (710 - (y == 760) * 260, y)], 6, C["creamS"]) for y in (620, 690, 760)]; a.ink([(440, 880), (500, 820), (520, 890), (570, 830), (600, 880), (700, 850)], 8, C["cobS"]); return a


def carimbo2(s="NULO", cor="red"):
    a = Art(900, 420, 1590 + len(s)); a.fill(poly([(40, 60), (860, 40), (866, 350), (34, 372)]), C["cream"], .95, sp=False); a.outline(poly([(40, 60), (860, 40), (866, 350), (34, 372)]), 20, 4, C[cor]); a.outline(poly([(70, 90), (830, 72), (836, 322), (64, 342)]), 7, 4, C[cor]); txt(a, s, 450, 268, 190 if len(s) < 6 else 140, C[cor], -1.4, 6); return a


def celular():
    a = Art(620, 1100, 1600); a.shape([(60, 40), (560, 40), (580, 70), (580, 1030), (560, 1064), (60, 1064), (40, 1030), (40, 70)], INK, 6, sp=False); a.shape(R4(66, 90, 554, 1010), C["cream"], 5, sp=False); a.shape(R4(90, 210, 530, 690), C["cobL"], 5, sp=False); a.raw('<g transform="translate(150,300) scale(.62)">'); rhino(a); a.raw("</g>")
    a.shape(R4(66, 660, 554, 1010), C["cream"], 0, sp=False); a.shape(ell(120, 150, 32, 32, 12), C["skin"], 4.5); a.ink([(170, 140), (280, 137), (380, 140)], 10, C["creamS"]); a.ink([(170, 166), (300, 164)], 8, C["creamS"]); txt(a, "VOTEM NELA", 310, 270, 62, C["cream"], 0, 0)
    a.shape([(130, 790), (96, 752), (102, 722), (130, 736), (158, 722), (164, 752)], C["red"], 5); txt(a, "100 mil", 270, 776, 56, INK, 0, 0); [a.ink([(90, y), (300, y - 3), (520 - (y == 940) * 180, y)], 9, C["creamS"]) for y in (850, 895, 940)]; return a


def medico(expr):
    """Cabeça 1000x1200, pescoço (500,860): pera invertida, barba e óculos redondos. Tipo inventado."""
    e = dict(lid=.4, brow=(0, 0), look=(0, 0), drop=0, mouth="fechada", pup=11, shock=0); e.update(elenco2.EX[expr]); a = Art(1000, 1200, 41); D = e["drop"]; J = lambda P, h=640: [(x, y + D * ease((y - h + 15) / 120)) for x, y in P]
    orelha(a, 306, 520, -1, 1.05, True); orelha(a, 694, 520, 1, 1.05); a.seed(21)
    massa(a, J([(500, 200), (640, 226), (716, 340), (712, 500), (676, 640), (620, 780), (500, 850), (380, 780), (324, 640), (288, 500), (284, 340), (360, 226)]))
    for s in (-1, 1): a.shape([(500 + 150 * s, 330), (500 + 222 * s, 300), (500 + 262 * s, 380), (500 + 246 * s, 480), (500 + 204 * s, 470), (500 + 196 * s, 390)], C["goldS"], 5); a.ticks([(500 + 220 * s, 320), (500 + 256 * s, 460)], 9, 26, -70 * s, 4, C["goldS"], 1)
    a.shape([(420, 236), (500, 150), (600, 200), (640, 170), (620, 250), (500, 262)], C["goldS"], 5)
    a.shape(J([(296, 560), (350, 640), (430, 654), (500, 640), (570, 654), (650, 640), (704, 560), (700, 720), (640, 870), (560, 950), (500, 970), (440, 950), (360, 870), (300, 720)]), C["goldS"], 5.5, shades=[(J([(280, 540), (400, 640), (400, 980), (280, 900)]), "#6b3626")]); a.ticks(J([(330, 800), (420, 920), (500, 960), (580, 920), (670, 800)]), 20, 26, 90, 4, "#6b3626", 1)
    olhos(a, e, (412, 588), 470, 36); sobr(a, e, (410, 590), 384, 54, 12, C["goldS"]); boca(a, e, 500, 742, 64); a.seed(22)
    for s in (-1, 1): a.outline(ell(500 + 88 * s, 474, 70, 70, 40), 9, 5, INK)
    a.ink([(570, 470), (500, 456), (430, 470)], 9); a.shape([(476, 480), (524, 480), (552, 560), (584, 604), (550, 646), (500, 640), (450, 648), (416, 606), (448, 560)], "#e2664f", 5, shades=[([(400, 470), (478, 480), (476, 660), (400, 660)], C["skinS"]), (ell(536, 590, 13, 11, 8), C["skinL"])]); return a


_cab = elenco2.cab
def cab(who, expr): return medico(expr) if who == "medico" else _cab(who, expr)


def tiao(mood="riso"):
    """Chimpanzé, busto 1000x1150."""
    a = Art(1000, 1150, 1610); F, FS, FL = "#4a2a22", "#2c1613", "#6b4030"
    a.shape([(180, 1150), (200, 900), (320, 790), (500, 760), (680, 790), (800, 900), (820, 1150)], F, 7, shades=[([(150, 700), (430, 740), (380, 1160), (150, 1160)], FS)]); a.ticks([(210, 900), (330, 800), (500, 770), (670, 800), (790, 900)], 26, 34, -90, 5, FS, 1)
    for s in (-1, 1): a.shape(ell(500 + 300 * s, 430, 92, 106, 14), F, 6.5); a.shape(ell(500 + 306 * s, 436, 56, 70, 12), C["skin"] if s > 0 else C["skinS"], 4.5)
    a.shape([(500, 120), (680, 150), (780, 290), (776, 480), (700, 640), (500, 700), (300, 640), (224, 480), (220, 290), (320, 150)], F, 7, shades=[([(180, 100), (420, 120), (330, 400), (400, 720), (180, 700)], FS)]); a.ticks([(330, 160), (500, 110), (670, 160)], 18, 44, -90, 6, F, 1)
    a.shape([(500, 330), (560, 264), (660, 270), (716, 370), (690, 480), (744, 600), (720, 760), (600, 840), (500, 850), (400, 840), (280, 760), (256, 600), (310, 480), (284, 370), (340, 270), (440, 264)], C["skin"], 6, shades=[([(240, 240), (380, 260), (340, 500), (380, 860), (240, 800)], C["skinS"]), (ell(640, 640, 50, 34, 10), C["skinL"])])
    lid = 1 if mood == "pisca" else .35
    for s in (-1, 1):
        x = 500 + 92 * s; Q = a.fill(ell(x, 390, 50, 46, 14), C["lilac"]); a.group(a.clip(Q)); lid < 1 and (a.fill(ell(x + 6, 398, 20, 20, 10), "#5b3524"), a.fill(ell(x + 6, 398, 12, 12, 9), INK), a.fill(ell(x + 12, 392, 4, 4, 7), "#fff", wob=0)); a.fill(R4(x - 60, 330, x + 60, 344 + 92 * lid - 8), C["skinS"], sp=False); a.end(); a.outline(Q, 4, 4); a.ink([(x - 54, 340 + 92 * lid), (x, 332 + 92 * lid), (x + 54, 340 + 92 * lid)], 10)
        a.ink([(x - 60, 320), (x, 292), (x + 60, 316)], 16, FS); a.fill(ell(500 + 24 * s, 560, 13, 9, 9, .4 * s), INK); [a.ink([(x - 40, 452 + k * 15), (x, 464 + k * 16), (x + 42, 450 + k * 14)], 3.6, FINE) for k in range(2)]
    a.ink([(440, 520), (500, 500), (560, 520)], 4.5, FINE)
    if mood == "grito": Q = a.shape([(330, 640), (500, 616), (670, 640), (640, 790), (500, 822), (360, 790)], "#3a0d12", 6); a.group(a.clip(Q)); a.shape(ell(500, 830, 110, 60, 12), "#d9525c", 4); [a.shape(R4(350 + k * 50, 600, 396 + k * 50, 668), C["cream"], 3, sp=False) for k in range(6)]; a.end(); a.outline(Q, 6, 5)
    elif mood == "riso": Q = a.shape([(300, 636), (500, 680), (700, 632), (640, 760), (500, 790), (360, 762)], "#3a0d12", 6); a.group(a.clip(Q)); [a.shape(R4(300 + k * 50, 630, 346 + k * 50, 716), C["cream"], 3, sp=False) for k in range(8)]; [a.shape(R4(320 + k * 50, 738, 366 + k * 50, 800), C["cream"], 3, sp=False) for k in range(7)]; a.end(); a.outline(Q, 6, 5)
    else: a.ink([(300, 660), (420, 706), (560, 700), (700, 650)], 9); a.ink([(690, 634), (712, 650), (704, 676)], 5)
    return a


def burro(mood=0):
    """Burro de gravata, busto 900x1100."""
    a = Art(900, 1100, 1620); K, KS, KL = "#a58a78", "#6d5648", "#cbb39c"
    a.shape([(120, 1100), (150, 900), (300, 800), (600, 800), (750, 900), (780, 1100)], C["cobL"], 7, shades=[([(100, 780), (380, 780), (340, 1110), (100, 1110)], C["cob"])]); a.shape([(330, 790), (450, 960), (570, 790)], C["cream"], 5, sp=False); a.shape([(426, 850), (476, 850), (500, 1080), (450, 1100), (404, 1080)], C["red"], 5, sp=False)
    for s, r in ((-1, -.32), (1, .46)): c, q = math.cos(r), math.sin(r); T = lambda u, v: (450 + 120 * s + u * c - v * q, 250 + u * q + v * c); a.shape([T(-44, 40), T(-66, -90), T(-20, -236), T(40, -110), T(44, 40)], K, 6.5, shades=[([T(-20, 40), T(-34, -80), T(-12, -180), T(16, -90), T(20, 40)], C["skin"])])
    a.shape([(450, 190), (590, 220), (640, 360), (610, 520), (640, 700), (580, 830), (450, 860), (320, 830), (260, 700), (290, 520), (260, 360), (310, 220)], K, 7, shades=[([(230, 180), (380, 200), (350, 560), (380, 870), (230, 860)], KS)]); a.shape([(450, 600), (580, 610), (630, 710), (580, 822), (450, 850), (320, 822), (270, 710), (320, 610)], KL, 5.5)
    a.shape([(400, 210), (450, 110), (500, 210), (480, 330), (450, 380), (420, 320)], KS, 5); 
    for s in (-1, 1): x = 450 + 92 * s; Q = a.fill(ell(x, 420, 46, 42, 14), C["lilac"]); a.group(a.clip(Q)); a.fill(ell(x + (14 if s < 0 else -14), 428, 12, 12, 9), INK); a.fill(R4(x - 60, 360, x + 60, 410), KS, sp=False); a.end(); a.outline(Q, 4, 4); a.ink([(x - 50, 412), (x, 404), (x + 50, 412)], 10); a.fill(ell(450 + 60 * s, 690, 20, 14, 10, .4 * s), INK)
    a.ink([(340, 770), (450, 794), (560, 764)], 8); [a.shape(R4(420 + k * 34, 784, 452 + k * 34, 836), C["cream"], 4, sp=False) for k in range(2)]; return a


def esqueleto():
    """Esqueleto de rinoceronte montado, 1700x1150."""
    a = Art(1700, 1150, 1630); B, S = C["cream"], C["creamS"]; o = lambda p, w=30: tube(a, p, [w * 1.25, w * .8, w * 1.25], B, S, 5)
    a.shape(R4(80, 1040, 1500, 1130), C["goldS"], 7, sp=False, shades=[(R4(80, 1040, 500, 1130), "#6b3626")]); [a.ink([(x, 480), (x, 1040)], 9, C["gold"]) for x in (420, 1000)]
    for x, q in ((330, -20), (1040, 20)): o([(x + 60, 560), (x + 60 + q, 700), (x + 40, 800)], 36); o([(x + 40, 800), (x + 56, 900), (x + 40, 1010)], 30)
    sp_ = spline([(210, 520), (380, 400), (640, 370), (900, 390), (1080, 420), (1190, 470)]); 
    for k in range(9): x, y = sp_[int(len(sp_) * (.30 + k * .06))]; a.ink([(x, y), (x + 60, y + 150), (x + 30, y + 290), (x - 40, y + 330)], 24, INK); a.ink([(x, y), (x + 60, y + 150), (x + 30, y + 288), (x - 36, y + 326)], 15, B)
    for k in range(0, 19): x, y = sp_[min(int(len(sp_) * k / 18.5), len(sp_) - 1)]; a.shape([(x - 20, y + 24), (x - 16, y - 14), (x - 4, y - 62), (x + 12, y - 58), (x + 16, y - 12), (x + 22, y + 24)], B, 4.5, shades=[(R4(x - 30, y - 70, x - 4, y + 40), S)])
    [a.shape(ell(196 - k * 22, 552 + k * 34, 15, 13, 9), B, 4) for k in range(6)]; a.shape([(250, 450), (380, 430), (420, 540), (330, 600), (240, 560)], B, 6, shades=[(R4(220, 420, 310, 610), S)]); a.shape([(990, 440), (1080, 430), (1090, 620), (1010, 600)], B, 6)
    for x, q in ((250, -30), (960, 24)): o([(x + 50, 580), (x + 60 + q, 720), (x + 50, 820)], 42); o([(x + 50, 820), (x + 62, 920), (x + 50, 1020)], 34); [a.shape(ell(x + 24 + k * 28, 1028, 16, 14, 9), B, 4) for k in range(3)]
    a.shape([(1170, 420), (1260, 380), (1380, 410), (1460, 470), (1590, 500), (1610, 560), (1560, 600), (1440, 600), (1330, 590), (1230, 560), (1170, 500)], B, 7, shades=[([(1150, 520), (1400, 560), (1620, 550), (1620, 620), (1150, 620)], S)]); a.shape([(1230, 590), (1360, 640), (1560, 636), (1540, 676), (1360, 690), (1240, 650)], B, 6, shades=[([(1200, 640), (1560, 660), (1560, 700), (1200, 700)], S)])
    a.shape(ell(1330, 480, 38, 32, 12), INK, 5); a.fill(ell(1560, 530, 20, 12, 9), INK); [a.shape(R4(1400 + k * 30, 596, 1426 + k * 30, 632), B, 3.6, sp=False) for k in range(5)]
    a.shape([(1500, 478), (1540, 360), (1620, 250), (1616, 380), (1590, 500)], S, 6); a.shape([(1390, 420), (1410, 340), (1450, 290), (1464, 370), (1462, 470)], S, 6); return a


def museu():
    a = Art(W0, H0, 1640); a.fill(R4(0, 0, W0, H0), C["creamS"], sp=False); a.fill([(700, 0), (1200, 0), (900, H0), (300, H0)], C["cream"], .6, sp=False)
    for x in (110, 1500): a.shape(R4(x, 380, x + 190, 1500), C["cream"], 6, sp=False, shades=[(R4(x, 380, x + 70, 1500), "#7f78a8")]); a.shape(R4(x - 34, 320, x + 224, 390), C["gold"], 6, sp=False)
    for x in (480, 1010): a.shape([(x, 1000), (x, 560), (x + 60, 470), (x + 160, 440), (x + 260, 470), (x + 320, 560), (x + 320, 1000)], C["sky"], 7, sp=False); a.ink([(x + 160, 446), (x + 160, 1000)], 9); a.ink([(x, 730), (x + 320, 730)], 9)
    a.shape(R4(-30, 1490, 1840, 2620), C["cob"], 7, sp=False); a.fill([(0, 1500), (600, 1500), (300, 2600), (0, 2600)], C["cobS"], sp=False); [a.ink([(x, 1494), ((x - 900) * 2.4 + 900, 2600)], 5, op=.6) for x in range(0, 1850, 150)]; return a


def cordao():
    a = Art(W0, 420, 1650); P = lambda x: a.shape(R4(x, 60, x + 34, 400), C["gold"], 6, sp=False, shades=[(R4(x, 60, x + 13, 400), C["goldS"])])
    for x in range(-60, 1800, 420): tube(a, [(x + 17, 90), (x + 227, 210), (x + 437, 90)], [30, 34, 30], C["red"], C["redS"], 5)
    for x in range(-60, 1900, 420): P(x); a.shape(ell(x + 17, 50, 36, 36, 12), C["gold"], 5.5)
    return a


def urna_e(tela="VEREADOR"):
    a = Art(1200, 860, 1660); a.shape([(60, 120), (1140, 110), (1170, 790), (30, 800)], C["cream"], 8, sp=False, shades=[(R4(20, 90, 330, 820), C["creamS"])]); a.shape(R4(110, 190, 660, 700), "#24304f", 7, sp=False); a.shape(R4(140, 220, 630, 670), C["sky"], 5, sp=False); txt(a, tela, 385, 310, 66, INK, 0, 0)
    for k in range(5): a.shape(R4(172 + k * 88, 380, 244 + k * 88, 480), C["cream"], 5, sp=False)
    txt(a, "NÚMERO?", 385, 600, 70, C["red"], 0, 2); a.shape(R4(710, 190, 1090, 750), INK, 7, sp=False)
    for k in range(9): x, y = 760 + (k % 3) * 104, 220 + (k // 3) * 92; a.shape(R4(x, y, x + 72, y + 64), "#4b3a3c", 4.5, sp=False); txt(a, str(k + 1), x + 36, y + 50, 48, C["cream"], 0, 0)
    a.shape(R4(864, 496, 936, 560), "#4b3a3c", 4.5, sp=False); txt(a, "0", 900, 546, 48, C["cream"], 0, 0)
    for x, w, c, s in ((726, 100, C["cream"], "BRANCO"), (836, 110, C["gold"], "CORRIGE"), (956, 122, "#5fae6a", "CONFIRMA")): a.shape(R4(x, 610, x + w, 704), c, 5, sp=False); txt(a, s, x + w / 2, 666, 21, INK, 0, 0)
    return a


def podio():
    a = Art(1500, 760, 1670)
    for x, y, c, n in ((80, 300, "cobL", "2"), (980, 400, "gold", "3"), (530, 160, "red", "1")): s = {"cobL": "cob", "gold": "goldS", "red": "redS"}[c]; a.shape(R4(x, y, x + 440, 750), C[c], 7, sp=False, shades=[(R4(x, y, x + 140, 750), C[s])]); a.shape(R4(x - 16, y - 30, x + 456, y + 24), C["cream"], 6, sp=False); txt(a, n, x + 220, y + 250, 230, C["cream"], 0, 0)
    return a


def livro():
    a = Art(900, 1050, 1680); a.shape([(60, 50), (800, 40), (850, 80), (856, 1000), (80, 1012), (56, 970)], C["cream"], 6, sp=False); a.shape([(50, 40), (800, 30), (806, 960), (44, 972)], C["cob"], 8, sp=False, shades=[(R4(20, 20, 190, 990), C["cobS"])]); txt(a, "LIVRO DOS", 440, 220, 100, C["cream"], 0, 2); txt(a, "RECORDES", 440, 340, 122, "gold" and C["gold"], 0, 2)
    a.shape([(330, 460), (550, 460), (540, 620), (480, 690), (400, 690), (340, 620)], C["gold"], 6.5, shades=[([(320, 450), (400, 450), (410, 700), (320, 700)], C["goldS"])]); [a.outline(ell(440 + 130 * s, 540, 44, 54, 26), 14, 4, C["goldS"]) for s in (-1, 1)]; a.shape(R4(415, 690, 465, 770), C["goldS"], 5, sp=False); a.shape(R4(340, 766, 540, 820), C["gold"], 6, sp=False); return a


def dicionario():
    a = Art(1400, 900, 1690); a.shape([(40, 90), (700, 130), (1360, 90), (1370, 840), (700, 870), (30, 840)], C["red"], 8, sp=False); a.shape([(70, 70), (380, 40), (700, 110), (700, 830), (380, 770), (74, 800)], C["cream"], 6, shades=[([(560, 60), (710, 100), (710, 840), (600, 800)], C["creamS"])]); a.shape([(700, 110), (1020, 40), (1330, 70), (1326, 800), (1020, 770), (700, 830)], C["cream"], 6, shades=[([(690, 100), (790, 80), (780, 810), (690, 840)], C["creamS"])])
    [a.ink([(120, y), (370, y - 16), (600, y + 14)], 7, C["creamS"]) for y in range(170, 740, 52)]; txt(a, "voto", 1030, 230, 110, C["cobS"], 0, 0); txt(a, "cacareco", 1030, 350, 124, C["red"], 0, 0); a.ink([(830, 392), (1030, 386), (1230, 392)], 6); txt(a, "voto de", 1030, 500, 86, INK, 0, 0); txt(a, "protesto", 1030, 600, 86, INK, 0, 0); return a


def programa(n=2):
    a = Art(900, 1120, 1700); a.shape([(70, 70), (830, 60), (836, 1050), (64, 1060)], C["cream"], 7, sp=False, shades=[(R4(40, 40, 210, 1080), C["creamS"])]); [a.shape(R4(30, y, 870, y + 70), C["gold"], 7, sp=False, shades=[(R4(30, y, 300, y + 70), C["goldS"])]) for y in (30, 1030)]; txt(a, "PROGRAMA", 450, 220, 116, C["red"], -.5, 4); a.ink([(130, 256), (450, 250), (770, 256)], 6)
    for k, (p, q, r) in enumerate([("1.", "NÃO CUMPRIR", "NADA"), ("2.", "REVOGAR A", "GRAVIDADE")][:n]): y = 400 + k * 320; txt(a, p, 165, y, 110, C["red"], 0, 0); txt(a, q, 500, y, 80, C["cobS"], 0, 0); txt(a, r, 500, y + 96, 92, C["cobS"], 0, 0)
    return a


def mapa():
    """Américas estilizadas 1300x1500: São Paulo (850,1130) e Montreal (640,380)."""
    a = Art(1300, 1500, 1710); K = dict(shades=[])
    a.shape([(90, 220), (180, 130), (330, 150), (430, 100), (560, 130), (600, 220), (680, 170), (800, 250), (770, 330), (690, 380), (650, 470), (580, 560), (560, 640), (500, 610), (420, 640), (440, 720), (520, 740), (560, 800), (620, 830), (580, 850), (480, 800), (390, 740), (330, 640), (270, 540), (230, 420), (130, 330)], C["cobL"], 8, segs=9, shades=[([(60, 80), (300, 80), (260, 500), (400, 800), (200, 700)], C["cob"])])
    a.shape([(620, 830), (720, 810), (820, 860), (960, 940), (1010, 1020), (950, 1100), (880, 1160), (820, 1240), (760, 1330), (730, 1440), (690, 1450), (690, 1300), (680, 1150), (610, 1030), (570, 930)], C["gold"], 8, segs=9, shades=[([(540, 800), (700, 800), (690, 1100), (740, 1460), (600, 1400)], C["goldS"])]); txt(a, "CANADÁ", 420, 260, 76, C["cream"], -4); txt(a, "SÃO PAULO", 1060, 1220, 62, C["cream"], 0, 0); txt(a, "MONTREAL", 1040, 330, 62, C["cream"], 0, 0); return a


def ponto():
    a = Art(120, 120, 1720); a.shape(ell(60, 60, 34, 34, 14), C["red"], 7); return a


def nota(k=0):
    a = Art(260, 340, 1730 + k); c = [C["red"], C["gold"], C["cream"]][k % 3]; a.shape(ell(80, 270, 58, 42, 12, -.3), c, 7); a.shape(R4(122, 40, 142, 266), c, 5, sp=False); a.shape([(122, 36), (220, 80), (226, 160), (142, 116)], c, 6); return a


def barra(cor):
    a = Art(300, 800, 1740); a.shape(R4(20, 10, 280, 790), C[cor], 7, sp=False, shades=[(R4(20, 10, 110, 790), C[cor + "S"] if cor + "S" in C else C["cob"])]); return a


def interroga():
    a = Art(500, 700, 1750); a.raw(f'<text x="250" y="560" font-family="Fredoka" font-weight="700" font-size="640" text-anchor="middle" fill="{INK}" stroke="{INK}" stroke-width="44" stroke-linejoin="round">?</text>'); txt(a, "?", 250, 560, 640, "#ffe21a", 0, 0); return a


def medalha():
    a = Art(360, 520, 1760); a.shape([(90, 10), (180, 10), (220, 260), (150, 280)], C["red"], 6, sp=False); a.shape([(270, 10), (180, 10), (140, 260), (210, 280)], C["cobL"], 6, sp=False); a.shape(ell(180, 370, 128, 128, 20), C["goldS"], 7, shades=[(ell(210, 350, 96, 96, 16), C["gold"])]); txt(a, "3º", 184, 420, 130, C["cream"], 0, 0); return a


def voador(k):
    """Figurante de corpo inteiro, para flutuar."""
    a = Art(420, 1150, 1820 + k); c = [C["cobS"], C["hair"], C["goldS"]][k % 3]
    for s in (-1, 1): a.shape([(210 + 14 * s, 720), (210 + 118 * s, 720), (210 + 128 * s, 960), (210 + 48 * s, 960)], c, 6, sp=False); a.shape([(210 + 40 * s, 950), (210 + 132 * s, 950), (210 + 186 * s, 1010), (210 + 44 * s, 1016)], C["red"] if k % 2 else C["hair"], 6, sp=False)
    b = tipo(k, "riso", True); a.group(a.clip(poly(R4(-10, 0, 430, 760)))); a.b += b.b; a.end(); a.ink([(60, 760), (210, 766), (360, 760)], 9); return a
