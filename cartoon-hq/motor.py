"""Núcleo do estilo cartoon: tempo, curvas de movimento, câmera 2.5D, recortes e texto com contorno. Tudo em Skia, 1080x1920."""
import skia,numpy as np,math,os,json,functools,unicodedata,re
W,H=1080,1920; AQ=os.path.dirname(os.path.abspath(__file__)); ARTE=os.environ.get('ARTE',f'{AQ}/recortes')
# ---------- paleta oficial
TINTA='#17101a';BEREN='#2a1230';ROXO='#4a1f45';LILAS='#a79bab';MADEIRA='#6d2f26';AMBAR='#e9bd5b';CREME='#f4ecd6';PAPEL='#efe9dc';VERDE='#2f8f63';NOTA='#b9d69a';AZUL='#3c6ea8';VERM='#c9284a';OURO='#d6a84b'
def cor(h,a=1.): h=h.lstrip('#');return skia.Color(int(h[:2],16),int(h[2:4],16),int(h[4:6],16),int(255*max(0,min(1,a))))
def P(h=None,a=1.,traco=0,**k):
    p=skia.Paint(AntiAlias=True)
    if h: p.setColor(cor(h,a))
    if traco: p.setStyle(skia.Paint.kStroke_Style);p.setStrokeWidth(traco);p.setStrokeJoin(skia.Paint.kRound_Join);p.setStrokeCap(skia.Paint.kRound_Cap)
    return p
# ---------- curvas (antecipação, mola, quique, acomodação)
cl=lambda x,a=0.,b=1.:a if x<a else b if x>b else x
mix=lambda a,b,u:a+(b-a)*u
def pr(t,t0,d): return cl((t-t0)/d) if d>0 else float(t>=t0)
suave=lambda u:u*u*(3-2*u)
sai=lambda u:1-(1-u)**3
entra=lambda u:u**3
def volta(u,s=1.9): u-=1;return u*u*((s+1)*u+s)+1           # passa do ponto e volta
def antecipa(u,s=1.7): return u*u*((s+1)*u-s)                # recua antes de sair
def mola(t,f=2.6,a=5.5): return 0. if t<=0 else 1-math.exp(-a*t)*math.cos(2*math.pi*f*t)   # 0 -> 1 balançando
def balanco(t,f=1.6,a=2.2): return 0. if t<=0 else math.exp(-a*t)*math.sin(2*math.pi*f*t)  # volta a zero (pêndulo)
def quique(u):
    if u<1/2.75: return 7.5625*u*u
    if u<2/2.75: u-=1.5/2.75;return 7.5625*u*u+.75
    if u<2.5/2.75: u-=2.25/2.75;return 7.5625*u*u+.9375
    u-=2.625/2.75;return 7.5625*u*u+.984375
def ruido(t,s=0): return (math.sin(t*1.7+s*3.1)+math.sin(t*2.9+s*1.7)*.6+math.sin(t*.73+s*5.3)*.8)/2.4
def sorte(*k): return np.random.default_rng(abs(hash(k))%(2**32) if not any(isinstance(x,str) for x in k) else sum(ord(c)*(i+1) for i,c in enumerate(repr(k))))
def chaves(t,ks,f=suave):
    """Interpola [(tempo,valor ou tupla),...]. É a linha do tempo das poses e da câmera."""
    if t<=ks[0][0]: return ks[0][1]
    for (a,x),(b,y) in zip(ks,ks[1:]):
        if t<b:
            u=f(pr(t,a,b-a));return tuple(mix(p,q,u) for p,q in zip(x,y)) if isinstance(x,tuple) else mix(x,y,u)
    return ks[-1][1]
# ---------- imagens
LIN=skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)
@functools.lru_cache(None)
def img(n):
    a=n if os.path.exists(n) else next((f'{ARTE}/{n}{e}' for e in('.webp','.png') if os.path.exists(f'{ARTE}/{n}{e}')),None)
    if a is None and os.environ.get('RASCUNHO'): s=skia.Surface(300,300);s.getCanvas().clear(0x88884488);return s.makeImageSnapshot().withDefaultMipmaps()
    assert a,f'falta a arte {n}'
    return skia.Image.open(a).convert(colorType=skia.kN32_ColorType,alphaType=skia.kPremul_AlphaType).withDefaultMipmaps()
def figura(c,n,x,y,w,rot=0,a=1.,ax=.5,ay=.5,sx=1,sy=1,esp=False,tinta=None):
    """Recorte na tela. (x,y) é o ponto de apoio (ax,ay) da figura."""
    i=img(n) if isinstance(n,str) else n;h=w*i.height()/i.width();c.save();c.translate(x,y);c.rotate(rot);c.scale(-sx if esp else sx,sy);p=skia.Paint(AntiAlias=True,Alphaf=cl(a))
    if tinta: p.setColorFilter(skia.ColorFilters.Blend(cor(*tinta),skia.BlendMode.kSrcATop))
    c.drawImageRect(i,skia.Rect.MakeXYWH(-w*ax,-h*ay,w,h),LIN,p);c.restore();return h
