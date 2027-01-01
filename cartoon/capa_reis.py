"""Capa 1080x1920 do episódio. Uso: ARTE=recortes python capa_reis.py saida.png"""
import sys
from ep_reis import *
def capa(c):
    t=4.35;fundo(c,'f_escritorio');raios(c,1,540,760,.28,40,330,1700,AMBAR,7,60);lampada(c,t);chuva_notas(c,7.3,0,16,s=3,w=(130,230),v=(330,520));boneco(c,'reis',t,540,1500,1.16,{'bracos':((8,0),(-8,0)),'cabeca':-4},olhar=(0,.1),piscar=False,palpebra=.18);fundo(c,'f_escritorio',abaixo=MESA)
    tecido(c,nota(SER),540,1165,700,-5,2.2,.04);carimbo(c,9,1,'VERDADEIRA',540,1165,98,-11,'#14633f',1.);etiqueta(c,9,'DINHEIRO FALSO',540,235,98,'vermelha',0,None,'salta',rot=-3,mov=False);etiqueta(c,9,'que era de verdade',540,368,62,'amarela',0,None,'salta',rot=2,mov=False);acabamento(c,0)
s=skia.Surface(W,H);capa(s.getCanvas());s.makeImageSnapshot().save(sys.argv[1],skia.kPNG)
