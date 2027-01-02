"""Troca por sombra escura o resto de verde do fundo que fica embaixo de objeto recortado. Uso: sombra.py [-v] id... (-v espelha também)"""
import sys,os;from PIL import Image;import numpy as np
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','recortes');A=sys.argv[1:];v='-v' in A
for x in [a for a in A if a!='-v']:
    p=f'{R}/{x}.webp';a=np.array(Image.open(p).convert('RGBA')).astype(int);r,g,b=a[...,0],a[...,1],a[...,2];m=(g>70)&(g>r*1.45)&(g>b*1.45);a[m,:3]=(18,8,24);a[m,3]=np.minimum(a[m,3],150);i=Image.fromarray(a.astype(np.uint8));(i.transpose(0) if v else i).save(p,quality=92);print(x,int(m.sum()))
