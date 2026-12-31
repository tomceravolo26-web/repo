"""Trilha original + desenho de som, sincronizados com as palavras. Tudo sintetizado aqui (sem amostras de terceiros)."""
import json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;J=json.load(open('web/words.json'));DUR=J['dur'];N=int(DUR*SR)
import re,unicodedata
nz=lambda s:re.sub('[^a-z0-9]','',''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c)!='Mn'))
def W(q,n=0): return [w for w in J['words'] if nz(w['w'])==nz(q)][n]['s']
P=J['paras'];rg=np.random.default_rng(4)
L=np.zeros((N+SR*4,2));FX=np.zeros_like(L)
f=lambda m:440*2**((m-69)/12);T=lambda d:np.arange(int(d*SR))/SR
def filt(x,k,fc,o=2): return sosfilt(butter(o,fc,k,fs=SR,output='sos'),x)
def add(B,x,t,g=1,pan=0):
    i=int(t*SR)
    if i<0: x=x[-i:];i=0
    x=x[:len(B)-i];B[i:i+len(x),0]+=x*g*np.sqrt((1-pan)/2)*1.414;B[i:i+len(x),1]+=x*g*np.sqrt((1+pan)/2)*1.414
def env(n,a,r): e=np.ones(n);A,Rr=max(1,int(a*SR)),max(1,int(r*SR));e[:A]=np.linspace(0,1,A)**1.5;e[-Rr:]*=np.linspace(1,0,Rr)**1.5;return e
saw=lambda fr,t,ph=0:2*((fr*t+ph)%1)-1
# --- música: 96 bpm, ré menor, 4 blocos: gancho/tensão, vazio, mecanismo, resolução
BPM=96;b=60/BPM;bar=4*b
CH=[[50,57,62,65,69],[46,53,58,62,65],[53,60,65,69,72],[48,55,60,64,67]]
def pad(ch,d,fc,g):
    t=T(d+1.2);x=sum(saw(f(m)*(1+dt),t,rg.random()) for m in ch for dt in(-.004,.003,.006));x=filt(x/len(ch)/3,'low',fc);return x*env(len(t),.5,1.2)*g
def pluck(m,g,d=.42): t=T(d);x=(saw(f(m),t)+.6*saw(f(m)*1.005,t))*np.exp(-t*11);return filt(x,'low',2100)*g*env(len(t),.003,.05)
def bass(m,d,g): t=T(d);return np.tanh(1.7*(np.sin(2*np.pi*f(m)*t)+.25*np.sin(4*np.pi*f(m)*t)))*env(len(t),.008,.07)*g
def kick(): t=T(.32);return np.sin(2*np.pi*(46*t+26*(1-np.exp(-t*34))/34*3.2))*np.exp(-t*11)
def hat(g=.12): t=T(.06);return filt(rg.standard_normal(len(t)),'high',7500)*np.exp(-t*85)*g
def clap(): t=T(.2);x=filt(rg.standard_normal(len(t)),'band',[900,4200]);return x*np.exp(-t*24)*.42
A,Bz,Cc,Z=0,P[3]-.1,P[4]-.1,P[6]-.1   # vazio em "agora pensa no seu time"
t0=0;i=0
while t0<DUR:
    ch=CH[i%4];quiet=Bz<=t0+.6*bar<Cc;late=t0>=Cc;card=P[5]-.3<=t0+.5*bar<P[5]+3.2
    add(L,pad(ch,bar,520 if quiet else(1100 if not late else 1500),.5 if quiet else .4),t0)
    if quiet: add(L,bass(ch[0]-12,bar*.9,.16),t0)
    else:
        for s in(0,1.5,2.5,3): add(L,bass(ch[0]-12 if s!=3 else ch[1]-24+12,b*.55,.27),t0+s*b)
        for s in range(16):
            if (s*5+i)%8<5: add(L,pluck(ch[(s*3+i)%5]+12,.13 if not late else .15),t0+s*b/4,1,.55*np.sin(s*1.7))
        if not card:
            for s in range(4):
                add(L,kick(),t0+s*b,.5 if s%2==0 or late else .28)
                add(L,hat(.10),t0+(s+.5)*b,1,.3)
                if late or t0>P[2]-1: add(L,hat(.05),t0+(s+.25)*b,1,-.3)
            for s in(1,3): add(L,clap(),t0+s*b,.5)
    t0+=bar;i+=1
