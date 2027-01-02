"""Elenco e objetos da série "E se...?" (EP05). Tudo desenhado em código; ninguém é retrato."""
import sys, os
_A = os.path.dirname(os.path.abspath(__file__)); sys.path += [_A + "/../ep04_santos_dumont", _A + "/../ep03_cafe", _A + "/../ep02_lagosta"]
import arte4
from arte4 import *
VN, VNS, VNL = "#4fae7a", "#2c7a58", "#a9e0b4"   # verde de nota
PK, PKS, PKL = "#f08fa8", "#c4607e", "#ffc4cf"   # porquinho
CAST = arte4.CAST; CAST.update(voce=("camisa", "gold", .88, "moreno"), rico=("camisa", "gold", .88, "moreno"))


def cab(who, expr):
    """'voce': cachos fofos e cara de quem acabou de acordar. 'rico': o mesmo, de óculos escuros."""
    if who not in ("voce", "rico"): return arte4.cab(who, expr)
    tom("moreno"); e = dict(lid=.4, brow=(0, 0), look=(0, 0), drop=0, mouth="fechada", pup=11, shock=0); e.update(EX[expr]); a = Art(1000, 1200, 5600); D = e["drop"]; J = lambda P, h=640: [(x, y + D * ease((y - h + 15) / 120)) for x, y in P]; h, hs = "#3a2030", "#22121e"
    [a.shape(ell(x, y, r, r * .95, 12), h, 6, shades=[(ell(x - r * .5, y + r * .3, r, r, 9), hs)]) for x, y, r in ((270, 470, 100), (730, 470, 100), (300, 340, 110), (700, 340, 110))]
    orelha(a, 292, 560, -1, 1.05, True); orelha(a, 708, 560, 1, 1.05); a.seed(3); massa(a, J([(500, 290), (650, 310), (716, 450), (706, 630), (630, 790), (500, 864), (370, 790), (294, 630), (284, 450), (350, 310)]), J([(626, 650), (686, 630), (666, 730), (620, 736)]))
    olhos(a, e, (408, 592), 540, 44); sobr(a, e, (404, 596), 452, 54, 13, h); boca(a, e, 500, 760, 66); a.shape([(480, 560), (520, 560), (556, 640), (500, 676), (444, 640)], NZ["moreno"], 5)
    [a.shape(ell(x, y, r, r * .92, 12), h, 6, shades=[(ell(x - r * .5, y + r * .4, r, r * .8, 9), hs)]) for x, y, r in ((330, 290, 92), (670, 290, 92), (420, 220, 104), (580, 220, 104), (500, 290, 84))]
    if who == "rico": a.ink([(300, 520), (500, 500), (700, 520)], 16, "#170b08", taper=.05); [a.shape([(500 + 24 * s, 496), (500 + 190 * s, 490), (500 + 180 * s, 590), (500 + 110 * s, 622), (500 + 40 * s, 590)], "#221a30", 7, shades=[([(500 + 60 * s, 480), (500 + 100 * s, 480), (500 + 60 * s, 620), (500 + 30 * s, 620)], "#6a5f8c")]) for s in (-1, 1)]; a.outline(ell(500, 960, 120, 90, 26), 16, 5, SD)
    tom("claro"); return a


# ---------- FUNDOS ----------
def rua5(t="dia"):
    """Rua de bairro: casinhas coladas, caixa-d'água, fio de poste, asfalto."""
    n = t == "noite"; a = Art(W0, H0, 5010); cs = ("#f2a65e", "#7fc4b4", "#f0c24a", "#e9839a", "#8fa6d8", "#f2a65e")
    for j, x in enumerate(range(-40, 1800, 310)):
        c = cs[j % 6] if not n else ("#4a4a80", "#3d4488")[j % 2]; y = 860 + (j * 83) % 130; a.shape(R4(x + 190, y - 150, x + 290, y - 50), "#4f8ac0" if not n else "#333a78", 6, shades=[(R4(x + 180, y - 160, x + 220, y - 40), "#2f6494")]); a.shape(R4(x, y, x + 306, 1420), c, 7, sp=False, shades=[(R4(x, y, x + 60, 1420), "#00000022")]); a.shape(R4(x - 10, y - 40, x + 316, y + 16), "#c2603c" if not n else "#262c60", 6, sp=False)
        a.shape(R4(x + 40, y + 110, x + 140, y + 230), "#bcd8e4" if not n else "#ffd76a", 6, sp=False); a.ink([(x + 90, y + 112), (x + 90, y + 228)], 5); a.shape(R4(x + 186, y + 150, x + 276, 1420), ("#2f6fa8", "#8a4a3a", "#356b4c")[j % 3], 6, sp=False); a.dots(x + 256, y + 330, 3, 3, 3, 5, SD, 1)
    for x in (300, 1240): a.shape(R4(x, 380, x + 34, 1430), "#8a7a78", 6, sp=False); a.ink([(x - 110, 440), (x + 150, 436)], 20, "#5a4a4c", taper=.05)
    for d in (0, 34): a.ink([(-40, 470 + d), (300, 440 + d), (780, 560 + d), (1250, 440 + d), (1840, 530 + d)], 6)
    a.fill(R4(0, 1410, W0, 1480), "#d8cdd2" if not n else "#4a4a80", sp=False); a.fill(R4(0, 1480, W0, H0), "#6a6478" if not n else "#262c60", sp=False); [a.shape([(x, 1700), (x + 190, 1700), (x + 170, 1740), (x - 20, 1740)], "#f6e7b0", 0, sp=False) for x in range(-40, 1800, 330)]; return a


def quarto5(t="dia"):
    """Quarto simples à noite: parede azul, janela com lua, pôster."""
    a = Art(W0, H0, 5020); a.fill(R4(0, 0, W0, H0), "#3d4a8c", sp=False); [a.fill(R4(x, 0, x + 60, 1700), "#46549a", sp=False) for x in range(0, 1800, 150)]
    a.shape(R4(480, 480, 920, 960), W_, 9, sp=False); a.shape(R4(514, 514, 886, 926), "#1d2150", 6, sp=False); a.shape(ell(780, 640, 62, 62, 18), "#fbe9a0", 0); a.dots(660, 720, 120, 170, 26, 6, W_, .9); a.ink([(700, 514), (700, 926)], 14, W_, taper=.05); a.ink([(514, 720), (886, 720)], 14, W_, taper=.05)
    a.shape(R4(1080, 520, 1330, 850), "#e9839a", 7, sp=False); txt(a, "R$", 1205, 730, 130, W_, -4, 0); a.fill(R4(0, 1560, W0, H0), "#2b3470", sp=False); a.shape(ell(900, 1990, 560, 190, 30), "#e9839a", 7); a.outline(ell(900, 1990, 450, 140, 40), 12, 5, W_); [a.shape(ell(x, y, 74, 34, 14), SD, 6) for x, y in ((820, 1960), (960, 2010))]; return a


