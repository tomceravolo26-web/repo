"""Cenas da série "E se...?". Usa o Plano e as cenas do EP04 e acrescenta as novas."""
import importlib.util, os
import arte5
from arte5 import *
_s = importlib.util.spec_from_file_location("cenas4", os.path.dirname(os.path.abspath(__file__)) + "/../ep04_santos_dumont/cenas.py"); C4 = importlib.util.module_from_spec(_s); _s.loader.exec_module(C4)
globals().update({k: v for k, v in vars(C4).items() if not k.startswith("__")})
from arte5 import *
C4.cab, C4.papel, C4.frente4 = cab, papel, frente4; FUNDOS |= {"rua5", "quarto5"}; _cen4 = C4.cen
AMA, ROXO = ("#ffe08a", "#fbcf5c"), ("#c9b8f0", "#b6a0e6"); PAD.update(ama=AMA, roxo=ROXO)


def cen(s, bg, d=.75):
    b, *r = bg.split("/"); t = r[0] if r else "dia"
    if b == "rua": s.fundo(ceu, t, d=.35); t != "noite" and s.nuvens(); s.fundo(rua5, t, d=d, dy=-60)
    elif b == "quarto": s.fundo(quarto5, d=d, dy=-60)
    else: _cen4(s, bg, d)
C4.cen = cen


