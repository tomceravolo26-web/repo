"""Trilha original (sintetizada aqui) + sons reais CC0 (Freesound/FSD50K), presos às palavras e aos cortes. python som.py ep"""
import sys,json,importlib,numpy as np,soundfile as sf,re,unicodedata,subprocess
from scipy.signal import butter,sosfilt,fftconvolve,lfilter,resample_poly
SR=48000; ep=sys.argv[1]; J=json.load(open(f'ep/{ep}/words.json')); DUR=J['dur']; N=int(DUR*SR); PA=J['paras']; rg=np.random.default_rng(len(ep)*7)
nz=lambda s:re.sub('[^a-z0-9]','',''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c)!='Mn'))
def W(q,n=0): return [w for w in J['words'] if nz(w['w'])==nz(q)][n]['s']
L=np.zeros((N+SR*5,2)); FX=np.zeros_like(L); AM=np.zeros_like(L)
f=lambda m:440*2**((m-69)/12); T=lambda d:np.arange(int(d*SR))/SR
def filt(x,k,fc,o=2): return sosfilt(butter(o,fc,k,fs=SR,output='sos'),x)
def add(B,x,t,g=1,pan=0):
    i=int(t*SR)
    if x.ndim==1: x=np.stack([x*np.sqrt((1-pan)/2)*1.414,x*np.sqrt((1+pan)/2)*1.414],1)
    if i<0: x=x[-i:];i=0
    x=x[:len(B)-i]; B[i:i+len(x)]+=x*g
