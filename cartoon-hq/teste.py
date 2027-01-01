"""Folha de referência do personagem: poses, olhares e bocas. Uso: teste.py <personagem> [escala] [saida.png]"""
import sys,skia
from motor import *;from boneco import *
def folha(nome,arq,esc=.62):
    s=skia.Surface(4*540,2*660);c=s.getCanvas();c.clear(cor('#8a6f8c'));L=[('X',{}),('A',{'cabeca':6}),('O',{'cabeca':-6,'bracos':((7,0),(-7,0))}),('U',{'bracos':((-5,-9),(5,9))}),('M',{}),('E',{'tronco':4}),('I',{'cabeca':4,'bracos':((0,12),(0,-12))}),('F',{})]
    for k,(v,p) in enumerate(L): boneco(c,nome,.9,270+540*(k%4),650+660*(k//4),esc,p,olhar=[(0,0),(1,0),(-1,0),(0,1),(0,-1),(.7,.7),(0,0),(0,0)][k],boca=VIS[v],piscar=False,palpebra=[0,0,0,0,1,.5,0,0][k])
    s.makeImageSnapshot().save(arq,skia.kPNG)
if __name__=='__main__': folha(sys.argv[1],sys.argv[3] if len(sys.argv)>3 else f'/home/claude/t_{sys.argv[1]}.png',float(sys.argv[2]) if len(sys.argv)>2 else .62)
