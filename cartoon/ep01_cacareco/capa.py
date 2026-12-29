"""Capa 1280x720 do vídeo longo. Uso: python3 capa.py"""
import sys, os
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI + "/../canal/branding")
import marca; from marca import *; from PIL import Image, ImageDraw, ImageFont
marca.Image, marca.ImageDraw, marca.ImageFont = Image, ImageDraw, ImageFont
from elenco2 import rcabeca
hm = M(-10, 250, -4, 1.42); pes = Art(1500, 700, 90); pes.shape([(40, 700), (90, 330), (330, 190), (560, 150), (800, 190), (1010, 330), (1060, 700)], C["cream"], 9, shades=[([(30, 700), (60, 200), (300, 200), (260, 700)], C["creamS"])])
it = [(raios(2560, 1440, 1750, 700, 26), M(), 1), (rcabeca("pisca"), M(1230, 60, 0, 1.6), 1), (pes, M(140, 1200, 0, 1), 1), (head("choque"), hm, 1), (visor(), hm @ M(0, -30, -4, px=500, py=400), 1)]
g = texto((np.clip(pinta(2560, 1440, it, 1.6), 0, 1) * 255).astype(np.uint8), [("ELEITA?", 1800, 1235, 330, "#ffe21a", 34)])
Image.fromarray(g).resize((1280, 720), Image.LANCZOS).save(AQUI + "/08_FINAL/capa-longo.jpg", quality=92)