def pintado(w,h,f):
    """Desenha uma vez e guarda como imagem (notas, placas, papéis)."""
    s=skia.Surface(int(w),int(h));f(s.getCanvas());return s.makeImageSnapshot().withDefaultMipmaps()
# ---------- câmera com profundidade
class Cam:
    def __init__(s,x=0,y=0,z=1,rot=0): s.x,s.y,s.z,s.rot=x,y,z,rot
    def camada(s,c,prof=1.):
        """prof 0 = preso na tela; 0.4 = fundo; 1 = personagens; 1.4 = primeiro plano."""
        c.save();k=1+(s.z-1)*prof;c.translate(W/2,H*.42);c.rotate(s.rot*prof);c.scale(k,k);c.translate(-W/2-s.x*prof,-H*.42-s.y*prof)
def tremor(t,impactos,forca=16):
    x=y=0
    for i in impactos:
        g=i[1] if isinstance(i,tuple) else 1;i=i[0] if isinstance(i,tuple) else i
        if 0<=t-i<.5: e=math.exp(-(t-i)*9)*forca*g;x+=e*math.sin((t-i)*75);y+=e*math.cos((t-i)*63)
    return x,y
# ---------- texto
@functools.lru_cache(None)
def tipo(n='ArchivoBlack'): return skia.Typeface.MakeFromFile(f'{AQ}/fontes/{n}.ttf')
@functools.lru_cache(4096)
def fonte(s,n='ArchivoBlack'): f=skia.Font(tipo(n),s);f.setEdging(skia.Font.Edging.kAntiAlias);f.setSubpixel(True);return f
def larg(tx,s,n='ArchivoBlack'): return fonte(s,n).measureText(tx)
def texto(c,tx,x,y,s,h=TINTA,al='c',n='ArchivoBlack',borda=0,hb=TINTA,a=1.,sombra=0,esp=None):
    """y = linha de base. borda = contorno escuro."""
    f=fonte(s,n);w=f.measureText(tx);x0=x-(w/2 if al=='c' else w if al=='d' else 0);b=skia.TextBlob.MakeFromString(tx,f)
    if b is None: return w
    if sombra: c.drawTextBlob(b,x0+sombra*.5,y+sombra,P(hb,a*.9,borda) if borda else P(hb,a*.5))
    if borda: c.drawTextBlob(b,x0,y,P(hb,a,borda))
    c.drawTextBlob(b,x0,y,P(h,a));return w
# ---------- traço de HQ
def linha_tinta(c,pts,esp=7,h=TINTA,a=1.,fecha=False):
    """Linha com peso variável (fina nas pontas), como pincel."""
    p=np.array(pts,float);n=len(p)
    d=np.gradient(p,axis=0);L=np.hypot(*d.T)+1e-6;nx=np.stack([-d[:,1]/L,d[:,0]/L],1);u=np.linspace(0,1,n);e=(esp/2*np.sin(np.pi*np.clip(u*.94+.03,0,1))**.5)[:,None]
    q=skia.Path();A=p+nx*e;B=p-nx*e;q.moveTo(*map(float,A[0]))
    for z in list(A[1:])+list(B[::-1]): q.lineTo(float(z[0]),float(z[1]))
    q.close();c.drawPath(q,P(h,a))
def hachura(c,cam_,ang=-35,passo=9,h=TINTA,a=.25,esp=2.2):
    b=cam_.getBounds();c.save();c.clipPath(cam_,True);c.translate(b.centerX(),b.centerY());c.rotate(ang);R=max(b.width(),b.height());p=P(h,a,esp);y=-R
    while y<R: c.drawLine(-R,y,R,y,p);y+=passo
    c.restore()
def poli(pts,fecha=True):
    q=skia.Path();q.moveTo(float(pts[0][0]),float(pts[0][1]))
    for a in pts[1:]: q.lineTo(float(a[0]),float(a[1]))
    if fecha: q.close()
    return q
# ---------- fundo (o desenho cobre a tela com folga para a câmera andar)
def fundo(c,n,x=0,y=0,folga=1.14,abaixo=None,acima=None,a=1.):
    i=img(n);k=max(W*folga/i.width(),H*folga/i.height());w,h=i.width()*k,i.height()*k;r=skia.Rect.MakeXYWH(W/2-w/2+x,H/2-h/2+y,w,h);c.save()
    if abaixo is not None: c.clipRect(skia.Rect.MakeLTRB(-3000,abaixo,4000,4000))
    if acima is not None: c.clipRect(skia.Rect.MakeLTRB(-3000,-3000,4000,acima))
    c.drawImageRect(i,r,LIN,skia.Paint(Alphaf=a));c.restore()
nz=lambda s:re.sub('[^a-z0-9-]','',''.join(q for q in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(q)!='Mn'))
class Fala:
    """Tempos da narração: T('palavra') = instante em que ela começa a ser dita."""
    def __init__(s,ep): s.j=json.load(open(f'{AQ}/ep/{ep}/words.json'));s.w=s.j['words'];s.dur=s.j['dur'];s.caps=s.j['caps'];s.letras=s.j['letras']
    def T(s,q,n=0): return [w for w in s.w if nz(w['w'])==nz(q)][n]['s']
    def F(s,q,n=0): return [w for w in s.w if nz(w['w'])==nz(q)][n]['e']
