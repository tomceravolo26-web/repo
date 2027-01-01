"""Auditoria automática do MP4 final: formato, volume, tela preta, trechos parados, clarão repetido, ritmo visual (mesma medida usada na referência) e boca x voz.
Uso: revisar.py video.mp4 [ep]. Salva folhas de contato (2 quadros por segundo) em out/folhas para olhar TUDO."""
import sys,subprocess,json,re,os,glob,numpy as np,cv2
v=sys.argv[1];ep=sys.argv[2] if len(sys.argv)>2 else None;A=os.path.dirname(os.path.abspath(__file__));R=[];ok=lambda n,c,d:R.append((n,'OK' if c else 'VER',d))
j=json.loads(subprocess.run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',v],capture_output=True,text=True).stdout);V=next(s for s in j['streams'] if s['codec_type']=='video');S=next(s for s in j['streams'] if s['codec_type']=='audio')
ok('Formato',(V['width'],V['height'],V['r_frame_rate'],V['codec_name'],S['codec_name'])==(1080,1920,'30/1','h264','aac'),f"{V['width']}x{V['height']} {V['r_frame_rate']} {V['codec_name']}/{S['codec_name']} {float(j['format']['duration']):.1f}s {int(j['format']['size'])/1e6:.0f} MB")
ok('Áudio e vídeo terminam juntos',abs(float(V['duration'])-float(S['duration']))<.12,f"diferença {abs(float(V['duration'])-float(S['duration'])):.2f}s")
e=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',v,'-vn','-af','loudnorm=print_format=json','-f','null','-'],capture_output=True,text=True).stderr;q=json.loads(e[e.rindex('{'):e.rindex('}')+1]);ok('Volume',abs(float(q['input_i'])+14)<1,q['input_i']+' LUFS');ok('Pico',float(q['input_tp'])<=-1,q['input_tp']+' dBTP')
c=cv2.VideoCapture(v);p=None;D=[];L=[];i=0
while True:
    k,f=c.read()
    if not k: break
    g=cv2.GaussianBlur(cv2.cvtColor(cv2.resize(f,(165,290)),6),(3,3),0).astype(np.float32);L.append(g.mean())
    if i%3==0:
        if p is not None: D.append(np.abs(g-p).mean())
        p=g
    i+=1
D=np.array(D);L=np.array(L);ok('Tela preta',L.min()>12,f'quadro mais escuro: brilho {L.min():.0f} aos {L.argmin()/30:.1f}s');par=D<.4;run=m=0;onde=0
for n,x in enumerate(par):
    run=run+1 if x else 0
    if run>m: m=run;onde=n/10
ok('Trecho parado',m<5,f'{par.mean()*100:.1f}% das amostras; maior {m/10:.1f}s perto de {onde:.1f}s (referência: 0,9%)');
def eventos(D):
    md=np.array([np.median(D[max(0,k-12):k+13]) for k in range(len(D))]);return [k for k in range(1,len(D)-1) if D[k]>1.35*md[k]+.5 and D[k]>=D[k-1] and D[k]>D[k+1]]
ev=eventos(D);ok('Ritmo visual',len(D)/10/max(1,len(ev))<1.5,f'um acontecimento forte a cada {len(D)/10/max(1,len(ev)):.2f}s; movimento médio {D.mean():.1f}, mediano {np.median(D):.1f}')
dl=np.diff(L);sg=[(k,np.sign(x)) for k,x in enumerate(dl) if abs(x)>20];tr=[sg[0]] if sg else []
for k,x in sg[1:]:
    if x!=tr[-1][1]: tr.append((k,x))
jan=max((sum(a<=k<a+30 for k,_ in tr)/2 for a in range(0,len(dl),3)),default=0);ok('Clarões por segundo',jan<=3,f'máximo {jan:.1f} pares claro-escuro em 1 s (limite de segurança: 3)')
if ep:
    sys.path.insert(0,A);E=__import__('ep_'+ep);from boneco import boca_da_fala;import soundfile as sf
    a,sr=sf.read(f'{A}/ep/{ep}/narr.wav');env=np.array([np.sqrt((a[int(t*sr):int((t+.033)*sr)]**2).mean()) for t in np.arange(0,len(a)/sr-.05,1/30)]);ab=np.array([boca_da_fala(E.F.letras,t,'M')[1] for t in np.arange(len(env))/30]);cs=[(np.corrcoef(env[10:-10],np.roll(ab,d)[10:-10])[0,1],d) for d in range(-8,9)];b=max(cs);ok('Boca x voz',b[0]>.3 and abs(b[1])<=3,f'correlação {b[0]:.2f}, desvio {b[1]*33} ms; boca fechada no silêncio: {100*(ab[env<.004]<.1).mean():.0f}%')
o=f'{A}/out/folhas';os.makedirs(o,exist_ok=True);[os.remove(x) for x in glob.glob(o+'/*.jpg')];subprocess.run(['ffmpeg','-v','error','-y','-i',v,'-vf','fps=2,scale=270:-1,tile=8x3','-q:v','3',o+'/f%02d.jpg'],check=True)
for r in R: print(f'{r[1]:4} {r[0]}: {r[2]}')
json.dump(R,open(f'{A}/out/auditoria.json','w'),ensure_ascii=False,indent=0)