# ---------- OBJETOS ----------
def carro(c=0, meio=0):
    """Carro esportivo de perfil, bico para a esquerda. 1300x560. meio=1: serrado ao meio."""
    k, s, l = (("#d8392f", "#9a2030", "#ff8a6a"), ("#f0c24a", "#c48a2a", "#fbe08e"), ("#3f8fd0", "#25609a", "#9ad0f4"), ("#4fae7a", "#2c7a58", "#a9e0b4"))[c]; a = Art(1300, 560, 5100 + c); cut = [(700, 90), (660, 170), (720, 250), (660, 330), (710, 430)]
    P = [(40, 330), (120, 240), (420, 200), (560, 90), (860, 80), (1060, 190), (1240, 210), (1262, 340), (1240, 430), (60, 430)] if not meio else [(40, 330), (120, 240), (420, 200), (560, 90)] + cut + [(60, 430)]
    a.shape(P, k, 9, sp=False, shades=[(R4(0, 330, 1300, 560), s), ([(130, 250), (420, 212), (440, 236), (140, 280)], l)]); a.shape([(480, 204), (588, 112), (660, 108), (650, 210)] if meio else [(480, 204), (588, 112), (700, 108), (700, 206)], "#cfe8f2", 6, sp=False); meio or a.shape([(730, 108), (850, 108), (970, 196), (730, 206)], "#cfe8f2", 6, sp=False)
    a.shape([(56, 290), (150, 268), (140, 318), (60, 326)], "#fff2b0", 5, sp=False); meio or a.shape(R4(1206, 232, 1252, 292), "#ff7a5a", 5, sp=False); meio or a.shape([(1090, 190), (1240, 120), (1270, 140), (1180, 206)], s, 6, sp=False)
    if meio: [a.ink([(700, 250 + q * 40), (770 + q * 14, 240 + q * 66)], 7, ("#d8392f", INK, SD)[q]) for q in range(3)]
    for x in ((290,) if meio else (290, 1020)): a.shape(ell(x, 430, 108, 108, 22), "#2a2030", 9); a.shape(ell(x, 430, 60, 60, 16), "#cfc8d8", 6); [a.ink([(x, 430), (x + 56 * math.cos(q * 1.2566), 430 + 56 * math.sin(q * 1.2566))], 8) for q in range(5)]
    return a


def mansao():
    """Mansão exagerada, com colunas, fonte e um flamingo. 1700x1150."""
    a = Art(1700, 1150, 5120); Wl, Ws = "#fff3dc", "#e0c4a0"
    for x0, x1, y in ((60, 620, 470), (1080, 1640, 470)): a.shape(R4(x0, y, x1, 1080), Wl, 8, sp=False, shades=[(R4(x0, y, x0 + 90, 1080), Ws)]); a.shape([(x0 - 30, y), (x0 + 120, y - 130), (x1 - 120, y - 130), (x1 + 30, y)], "#e2664f", 8, sp=False); [a.shape(R4(x0 + 70 + q * 160, v, x0 + 170 + q * 160, v + 170), "#9ad0e4", 6, sp=False) for q in range(3) for v in (540, 810)]
    a.shape(R4(560, 360, 1140, 1080), Wl, 8, sp=False); a.shape([(510, 370), (850, 110), (1190, 370)], "#f0c24a", 9, sp=False, shades=[([(510, 380), (850, 110), (760, 380)], "#c48a2a")]); a.shape(ell(850, 285, 52, 52, 16), "#9ad0e4", 6); a.shape([(740, 1080), (740, 800), (850, 720), (960, 800), (960, 1080)], "#8a4a3a", 8, sp=False); a.ink([(850, 740), (850, 1076)], 7)
    for x in (600, 690, 970, 1060): a.shape(R4(x, 420, x + 46, 1080), W_, 6, sp=False, shades=[(R4(x, 420, x + 14, 1080), Ws)]); a.shape(R4(x - 12, 400, x + 58, 430), SD, 5, sp=False)
    a.shape(R4(20, 1076, 1680, 1140), VD, 7, sp=False); a.ink([(1480, 1076), (1470, 980), (1500, 940), (1470, 890)], 20, PK, taper=.1); a.shape(ell(1510, 950, 60, 40, 12), PK, 6); a.shape(ell(1462, 880, 26, 22, 10), PK, 5); return a


def porco(k=0):
    """Cofrinho de porco de frente para a câmera. 900x860. k=1: estufado e feliz."""
    a = Art(900, 860, 5140 + k); w = 1.12 if k else 1.0; [a.shape(R4(x - 46, 680, x + 46, 820), PKS, 7) for x in (250, 360, 560, 670)]; [a.shape([(450 + 150 * s, 250), (450 + 290 * s, 90), (450 + 340 * s, 300)], PKS, 7, sp=False) for s in (-1, 1)]
    a.shape(ell(450, 460, 350 * w, 300 * w, 26), PK, 9, shades=[(ell(330, 600, 420 * w, 300 * w, 20), PKS), (ell(590, 290, 90, 50, 12, -.3), PKL)]); a.shape(R4(370, 176 - 22 * k, 530, 204 - 22 * k), "#4a2030", 5, sp=False); [a.shape(ell(450 + 130 * s, 390, 50, 56 if not k else 24, 16), "#fff", 6) for s in (-1, 1)]; [a.fill(ell(450 + 130 * s, 396, 16, 18 if not k else 12, 10), INK) for s in (-1, 1)]
    a.shape(ell(450, 540, 130, 92, 18), PKL, 7); [a.fill(ell(450 + 48 * s, 540, 20, 32, 10), "#8a3050") for s in (-1, 1)]; a.ink([(350, 660), (450, 700 + 20 * k), (550, 660)], 9); return a


