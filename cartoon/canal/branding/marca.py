"""Marca do canal em nanquim: avatar 800, banner 2560x1440, símbolo e selo de vídeo. Uso: python3 marca.py"""
import sys, os
H_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H_ + "/../../ep01_cacareco"); sys.path.insert(0, H_ + "/../..")
from arte import *
FONTE = H_ + "/../../fonts/Fredoka.ttf"


def jura(manga="red"):
    """A mão que jura: mão direita erguida com um curativo no dedo. Canvas 800x900."""
    a = Art(800, 900, 77); col, sh = C["skin"], C["skinS"]
    tube(a, [(405, 905), (400, 760), (400, 610)], [250, 235, 200], C[manga], C[manga + "S"], 9)
    a.shape([(285, 640), (515, 628), (522, 700), (280, 712)], C["cream"], 8, sp=False, shades=[([(280, 630), (350, 630), (350, 715), (270, 715)], C["creamS"])])
    finger(a, 300, 520, -2.45, 235, 84, col, sh, .55, False)
    for x, an, L in ((296, -1.72, 300), (368, -1.61, 345), (442, -1.52, 325), (510, -1.38, 262)): finger(a, x, 400, an, L, 72, col, sh, .05, False)
    a.shape([(262, 400), (330, 372), (470, 368), (545, 398), (556, 500), (520, 612), (400, 650), (292, 616), (250, 520)], col, 9, shades=[([(240, 390), (330, 380), (320, 520), (380, 640), (290, 660), (230, 520)], sh)])
    a.ink([(300, 470), (380, 452), (470, 470), (530, 455)], 7, FINE, .8); a.ink([(292, 520), (370, 510), (440, 545), (470, 600)], 7, FINE, .8); a.ink([(345, 600), (330, 540), (352, 480), (400, 455)], 7, FINE, .8)
    a.shape([(328, 178), (398, 172), (402, 226), (330, 232)], C["gold"], 6, sp=False); a.dots(365, 202, 18, 14, 5, 3)
    return a


def raios(w, h, cx, cy, n=22, c1="cob", c2="cobS"):
    a = Art(w, h, 78); a.fill(poly([(0, 0), (w, 0), (w, h), (0, h)]), C[c1], sp=False, wob=0); R = w + h
    for k in range(n):
        t = 2 * math.pi * k / n; a.fill([(cx, cy), (cx + R * math.cos(t), cy + R * math.sin(t)), (cx + R * math.cos(t + math.pi / n), cy + R * math.sin(t + math.pi / n))], C[c2], sp=False, wob=0)
    return a


def dirigivel():
    a = Art(700, 420, 80); a.shape(ell(350, 150, 300, 105, 30), C["gold"], 6, shades=[(ell(350, 240, 330, 90, 24), C["goldS"])])
    for k in (-1, 0, 1): a.ink([(350 + k * 110, 52 + 8 * abs(k)), (350 + k * 135, 150), (350 + k * 110, 248 - 8 * abs(k))], 3, FINE, .7)
    a.shape([(70, 150), (10, 70), (40, 60), (120, 115)], C["red"], 5); a.shape([(70, 160), (8, 236), (40, 246), (120, 190)], C["red"], 5)
    for x in (230, 320, 410, 480): a.ink([(x, 250), (350 + (x - 350) * .7, 340)], 3)
    a.shape([(240, 335), (470, 330), (450, 385), (265, 388)], C["cream"], 5, sp=False, shades=[([(230, 330), (300, 330), (300, 390), (230, 390)], C["creamS"])]); a.shape(ell(345, 312, 20, 22), C["skin"], 4); a.shape([(312, 300), (378, 296), (366, 282), (326, 284)], C["hair"], 3); return a


