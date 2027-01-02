"""Recria arte/<id>.png a partir de recortes/<id>.webp, para usar um personagem antigo como "ref" de pose nova numa máquina limpa. Uso: base_para_ref.py <pasta_arte> id1 id2 ..."""
import sys,os;from PIL import Image
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','recortes');d,*n=sys.argv[1:]
for x in n:
    o=f'{d}/{x}.png'
    if os.path.exists(o): print('já existe',x);continue
    i=Image.open(f'{R}/{x}.webp').convert('RGBA');q=Image.new('RGB',(688,848),(0,255,0));k=min(688/i.width,848/i.height);i=i.resize((int(i.width*k),int(i.height*k)),3);q.paste(i,((688-i.width)//2,848-i.height),i);q.save(o);print('ok',x)