def nota5(k=0, f=0):
    """Nota de dinheiro com cara e perninhas, correndo. 760x760. f = passo."""
    a = Art(760, 760, 5160 + k * 4 + f % 4); L = [((300, 520), (200, 600), (110, 690)), ((460, 520), (540, 600), (480, 710))] if f % 2 == 0 else [((300, 520), (330, 620), (250, 710)), ((460, 520), (600, 570), (670, 660))]
    for P in L: a.ink(P, 30, INK, taper=.05); a.ink(P, 18, VNS, taper=.05); x, y = P[-1]; a.shape(ell(x - 20, y + 6, 46, 24, 10), "#d8392f", 6)
    a.shape([(40, 170), (720, 130), (732, 500), (56, 544)], VN, 9, sp=False, shades=[([(40, 420), (740, 380), (740, 560), (40, 560)], VNS)]); a.shape([(84, 210), (682, 174), (690, 460), (98, 498)], VNL, 6, sp=False); txt(a, "100", 180, 300, 84, VNS, -3, 0); txt(a, "100", 596, 440, 84, VNS, -3, 0)
    [a.shape(ell(x, 300, 56, 64, 16), "#fff", 6) for x in (320, 450)]; [a.fill(ell(x - 20, 306, 20, 24, 10), INK) for x in (320, 450)]; a.ink([(262, 212), (350, 246)], 14); a.ink([(510, 196), (424, 240)], 14); a.shape([(290, 390), (480, 380), (450, 450), (380, 470), (316, 452)], "#5a1a28", 6); a.fill([(300, 393), (470, 384), (460, 408), (310, 414)], "#fff", sp=False); return a


def celular(t="R$ 1.000.000.000", sub="SALDO"):
    """Telefone com o saldo na tela. 900x1500."""
    a = Art(900, 1500, 5180); a.shape([(70, 110), (130, 50), (770, 50), (830, 110), (830, 1390), (770, 1450), (130, 1450), (70, 1390)], "#2a2440", 11, sp=False); a.shape(R4(116, 130, 784, 1370), "#f6f1ff", 7, sp=False, shades=[(R4(116, 130, 784, 400), "#6a4fc0")]); txt(a, "MEU BANCO", 450, 300, 92, W_, 0, 2); txt(a, sub, 450, 540, 90, "#6a4fc0", 0, 4)
    a.shape(R4(150, 600, 750, 830), VNL, 7, sp=False); txt(a, t, 450, 750, int(min(150, 560 / (.58 * len(t)))), VNS, 0, 0); [a.shape(R4(160 + q * 200, 920, 330 + q * 200, 1080), c, 6) for q, c in enumerate((SD, PK, "#8fa6d8"))]; [a.shape(R4(160, y, 740, y + 60), "#dcd2f4", 4, sp=False) for y in (1150, 1250)]; return a


def saldo(t="990", sub="MILHÕES", c=0):
    """Placa de saldo, como painel de loja. 1200x800. c=1 verde (subiu)."""
    a = Art(1200, 800, 5200 + c); a.shape([(40, 60), (1160, 40), (1170, 750), (30, 764)], "#2a2440", 11, sp=False); a.shape([(86, 106), (1114, 88), (1122, 704), (78, 716)], ("#3d2f6a", "#1f5a44")[c], 7, sp=False); [a.shape(ell(x, y, 15, 15, 9), SD, 4) for x in range(110, 1130, 92) for y in (76, 740)]
    z = int(min(360, 900 / (.6 * len(t)))); txt(a, t, 600, 470, z, ("#ffe21a", "#a9f0b4")[c], -1, 0); txt(a, sub, 600, 640, min(140, int(900 / (.68 * len(sub)))), W_, -1, 4); return a