# reverb curto
ir=rg.standard_normal((int(1.3*SR),2))*np.exp(-T(1.3)*5.2)[:,None];ir=np.stack([filt(ir[:,k],'band',[300,5000]) for k in(0,1)],1);ir/=np.sqrt((ir**2).sum(0))
verb=lambda X,g:X+g*np.stack([fftconvolve(X[:,k],ir[:,k])[:len(X)] for k in(0,1)],1)
# --- efeitos
def whoosh(d=.55,lo=250,hi=5200,pk=.6):
    n=int(d*SR);x=rg.standard_normal(n);u=np.linspace(0,1,n);y=np.zeros(n);K=14
    for k in range(K):
        c=lo*(hi/lo)**(k/(K-1));bb=filt(x,'band',[c*.75,min(c*1.35,20000)],1);y+=bb*np.exp(-((np.log(c/lo)/np.log(hi/lo)-np.sin(np.pi*np.clip(u/pk/2,0,1))**1.4)/.17)**2)
    return y*np.sin(np.pi*u**.8)**1.6*.6
def impact(): t=T(1.5);return np.tanh(2*np.sin(2*np.pi*(38*t+3.2*(1-np.exp(-t*22))))*np.exp(-t*3.4))*.8+filt(rg.standard_normal(len(t)),'low',1800)*np.exp(-t*26)*.7
def thunk(): t=T(.3);return (np.sin(2*np.pi*150*t)*np.exp(-t*30)+.5*np.sin(2*np.pi*1370*t)*np.exp(-t*55)+.35*np.sin(2*np.pi*2310*t)*np.exp(-t*70)+.5*filt(rg.standard_normal(len(t)),'band',[1500,6000])*np.exp(-t*90))*.75
def tick(m=1,g=.35): t=T(.07);return (np.sin(2*np.pi*880*m*t)+.4*np.sin(2*np.pi*2140*m*t))*np.exp(-t*70)*g
def bell(m=74,g=.28): t=T(2.4);return sum(a*np.sin(2*np.pi*f(m)*r*t)*np.exp(-t*d) for r,a,d in[(1,1,2),(2.01,.5,3),(2.99,.3,4.2),(5.4,.12,7)])*g
def riser(d): t=T(d);u=t/d;return (filt(rg.standard_normal(len(t)),'high',1500)*u**2.6*.3+np.sin(2*np.pi*(180*t+260*t*t/d))*u**3*.14)
def crowd(d,g,roar=None):
    t=T(d);x=sum(filt(rg.standard_normal(len(t)),'band',b_,1)*a for b_,a in(([260,620],1),([700,1300],.7),([1800,3000],.25)));am=1+.25*np.sin(2*np.pi*.7*t)+.18*np.sin(2*np.pi*1.9*t+1);return x*am*env(len(t),.25,.45)*g
