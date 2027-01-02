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
    s.pes(270 + 16 * math.sin(s.u * 7), 950 - 40 * abs(math.sin(s.u * 9)), .66, "voce", ["choque"], "acena", None, -2); chao(s, 0, 1300); bal and balz(s, 760, V_(s, 330, 430), bal, .56, .35)
def estufa(s, bal="PARA!"): s.esc(*ROXO); a, b = vibra(s, 5); g = .86 + .2 * ease(s.u / max(s.dur, .6)); s.A(M(540 + a, 1230 + b) @ np.diag([g, g, 1.]) @ M(-450, -820), porco, 1); balz(s, 540, 300, bal, .6)
def pratoz(s, c=0, meio=0, t="CAFÉ"): s.esc(*PAD[("ama", "verde", "roxo")[c % 3]]); e = ap(s.u, .04, 2.2, 8); s.P(540, V_(s, 960, 900), .86, 0, prato5); s.P(540 + (190 if meio else 0), V_(s, 800, 740) - 700 * (1 - e), .62, 3 * math.sin(s.u * 4), carro, c, meio); balz(s, 540, V_(s, 420, 400), t, .6, .1)
def mao(s): s.esc(*OCRE); f = s.u * 7; s.P(V_(s, 890, 1090), V_(s, 380, 480) - 30 * abs(math.sin(f)), V_(s, .5, .7), 5 * math.sin(f), nota5, 1, int(f / math.pi) % 2); s.A(M(V_(s, 110, 60), OYY(s) - 380 + 1100 * (1 - ap(s.u, 0, 1.8, 7)), 5 * math.sin(s.u * 5), V_(s, 1.12, 1.0), None, 400, 850), jura); s.A(M(OX, V_(s, 1290, 1200)), frente4, 0, d=1.05)


# ---------- SEGUNDA LEVA ----------
def dia(s, n, val="", pad="roxo", sub="DIA", c="#2c7a58"):
    """Folhinha vira e o valor carimba embaixo."""
    s.esc(*PAD[pad]); e = ap(s.u, 0, 2.3, 8); s.P(540, (600 if val else 720) - 500 * (1 - e), .74 if val else .95, 3 * math.sin(s.u * 3), folhinha, n, sub); q = ap(s.u, .32, 2.4, 8); val and q > .03 and s.P(540, 1010, .82 * q, -2, etiqueta, val, c)
def queda(s, v=1500, bal="AAAH!", y=760, k=.95, gira=40):
    """Dentro do túnel: a parede corre para cima (v>0, caindo) ou para baixo (v<0)."""
    s.A(M(-360, -480 - (s.u * v) % 480), tunel5, d=1.0, border=True); [s.P((300, 800, 420, 690)[j] , 1900 - (s.u * v * 1.5 + j * 530) % 2300 if v > 0 else -300 + (-s.u * v * 1.5 + j * 530) % 2300, .5, 0, risca5) for j in range(4)]
    s.P(540 + 46 * math.sin(s.u * 3.1), y + 40 * math.sin(s.u * 4.3), k, gira * math.sin(s.u * 2.4), caindo, int(s.u * 8) % 2); bal and balz(s, 760, y - 400, bal, .5, .15)
def risca5(): a = Art(60, 500, 5470); a.ink([(30, 10), (30, 490)], 16, "#fff6e6", .55, taper=1.0); return a
def planeta(s, q0=-.5, q1=.5, bal="", vai=0):
    """O planeta cortado, com o boneco correndo pelo túnel. vai>0: vaivém com esse período."""
    s.esc(*PAD["breu"]); z = .84 * ap(s.u, -.3, 2, 9); s.P(540, 740, z, 0, terra5); q = -.5 * math.cos(s.u * math.tau / vai) if vai else q0 + (q1 - q0) * ease(s.u / max(s.dur, .5)); s.P(540, 740 + q * 1010, .3, 200 * s.u, caindo, int(s.u * 9) % 2); [s.P(540, y, .5, 0, etiqueta, t, "#3d2f6a") for y, t in ((180, "SEU QUINTAL"), (1345, "JAPÃO"))] if vai else None; bal and balz(s, 850, 330, bal, .5)
def abre(s, bal="OPA!"): cen(s, "rua"); s.P(540, 1180, .95, 0, buraco5); q = min(1, s.u / max(1.1, s.dur * .8)); s.P(540, 560 + 600 * q * q, .95 * (1 - .78 * q ** 3), 50 * q, caindo, int(s.u * 9) % 2); bal and balz(s, 830, 330, bal, .52, .1)
def japao(s, cai=0, bal="JAPÃO?"):
    s.fundo(ceu, "dia", d=.35); s.nuvens(); s.onda(0, 960); q = s.u / max(s.dur, .5); y = 800 - 260 * math.sin(min(q * 1.6, 1) * math.pi / 2) if not cai else 540 + 900 * q * q; s.P(540, y, .9, 10 * math.sin(s.u * 3), caindo, int(s.u * 6) % 2); s.onda(1, 1060); s.onda(2, 1180); bal and balz(s, 830, 330, bal, .54, .25)
