"""Capa 1280x720 do vídeo longo. Uso: python3 capa.py"""
import sys, os
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [AQUI, AQUI + "/..", AQUI + "/../canal/branding"]; sys.path.append(AQUI + "/../ep02_lagosta")
import marca; from marca import *; from PIL import Image, ImageDraw, ImageFont
marca.Image, marca.ImageDraw, marca.ImageFont = Image, ImageDraw, ImageFont
import arte3 as A
F = lambda x, y, k, r=0, fx=1: M(x, y, r) @ np.diag([k * fx, k, 1.])
it = [(A.ceu("noite"), M(-100, -560, 0, 1.55), 1), (A.santos("noite"), M(-100, -900, 0, 1.55), 1)]
it += [(A.chama(j), F(-120 + j * 420, 60 + 90 * (j % 2), 1.75), 1) for j in range(6)] + [(A.grao("choque", 2), F(720, -70, 1.12, -4), 1)] + [(A.chama(j + 1), F(-190 + j * 330, 830 + 70 * (j % 2), 1.1), 1) for j in range(9)]
g = texto((np.clip(pinta(2560, 1440, it, 1.6), 0, 1) * 255).astype(np.uint8), [("DE PROPÓSITO", 1280, 1290, 290, "#ffe21a", 34)])
Image.fromarray(g).resize((1280, 720), Image.LANCZOS).save(AQUI + "/08_FINAL/capa-longo.jpg", quality=92)
