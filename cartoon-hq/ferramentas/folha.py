"""Folha de contato das artes brutas. Uso: folha.py <pasta> saida.jpg id1 id2 ..."""
import sys;from PIL import Image
d,o,*n=sys.argv[1:];c=min(4,len(n));z=420;I=[Image.open(f'{d}/{x}.png').convert('RGB') for x in n];I=[i.resize((z,int(i.height*z/i.width))) for i in I];h=max(i.height for i in I);W=Image.new('RGB',(z*c,h*-(-len(n)//c)))
for k,i in enumerate(I): W.paste(i,(k%c*z,k//c*h))
W.save(o,quality=90)
