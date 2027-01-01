"""Legenda da narração: palavra por palavra no tempo da fala, sempre sobre área calma, com destaque amarelo (dado) ou vermelho (perigo)."""
from motor import *
def _n(w): return nz(w)
def legenda(c,t,fala,amar=(),verm=(),y=1400,s=68):
    for k,cp in enumerate(fala.caps):
        if cp['s']-.02<=t<cp['e']:
            ws=cp['w'];L=[w['w'] for w in ws];sp=s*.27;tw=sum(larg(w,s) for w in L)+sp*(len(L)-1);e=min(1,900/tw);c.save();c.translate(W/2-20,y);c.scale(e,e);x=-tw/2
            f=1-entra(pr(t,cp['e']-.07,.07))
            for w in ws:
                l=larg(w['w'],s)
                if t>=w['s']-.02:
                    u=t-w['s']+.02;d=_n(w['w']);h='#ff4564' if d in verm else '#ffd257' if d in amar else '#ffffff';z=1+(.20 if h!='#ffffff' else .09)*math.exp(-u*9)*math.cos(u*16);c.save();c.translate(x+l/2,(1-sai(cl(u/.09)))*16);c.scale(z,z);texto(c,w['w'],0,s*.34,s,h,borda=15,a=f*cl(u/.05+.3),sombra=7);c.restore()
                x+=l+sp
            c.restore();return
