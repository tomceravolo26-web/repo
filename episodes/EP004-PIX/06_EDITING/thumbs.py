"""Thumbnails do EP004 (1280x720): painel escuro, linha de metrô e cronômetro. Sem logotipo do Pix, do BC ou de bancos."""
import os
from PIL import Image, ImageDraw, ImageFont
B = os.path.dirname(os.path.abspath(__file__)); V = os.path.join(B, "../04_VISUALS/pix"); O = os.path.join(B, "../08_FINAL"); F = os.path.join(B, "../../../assets/fonts")
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
def font(sz, w="Black"):
    f = ImageFont.truetype(os.path.join(F, "Montserrat[wght].ttf"), sz); f.set_variation_by_name(w); return f
def icon(img, name, x, y, h):
    ic = Image.open(os.path.join(V, name + ".png")).convert("RGBA"); k = h / ic.height; ic = ic.resize((int(ic.width * k), h)); img.alpha_composite(ic, (int(x - ic.width / 2), int(y - h / 2)))
def text(d, s, x, y, sz, col, anchor="mm", w="Black", f=None):
    d.text((x, y), s, font=f or font(sz, w), fill=col, anchor=anchor)
def base():
    im = Image.open(os.path.join(V, "board.png")).convert("RGBA").resize((1280, 720)); return im, ImageDraw.Draw(im)
# A: "O QUE ACONTECE EM 10 SEGUNDOS" — cronômetro + linha
im, d = base(); icon(im, "ic_clock", 300, 330, 430); d = ImageDraw.Draw(im)
text(d, "10 s", 300, 430, 96, "#FFB547", f=ImageFont.truetype(MONO, 96))
text(d, "O CAMINHO", 880, 200, 104, "#EAF2F5"); text(d, "DE UM PIX", 880, 330, 118, "#2FD5C0")
d.line([(600, 500), (1160, 500)], fill="#2FD5C0", width=12)
for i, x in enumerate((620, 793, 966, 1140)): icon(im, "station_on", x, 500, 70)
text(d, "por dentro do Banco Central", 880, 610, 46, "#EAF2F5", w="ExtraBold")
im.convert("RGB").save(os.path.join(O, "thumbnail-A.jpg"), quality=92)
# B: "SEU DINHEIRO NÃO VIAJA"
im, d = base(); icon(im, "ledger_minus", 230, 380, 330); icon(im, "ledger_plus", 1050, 380, 330); icon(im, "arrow_r_c", 640, 560, 70)
text(d, "SEU DINHEIRO", 640, 190, 96, "#EAF2F5"); text(d, "NÃO VIAJA", 640, 330, 120, "#FFB547")
im.convert("RGB").save(os.path.join(O, "thumbnail-B.jpg"), quality=92); print("ok")
