"""Revisão enxuta: em vez de olhar tudo, escolhe 2 quadros por cena (meio e fim) + os trechos que a auditoria marcou. Também lista etiquetas que não cabem.
Uso: olhar.py <ep>  -> imprime os instantes; use com: RASCUNHO=1 render.py <ep> q $(olhar.py <ep>)"""
import sys,os,json,importlib
H=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');sys.path.insert(0,H);os.chdir(H);E=importlib.import_module('ep_'+sys.argv[1]);n=2 if len(sys.argv)<3 else int(sys.argv[2])
print(' '.join(f'{a+(b-a)*(k+1)/(n+.25):.2f}' for a,b,_ in E.CENAS for k in range(n)))
try:
    import kit;[print('AVISO',x,file=sys.stderr) for x in kit.AVISOS]
except ImportError: pass
