"""Thumbnails do EP003 (1280x720): lousa + giz, sem escudos nem fotos."""
import os
from PIL import Image, ImageDraw, ImageFont
B = os.path.dirname(os.path.abspath(__file__)); V = os.path.join(B, "../04_VISUALS/saf"); O = os.path.join(B, "../08_FINAL"); F = os.path.join(B, "../../../assets/fonts")
def font(sz, w="Black"):
    f = ImageFont.truetype(os.path.join(F, "Montserrat[wght].ttf"), sz); f.set_variation_by_name(w); return f
def icon(img, name, x, y, h):
    ic = Image.open(os.path.join(V, name + ".png")).convert("RGBA"); k = h / ic.height; ic = ic.resize((int(ic.width * k), h)); img.alpha_composite(ic, (int(x - ic.width / 2), int(y - h / 2)))
def text(d, s, x, y, sz, col, anchor="mm", w="Black", stroke=0):
    d.text((x, y), s, font=font(sz, w), fill=col, anchor=anchor, stroke_width=stroke, stroke_fill="#13261B")
def base():
    im = Image.open(os.path.join(V, "board.png")).convert("RGBA").resize((1280, 720)); return im, ImageDraw.Draw(im)
# A: "CLUBE À VENDA"
im, d = base(); icon(im, "ic_shield", 300, 380, 470); icon(im, "pie_75", 300, 380, 280)
text(d, "CLUBE", 860, 210, 150, "#F2EFE6"); text(d, "À VENDA", 860, 370, 150, "#F2C94C"); icon(im, "underline", 860, 460, 50)
text(d, "O QUE É SAF?", 860, 580, 70, "#F2EFE6", w="ExtraBold"); im.convert("RGB").save(os.path.join(O, "thumbnail-A.jpg"), quality=92)
# B: "QUEM É O DONO?"
im, d = base(); icon(im, "ic_crown", 170, 250, 170); icon(im, "ic_ball", 170, 480, 220); icon(im, "ic_question", 1150, 380, 380)
text(d, "QUEM É", 650, 230, 130, "#F2EFE6"); text(d, "O DONO", 650, 380, 150, "#F2C94C"); text(d, "do seu clube?", 650, 520, 72, "#F2EFE6", w="ExtraBold")
im.convert("RGB").save(os.path.join(O, "thumbnail-B.jpg"), quality=92)
# C: "R$ 913 MI ... SÓ 600"
im, d = base(); icon(im, "ic_bag", 230, 380, 420)
text(d, "R$ 913 MI", 800, 220, 140, "#F2C94C"); icon(im, "cross", 800, 220, 190); text(d, "SÓ 600", 800, 400, 150, "#E06A5A"); text(d, "eram dinheiro novo", 800, 540, 64, "#F2EFE6", w="ExtraBold")
im.convert("RGB").save(os.path.join(O, "thumbnail-C.jpg"), quality=92); print("ok")
