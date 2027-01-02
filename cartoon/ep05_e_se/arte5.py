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