def env(n,a,r): e=np.ones(n);A,R=max(1,min(n,int(a*SR))),max(1,min(n,int(r*SR)));e[:A]*=np.linspace(0,1,A)**1.5;e[-R:]*=np.linspace(1,0,R)**1.5;return e
rms=lambda x:np.sqrt((x**2).mean()+1e-12)
_c={}
def real(n,d=None,ini=0,db=-24,a=.05,r=.3,lp=None,hp=60,pitch=1.):
    """Trecho de gravação real, nivelado; repete com emenda suave se for curto."""
    if n not in _c: x,s=sf.read(f'sfx/{n}.wav',always_2d=True); x=x.astype(np.float64); x=np.repeat(x,2,1) if x.shape[1]==1 else x[:,:2]; g=np.gcd(s,SR); _c[n]=resample_poly(x,SR//g,s//g,axis=0)
    x=_c[n][int(ini*SR):]; 
    if pitch!=1: k=np.arange(0,len(x)-1,pitch); x=np.stack([np.interp(k,np.arange(len(x)),x[:,j]) for j in(0,1)],1)
    if d:
        m=int(d*SR); 
        while len(x)<m: q=min(int(.4*SR),len(x)//3); u=np.linspace(0,1,q)[:,None]; x=np.concatenate([x[:-q],x[-q:]*(1-u)+x[:q]*u,x[q:]])
        x=x[:m].copy()
    x=np.stack([filt(x[:,j],'high',hp) for j in(0,1)],1); 
    if lp: x=np.stack([filt(x[:,j],'low',lp) for j in(0,1)],1)
    p=np.sqrt(np.convolve((x**2).mean(1),np.ones(4800)/4800,'same')).max(); return x/(p+1e-9)*10**(db/20)*env(len(x),a,r)[:,None]
saw=lambda fr,t,ph=0:2*((fr*t+ph)%1)-1
def pad(ch,d,fc,g):
    t=T(d+1.5); x=sum(saw(f(m)*(1+dt),t,rg.random()) for m in ch for dt in(-.005,.0,.004)); x=filt(x/len(ch)/3,'low',fc); return x*env(len(t),.7,1.5)*g*(1+.12*np.sin(2*np.pi*.23*t))
def piano(m,g,d=2.2): t=T(d); fr=f(m); x=sum(a*np.sin(2*np.pi*fr*k*(1+.0004*k*k)*t)*np.exp(-t*(1.6+.9*k)) for k,a in((1,1),(2,.5),(3,.24),(4,.13),(5,.07))); return filt(x+.03*rg.standard_normal(len(t))*np.exp(-t*60),'low',3400)*g*env(len(t),.004,.2)
def cordas(m,g,d=.26): t=T(d); x=(saw(f(m),t)+saw(f(m)*1.006,t)+.5*saw(f(m)*2,t))*np.exp(-t*9); return filt(x,'band',[180,3200])*g*env(len(t),.006,.06)
def baixo(m,d,g): t=T(d); return np.tanh(1.5*(np.sin(2*np.pi*f(m)*t)+.22*np.sin(4*np.pi*f(m)*t)))*env(len(t),.01,.12)*g
def bumbo(g=1): t=T(.5); return np.sin(2*np.pi*(44*t+2.4*(1-np.exp(-t*30))))*np.exp(-t*8)*g
def taiko(g=1): t=T(.9); return (np.sin(2*np.pi*(62*t+1.6*(1-np.exp(-t*24))))*np.exp(-t*6)+.25*filt(rg.standard_normal(len(t)),'low',900)*np.exp(-t*28))*g
def prato(g=.1): t=T(.07); return filt(rg.standard_normal(len(t)),'high',7000)*np.exp(-t*75)*g
def whoosh(d=.5,lo=250,hi=4800,g=1):
    n=int(d*SR);x=rg.standard_normal(n);u=np.linspace(0,1,n);y=np.zeros(n);K=12
    for k in range(K): c=lo*(hi/lo)**(k/(K-1)); y+=filt(x,'band',[c*.75,min(c*1.35,20000)],1)*np.exp(-((np.log(c/lo)/np.log(hi/lo)-np.sin(np.pi*np.clip(u/1.2,0,1))**1.4)/.17)**2)
    return y*np.sin(np.pi*u**.8)**1.6*.6*g
def impacto(g=1): t=T(1.6); return (np.tanh(2*np.sin(2*np.pi*(36*t+3*(1-np.exp(-t*22))))*np.exp(-t*3.2))*.8+filt(rg.standard_normal(len(t)),'low',1500)*np.exp(-t*24)*.5)*g
def batida(g=1): t=T(.25); return (np.sin(2*np.pi*120*t)*np.exp(-t*26)+.4*filt(rg.standard_normal(len(t)),'band',[900,4000])*np.exp(-t*80))*g
def sobe(d,g=1): t=T(d);u=t/d; return (filt(rg.standard_normal(len(t)),'high',1400)*u**2.6*.3+np.sin(2*np.pi*(150*t+200*t*t/d))*u**3*.10)*g
# --- por episódio: andamento, acordes, instrumento, intensidade por parágrafo
CFG={'saf':(100,[[50,57,62,65],[46,53,58,62],[53,60,65,69],[48,55,60,64]],'cordas',[1,.75,.9,.8,.6,.9,.7]),
'ford':(84,[[45,52,57,60],[41,48,53,57],[43,50,55,59],[40,47,52,56]],'piano',[.8,.6,.75,1,.6,.8,.5]),
'cafe':(92,[[48,55,60,63],[44,51,56,60],[51,58,63,67],[46,53,58,62]],'piano',[.9,.7,.7,1,.85,.7,.4]),
'torre':(108,[[52,59,64,67],[48,55,60,64],[45,52,57,60],[47,54,59,63]],'pizz',[.8,.6,.8,.9,.7,.5,.6]),
'patos':(96,[[50,57,62,66],[47,54,59,62],[43,50,55,59],[45,52,57,61]],'pizz',[.8,1,.6,.7,.7,.8,.5,.7]),
'aviao':(112,[[45,52,57,60],[45,52,56,59],[41,48,53,57],[40,47,52,56]],'cordas',[.9,.6,.8,1,.7,.9,.5])}
BPM,CH,INS,NIV=CFG.get(ep,CFG['saf']); b=60/BPM; bar=4*b; lim=PA+[DUR]
def niv(t): i=max(0,sum(p-.2<=t for p in PA)-1); return NIV[min(i,len(NIV)-1)]
t0=0;i=0
while t0<DUR+.1:
    ch=CH[i%4]; v=niv(t0+.4*bar); add(L,pad(ch,bar,420+900*v,.34),t0)
    add(L,baixo(ch[0]-12,bar*.92 if v<.65 else b*.6,.22),t0)
    if v>=.65: add(L,baixo(ch[0]-12,b*.5,.18),t0+1.5*b); add(L,baixo(ch[0]-12,b*.6,.2),t0+2.5*b)
    if INS=='piano':
        for s,k in enumerate((0,2,1,3,2,1)): add(L,piano(ch[k]+12,.15*(.6+.4*v)),t0+s*b*(4/6),1,.3*np.sin(s*2))
    elif INS=='cordas':
        for s in range(16 if v>=.7 else 8): 
            q=b/4 if v>=.7 else b/2; add(L,cordas(ch[(0,2,1,3)[s%4]]+(12 if s%8>5 else 0),.10*(1.25 if s%4==0 else .8)*v),t0+s*q,1,.45*np.sin(s*1.3))
    else:
        for s in range(8):
            if (s*3+i)%7!=2: add(L,cordas(ch[(s*2+i)%4]+12,.13*(1.2 if s%2==0 else .8),.18),t0+s*b/2+(.03 if s%2 else 0),1,.4*np.sin(s*1.9))
        add(L,piano(ch[3]+12,.07),t0)
    if v>=.7:
        for s in(0,2): add(L,bumbo(.42*v),t0+s*b)
        if v>=.85: add(L,taiko(.34),t0+3*b); add(L,taiko(.22),t0+3.5*b)
        for s in range(8): add(L,prato(.05+.04*(s%2)),t0+s*b/2,1,.3)
    elif ep in('torre',):
        for s in range(4): add(L,prato(.05),t0+s*b,1,.2)
    t0+=bar;i+=1
# --- transições, a partir da montagem de verdade
sys.path.insert(0,'.'); mod=importlib.import_module('cenas_'+ep); CS=mod.cenas()
for k,s in enumerate(CS):
    if k==0: continue
    if s.tr in('chicote','chicoteV'): add(FX,whoosh(.42,300,5200,.75),s.ini-.10,1,.35 if k%2 else -.35)
    elif s.tr=='zoom': add(FX,whoosh(.6,160,3200,.8),s.ini-.18)
    elif s.tr=='flash': add(FX,batida(.7),s.ini); add(FX,impacto(.32),s.ini)
    elif s.tr=='cortina': add(FX,whoosh(.4,500,7000,.6),s.ini-.05)
    elif s.tr=='fusao': add(FX,whoosh(.9,120,1500,.45),s.ini-.3)
    else: add(FX,batida(.35),s.ini)
A=lambda n,t,d=None,**k: add(AM,real(n,d,**k),t)
carimbo=lambda t:(add(FX,batida(1.1),t+.09),add(FX,impacto(.45),t+.09))
if ep=='saf':
    A('grito',0,2.2,ini=3,db=-25,a=.02,r=.5); add(FX,impacto(.8),W('cor')+.05); A('torcida',2.0,2.1,db=-21,a=.05,r=.6); A('estadio',5.9,3.1,db=-27,a=.3,r=.6); add(FX,impacto(.7),W('vermelho')); add(FX,sobe(.8),W('vermelho')-.85); A('vibra',15.7,2.2,db=-24,r=.7); A('torcida',W('torcida',1)-.15,1.6,ini=2,db=-23,r=.5); A('vibra',W('azul',2),2.6,ini=1,db=-24,a=.1,r=1.2)
    A('estadio',23.4,2.8,db=-28,a=.3,r=.6); add(FX,whoosh(.5,300,5000,.8),W('violeta')-.1); add(FX,batida(1),W('violeta')+.25); A('torcida',W('Parte')-.1,2.0,ini=4,db=-26,r=.6); add(FX,impacto(.5),W('sétima')); A('grito',W('Brasil')-.25,1.7,ini=8,db=-22,r=.5)
    for q in('investidor','noventa'): add(FX,batida(.7),W(q))
    for q in('nome','escudo','cores','mudança'): add(FX,batida(1),W(q)); A('crane',W(q)+.1,.35,ini=1,db=-30,a=.01,r=.2)
    carimbo(W('só')+.35); carimbo(W('nem')-.05); A('grito',W('Agora')-.1,DUR-W('Agora')+.1,ini=10,db=-27,a=.3,r=.6)
if ep=='ford':
    A('mata',0,5,db=-27,a=.2,r=.8); add(FX,impacto(.6),W('nunca')); add(FX,batida(.8),W('pisou')); A('mata',W('plantar'),4.5,ini=6,db=-29,a=.4,r=.8)
    for q in('hospital','serraria','caixadágua','casas'): add(FX,batida(1),W(q)-.02); A('crane',W(q)-.05,.5,ini=2,db=-31,a=.01,r=.3)
    A('apito',W('sirene')-.05,1.5,db=-22,a=.03,r=.5); A('tique',W('relógio'),1.6,db=-24,a=.02,r=.3); add(FX,impacto(.5),W('bebida')); A('mata',29.7,4.2,ini=14,db=-28,a=.5,r=.6)
    add(FX,sobe(1.2),W('quebraram')-1.25); [A(n,W('quebraram')+o,db=-19,a=.002,r=.25) for n,o in(('vidro',-.02),('vidro2',.22),('vidro',.55),('crane',.35))]; A('torcida',W('quebraram')-.1,2.0,db=-25,r=.6); A('mar',W('fugiram')-.2,2.0,db=-25,a=.2,r=.5)
    add(FX,impacto(.7),W('fungo')); [add(FX,batida(.22),W('praga')+k*.085,1,.5*np.sin(k*2)) for k in range(20)]; [add(FX,batida(.3),W('espalhadas')-.9+k*.12) for k in range(5)]; A('moedas',W('vinte',1)-.1,1.4,db=-25,r=.5); add(FX,impacto(.6),W('milhões')); A('mata',W('A' if 0 else 'cidade',1)-.3,DUR-W('cidade',1)+.3,ini=3,db=-26,a=.4,r=.7)
if ep=='cafe':
    A('trem',0,4.2,ini=2,db=-22,a=.05,r=.6); A('apito',W('trem')+.05,1.3,db=-26,a=.02,r=.6); A('fogo2',2.5,1.7,db=-24,r=.4); add(FX,impacto(.8),W('demais')); add(FX,sobe(1.0),W('quebrou')-1.0); add(FX,impacto(.9),W('quebrou')); A('gaivota',W('mundo')-.2,1.8,db=-30,r=.5); A('mar',W('mundo')-.2,2.0,db=-28,a=.2,r=.5)
    [add(FX,batida(.4),19.05+k*.045,1,.4*np.sin(k)) for k in range(27)]; add(FX,whoosh(.8,2500,200,.7),W('cai')-.2); A('fogo2',23.7,4.8,db=-21,a=.2,r=.5); A('mar2',W('Jogaram')-.1,2.0,db=-23,a=.1,r=.4); A('trem2',34.4,5.4,db=-22,a=.2,r=.6); A('apito',W('queimando'),1.4,ini=.2,db=-25,r=.6); A('fogo2',40.0,1.9,ini=5,db=-21,r=.4); add(FX,impacto(.8),W('setenta',1)+.2)
    [add(FX,batida(.25),W('cinquenta')-.2+k*.022,1,.5*np.sin(k*3)) for k in range(50)]; A('fogo2',W('Treze',1)-.1,2.5,ini=8,db=-21,r=.6); A('cafe',W('Agora')-.1,3.0,db=-25,a=.1,r=.8); add(FX,impacto(.5),W('Você'))
if ep=='torre':
    A('vento',0,2.4,db=-28,a=.2,r=.6); carimbo(W('vendeu')-.05); A('crane',W('Pra')-.05,1.5,db=-25,a=.02,r=.5); add(FX,impacto(.5),W('vinte',1)); A('vento',9.0,4.0,ini=4,db=-29,a=.3,r=.6); add(FX,impacto(.7),W('desmontar')); [A('maquina',13.3+o,1.0,ini=1+o,db=-27,a=.01,r=.1) for o in(0,1.0,2.0)]; carimbo(12.82+2.3)
    A('maquina',17.0,2.6,ini=2,db=-24,a=.05,r=.2); A('ding',W('timbrado')+.5,1.2,db=-26,a=.002); carimbo(W('governo')); [add(FX,batida(.7),W('chamou')-.25+.15+i*.28+.2) for i in range(5)]; carimbo(W('segredo')); [add(FX,batida(.2),26.5+k*.05) for k in range(16)]; A('crane',W('toneladas'),1.4,ini=3,db=-27,r=.5); add(FX,impacto(.5),W('desconfiado')); add(FX,sobe(1.3),W('mestre')-1.3); add(FX,impacto(.8),W('mestre')); A('moedas',W('propina'),1.3,db=-22,a=.01,r=.5); add(FX,batida(1),W('pedindo')); add(FX,impacto(.6),W('só')); A('moedas',W('pagou'),1.0,ini=3,db=-25,r=.4); carimbo(W('novo')); A('maquina',W('Mas'),4.5,ini=0,db=-28,a=.1,r=.5); A('vento',W('Ou'),DUR-W('Ou'),db=-26,a=.4,r=.6); add(FX,impacto(.9),W('você')-.02)
if ep=='patos':
    A('mar',0,6,db=-24,a=.05,r=.8); A('pato',W('patinhos'),.9,db=-22,a=.005,r=.2); A('gaivota',2.6,2.2,db=-29,r=.6); A('mar2',5.8,2.6,db=-26,a=.2,r=.4); A('trovao2',9.45,3.5,db=-19,a=.02,r=.8); A('ventania',9.4,3.6,db=-22,a=.1,r=.4); A('trovao',11.45,1.8,db=-18,a=.01,r=.8); A('crane',W('arranca'),1.6,ini=2,db=-23,r=.5); A('splash',12.7,1.6,db=-19,a=.005,r=.5); A('splash2',W('solta'),1.4,db=-20,a=.005,r=.5); A('mar',14.4,2.4,ini=3,db=-26,r=.4)
    for q in('patos','tartarugas','sapos','castores'): add(FX,batida(.8),W(q)); 
    A('pato',W('patos'),.5,ini=1.5,db=-26,a=.005,r=.15); A('mar',20.4,4.6,db=-27,a=.3,r=.5); add(FX,batida(.9),W('afundavam')); A('gaivota',30.2,2.0,ini=2,db=-28,a=.1,r=.6); A('mar',30.2,1.3,db=-26,a=.1,r=.4); [add(FX,batida(.16),36.0+k*.06,1,.5*np.sin(k)) for k in range(50)]; add(FX,impacto(.6),W('vinte',1)); [add(FX,batida(.2),42.7+k*.03,1,.6*np.sin(k*2.1)) for k in range(50)]; add(FX,impacto(.8),W('quase',1)+.05)
    [add(FX,batida(.5),47.1+a*.8) for a in(0,.4,.7,1,1.3,1.55,1.8,2,2.2)]; add(FX,impacto(.7),W('Washington')); A('mar',W('sol')-.3,DUR-W('sol')+.3,db=-25,a=.4,r=.8); A('gaivota',60.2,3,db=-28,a=.2,r=.8); A('pato',W('olha')-.05,.8,ini=3,db=-24,a=.005,r=.2)
if ep=='aviao':
    A('vento',0,3.7,db=-23,a=.05,r=.6); add(FX,impacto(.7),W('sem')); add(FX,impacto(.5),W('doze')); [A('maquina',17.9+o,.9,ini=o,db=-27,a=.01,r=.1) for o in(0,.9)]; add(FX,impacto(.6),W('defeito')); add(FX,whoosh(1.0,2400,150,.8),W('libras',1)-.1); A('cabine',23.8,2.6,db=-23,a=.1,r=.4); A('cabine',26.0,2.3,db=-24,a=.1,r=.1); A('cinto',26.3,1.0,ini=0,db=-27,a=.01,r=.3); [A('alarme',W('alarme')+k*.42,.26,db=-25,a=.005,r=.05,lp=3500) for k in range(3)]; A('motorpara',28.05,2.7,ini=.6,db=-19,a=.02,r=.8,pitch=.8); add(FX,impacto(.8),W('parou')); add(FX,impacto(.9),W('outro')); add(FX,batida(1.2),W('apagaram')); A('vento',W('apagaram'),4.3,db=-23,a=.3,r=.6)
    A('vento',35.5,4.2,ini=4,db=-27,a=.3,r=.5); add(FX,sobe(1.1),W('pista')-1.15); A('corrida2',44.4,3.8,ini=4,db=-20,a=.05,r=.4); A('corrida',48.05,1.2,db=-17,a=.01,r=.3); A('vento',49.4,3.4,db=-21,a=.3,r=.3); add(FX,impacto(1),W('tocou')); A('freada',W('raspou')-.1,1.5,db=-18,a=.02,r=.5,pitch=.75); A('crane',W('raspou')-.1,1.5,ini=2,db=-22,a=.02,r=.5); A('vibra',W('frente'),3.0,db=-23,a=.2,r=.9); add(FX,impacto(.6),W('Ninguém')); A('cabine',W('voou')-.3,DUR-W('voou')+.3,db=-26,a=.4,r=.8)
ir=rg.standard_normal((int(1.6*SR),2))*np.exp(-T(1.6)*4.4)[:,None]; ir=np.stack([filt(ir[:,k],'band',[250,5200]) for k in(0,1)],1); ir/=np.sqrt((ir**2).sum(0)); verb=lambda X,g:X+g*np.stack([fftconvolve(X[:,k],ir[:,k])[:len(X)] for k in(0,1)],1)
M=verb(L,.22)[:N]; X=verb(FX,.12)[:N]; Am=AM[:N]
vo,sr=sf.read(f'ep/{ep}/narr.wav'); assert sr==SR; vv=np.zeros(N); vv[:len(vo)]=vo[:N]
# clareza: tira 200-350 Hz embolado e abre presença de leve
e=np.sqrt(np.convolve(vv**2,np.ones(2400)/2400,'same')); e=np.clip(e/.05,0,1); a=np.exp(-1/(.12*SR)); e=lfilter([1-a],[1,-a],e[::-1])[::-1]; e=lfilter([1-a],[1,-a],e)
M*=.050/rms(M); X*=.045/rms(X)
mix=vv[:,None]*np.array([[1,1]])+M*(1-.55*e)[:,None]+X*(1-.30*e)[:,None]+Am*(1-.35*e)[:,None]*1.1
fi=int(.03*SR); mix[:fi]*=np.linspace(0,1,fi)[:,None]; q=int(.25*SR); mix[-q:]*=np.linspace(1,0,q)[:,None]
o=f'ep/{ep}/mix.wav'; sf.write(o,np.tanh(mix*.9)/.9,SR)
r=subprocess.run(['ffmpeg','-hide_banner','-i',o,'-af','loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr; j=json.loads(r[r.rindex('{'):r.rindex('}')+1])
subprocess.run(['ffmpeg','-y','-v','error','-i',o,'-af',f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true",'-ar','48000',f'ep/{ep}/final.wav'],check=True)
print(ep,'voz',round(20*np.log10(rms(vv)),1),'música sob a voz',round(20*np.log10(rms((M*(1-.55*e)[:,None])[e>.7])),1),'fx',round(20*np.log10(rms(X)),1),'ambiente',round(20*np.log10(rms(Am)),1),'dB')
