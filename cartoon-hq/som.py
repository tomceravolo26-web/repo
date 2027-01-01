"""Som do estilo cartoon: trilha original sintetizada + efeitos presos aos MESMOS instantes usados na animação.
Cada episódio declara em SONS=[(instante, nome, ganho, lado)] e MUSICA=(bpm, acordes, intensidade por bloco). Uso: python som.py <ep>
Gravações reais: CC0, lista com autor e link em ../documentario/sfx/usados.json"""
import sys,json,importlib,numpy as np,soundfile as sf,re,unicodedata,subprocess
from scipy.signal import butter,sosfilt,fftconvolve,lfilter,resample_poly
import os;AQ=os.path.dirname(os.path.abspath(__file__));os.chdir(AQ);sys.path.insert(0,AQ);SFXD=AQ+'/../documentario/sfx'
SR=48000; ep=sys.argv[1]; J=json.load(open(f'ep/{ep}/words.json')); DUR=importlib.import_module('ep_'+ep).DUR; N=int(DUR*SR); PA=J['paras']; rg=np.random.default_rng(len(ep)*7)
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
    if n not in _c: x,s=sf.read(f'{SFXD}/{n}.flac',always_2d=True); x=x.astype(np.float64); x=np.repeat(x,2,1) if x.shape[1]==1 else x[:,:2]; g=np.gcd(s,SR); _c[n]=resample_poly(x,SR//g,s//g,axis=0)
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

EP=importlib.import_module('ep_'+ep);DUR=EP.DUR;BPM,CH,NIV=EP.MUSICA
b=60/BPM;bar=4*b
def niv(t): i=max(0,sum(p-.2<=t for p in PA)-1);return NIV[min(i,len(NIV)-1)]
def pizz(m,g,d=.30): t=T(d);x=sum(a*np.sin(2*np.pi*f(m)*k*t)*np.exp(-t*(9+4*k)) for k,a in((1,1),(2,.55),(3,.3),(4,.12)));return (x+.10*filt(rg.standard_normal(len(t)),'band',[700,3000])*np.exp(-t*90))*g*env(len(t),.003,.06)
def caixa_(g): t=T(.16);return (filt(rg.standard_normal(len(t)),'band',[1200,7000])*np.exp(-t*30)+.4*np.sin(2*np.pi*190*t)*np.exp(-t*40))*g
def metal(ch,g,d=.5): t=T(d);x=sum(np.tanh(1.6*saw(f(m)*(1+.003*np.sin(2*np.pi*5*t)),t)) for m in ch)/len(ch);x=filt(x,'low',2600);return x*env(len(t),.02,.18)*np.exp(-t*2.2)*g
def sanfona(m,g,d): t=T(d);x=sum(a*saw(f(m)*r,t,rg.random()) for r,a in((1,1),(1.006,.9),(2.002,.35)));return filt(x,'band',[220,3000])*env(len(t),.05,.10)*g*(1+.10*np.sin(2*np.pi*5.4*t))
def violino(m,g,d): t=T(d);v=.006*np.sin(2*np.pi*5.6*t)*np.clip(t/.25,0,1);x=saw(f(m),t+np.cumsum(v)/SR)+.5*saw(f(m)*1.003,t);return filt(x,'band',[300,4200])*env(len(t),.08,.16)*g
def caixas(g,t0,pad_):                              # caixa militar
    for s,v in pad_: add(L,caixa_(g*v),t0+s)
TRILHA=getattr(EP,'TRILHA','golpe')
def t_golpe():
    t0=0;i=0
    while t0<DUR+.1:                                   # marcha de "golpe": contrabaixo andando, pizzicato no contratempo, metais nas viradas
        ch=CH[i%len(CH)];v=niv(t0+.4*bar);anda=[ch[0]-12,ch[1]-12,ch[0]-12+(7 if i%2 else 5),ch[1]-12-(2 if i%2 else -1)]
        for s,m in enumerate(anda):
            if v>.35 or s%2==0: add(L,baixo(m,b*.72,.30*(.7+.3*v)),t0+s*b)
        if v>.3:
            for s in range(8):
                if s%2 or(v>.8 and(s*5+i)%3==0): add(L,pizz(ch[(s*3+i)%len(ch)]+12,.20*(.6+.5*v)),t0+s*b/2+(.025 if s%2 else 0),1,.4*np.sin(s*2+i))
        if v>.55:
            for s in range(4): add(L,caixa_(.10*v if s%2 else .03),t0+s*b)
            for s in range(8): add(L,prato(.035+.03*(s%2)),t0+s*b/2+(.03 if s%2 else 0),1,.3)
            add(L,bumbo(.34*v),t0);add(L,bumbo(.28*v),t0+2*b)
        if v>=.85 and i%2==1: add(L,metal([m+12 for m in ch[1:]],.16),t0+3*b);add(L,metal([m+12 for m in ch[1:]],.16),t0+3.5*b)
        if v<=.35: add(L,pad(ch,bar,700,.30),t0)
        t0+=bar;i+=1
def t_marcha():
    """Marcha militar cômica: tuba no tempo, caixa rufando, assobio de metais curto."""
    t0=0;i=0
    while t0<DUR+.1:
        ch=CH[i%len(CH)];v=niv(t0+.4*bar)
        for s,m in enumerate([ch[0]-12,ch[2]-24,ch[0]-12,ch[2]-24]):
            if v>.3 or s%2==0: add(L,baixo(m,b*.46,.34*(.7+.3*v)),t0+s*b)
            if v>.4: add(L,metal([m_+(0 if s%2 else 0) for m_ in ch[1:]],.13*v,.16),t0+(s+.5)*b)
        if v>.45: caixas(.13*v,t0,[(0,1),(.5*b,.5),(.75*b,.5),(b,.9),(1.5*b,.5),(2*b,1),(2.25*b,.45),(2.5*b,.6),(2.75*b,.5),(3*b,1)]+[(3.5*b+k*b/8,.35+.12*k) for k in range(4)])
        if v>.55:
            mel=[(0,ch[2]+12,.9),(1,ch[3]+12,.45),(1.5,ch[2]+12,.45),(2,ch[1]+12,.9),(3,ch[2]+12,.9)] if i%2==0 else [(0,ch[3]+12,1.4),(1.5,ch[2]+12,.45),(2,ch[3]+12,1.6)]
            for s,m,d in mel: add(L,pizz(m,.24*v,.34),t0+s*b,1,.25);add(L,sanfona(m,.035*v,d*b*.9),t0+s*b,1,-.2)
        if v>.5: add(L,bumbo(.34*v),t0);add(L,bumbo(.28*v),t0+2*b)
        if v<=.35: add(L,pad(ch,bar,600,.26),t0)
        t0+=bar;i+=1
def t_mar():
    """Balanço de canção de marinheiro em 6/8: sanfona, baixo e palma."""
    t0=0;i=0;c_=b*3                                   # compasso de 6 colcheias
    while t0<DUR+.1:
        ch=CH[i%len(CH)];v=niv(t0+.4*c_)
        add(L,baixo(ch[0]-12,b*1.2,.33*(.7+.3*v)),t0);add(L,baixo(ch[2]-24,b*1.0,.26*(.7+.3*v)),t0+1.5*b)
        if v>.3:
            for s in(1,2,4,5): add(L,pizz(ch[1+s%3]+(12 if s%2 else 0),.17*(.6+.5*v)),t0+s*b/2,1,.3*(-1)**s)
        if v>.45:
            arp=[2,3,2,1,2,1] if i%2==0 else [3,2,1,2,3,3]
            for s,k in enumerate(arp): add(L,sanfona(ch[k]+12,.07*v,b*.46),t0+s*b/2,1,-.15)
        if v>.6: add(L,bumbo(.34*v),t0);add(L,caixa_(.11*v),t0+1.5*b);[add(L,prato(.04),t0+s*b/2,1,.3) for s in(2,5)]
        if v<=.45: add(L,pad(ch,c_,560,.28),t0)
        t0+=c_;i+=1
def t_cigana():
    """Dança húngara estilizada (original): começa lenta e acelera por bloco, violino e baixo em contratempo."""
    t0=0;i=0
    while t0<DUR+.1:
        ch=CH[i%len(CH)];v=niv(t0+.3*bar);B2=b/(1+.10*(v>.8))
        for s in range(4):
            if v>.3 or s%2==0: add(L,baixo(ch[0]-12 if s%2==0 else ch[2]-24,B2*.5,.32*(.7+.3*v)),t0+s*B2)
            if v>.3:
                for m in ch[1:]: add(L,cordas(m+12,.055*(.6+.6*v),.18),t0+(s+.5)*B2,1,.25)
        if v>.5:
            mel=[(0,3,.5),(.5,2,.5),(1,3,1),(2,2,.5),(2.5,1,.5),(3,2,1)] if i%2==0 else [(0,1,1),(1,2,.5),(1.5,3,.5),(2,3,1.9)]
            for s,k,d in mel: add(L,violino(ch[k]+12,.085*v,d*B2*.95),t0+s*B2,1,-.15)
        if v>.75: [add(L,prato(.05),t0+(s+.5)*B2,1,.3) for s in range(4)];add(L,bumbo(.34*v),t0);add(L,bumbo(.3*v),t0+2*B2)
        if v<=.45: add(L,pad(ch,4*B2,620,.27),t0)
        t0+=4*B2;i+=1
{'golpe':t_golpe,'marcha':t_marcha,'mar':t_mar,'cigana':t_cigana}[TRILHA]()
# ---- efeitos
def rasgo(d=.38): n=int(d*SR);x=filt(rg.standard_normal(n),'band',[900,9000]);g=np.repeat(rg.random(n//180+1),180)[:n];return x*(.25+g)*env(n,.01,.1)*.55
def papel(d=.22): n=int(d*SR);x=filt(rg.standard_normal(n),'band',[1800,9500]);g=np.repeat(rg.random(n//700+1)**3,700)[:n];return x*g*env(n,.02,.08)*.5
def pop(fr=420): t=T(.13);return np.sin(2*np.pi*(fr*t+900*t*t))*np.exp(-t*26)*.5
def boing(): t=T(.5);return np.sin(2*np.pi*(150*t+18*np.sin(2*np.pi*9*t)*np.exp(-t*5)/9*3))*np.exp(-t*7)*.5
def tique(): t=T(.03);return filt(rg.standard_normal(len(t)),'band',[2200,7000])*np.exp(-t*220)*.8
def ferro(): t=T(.9);return sum(a*np.sin(2*np.pi*q*t)*np.exp(-t*k) for q,a,k in((310,.5,7),(743,.4,9),(1290,.3,12),(2210,.2,16),(3380,.12,22)))*.5+batida(.5)[0]*0
def chama(d=1.): return whoosh(d,90,1800,.9)
def corr(): 
    x=np.zeros(int(.55*SR))
    for k in range(9): j=int((k*.052+.01*rg.random())*SR);z=filt(rg.standard_normal(1400),'band',[2400,9000])*np.exp(-np.arange(1400)/260);x[j:j+1400]+=z*(.5+.5*rg.random())
    return x*.5
def tiro(n=5):
    x=np.zeros(int((n*.085+.5)*SR))
    for k in range(n): z=filt(rg.standard_normal(int(.16*SR)),'band',[300,6500])*np.exp(-T(.16)*34)+.9*np.sin(2*np.pi*95*T(.16))*np.exp(-T(.16)*30);j=int(k*.085*SR);x[j:j+len(z)]+=z*(.8+.2*rg.random())
    return np.tanh(x*1.2)*.55
def canhao(): t=T(1.5);return np.tanh(2.2*(np.sin(2*np.pi*(40*t+2.5*(1-np.exp(-t*18))))*np.exp(-t*3)+.8*filt(rg.standard_normal(len(t)),'low',1800)*np.exp(-t*7)))*.6
def grave_ave():                                    # o "tambor" que o emu faz com a garganta
    x=np.zeros(int(.7*SR))
    for k in range(3): z=np.sin(2*np.pi*(118-9*k)*T(.16))*np.exp(-T(.16)*16)*np.clip(T(.16)/.01,0,1);j=int(k*.17*SR);x[j:j+len(z)]+=z
    return x*.8
def varre(): t=T(.42);return filt(rg.standard_normal(len(t)),'band',[1500,8000])*np.sin(np.pi*t/.42)**1.5*.4
def tictac(): x=np.zeros(int(.5*SR));[x.__setitem__(slice(int(o*SR),int(o*SR)+1440),x[int(o*SR):int(o*SR)+1440]+filt(rg.standard_normal(1440),'band',[fa,fa*2.2])*np.exp(-np.arange(1440)/170)) for o,fa in((0,2600),(.25,1900))];return x*.9
def coco():                                         # galinha de desenho
    x=np.zeros(int(.6*SR))
    for k,(o,d,a) in enumerate(((0,.07,500),(.13,.07,520),(.27,.24,640))): t=T(d);z=np.tanh(1.5*saw(a*(1+.28*np.sin(np.pi*t/d))*(1+.02*np.sin(2*np.pi*38*t)),t*1))*np.sin(np.pi*t/d)**.7;j=int(o*SR);x[j:j+len(z)]+=filt(z,'band',[500,4200])
    return x*.45
def fole(): return whoosh(1.5,160,1600,1.1)
SIN={'tiro':tiro,'canhao':canhao,'ave':grave_ave,'varre':varre,'tictac':tictac,'coco':coco,'agua':lambda:whoosh(.95,110,2200,1.3),'vento':fole,'whoosh':lambda:whoosh(.45,300,5200,.8),'whoosh_g':lambda:whoosh(.7,140,2600,1.),'impacto':lambda:impacto(.9),'baque':lambda:batida(1.1),'carimbo':lambda:np.pad(batida(1.3),(0,int(1.35*SR)))+impacto(.5)[:len(batida(1))+int(1.35*SR)],'rasgo':rasgo,'papel':papel,'pop':pop,'boing':boing,'tique':tique,'ferro':ferro,'corrente':corr,'fumaca':lambda:chama(.9),'sobe':lambda:sobe(1.2),'estouro':lambda:np.tanh(1.5*(impacto(1.)+np.pad(filt(rg.standard_normal(int(.5*SR)),'band',[500,8000])*np.exp(-T(.5)*9)*.5,(0,int(1.1*SR)))))}
REAL={'moedas':('moedas',1.2,-22),'maquina':('maquina',3.9,-23),'mar':('mar',3.6,-25),'apito':('apito',1.5,-24),'ding':('ding',1.,-24),'torcida':('torcida',1.6,-26),'crane':('crane',.6,-25),'gaivota':('gaivota',1.6,-27),'splash':('splash',1.4,-21),'bolhas':('borbulha',2.4,-24),'ventania':('ventania',3.,-25),'correria':('corrida',1.6,-24),'grito':('grito',1.4,-26),'motor':('trem',2.2,-25),'trovao':('trovao',2.,-24)}
def EVENTO(t,n,g=1,p=0,d=None):
    if n in SIN: add(FX,SIN[n](),t,g,p)
    else: a,du,db=REAL[n];add(AM,real(a,d or du,db=db,a=.02,r=.35),t,g)
for e in EP.SONS: EVENTO(*e)
N0=len(EP.SONS)
ir=rg.standard_normal((int(1.6*SR),2))*np.exp(-T(1.6)*4.4)[:,None]; ir=np.stack([filt(ir[:,k],'band',[250,5200]) for k in(0,1)],1); ir/=np.sqrt((ir**2).sum(0)); verb=lambda X,g:X+g*np.stack([fftconvolve(X[:,k],ir[:,k])[:len(X)] for k in(0,1)],1)
M=verb(L,.22)[:N]; X=verb(FX,.12)[:N]; Am=AM[:N]
vo,sr=sf.read(f'ep/{ep}/narr.wav'); assert sr==SR; vv=np.zeros(N); vv[:len(vo)]=vo[:N]
# clareza: tira 200-350 Hz embolado e abre presença de leve
e=np.sqrt(np.convolve(vv**2,np.ones(2400)/2400,'same')); e=np.clip(e/.05,0,1); a=np.exp(-1/(.12*SR)); e=lfilter([1-a],[1,-a],e[::-1])[::-1]; e=lfilter([1-a],[1,-a],e)
M*=.060/rms(M); X*=.050/rms(X)
mix=vv[:,None]*np.array([[1,1]])+M*(1-.55*e)[:,None]+X*(1-.30*e)[:,None]+Am*(1-.35*e)[:,None]*1.1
fi=int(.03*SR); mix[:fi]*=np.linspace(0,1,fi)[:,None]; q=int(.25*SR); mix[-q:]*=np.linspace(1,0,q)[:,None]
o=f'ep/{ep}/mix.wav'; sf.write(o,np.tanh(mix*.9)/.9,SR)
r=subprocess.run(['ffmpeg','-hide_banner','-i',o,'-af','loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr; j=json.loads(r[r.rindex('{'):r.rindex('}')+1])
subprocess.run(['ffmpeg','-y','-v','error','-i',o,'-af',f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true",'-ar','48000',f'ep/{ep}/final.wav'],check=True)
print(ep,'voz',round(20*np.log10(rms(vv)),1),'música sob a voz',round(20*np.log10(rms((M*(1-.55*e)[:,None])[e>.7])),1),'fx',round(20*np.log10(rms(X)),1),'ambiente',round(20*np.log10(rms(Am)),1),'dB')
