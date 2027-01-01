"""Capa 1280x720 do vídeo longo. Uso: python3 capa.py"""
import sys, os
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [AQUI, AQUI + "/..", AQUI + "/../canal/branding"]; sys.path += [AQUI + "/../ep03_cafe", AQUI + "/../ep02_lagosta"]
import marca; from marca import *; from PIL import Image, ImageDraw, ImageFont
marca.Image, marca.ImageDraw, marca.ImageFont = Image, ImageDraw, ImageFont
import arte4 as A
F = lambda x, y, k, r=0, fx=1: M(x, y, r) @ np.diag([k * fx, k, 1.])
r, c, w, t = A.CAST["alberto"]
it = [(A.ceu("dia"), M(-100, -560, 0, 1.55), 1), (A.telhados("dia"), M(-100, -760, 0, 1.55), 1), (A.torre(), F(1780, -40, .86), 1), (A.dirigivel(0), F(1360, 130, .6, -5), 1)]
B = F(40, 560, 1.0); it += [(A.corpo(r, c, w, t), B, 1), (A.base(c, t), B, 1), (A.cab("alberto", "riso"), F(190, -60, 1.0), 1), (A.notas4(0), F(1090, 640, 1.15, -8), 1)] if hasattr(A, "base") else []
g = texto((np.clip(pinta(2560, 1440, it, 1.6), 0, 1) * 255).astype(np.uint8), [("DEU TUDO", 1640, 1290, 300, "#ffe21a", 34)])
Image.fromarray(g).resize((1280, 720), Image.LANCZOS).save(AQUI + "/08_FINAL/capa-longo.jpg", quality=92)