def churras():
    """Churrasqueira de tambor com espetos. 1300x900."""
    a = Art(1300, 900, 5220); [a.ink([(x, 480), (x + d, 880)], 28, "#4a3a40", taper=.05) for x, d in ((260, -60), (1040, 60))]; a.shape([(120, 300), (1180, 290), (1120, 560), (180, 570)], "#4f6078", 10, sp=False, shades=[(R4(100, 440, 1200, 600), "#33405a")]); a.shape(R4(90, 262, 1210, 312), "#7f8fae", 7, sp=False); [a.shape(ell(x, 262, 56, 24, 10), ("#ef7a2c", "#ffc93c")[q % 2], 0) for q, x in enumerate(range(170, 1160, 96))]
    for q, x in enumerate(range(200, 1160, 150)): a.ink([(x, 330), (x + 20, 30)], 12, "#a8a4bc", taper=.05); [a.shape(ell(x + 6 + v * .05, 240 - v, 54, 38, 11), ("#9a4a30", "#c2603c", "#7a3324")[(q + v // 70) % 3], 6) for v in (0, 70, 140)]
    return a


def cama():
    """Cama vista de lado, pé para a direita, com cobertor. 1500x800 (a cabeça entra à esquerda)."""
    a = Art(1500, 800, 5240); a.shape(R4(40, 60, 110, 780), CQ, 8, sp=False); a.shape(R4(1400, 300, 1470, 780), CQ, 8, sp=False); a.shape(R4(90, 560, 1420, 700), "#a8683c", 8, sp=False); a.shape(R4(100, 440, 1410, 580), W_, 8); a.shape([(480, 330), (700, 250), (1000, 300), (1240, 270), (1400, 360), (1410, 620), (460, 620)], "#e2664f", 9, shades=[(R4(440, 500, 1420, 640), "#b0403c")]); [a.shape(ell(x, y, 42, 42, 14), SD, 5) for x, y in ((660, 420), (880, 500), (1080, 400), (1290, 490))]; return a


def travesseiro():
    a = Art(560, 320, 5260); a.shape([(40, 80), (280, 40), (520, 80), (540, 240), (280, 290), (30, 240)], W_, 8, shades=[(R4(0, 180, 560, 320), "#d8cde0")]); return a


def prato5():
    """Prato com talheres. 1200x420."""
    a = Art(1200, 420, 5280); a.shape(ell(600, 220, 480, 150, 30), W_, 9, shades=[(ell(600, 300, 480, 130, 24), "#d8cde0")]); a.shape(ell(600, 206, 340, 92, 26), "#efe6f6", 6); a.ink([(70, 40), (70, 390)], 26, "#a8a4bc", taper=.05); [a.ink([(50 + q * 20, 20), (50 + q * 20, 130)], 10, "#a8a4bc", taper=.05) for q in range(3)]; a.ink([(1140, 30), (1140, 390)], 30, "#a8a4bc", taper=.2); return a


def papel(c1="#f6dfae", c2="#eccb8a"):
    """Papel de parede com moedinhas e cifrões. Período 240 x 240."""
    a = Art(2640, 2640, 5400); a.fill(R4(0, 0, 2640, 2640), c1, sp=False, wob=0)
    for r in range(23):
        for k in range(-1, 12): x, y = k * 240 + (r % 2) * 120, r * 120; a.raw(f'<g transform="translate({x},{y}) rotate({-12 if r % 2 else 12})"><circle r="40" fill="{c2}"/><text y="21" font-family="Fredoka" font-weight="700" font-size="58" text-anchor="middle" fill="{c1}">$</text></g>')
    return a


def frente4(k=0):
    """k=0 vira muro baixo de tijolo; o resto vem do EP04."""
    if k: return arte4.frente4(k)
    a = Art(W0, 1300, 5410); a.shape(R4(-40, 90, 1840, 1300), "#d9825a", 7, sp=False); a.shape(R4(-40, 40, 1840, 110), "#f0e2d0", 7, sp=False, shades=[(R4(-40, 82, 1840, 110), "#cdb8a6")])
    for r in range(12): y = 130 + r * 96; a.ink([(-40, y + 90), (1840, y + 90)], 7, "#a8573c", taper=.05); [a.ink([(x + (r % 2) * 90, y), (x + (r % 2) * 90, y + 88)], 7, "#a8573c", taper=.05) for x in range(-20, 1840, 180)]
    [a.fill(R4(x + 8, y + 8, x + 168, y + 82), "#e99a70", .8, sp=False) for x, y in ((250, 226), (880, 130), (1150, 418), (520, 514), (1420, 226), (70, 610), (790, 706))]; return a


# ---------- SEGUNDA LEVA (shorts 02 a 07) ----------
CAST.update(ruivo5=("listra", "cob", .8, "claro"), padeiro=("camisa", "cream", 1.1, "claro"), primo=("camisa", "red", .84, "moreno"), cabral=("terno", "red", 1.0, "claro"))
_cab5 = cab


def cab(who, expr):
    """Coadjuvantes montados sobre o elenco do EP04, com um acessório que os identifica."""
    if who == "ruivo5": a = arte4.cab("ruivo", expr); return a
    if who == "padeiro":
        a = arte4.cab("milionario", expr); a.shape([(214, 400), (230, 300), (190, 200), (290, 120), (400, 130), (500, 70), (610, 130), (720, 120), (810, 200), (770, 300), (786, 400), (500, 430)], W_, 8, shades=[(R4(180, 60, 380, 440), "#d8cde0")]); return a
    if who == "primo":
        a = _cab5("voce", expr); a.shape([(250, 380), (270, 230), (400, 150), (600, 150), (730, 230), (750, 380), (500, 350)], "#3f8fd0", 7, shades=[(R4(240, 140, 400, 390), "#25609a")]); a.shape([(250, 380), (500, 340), (750, 380), (860, 420), (700, 430), (500, 400), (260, 420)], "#25609a", 7); return a
    if who == "cabral":
        a = arte4.cab("milionario", expr); a.shape([(200, 380), (240, 230), (400, 120), (640, 110), (770, 230), (810, 390), (500, 410)], "#35508a", 8, shades=[(R4(190, 100, 400, 420), "#22386a")]); a.shape([(600, 200), (760, 60), (900, 60), (960, 160), (820, 200), (700, 260)], W_, 7); a.shape([(196, 360), (500, 380), (812, 366), (816, 430), (500, 450), (192, 424)], SD, 6); return a
    return _cab5(who, expr)


def moeda5(t="1", sub="CENTAVO"):
    """Moeda grande com carinha de paisagem. 800x800."""
    a = Art(800, 800, 5300); a.shape(ell(400, 400, 350, 350, 40), SD, 11, shades=[(ell(300, 520, 360, 340, 28), SDS)]); a.outline(ell(400, 400, 290, 290, 50), 10, 5, SDS); txt(a, t, 400, 450, min(330, int(500 / (.6 * len(t)))), "#8a5a20", 0, 0); sub and txt(a, sub, 400, 570, 92, "#8a5a20", 0, 2); return a


def folhinha(t="10", sub="DIA"):
    """Folhinha de calendário. 800x860."""
    a = Art(800, 860, 5310); a.shape(R4(70, 90, 730, 810), W_, 9, sp=False, shades=[(R4(70, 90, 150, 810), "#ddd0e2")]); a.shape(R4(70, 90, 730, 290), "#d8392f", 8, sp=False); [a.shape(R4(x, 40, x + 34, 150), "#a8a4bc", 6, sp=False) for x in (210, 560)]; txt(a, sub, 400, 250, 140, W_, 0, 6); txt(a, t, 400, 650, min(400, int(560 / (.6 * len(t)))), "#3d2f6a", 0, 0); return a


def etiqueta(t, c="#2c7a58"):
    """Valor em destaque, 1200x340."""
    a = Art(1200, 340, 5320); a.shape([(40, 60), (1160, 40), (1170, 290), (30, 304)], W_, 10, sp=False); txt(a, t, 600, 232, min(190, int(980 / (.58 * len(t)))), c, -1, 0); return a


def terra5():
    """Planeta cortado ao meio, com o buraco de um lado a outro. 1200x1200."""
    a = Art(1200, 1200, 5330); a.shape(ell(600, 600, 560, 560, 50), "#3f8fd0", 11, shades=[([(60, 300), (300, 120), (520, 180), (460, 420), (240, 520), (90, 480)], VD), ([(760, 860), (1040, 720), (1140, 860), (960, 1080), (780, 1060)], VD)])
    for r, c in ((470, "#9a4a30"), (400, "#d8622f"), (270, "#f2962f"), (140, "#ffd76a")): a.shape(ell(600, 600, r, r, 44), c, 6)
    a.shape([(548, 30), (652, 30), (652, 1170), (548, 1170)], "#2a1830", 8, sp=False); return a


def caindo(k=0):
    """O 'você' de corpo inteiro, de braços abertos, caindo. 500x700."""
    tom("moreno"); a = Art(500, 700, 5340 + k); h = "#3a2030"; d = 30 if k else -30
    [a.ink(P, 46, INK, taper=.05) or a.ink(P, 34, c, taper=.05) for P, c in (([(220, 470), (150, 560 + d), (110, 660)], "#35508a"), ([(280, 470), (350, 560 - d), (400, 650)], "#35508a"), ([(190, 320), (90, 250 + d), (40, 150)], C["skin"]), ([(310, 320), (410, 250 - d), (460, 150)], C["skin"]))]
    a.shape([(180, 280), (320, 280), (330, 490), (170, 490)], SD, 7, shades=[(R4(160, 270, 215, 500), SDS)]); [a.shape(ell(x, y, 48, 46, 10), h, 5) for x, y in ((180, 110), (320, 110), (210, 60), (290, 60), (250, 50))]; a.shape(ell(250, 170, 82, 98, 16), C["skin"], 7); [a.shape(ell(x, 155, 24, 28, 12), "#fff", 4) for x in (220, 282)]; [a.fill(ell(x, 157, 8, 9, 8), INK) for x in (220, 282)]; a.shape(ell(250, 222, 24, 28, 12), "#5a1a28", 5); a.shape(ell(250, 92, 74, 30, 10), h, 5); tom("claro"); return a


def tunel5():
    """Parede do túnel, listras de terra que sobem. Período vertical 480. 1800x3100."""
    a = Art(1800, 3120, 5350); a.fill(R4(0, 0, 1800, 3120), "#2a1830", sp=False, wob=0)
    for r in range(7):
        for j, c in enumerate(("#9a4a30", "#c2603c", "#7a3a2c")): y = r * 480 + j * 160 - 20; [a.raw(f'<path d="M{x0},{y} L{x1},{y + 40} L{x1 + 30 * f},{y + 110} L{x1},{y + 200} L{x0},{y + 160}Z" fill="{c}" stroke="#170b08" stroke-width="7"/>') for x0, x1, f in ((0, 620, 1), (1800, 1180, -1))]
    return a


def loja5(t="PADARIA", c=0, fechada=0):
    """Fachada com toldo e letreiro. 1500x1150."""
    k, s = (("#e2664f", "#b0403c"), ("#3f8fd0", "#25609a"), ("#4fae7a", "#2c7a58"))[c]; a = Art(1500, 1150, 5360 + c); a.shape(R4(70, 120, 1430, 1130), PDL, 9, sp=False, shades=[(R4(70, 120, 180, 1130), PD)]); a.shape(R4(40, 60, 1460, 300), k, 9, sp=False); txt(a, t, 750, 246, min(190, int(1200 / (.66 * len(t)))), W_, 0, 6)
    for j in range(10): x = 60 + j * 138; a.shape([(x, 330), (x + 138, 330), (x + 138, 480), (x + 69, 530), (x, 480)], (k, W_)[j % 2], 6, sp=False)
    if fechada: a.shape(R4(160, 560, 1340, 1120), "#a8a4bc", 7, sp=False); [a.ink([(160, y), (1340, y)], 8, "#6f6a88", taper=.02) for y in range(610, 1120, 56)]; a.shape([(420, 690), (1080, 670), (1090, 900), (414, 914)], W_, 9, sp=False); txt(a, "FECHADO", 752, 842, 140, C["red"], -1, 2)
    else: a.shape(R4(160, 570, 900, 900), "#9ad0e4", 7, sp=False); a.shape(R4(1000, 570, 1300, 1120), s, 7, sp=False); a.dots(1050, 850, 3, 3, 4, 9, SD, 1); [a.fill([(x, 890), (x + 130, 580), (x + 180, 580), (x + 50, 890)], "#d8f0f8", .8, sp=False) for x in (230, 560)]
    return a


def atm5(t="ACABOU"):
    """Caixa eletrônico com cara. 900x1350."""
    a = Art(900, 1350, 5370); a.shape(R4(80, 60, 820, 1310), "#5a78b8", 10, sp=False, shades=[(R4(80, 60, 200, 1310), "#35508a")]); a.shape(R4(80, 60, 820, 210), "#35508a", 8, sp=False); txt(a, "24 HORAS", 450, 172, 96, W_, 0, 4); a.shape(R4(170, 270, 730, 640), "#1f2a4a", 8, sp=False); txt(a, t, 450, 510, min(150, int(500 / (.66 * len(t)))), "#a9f0b4", 0, 2)
    [a.shape(R4(300 + (q % 3) * 110, 720 + (q // 3) * 76, 380 + (q % 3) * 110, 774 + (q // 3) * 76), W_, 5, sp=False) for q in range(9)]; a.shape(R4(210, 1010, 690, 1070), "#170b18", 7, sp=False); a.shape([(330, 1046), (560, 1040), (566, 1200), (540, 1180), (500, 1204), (450, 1184), (400, 1206), (336, 1190)], W_, 6, sp=False); [a.ink([(370, y), (520, y - 2)], 6) for y in (1090, 1126)]; return a


def cofre5():
    """Cofre aberto e vazio, com uma teia. 1200x1100."""
    a = Art(1200, 1100, 5380); a.shape(R4(330, 80, 1140, 1020), "#7f8fae", 11, sp=False, shades=[(R4(330, 820, 1140, 1020), "#56648a")]); a.shape(R4(430, 180, 1040, 920), "#1f1a30", 9, sp=False); a.ink([(430, 560), (1040, 560)], 16, "#56648a", taper=.02); [a.ink(P, 5, "#cfc8d8") for P in ([(1036, 184), (860, 360)], [(1036, 300), (940, 290), (920, 186)], [(1036, 380), (890, 340), (830, 186)])]
    a.shape([(330, 90), (60, 180), (50, 960), (330, 1010)], "#a8b4cc", 10, sp=False, shades=[([(330, 90), (250, 110), (250, 1000), (330, 1010)], "#7f8fae")]); a.shape(ell(180, 560, 74, 92, 20), SD, 8); [a.ink([(180, 560), (180 + 100 * math.cos(q), 560 + 124 * math.sin(q))], 15, SDS, taper=.1) for q in (.5, 2.6, 4.7)]; [a.shape(R4(x, 1016, x + 90, 1070), "#33405a", 7, sp=False) for x in (390, 990)]; return a


def caravela5():
    """Caravela com cruz na vela. 1500x1400, linha d'água em 1180."""
    a = Art(1500, 1400, 5390); [a.ink([(x, 1000), (x, y)], 26, CQ, taper=.05) for x, y in ((480, 260), (900, 120))]
    for x, y, w, h in ((480, 330, 250, 420), (900, 190, 330, 560)): a.shape([(x - w, y), (x + w, y), (x + w + 40, y + h * .5), (x + w - 10, y + h), (x - w + 30, y + h), (x - w + 60, y + h * .5)], W_, 9, shades=[([(x - w - 10, y), (x - w * .5, y), (x - w * .3, y + h), (x - w, y + h)], "#ddd0c2")]); a.shape(R4(x - 26, y + h * .2, x + 46, y + h * .84), C["red"], 0, sp=False); a.shape(R4(x - w * .5, y + h * .42, x + w * .62, y + h * .56), C["red"], 0, sp=False)
    a.shape([(120, 820), (380, 960), (1060, 960), (1200, 760), (1420, 740), (1300, 1240), (1100, 1330), (360, 1330), (220, 1160)], "#a8683c", 10, sp=False, shades=[(R4(100, 1130, 1440, 1340), "#6f4028")]); [a.ink([(210 + q * 20, 1040 + q * 80), (1340 - q * 20, 1030 + q * 80)], 8, "#6f4028", taper=.05) for q in range(3)]; [a.shape(ell(x, 1070, 32, 32, 12), "#33252a", 6) for x in (480, 680, 880)]; a.shape([(900, 120), (900, 30), (1060, 76)], "#4fae7a", 6, sp=False); return a


def pao5():
    """Pãozinho francês com carinha metida. 900x560."""
    a = Art(900, 560, 5400 + 7); a.shape([(60, 330), (150, 160), (440, 90), (740, 150), (850, 320), (740, 460), (440, 500), (150, 460)], "#e0a04e", 10, shades=[([(40, 380), (450, 430), (870, 360), (870, 560), (40, 560)], "#b5743a")]); a.shape([(250, 190), (450, 140), (660, 190), (450, 232)], "#f6d99a", 6); [a.shape(ell(x, 310, 40, 46, 14), "#fff", 6) for x in (370, 530)]; [a.fill(ell(x, 300, 14, 16, 9), INK) for x in (370, 530)]; [a.ink([(x - 50, 262), (x + 50, 272)], 14) for x in (370, 530)]; a.ink([(400, 400), (460, 420), (520, 390)], 10); return a


def ovos5():
    a = Art(1000, 560, 5420); [a.shape([(x - 110, 300), (x - 80, 140), (x, 70), (x + 80, 140), (x + 110, 300), (x, 400)], c, 9, shades=[(ell(x - 60, 330, 110, 130, 14), s)]) for x, c, s in ((210, "#fff3dc", "#dcc6a8"), (500, "#f2c79a", "#cf9868"), (790, "#fff3dc", "#dcc6a8"))]; a.shape([(50, 330), (950, 330), (900, 500), (100, 500)], "#a8a4bc", 9, sp=False, shades=[(R4(40, 430, 960, 510), "#7d7a98")]); return a


def cedula5(t="100 BILHÕES", sub="ZIMBÁBUE"):
    """Nota gigante, 1400x760."""
    a = Art(1400, 760, 5430); a.shape([(40, 60), (1360, 40), (1370, 700), (30, 716)], "#d9a860", 11, sp=False, shades=[([(40, 560), (1380, 530), (1380, 730), (30, 730)], "#b07c3c")]); a.shape([(100, 120), (1300, 102), (1308, 644), (94, 656)], "#f6e2b4", 7, sp=False); txt(a, t, 700, 430, min(230, int(1080 / (.6 * len(t)))), "#2c7a58", -1, 0); txt(a, sub, 700, 590, 100, "#8a5a20", -1, 8); [a.shape(ell(x, 220, 60, 60, 16), "#4fae7a", 6) for x in (210, 1190)]; return a


def geladeira5():
    a = Art(800, 1300, 5440); a.shape([(90, 70), (710, 70), (720, 1230), (80, 1230)], "#cfe8f2", 11, shades=[(R4(70, 60, 220, 1240), "#9ac4d4")]); a.ink([(90, 470), (712, 470)], 12, taper=.05); [a.shape(R4(600, y, 640, y + 170), "#7f8fae", 7, sp=False) for y in (250, 540)]; [a.shape(ell(x, 690, 56, 62, 16), "#fff", 7) for x in (290, 460)]; [a.fill(ell(x, 690, 20, 22, 10), INK) for x in (290, 460)]; a.ink([(330, 850), (380, 830), (430, 850)], 13); [a.shape(R4(x, y, x + 80, y + 70), c, 5, sp=False) for x, y, c in ((230, 160, SD), (350, 250, PK), (250, 330, VN))]; [a.shape(R4(x, 1226, x + 80, 1270), "#33405a", 6, sp=False) for x in (150, 560)]; return a


def predio5():
    """Prédio de apartamento pequeno. 900x1200."""
    a = Art(900, 1200, 5450); a.shape(R4(120, 90, 780, 1180), "#f2a65e", 10, sp=False, shades=[(R4(120, 90, 250, 1180), "#c97a3c")]); a.shape(R4(90, 50, 810, 110), "#c2603c", 8, sp=False)
    for r in range(4): [a.shape(R4(x, 180 + r * 210, x + 150, 320 + r * 210), "#bcd8e4" if (r, x) != (1, 540) else "#ffe21a", 7, sp=False) for x in (290, 540)]
    a.shape(R4(400, 1010, 540, 1180), "#8a4a3a", 7, sp=False); return a


def buraco5():
    a = Art(900, 320, 5460); a.shape(ell(450, 160, 420, 130, 26), "#c98a4e", 9); a.shape(ell(450, 170, 340, 92, 24), "#1a0e1e", 8); [a.ink([(450 + 380 * math.cos(q), 160 + 110 * math.sin(q)), (450 + 440 * math.cos(q + .1), 160 + 150 * math.sin(q + .1))], 8) for q in (.3, 1.1, 2.2, 3.6, 5.4)]; return a


# ---------- TERCEIRA LEVA (shorts 08 a 11) ----------
CAST.update(remarca=("camisa", "cob", 1.0, "claro"))
_cab5b = cab


def cab(who, expr):
    if who == "remarca":
        a = arte4.cab("ruivo", expr); a.shape([(230, 400), (250, 240), (390, 150), (610, 150), (750, 240), (770, 400), (500, 360)], "#d8392f", 8, shades=[(R4(220, 140, 400, 410), "#a8272a")]); a.shape([(230, 400), (500, 350), (770, 400), (880, 440), (700, 450), (500, 415), (240, 440)], "#a8272a", 7); return a
    return _cab5b(who, expr)


def _olhos(a, x, y, d, r=40, dx=0, dy=0, bravo=0):
    for q in (-d, d): a.shape(ell(x + q, y, r, r * 1.15, 14), "#fff", 6); a.fill(ell(x + q + dx, y + dy, r * .38, r * .42, 9), INK)
    if bravo: [a.ink([(x + q * 1.6, y - r * 1.7), (x + q * .5, y - r * 1.0)], 15) for q in (-d, d)]


def lua5(mala=0):
    """Lua cheia com cara; mala=1: de bagagem na mão. 1000x900."""
    a = Art(1000, 900, 5500 + mala); a.shape(ell(440, 420, 340, 340, 40), "#fbe7a6", 11, shades=[(ell(330, 540, 330, 310, 28), "#e0bd6a")]); [a.shape(ell(x, y, r, r * .85, 16), "#d9b565", 5) for x, y, r in ((270, 250, 52), (600, 210, 40), (640, 590, 58), (250, 600, 40), (440, 690, 30))]
    _olhos(a, 440, 380, 92, 46, 14 if mala else 0, -4); a.ink([(360, 500), (440, 540 if not mala else 512), (530, 496)], 15)
    if mala: a.ink([(740, 520), (820, 600), (830, 650)], 34, INK, taper=.05); a.ink([(740, 520), (820, 600), (830, 650)], 22, "#fbe7a6", taper=.05); a.shape(R4(700, 690, 960, 870), "#b0543c", 9, sp=False, shades=[(R4(700, 800, 960, 870), "#7d3628")]); a.ink([(780, 690), (784, 640), (876, 640), (880, 690)], 12, taper=.05); a.shape(R4(740, 690, 772, 870), SD, 5, sp=False); a.shape(R4(890, 690, 922, 870), SD, 5, sp=False)
    return a


def globo5(f=0):
    """Terra inteira com cara. f: 0 normal, 1 tonta, 2 entediada. 1000x1000."""
    a = Art(1000, 1000, 5510 + f); a.shape(ell(500, 500, 400, 400, 44), "#3f8fd0", 11, shades=[(ell(380, 640, 380, 360, 30), "#25609a")])
    for P in ([(200, 300), (330, 180), (480, 170), (470, 290), (360, 340), (330, 440), (230, 420)], [(620, 190), (760, 270), (850, 420), (740, 440), (640, 340)], [(330, 690), (470, 660), (520, 770), (440, 870), (350, 800)], [(700, 620), (820, 600), (800, 740), (690, 760)]): a.shape(P, VD, 7)
    _olhos(a, 500, 480, 100, 52, 0, (0, 0, 10)[f]); f == 2 and [a.shape([(500 + q - 60, 430), (500 + q + 60, 430), (500 + q + 60, 476), (500 + q - 60, 476)], "#25609a", 6, sp=False) for q in (-100, 100)]
    f == 1 and [a.ink([(500 + q + 34 * math.cos(u) * u / 10, 480 + 38 * math.sin(u) * u / 10) for u in [j * .6 for j in range(2, 17)]], 7, taper=.05) for q in (-100, 100)]; a.shape(ell(500, 620, 44, 50, 14), "#5a1a28", 7) if f == 1 else a.ink([(430, 610), (500, 622 if f == 2 else 650), (580, 606)], 15); return a


def eixo5(): a = Art(200, 1400, 5515); a.ink([(100, 20), (100, 1380)], 34, INK, taper=.02); a.ink([(100, 30), (100, 1370)], 20, "#d8392f", taper=.02); [a.shape(ell(100, y, 44, 44, 14), SD, 7) for y in (46, 1354)]; return a


def siri5(k=0):
    a = Art(900, 620, 5520 + k); [a.ink([(330 + 240 * (q > 0), 420), (450 + q * 300, 440 + j * 40), (450 + q * 340, 540 + j * 16)], 24, "#a8272a", taper=.2) for q in (-1, 1) for j in range(2)]
    for q in (-1, 1): y = 120 - 40 * k; a.ink([(450 + q * 190, 360), (450 + q * 310, 290), (450 + q * 320, y + 90)], 34, "#a8272a", taper=.05); a.shape([(450 + q * 260, y + 110), (450 + q * 250, y + 10), (450 + q * 310, y - 50), (450 + q * 322, y + 30), (450 + q * 380, y - 40), (450 + q * 400, y + 50), (450 + q * 340, y + 130)], "#e2564a", 8)
    a.shape(ell(450, 390, 230, 140, 26), "#e2564a", 10, shades=[(R4(200, 440, 700, 560), "#a8272a")]); [a.ink([(450 + q, 280), (450 + q * 1.1, 200)], 16, "#a8272a", taper=.05) for q in (-70, 70)]; _olhos(a, 450, 180, 78, 42, 0, -8); a.ink([(390, 430), (450, 412), (510, 430)], 13); return a


def tartaruga5():
    a = Art(1100, 640, 5530); [a.shape(P, "#7fb86a", 8) for P in ([(330, 470), (250, 590), (330, 610), (430, 500)], [(690, 480), (740, 600), (820, 590), (780, 470)])]; a.shape([(790, 380), (850, 220), (960, 160), (1050, 220), (1060, 330), (960, 400), (860, 470)], "#7fb86a", 9); a.shape([(170, 470), (220, 260), (420, 130), (620, 130), (800, 260), (850, 470), (510, 510)], "#3f7a4a", 10, shades=[([(160, 400), (860, 400), (860, 520), (160, 520)], "#2a5636")]); [a.shape(ell(x, y, 62, 50, 7), "#8ab85c", 6) for x, y in ((380, 300), (540, 240), (670, 330), (500, 390))]; _olhos(a, 965, 260, 38, 30, 0, -6); a.ink([(930, 345), (975, 330), (1020, 348)], 11); return a


def cachorro5():
    a = Art(900, 600, 5540); a.ink([(180, 330), (80, 260), (70, 170)], 34, "#b5743a", taper=.3); [a.shape(R4(x, 400, x + 56, 570), "#b5743a", 7, sp=False) for x in (230, 320, 520, 600)]; a.shape(ell(420, 360, 250, 130, 26), "#d9a45e", 10, shades=[(R4(160, 410, 690, 500), "#b5743a")]); a.shape(ell(680, 230, 130, 125, 22), "#d9a45e", 10); [a.shape(P, "#8a5230", 8) for P in ([(580, 160), (540, 190), (530, 310), (590, 290), (610, 190)], [(770, 150), (820, 190), (830, 300), (780, 290), (750, 190)])]; _olhos(a, 680, 210, 46, 30, 0, -4); a.shape(ell(700, 282, 30, 22, 10), INK, 0); a.shape(ell(700, 326, 30, 24, 10), "#5a1a28", 5); return a


def areia5(): a = Art(W0, 1100, 5550); a.shape([(-20, 120), (500, 60), (1100, 110), (1700, 70), (W0 + 20, 120), (W0 + 20, 1110), (-20, 1110)], "#f2d08a", 8, sp=True, segs=10); [a.ink([(x, y), (x + 90, y - 10), (x + 170, y + 4)], 7, "#d6a95e") for x, y in ((200, 260), (700, 320), (1150, 230), (450, 480), (980, 520), (1500, 400))]; [a.shape(ell(x, y, 34, 26, 7), c, 6) for x, y, c in ((560, 220, PK), (1290, 330, "#fff6e6"), (880, 420, VN))]; return a


def prat5():
    """Gôndola de mercado. 2000 de largura."""
    a = Art(W0, H0, 5560); a.fill(R4(-20, -20, W0 + 20, H0 + 20), "#cfe6dc", sp=False, wob=0); cs = ("#e2664f", "#f2c04a", "#4fae7a", "#3f8fd0", "#e88aa0", "#8d78c8")
    for r in range(5):
        y = 330 + r * 250; a.shape(R4(-20, y, W0 + 20, y + 34), "#8d9ab4", 6, sp=False)
        for j in range(18):
            x = 20 + j * 112 + 20 * (r % 2); c = cs[(j * 5 + r * 2 + j // 4) % 6]; h = (150, 120, 180)[(j + r) % 3]
            (a.shape(R4(x, y - h, x + 84, y), c, 5, sp=False), a.fill(R4(x + 10, y - h * .7, x + 74, y - h * .35), W_, sp=False)) if (j + r) % 2 else a.shape([(x + 10, y), (x + 4, y - h * .7), (x + 28, y - h), (x + 56, y - h), (x + 80, y - h * .7), (x + 74, y)], c, 5)
    return a


def leite5(k=0):
    a = Art(700, 1000, 5570); a.shape([(110, 260), (200, 90), (500, 90), (590, 260)], "#3f8fd0", 10, sp=False); a.shape(R4(110, 260, 590, 950), W_, 10, sp=False, shades=[(R4(110, 260, 220, 950), "#ddd0e2")]); a.shape(R4(110, 760, 590, 950), "#3f8fd0", 8, sp=False); txt(a, "LEITE", 350, 400, 130, "#25609a", 0, 2); _olhos(a, 350, 540, 82, 46, 0, 6); a.ink([(290, 660), (350, 690), (410, 660)], 13); return a


def tec5():
    """Maquininha de remarcar preço. 900x760."""
    a = Art(900, 760, 5580); a.shape([(560, 330), (700, 330), (760, 700), (610, 720)], "#35508a", 10, shades=[([(560, 330), (610, 330), (660, 720), (610, 720)], "#22386a")]); a.shape([(150, 150), (700, 110), (790, 200), (760, 390), (240, 400), (130, 330)], "#e2664f", 11, sp=False, shades=[([(140, 290), (780, 280), (760, 400), (240, 410), (130, 340)], "#b0403c")]); a.shape(R4(300, 180, 560, 290), "#1f2a4a", 7, sp=False); txt(a, "1.300", 430, 268, 88, "#a9f0b4", 0, 0); a.shape(ell(660, 220, 64, 64, 16), W_, 8); a.ink([(520, 400), (500, 500), (560, 540)], 22, INK, taper=.05); a.shape([(20, 290), (170, 260), (180, 380), (30, 400)], W_, 7, sp=False); txt(a, "+", 102, 372, 100, "#d8392f", 0, 0); return a


def real5(): return moeda5("1", "REAL")


def atomo5():
    a = Art(900, 900, 5590)
    for q in range(3): c, s_ = math.cos(q * 1.047), math.sin(q * 1.047); P = [(450 + 390 * math.cos(u) * c - 140 * math.sin(u) * s_, 450 + 390 * math.cos(u) * s_ + 140 * math.sin(u) * c) for u in [j * math.tau / 40 for j in range(40)]]; a.ink(P + P[:2], 15, "#35508a", taper=.02)
    [a.shape(ell(450 + x, 450 + y, 62, 62, 14), c, 7) for x, y, c in ((-44, -24, VN), (44, -28, SD), (-4, 46, "#e88aa0"))]; [a.shape(ell(x, y, 34, 34, 12), "#4fae7a", 7) for x, y in ((838, 470), (270, 130), (270, 780))]; return a


def sismo5():
    """Papel do sismógrafo: quase reto, um soluço no meio. 1300x760."""
    a = Art(1300, 760, 5600); a.shape(R4(50, 60, 1250, 700), W_, 10, sp=False); [a.ink([(60, y), (1240, y)], 4, "#cfc2d6", taper=.01) for y in range(140, 690, 90)]; P = [(70, 390)]
    for j in range(1, 58): x = 70 + j * 20; h = 74 * math.exp(-((x - 690) / 70) ** 2) + 5; P.append((x, 390 + h * (1 if j % 2 else -1)))
    [a.ink([p, q], 9, "#d8392f", taper=.02) for p, q in zip(P, P[1:])]; return a


def fatura5(v="1.000", f=0):
    """Fatura com boca de dentes. f: 0 quieta, 1 sorrindo, 2 monstro. 900x1160."""
    a = Art(900, 1160, 5610 + f); P = [(70, 50), (830, 50), (840, 1060)] + [(840 - j * 70, 1060 + (60 if j % 2 else 0)) for j in range(1, 11)] + [(60, 1060)]; a.shape(P, ("#fff6e6", "#ffe3c4", "#ffb9a0")[f], 11, sp=False, shades=[(R4(60, 50, 180, 1130), ("#ddd0e2", "#e8b98e", "#d97a66")[f])]); a.shape(R4(70, 50, 830, 190), "#6b3fa0", 9, sp=False); txt(a, "FATURA", 450, 160, 120, W_, 0, 6)
    _olhos(a, 450, 360, 130, 66, 0, 12, f); (a.ink([(360, 520), (450, 508), (540, 520)], 16) if f == 0 else a.shape([(220, 500), (680, 490), (630, 660 + 40 * (f == 2)), (450, 710 + 50 * (f == 2)), (270, 660 + 40 * (f == 2))], "#5a1a28", 10)); f and [a.shape([(250 + j * 82, 500), (326 + j * 82, 498), (288 + j * 82, 572)], "#fff", 6, sp=False) for j in range(5)]
    txt(a, "R$ " + v, 450, 920, min(190, int(700 / (.58 * (len(v) + 3)))), "#c2352c", -1, 0); return a


def gaveta5(): a = Art(W0, 900, 5620); a.shape(R4(300, 40, 1500, 880), "#b5743a", 11, sp=False, shades=[(R4(300, 620, 1500, 880), "#8a5230")]); a.shape(R4(260, 40, 1540, 110), "#d99a54", 9, sp=False); a.shape(R4(380, 300, 1420, 760), "#d99a54", 9, sp=False); a.shape(R4(800, 500, 1000, 560), SD, 8, sp=False); return a


def noite5():
    """Céu estrelado sem Lua."""
    a = Art(W0, H0, 5630); a.fill(R4(-20, -20, W0 + 20, H0 + 20), "#27265a", sp=False, wob=0); [a.fill(ell(a.r.uniform(0, W0), a.r.uniform(0, H0), q, q, 6), "#fff6c8", a.r.uniform(.5, 1), wob=0) for q in [a.r.uniform(3, 9) for _ in range(150)]]; return a


def barra5(h, c, t):
    """Barra de comparação com o rótulo em cima. 460 de largura."""
    a = Art(460, h + 240, 5640); a.shape(R4(40, 220, 420, 220 + h), c, 10, sp=False); txt(a, t, 230, 170, min(170, int(420 / (.6 * len(t)))), W_, 0, 0); return a


def sol5():
    """Sol com raios, para não parecer a Lua."""
    a = Art(700, 700, 5660); R = [330 if j % 2 else 245 for j in range(24)]; a.shape([(350 + r * math.cos(j * math.pi / 12), 350 + r * math.sin(j * math.pi / 12)) for j, r in enumerate(R)], "#ff9d2e", 9, sp=False); a.shape(ell(350, 350, 215, 215, 30), "#ffd23f", 9); return a
