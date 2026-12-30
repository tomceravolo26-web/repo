"""Capa 1280x720 do vídeo longo. Uso: python3 capa.py"""
import sys, os
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [AQUI, AQUI + "/..", AQUI + "/../canal/branding"]
import marca; from marca import *; from PIL import Image, ImageDraw, ImageFont
marca.Image, marca.ImageDraw, marca.ImageFont = Image, ImageDraw, ImageFont
import arte2 as A
F = lambda x, y, k, r=0, fx=1: M(x, y, r) @ np.diag([k * fx, k, 1.])
def B(p): a = Art(260, 260, 7); A.bandeira(a, 20, 30, p, 1); return a
it = [(A.ceu("tarde"), M(-100, -560, 0, 1.55), 1), (A.destroier("fr", ""), F(-420, 260, .98, -3), 1), (A.destroier("br", ""), F(2980, 260, .98, 3, -1), 1), (A.onda(1, "tarde"), M(-20, 880), 1), (A.lagr("choque"), F(690, 40, 1.18), 1), (A.onda(2, "tarde"), M(-30, 1060), 1), (B("fr"), M(110, 60, -4, 1.7), 1), (B("br"), M(2110, 60, 4, 1.7), 1)]
g = texto((np.clip(pinta(2560, 1440, it, 1.6), 0, 1) * 255).astype(np.uint8), [("GUERRA?", 1280, 1235, 330, "#ffe21a", 34)])
Image.fromarray(g).resize((1280, 720), Image.LANCZOS).save(AQUI + "/08_FINAL/capa-longo.jpg", quality=92)