def vibra(s, a=6, f=26): return a * math.sin(s.u * f), a * math.sin(s.u * f * 1.3)
def chove(s, quem="voce", bal="", bg="rua"): cen(s, bg); s.chuva(notas4, 0, 9, .5, 620); s.pes(V_(s, 500, 520), 900, .84, quem, ["choque", "choque", "riso"] if quem == "voce" else RI, "acena", None, -2); [s.P((60, 1000, 150, 940)[j % 4], -200 + (s.u * 900 + j * 437) % 1750, .72, 70 * math.sin(j) + s.u * 90, notas4, j % 2) for j in range(5)]; chao(s, 0); bal and balz(s, V_(s, 780, 1040), 330, bal, .56)
def fone(s, t="R$ 1 BILHÃO"): s.esc(*ROXO); a, b = vibra(s, 7 * math.exp(-s.u * 2)); s.P(540 + a, OYY(s) + 20 + b + 700 * (1 - ap(s.u, 0, 1.9, 8)), V_(s, .74, .62), -5 + 2 * math.sin(s.u * 3), celular, t)
def carros(s, bal="10 x 1/MILHÃO"):
    cen(s, "rua")
    for j in range(10): r = j % 2; x = 1500 + j * 330 - s.u * 1750; x = max(x, -40 + (j // 2) * 250 + r * 130 - s.u * 30); s.P(x, (1010, 1190)[r] + 5 * math.sin(s.t * 15 + j), (.5, .62)[r], 0, carro, (j * 3 + j // 4) % 4)
    bal and balz(s, 540, V_(s, 420, 470), bal, .62, .5)
def saldoz(s, t="990", sub="MILHÕES", c=0): s.esc(*(PAD["verde"] if c else ROXO)); s.P(540, OYY(s), V_(s, .84, .9) * ap(s.u, 0, 2.3, 8), 2 * math.sin(s.u * 3), saldo, t, sub, c)
def casa(s, bal="50/MILHÕES"):
    cen(s, "bosque", .6); q = min(1, s.u / .42); y = 860 - 1300 * (1 - q * q); b = 1 - .13 * math.exp(-(s.u - .42) * 6) * math.cos((s.u - .42) * 22) if q >= 1 else 1.05
    s.A(M(540, y + 330) @ np.diag([.62 * (2 - b), .62 * b, 1.]) @ M(-850, -1130), mansao)
    if q >= 1: [s.P(540 + f * (420 + 260 * min(1, s.u - .42)), 1170 - 40 * j, .5 + .3 * j, 0, fumaca, alpha=max(0, .8 - (s.u - .42) * 1.1)) for f in (-1, 1) for j in range(3)]
    chao(s, 2, V_(s, 1290, 1210)); balz(s, V_(s, 800, 1040), V_(s, 330, 430), bal, .54, .7)
def churrasco(s, bal="PODE VIR!"): cen(s, "rua"); [s.A(M(-420 + (j % 9) * 220 + (j // 9) * 90, (470 if not s.hor else 560) + (j // 9) * 130 - 36 * abs(math.sin(s.t * 7 + j * 1.7)), 0, .95, None, 230, 600), tipo, j, "riso", d=1.0 + .05 * (j // 9)) for j in range(18)]; chao(s, 2, 1180); s.P(540, 1130, .62, 0, churras); [s.fogo(310 + 93 * j, 1030, .13, 1) for j in range(6)]; s.vapores(540, 850, .8, 4, 170); bal and balz(s, 540, V_(s, 330, 420), bal, .58, .15)
def poupa(s, k=0): s.esc(*AMA); [s.P(540 + 40 * math.sin(j * 2.2), 120 + 330 * ((s.u * 1.7 + j / 4) % 1), .5, 30 * math.sin(s.u * 6 + j), notas4, j % 2) for j in range(4)]; g = 1 + .05 * abs(math.sin(s.u * 5.3)); s.A(M(540, V_(s, 1230, 1090)) @ np.diag([V_(s, 1.02, .86) * (2 - g), V_(s, 1.02, .86) * g, 1.]) @ M(-450, -820), porco, k)
def sono(s, n=0, bal="ZZZ"):
    """Dormindo; n = quantas notas vieram olhar."""
    cen(s, "quarto"); [s.P(330 + j * 300, (560, 500, 590)[j] + 900 * (1 - ap(s.u, .15 + j * .25, 1.9, 8)) - 14 * abs(math.sin(s.u * 6 + j)), .58, 4 * math.sin(s.u * 5 + j), nota5, j, int(s.u * 5) % 2) for j in range(n)]
    b = math.sin(s.u * 2.6); s.A(M(540, 1290) @ np.diag([.84, .84, 1.]) @ M(-750, -780), cama); s.P(190, 960, .62, -4, travesseiro); s.A(M(215, 930 + 4 * b, -72, .46, None, 0, 0) @ M(-500, -560), cab, "voce", "pisca"); s.A(M(540, 1290) @ np.diag([.84, .84 * (1 + .015 * b), 1.]) @ M(-750, -780) @ M(0, 0), coberta); bal and balz(s, V_(s, 330, 200), V_(s, 560, 480), bal, .4)
def coberta():
    a = Art(1500, 800, 5245); a.shape([(400, 400), (560, 300), (760, 250), (1000, 300), (1240, 270), (1400, 360), (1410, 620), (380, 620)], "#e2664f", 9, shades=[(R4(360, 500, 1420, 640), "#b0403c")]); [a.shape(ell(x, y, 42, 42, 14), SD, 5) for x, y in ((660, 420), (880, 500), (1080, 400), (1290, 490))]; return a
def persegue(s, bal="VEM CÁ!"):
    s.fundo(ceu, "dia", d=.35); s.nuvens(); s.fundo(rua5, "dia", d=.75, dy=-60, dx=-180 + min(360, s.u * 190))
    for j, (x, y, k) in enumerate(((1010, 700, .5), (760, 760, .55), (1060, 960, .8), (720, 1040, .78))): f = s.u * 9 + j * .7; s.P(x + 200 * (1 - ap(s.u, 0, 1.6, 8)) + 26 * math.sin(s.u * 3 + j), y - 46 * abs(math.sin(f)), k, -6 + 6 * math.sin(f), nota5, j, int(f / math.pi) % 2)
    s.pes(270 + 16 * math.sin(s.u * 7), 950 - 40 * abs(math.sin(s.u * 9)), .66, "voce", ["choque", "choque", "grito"], "acena", None, -2); chao(s, 0, 1300); bal and balz(s, 760, V_(s, 330, 430), bal, .56, .35)
def estufa(s, bal="PARA!"): s.esc(*ROXO); a, b = vibra(s, 5); g = .86 + .2 * ease(s.u / max(s.dur, .6)); s.A(M(540 + a, 1230 + b) @ np.diag([g, g, 1.]) @ M(-450, -820), porco, 1); balz(s, 540, 300, bal, .6)
def pratoz(s, c=0, meio=0, t="CAFÉ"): s.esc(*PAD[("ama", "verde", "roxo")[c % 3]]); e = ap(s.u, .04, 2.2, 8); s.P(540, V_(s, 960, 900), .86, 0, prato5); s.P(540 + (190 if meio else 0), V_(s, 800, 740) - 700 * (1 - e), .62, 3 * math.sin(s.u * 4), carro, c, meio); balz(s, 540, V_(s, 420, 400), t, .6, .1)
def mao(s): s.esc(*OCRE); f = s.u * 7; s.P(V_(s, 890, 1090), V_(s, 380, 480) - 30 * abs(math.sin(f)), V_(s, .5, .7), 5 * math.sin(f), nota5, 1, int(f / math.pi) % 2); s.A(M(V_(s, 110, 60), OYY(s) - 380 + 1100 * (1 - ap(s.u, 0, 1.8, 7)), 5 * math.sin(s.u * 5), V_(s, 1.12, 1.0), None, 400, 850), jura); s.A(M(OX, V_(s, 1290, 1200)), frente4, 0, d=1.05)