v=W('vermelho')
add(FX,crowd(P[0]+6.2 if 0 else 5.4,.10),0);add(FX,crowd(1.6,.30),v-.05)
add(FX,whoosh(.9,200,3500),-.12,.7);add(FX,thunk(),W('comprou')-.02,1.0);add(FX,impact(),W('comprou')-.01,.35)
add(FX,riser(1.0),v-1.02,.8);add(FX,impact(),v,.95);add(FX,whoosh(.7),v-.18,.8)
add(FX,whoosh(.5),W('Cardiff')-.68,.7);add(FX,whoosh(1.0,180,3000),W('trocados')-.05,.6);add(FX,impact(),W('doze')+.03,.7)
add(FX,crowd(3.9,.34),W('torcida')-.3)
for k in range(9): add(FX,filt(kick(),'low',300),W('torcida')+.1+k*.312,.34)
add(FX,whoosh(.6),W('até')-.25,.7);add(FX,bell(77),W('voltar')-.02,.9);add(FX,crowd(1.3,.26),W('voltar')-.1)
add(FX,whoosh(.5),P[2]-.3,.6)
for q,m in(('nome',1),('escudo',1.12),('cores',1.26)): add(FX,whoosh(.32,500,6000),W(q)-.17,.55);add(FX,thunk(),W(q)+.12,.6);add(FX,tick(m),W(q)+.12)
add(FX,whoosh(.5),W('Inglaterra')-.8,.6);add(FX,whoosh(1.3,150,2600),W('mudou')-.15,.75);add(FX,thunk(),W('cidade')+.35,.8);add(FX,impact(),W('cidade')+.35,.3)
add(FX,impact(),P[3]-.05,.4)
for k in range(6): add(FX,tick(1+.12*k,.5),W('fazer')+k*.12)
add(FX,riser(.9),P[4]-.95,.5);add(FX,whoosh(.55),P[4]-.3,.6)
for k in range(34): add(FX,tick(.6+.5*rg.random(),.3),W('empresa')-.6+k*.03+.2*rg.random(),.55,rg.uniform(-.7,.7))
for k in range(18): add(FX,tick(1.3+k*.05,.3),W('noventa')-.25+k*.035,.6,-.6+k*.066)
add(FX,impact(),W('noventa')+.35,.55)
for q in('contrata','vende','troca'): add(FX,thunk(),W(q),.55);add(FX,tick(.8),W(q),.8)
add(FX,whoosh(.9,200,4500),P[5]-.15,.7);add(FX,whoosh(.7,600,8000),P[5]+.6,.5);add(FX,bell(74),P[5]+1.15,1);add(FX,bell(81),P[5]+1.27,.55)
add(FX,impact(),W('mesmo')+.1,.45);add(FX,whoosh(.8,120,1800),W('mesmo')-.3,.7)
add(FX,whoosh(.5),W('não')-1.0,.6)
for k,q in enumerate([W('nome',1),W('escudo',1),W('cores',1),W('cidade',1)]): add(FX,whoosh(.25,500,5000),q-.22,.4);add(FX,thunk(),q,1.15,-.3 if k%2==0 else .3);add(FX,bell(74+[0,3,7,12][k],.12),q)
add(FX,crowd(DUR-P[6]+.3,.13),P[6]-.2);add(FX,whoosh(.5),P[6]-.3,.6);add(FX,thunk(),W('comprar',1),.8)
q=W('deixar');add(FX,thunk(),q,1.3);add(FX,impact(),q,.6);add(FX,bell(74),q+.02,.7);add(FX,whoosh(.6),DUR-.5,.7)
M=verb(L,.16)[:N];X=verb(FX,.12)[:N]
# --- voz + ducking
vo,sr=sf.read('audio/narr.wav');assert sr==SR;vv=np.zeros(N);vv[:len(vo)]=vo[:N]
e=np.sqrt(np.convolve(vv**2,np.ones(2400)/2400,'same'));e=np.clip(e/.05,0,1);a=np.exp(-1/(.12*SR))
from scipy.signal import lfilter
e=lfilter([1-a],[1,-a],e[::-1])[::-1];e=lfilter([1-a],[1,-a],e)
rms=lambda x:np.sqrt((x**2).mean());M*=.060/rms(M);X*=.055/rms(X)
duck=(1-.52*e)[:,None];hold=np.ones(N)
s0,s1=int((W('isso')+.35)*SR),int((P[4]-.05)*SR);hold[s0:s1]=.25   # respiro antes da virada
mix=vv[:,None]*np.array([[1,1]])+M*duck*hold[:,None]+X*(1-.30*e)[:,None]
fi=int(.04*SR);mix[:fi]*=np.linspace(0,1,fi)[:,None];mix[-int(.12*SR):]*=np.linspace(1,0,int(.12*SR))[:,None]
sf.write('audio/mix.wav',np.tanh(mix*.9)/.9,SR);sf.write('audio/so_musica_fx.wav',M*duck+X,SR)
print('voz',rms(vv),'mus',rms(M*duck),'fx',rms(X),'pico',abs(mix).max())
