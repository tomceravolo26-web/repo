"""Legenda .srt a partir do words.json. Uso: srt.py <ep> [saida.srt]"""
import sys,json,os
A=os.path.dirname(os.path.abspath(__file__));ep=sys.argv[1];J=json.load(open(f'{A}/ep/{ep}/words.json'));h=lambda t:f'{int(t//3600):02d}:{int(t%3600//60):02d}:{int(t%60):02d},{int(round(t%1*1000))%1000:03d}'
open(sys.argv[2] if len(sys.argv)>2 else f'{A}/ep/{ep}/legenda.srt','w').write('\n'.join(f"{i}\n{h(c['s'])} --> {h(c['e'])}\n{' '.join(w['w'] for w in c['w'])}\n" for i,c in enumerate(J['caps'],1)))
