"""Recorte ampliado com grade de coordenadas, para medir olho, boca e pescoço. Uso: zoom.py arte.png saida.png x0 y0 x1 y1"""
import sys;from PIL import Image,ImageDraw
a,o,*q=sys.argv[1:];x0,y0,x1,y1=map(int,q);im=Image.open(a).convert('RGB').crop((x0,y0,x1,y1));k=760/im.width;im=im.resize((760,int(im.height*k)),3);d=ImageDraw.Draw(im)
for x in range((x0//20+1)*20,x1,20): d.line([((x-x0)*k,0),((x-x0)*k,im.height)],fill=(255,0,255) if x%100==0 else (120,120,255));d.text(((x-x0)*k+2,2),str(x),fill=(255,0,0))
for y in range((y0//20+1)*20,y1,20): d.line([(0,(y-y0)*k),(760,(y-y0)*k)],fill=(255,0,255) if y%100==0 else (120,120,255));d.text((2,(y-y0)*k+1),str(y),fill=(255,0,0))
im.save(o)
