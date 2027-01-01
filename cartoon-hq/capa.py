"""Capa 1080x1920 de qualquer episódio que declare capa(c) em capas.py. Uso: ARTE=recortes python capa.py <ep> saida.png"""
import sys,importlib,skia
sys.path.insert(0,__file__.rsplit('/',1)[0]);import capas
s=skia.Surface(1080,1920);getattr(capas,sys.argv[1])(s.getCanvas());s.makeImageSnapshot().save(sys.argv[2],skia.kPNG);print('ok',sys.argv[2])
