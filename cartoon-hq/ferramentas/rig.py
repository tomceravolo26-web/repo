"""Atalhos para anotar personagem em rigs.json.  from rig import *;  por(nome=dict(pele=..., olhos=[olho(x,y,rx,ry)], bracos=arms(dict(...),690)))"""
import json,os
F=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','rigs.json')
def arms(L,cx2):
    """Braço esquerdo descrito à mão; o direito é o espelho em torno de cx2/2."""
    m=lambda p:[cx2-p[0],p[1]]
    return [L,{k:(m(v) if k!='area' and isinstance(v,list) else [m(p) for p in v] if k=='area' else v) for k,v in L.items()}]
def olho(x,y,rx,ry,p=8.5,**k): return dict(c=[x,y],r=[rx,ry],p=p,**k)
def por(**N):
    g=json.load(open(F));[g.__setitem__(n,dict(base=688,alt=848,**v)) for n,v in N.items()];json.dump(g,open(F,'w'),indent=0)
