"""Passa por todo o episódio em miniatura só para achar erro de código. Uso: RASCUNHO=1 python fumaca_teste.py <ep> [passo]"""
import sys,importlib,skia,traceback
E=importlib.import_module('ep_'+sys.argv[1]);s=skia.Surface(108,192);c=s.getCanvas();c.scale(.1,.1);t=0;er={};p=float(sys.argv[2]) if len(sys.argv)>2 else .2
while t<E.DUR:
    c.save()
    try: E.quadro(c,t)
    except Exception as e: k=traceback.extract_tb(e.__traceback__)[-1];er.setdefault((repr(e)[:160],k.name,k.lineno),[]).append(round(t,2))
    c.restoreToCount(2);t+=p
for k,v in er.items(): print(k,v[:4],len(v))
print('fim',len(er),'erros')