def lagosta():
    a = Art(620, 760, 81); r, s = C["red"], C["redS"]
    for q in (-1, 1):
        X = lambda x: 310 + q * x
        a.ink([(X(30), 230), (X(80), 110), (X(190), 20)], 5, C["redS"])
        for k in range(4): a.ink([(X(80), 330 + k * 48), (X(165), 320 + k * 60), (X(205), 380 + k * 62)], 10, C["redS"])
        tube(a, [(X(80), 290), (X(180), 260), (X(200), 170)], [44, 42, 50], r, s, 5); a.shape([(X(165), 180), (X(150), 80), (X(200), 10), (X(212), 90), (X(240), 40), (X(275), 110), (X(240), 190)], r, 6, shades=[([(X(150), 190), (X(145), 70), (X(180), 100), (X(200), 195)], s)])
    for k in range(5): a.shape(ell(310, 660 - k * 52, 70 + k * 9, 42), r, 6, shades=[(ell(260 - k * 4, 670 - k * 52, 50, 44), s)])
    for q in (-1, 0, 1): a.shape(ell(310 + q * 66, 712, 42, 28, 12, q * .4), r, 5)
    a.shape([(310, 170), (400, 230), (412, 370), (310, 440), (208, 370), (220, 230)], r, 7, shades=[([(200, 220), (270, 190), (262, 330), (310, 450), (190, 400)], s)])
    for q in (-1, 1): a.shape(ell(310 + q * 38, 205, 24, 26), "#fff6e2", 5); a.fill(ell(310 + q * 34, 210, 9, 10), C["hair"])
    a.ink([(280, 285), (310, 272), (340, 285)], 6); return a


def saca():
    a = Art(560, 760, 82)
    for c, k in ((C["red"], 1), (C["gold"], .68), ("#fff0b0", .36)): a.shape([(280 + x * k, 330 - y * k) for x, y in ((-190, -30), (-205, 90), (-130, 60), (-115, 200), (-40, 130), (15, 310), (70, 150), (130, 215), (140, 70), (205, 110), (185, -30))], c, 6 if k == 1 else 3)
    a.shape([(110, 320), (190, 296), (280, 316), (370, 294), (455, 322), (490, 520), (460, 715), (280, 735), (100, 715), (72, 520)], "#d8b07a", 7, shades=[([(60, 300), (200, 300), (170, 500), (230, 750), (60, 750)], C["goldS"])]); a.grain(120, 360, 440, 690, 60)
    a.raw(f'<text x="285" y="560" font-family="Fredoka" font-weight="700" font-size="112" text-anchor="middle" fill="{C["hair"]}">CAFÉ</text>'); return a


def texto(img, linhas):
    im = Image.fromarray(img); d = ImageDraw.Draw(im)
    for t, x, y, s, cor, b in linhas:
        f = ImageFont.truetype(FONTE, s); f.set_variation_by_axes([700, 100] if len(f.get_variation_axes()) > 1 else [700]); d.text((x, y), t, font=f, fill=cor, anchor="mm", stroke_width=b, stroke_fill="#1d100e")
    return np.asarray(im)


def pinta(w, h, itens, ss=1.5):
    cv = np.zeros((h, w, 3), np.float32)
    for a, m, al in itens: draw(cv, a.render(ss), m, ss, alpha=al)
    return cv


if __name__ == "__main__":
    from PIL import Image, ImageDraw, ImageFont
    f = pinta(1600, 1600, [(raios(1600, 1600, 800, 980), M(), 1), (jura(), M(800 - 400 * 1.75, 75, 0, 1.75), 1)])
    im = Image.fromarray((np.clip(f, 0, 1) * 255).astype(np.uint8)); im.resize((800, 800), Image.LANCZOS).save(H_ + "/avatar-800.png");
    from arte import urn
    from elenco2 import rcabeca
    b = [(raios(2560, 1440, 1280, 760, 30), M(), 1), (dirigivel(), M(150, 70, -8, .95), 1), (saca(), M(130, 760, -7, .85), 1), (lagosta(), M(1960, 720, 12, .92), 1), (rcabeca("normal"), M(1790, 60, 4, .85), 1), (jura(), M(1280 - 400 * .92, 912, 0, .92), 1)]
    g = (np.clip(pinta(2560, 1440, b), 0, 1) * 255).astype(np.uint8)
    g = texto(g, [("JURO QUE", 1280, 610, 150, "#f3e4c6", 14), ("ACONTECEU", 1280, 750, 190, "#ffe21a", 16), ("Histórias reais, absurdas demais para inventar", 1280, 868, 50, "#f3e4c6", 6)]); Image.fromarray(g).save(H_ + "/banner-2560x1440.png")
    r = np.clip(jura().render(1.0), 0, 1); al = r[..., 3:]; r = np.dstack([r[..., :3] / np.maximum(al, 1e-3), al]); Image.fromarray((np.clip(r, 0, 1) * 255).astype(np.uint8)).save(H_ + "/simbolo-transparente.png")
