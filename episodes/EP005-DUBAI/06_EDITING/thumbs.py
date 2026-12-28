"""Thumbnails do EP005 (1280x720): horizonte de deserto ao entardecer e silhueta da cidade. Sem foto real, logotipo ou prédio reconhecível."""
import os
from PIL import Image, ImageDraw, ImageFont
B = os.path.dirname(os.path.abspath(__file__)); V = os.path.join(B, "../04_VISUALS/dubai"); O = os.path.join(B, "../08_FINAL"); F = os.path.join(B, "../../../assets/fonts")
def font(sz, w="Black"):
    f = ImageFont.truetype(os.path.join(F, "Montserrat[wght].ttf"), sz); f.set_variation_by_name(w); return f
def icon(img, name, x, y, h):
    ic = Image.open(os.path.join(V, name + ".png")).convert("RGBA"); k = h / ic.height; ic = ic.resize((int(ic.width * k), h)); img.alpha_composite(ic, (int(x - ic.width / 2), int(y - h / 2)))
def text(d, s, x, y, sz, col, anchor="mm", w="Black", stroke=0):
    d.text((x, y), s, font=font(sz, w), fill=col, anchor=anchor, stroke_width=stroke, stroke_fill="#140C22")
def base():
    im = Image.open(os.path.join(V, "sky.png")).convert("RGBA").resize((1280, 720))
    for n in ("sk_vila", "sk_porto", "sk_torres", "sk_alta"): icon(im, n, 640, 395, 267)
    return im, ImageDraw.Draw(im)
# A: "NÃO FOI SÓ PETRÓLEO" — gota riscada + cidade
im, d = base(); icon(im, "ic_drop", 1090, 250, 230); icon(im, "cross", 1090, 250, 200); d = ImageDraw.Draw(im)
text(d, "DUBAI", 430, 150, 150, "#F4E3C3", stroke=6); text(d, "NÃO FOI SÓ", 430, 290, 84, "#FF8A3D", stroke=5); text(d, "PETRÓLEO", 430, 390, 104, "#FF8A3D", stroke=5)
im.convert("RGB").save(os.path.join(O, "thumbnail-A.jpg"), quality=92)
# B: "12 MIL → 4,5 MI"
im, d = base()
text(d, "12 MIL", 300, 200, 120, "#F4E3C3", stroke=6); text(d, "→", 640, 200, 120, "#FF8A3D", stroke=6); text(d, "4,5 MI", 980, 200, 130, "#FF8A3D", stroke=6)
text(d, "COMO?", 640, 360, 110, "#F4E3C3", stroke=6)
im.convert("RGB").save(os.path.join(O, "thumbnail-B.jpg"), quality=92); print("ok")