def vitrine(s, t="PADARIA", c=0, fechada=0, bal="", quem="", seq=None, car=-1, obj=None):
    """Rua com uma loja e, na frente, alguém, um carro ou um objeto."""
    cen(s, "rua"); s.A(M(540, 1215) @ np.diag([.72, .72, 1.]) @ M(-750, -1130), loja5, t, c, fechada); car >= 0 and s.P(540, 1120 + 4 * math.sin(s.t * 14), .68, 0, carro, car); obj and s.P(540, 1080, .5, 3 * math.sin(s.u * 3), *obj); quem and (s.pes(540, 1010, .62, quem, seq or CO, "acena"), chao(s, 0, 1330)); bal and balz(s, 800 if quem else 540, 330 if quem else 300, bal, .56, .15)
def gente(s, bal="", chove_=0, loja="", c=1, pressa=0):
    """Povo do bairro; com chuva de dinheiro ou na porta de uma loja."""
    cen(s, "rua"); loja and s.A(M(540, 1070) @ np.diag([.72, .72, 1.]) @ M(-750, -1130), loja5, loja, c, 0); [s.A(M(-420 + (j % 9) * 220 + (j // 9) * 90 + (60 * math.sin(s.t * 8 + j) if pressa else 0), (640 if loja else 520) + (j // 9) * 150 - (60 if pressa else 40) * abs(math.sin(s.t * (11 if pressa else 7) + j * 1.7)), 0, .95, None, 230, 600), tipo, j, "choque" if pressa else "riso", d=1.0 + .05 * (j // 9)) for j in range(18)]; chove_ and s.chuva(notas4, 0, 12, .6, 760, y1=1400); chao(s, 0, 1270); bal and balz(s, 540, 205 if loja else 280, bal, .5 if loja else .58, .1)
def placar(s, *L, pad="verde"): C4.quadro(s, *L, pad=pad)
def caravz(s, bal="TERRA/À VISTA!"): s.fundo(ceu, "tarde", d=.35); s.onda(0, 940, "tarde"); b, r = s.bob(); s.A(M(600 - 60 * s.u, 1130 + b, r * 1.6) @ np.diag([.66, .66, 1.]) @ M(-750, -1180), caravela5); s.onda(1, 1060, "tarde"); s.onda(2, 1180, "tarde"); bal and balz(s, 330, 330, bal, .54, .2)
def dupla(s, a="voce", b="primo", sa=None, sb=None, bal="", bg="rua"): cen(s, bg); s.pes(240, 930, .62, a, sa or NE, "mesa"); s.pes(830, 930, .62, b, sb or CO, "acena", None, .1); chao(s, 0); bal and balz(s, 620, 300, bal, .56, .2)
def briga(s, bal="TÁ OLHANDO/O QUÊ?"): cen(s, "quarto"); s.P(830 + vibra(s, 4)[0], 860, .72, 0, geladeira5); s.pes(290, 950, .68, "voce", RA, "acena"); chao(s, 3, 1290); balz(s, 560, 300, bal, .58, .1)
def zonzo(s, who="voce", bal="QUEM/SOU EU?", bg="quarto"): cen(s, bg); c = s.cam; r = 5 * math.sin(s.u * 3.4); s.cam = lambda d: c(d) @ M(0, 0, r, px=540, py=1200); s.pes(480, 920, .82, who, ["pisca", "choque", "neutra"], "mesa"); s.cam = c; chao(s, 3, 1290); bal and balz(s, 790, 320, bal, .56)
def relogio(s, de, ate, t, pad="roxo"): C4.cronoz(s, de, ate, t, pad, .9)
def vira(s, a, b, pad="ocre", ka=.62, kb=.62, pr="ama"):
    """Uma coisa vira outra."""
    s.esc(*PAD[pr]); q = .42 * s.dur; e = ap(s.u, q, 2.4, 8); s.u < q and s.P(540, 740, ka * (1 - .3 * s.u / q), 300 * s.u, *a); e > .03 and s.u >= q and s.P(540, 740, kb * e, 3 * math.sin(s.u * 3), *b)
FUNDOS |= {"tunel5"}


# ---------- TERCEIRA LEVA ----------
FUNDOS |= {"noite5", "prat5", "areia5"}
def estrelas(s): s.fundo(noite5, d=.3)
def noite(s, some=0, bal="", quem="voce", seq=None):
    """Rua à noite. some=1: a Lua está lá e evapora no meio do plano."""
    estrelas(s); q = s.u / max(s.dur, .5) if some else 1
    if q < .5: s.P(300, 330 + 8 * math.sin(s.u * 3), .5, 4 * math.sin(s.u * 2), lua5)
    elif some: e = s.u - .5 * s.dur; e < .35 and s.P(300, 330, .5 * (1 - e / .35), 500 * e, lua5)
    s.fundo(rua5, "noite", d=.75, dy=-60); s.pes(600, 930, .76, quem, seq or ["neutra", "pisca", "choque"], "acena"); chao(s, 0); bal and balz(s, 800, 330, bal, .54, .12)
def tropeca(s, bal="AU!"): estrelas(s); s.fundo(rua5, "noite", d=.75, dy=-60); q = min(1, s.u / max(.5, s.dur * .7)); s.P(360, 1130, .55, 3 * math.sin(s.u * 14), cachorro5); s.P(260 + 560 * q, 800 - 260 * math.sin(q * 2.6), .8, 130 * q, caindo, int(s.u * 9) % 2); balz(s, 330, 800, bal, .44, .1)
def mare(s, y0=800, y1=800, bal="CADÊ/O MAR?", cara_=1):
    """Praia: o mar vai de y0 a y1; o siri espera na areia."""
    s.fundo(ceu, "dia", d=.35); sol(s); s.nuvens(); y = y0 + (y1 - y0) * ease(min(1, s.u / max(.6, s.dur * .9))); s.onda(0, y); s.onda(1, y + 90); s.A(M(-360, 1020), areia5, d=.9); s.P(540, 1120, .86, 3 * math.sin(s.u * 5), siri5, int(s.u * 3) % 2) if cara_ else None; bal and balz(s, 760, 690, bal, .56, .25)
def tarta(s, bal="PRA ONDE?"): estrelas(s); s.onda(0, 860, "noite"); s.A(M(-360, 980), areia5, d=.9); x = 420 + 130 * math.sin(s.u * 1.6); s.P(x, 1060 - 10 * abs(math.sin(s.u * 7)), .78, 4 * math.sin(s.u * 7), tartaruga5); bal and balz(s, 720, 580, bal, .56, .2)
def bamba(s, a0=4, a1=34, f=1, bal=""): estrelas(s); q = s.u / max(s.dur, .5); r = (a0 + (a1 - a0) * q) * math.sin(s.u * 3.6); s.P(540, 740, .84, 12 + r, eixo5); s.P(540, 740, .84, r, globo5, f); bal and balz(s, 800, 290, bal, .54, .15)
def globoz(s, f=2, bal="HÃ?"): estrelas(s); s.P(540, 790 + 10 * math.sin(s.u * 3), .88 * ap(s.u, -.25, 2, 8), 3 * math.sin(s.u * 2), globo5, f); bal and balz(s, 790, 300, bal, .58, .25)
def luavai(s, bal="FUI!"): estrelas(s); q = s.u / max(s.dur, .5); s.P(430 + 300 * q, 760 - 180 * q, .95 - .3 * q, -6 + 8 * math.sin(s.u * 4), lua5, 1); bal and balz(s, 300, 330, bal, .56, .2)
def mercado(s, quem="voce", bal="", seq=None, k=.84): s.fundo(prat5, d=.7, dy=-120); s.pes(V_(s, 500, 520), 900, k, quem, seq or CO, "acena", None, -2); chao(s, 3); bal and balz(s, 800, 330, bal, .54, .12)
def corre(s, bal="É MEU!"):
    s.fundo(prat5, d=.75, dy=-120, dx=-330 + min(560, s.u * 260)); f = abs(math.sin(s.u * 10)); s.pes(300 + 14 * math.sin(s.u * 7), 950 - 40 * f, .66, "voce", ["choque", "riso"], "acena", None, -3); s.pes(840 + 20 * math.sin(s.u * 5), 960 - 30 * abs(math.sin(s.u * 8)), .6, "remarca", RI, "mesa"); chao(s, 3, 1300); bal and balz(s, 430, 290, bal, .54, .12)
def tecz(s):
    s.esc(*PAD["ama"]); h = (s.u % .42) / .42; s.P(560 + 26 * math.exp(-h * 7), 760, .98, -4 * math.exp(-h * 6), tec5); [s.P((270, 800, 420)[j], (330, 400, 1120)[j], .5 * ap(s.u, .05 + j * .42, 2.4, 8), (-8, 7, -4)[j], balao, "TEC!") for j in range(3) if s.u > .05 + j * .42]
def leitez(s, v="1.000", pad="verde", k=.72): s.esc(*PAD[pad]); s.P(540, 530, k * ap(s.u, -.2, 2, 8), 3 * math.sin(s.u * 3), leite5); q = ap(s.u, .22, 2.4, 8); q > .03 and s.P(540, 980, .7 * q, -3, etiqueta, v, "#c2352c")
def pulo5(s, bal="", n=1):
    """Todo mundo pula ao mesmo tempo, n vezes no plano."""
    cen(s, "rua"); q = (s.u / max(s.dur, .5) * n) % 1; h = 330 * math.sin(math.pi * min(1, q * 1.15)) if n else 0
    for j in range(18): s.A(M(-420 + (j % 9) * 220 + (j // 9) * 90, 600 + (j // 9) * 150 - h * (1 + .12 * math.sin(j * 2.3)), 0, .95, None, 230, 600), tipo, j, "riso" if h > 60 or j % 3 else "choque", d=1.0 + .05 * (j // 9))
    chao(s, 0, 1270); bal and balz(s, 540, 250, bal, .56, .05)
def aperta(s, bal="LICENÇA!"):
    cen(s, "rua"); e = ap(s.u, 0, 1.3, 7)
    for j in range(27): r = j // 9; lado = -1 if j % 2 else 1; s.A(M(-470 + (j % 9) * 215 + r * 70 + lado * 1500 * (1 - e), 470 + r * 160 - 14 * abs(math.sin(s.t * 9 + j)), 0, .95, None, 230, 600), tipo, j, "choque" if j % 3 else "riso", d=1.0 + .04 * r)
    chao(s, 0, 1270); bal and balz(s, 540, 230, bal, .52, .3)
def conta3(s): k = min(2, int(s.u / max(s.dur, .5) * 3)); C4.quadro(s, str(k + 1) + "|520|" + "avo"[k], pad=("verde", "ama", "roxo")[k])
def transito(s, bal="BIIIP!"):
    cen(s, "rua"); [s.P(40 + (j % 4) * 330 + 110 * (j // 4 % 2) + 4 * math.sin(s.t * 20 + j), 850 + (j // 4) * 150 + 3 * math.sin(s.t * 23 + j * 2), .5 + .05 * (j // 4), 0, carro, (j * 3 + j // 4) % 4) for j in range(16)]; [s.P((280, 800, 540)[j], (330, 420, 600)[j], .5 * ap(s.u, .05 + j * .3, 2.4, 8), 0, balao, bal) for j in range(3) if s.u > .05 + j * .3]
def fat(s, v="1.000", f=0, k0=.6, k1=.7, bal="", pad="ocre"): s.esc(*PAD[pad]); k = k0 + (k1 - k0) * ease(s.u / max(s.dur, .5)); a = vibra(s, 3 * f)[0]; s.P(540 + a, 740, k * ap(s.u, -.15, 2.2, 8), 2 * math.sin(s.u * 4), fatura5, v, f); bal and balz(s, 820, 290, bal, .5, .2)
def gaveta(s, bal="SHHH..."): cen(s, "quarto"); q = ease(min(1, s.u / max(.6, s.dur * .75))); s.P(540, 620 + 420 * q, .56, 5 * math.sin(s.u * 3), fatura5, "1.000", 0); s.A(M(540 - 900 * .72, 1000) @ np.diag([.72, .72, 1.]), gaveta5); bal and balz(s, 780, 300, bal, .56, .3)
def teto(s, v="2.000"):
    """A fatura tenta crescer e bate na tábua da lei."""
    s.esc(*PAD["verde"]); q = ap(s.u, .25, 2.2, 8); k = .68 - .08 * min(q, 1.1); s.P(540, 760, k, vibra(s, 2)[0], fatura5, v, 2 if s.u < .4 else 1); s.P(540, -200 + 470 * min(q, 1.1), .72, 0, etiqueta, "LEI: NO MÁXIMO 2X", "#3d2f6a")
def duelo(s, k=0):
    """Barras na mesma escala: 8% e 450%. k=1 mostra a segunda."""
    s.esc(*PAD["breu"]); s.A(M(90, 1022 - 220 - 13), barra5, 13, "#4fae7a", "8%"); k and s.A(M(530, 1022) @ np.diag([1., max(.02, ease(min(1, s.u / .35))), 1.]) @ M(0, -960), barra5, 740, "#e2564a", "450%"); s.P(540, 1094, .9, 0, chao5)
def chao5(): a = Art(1300, 160, 5650); a.shape(R4(20, 10, 1280, 150), "#1c1b40", 8, sp=False); txt(a, "VOCÊ", 260, 112, 88, W_, 0, 4); txt(a, "BANCO", 960, 112, 88, W_, 0, 4); return a
def sol(s): s.P(120, 190, .62, s.u * 20, sol5)
def diaclaro(s, *a): C4.cara(s, "rua", *a); sol(s)
