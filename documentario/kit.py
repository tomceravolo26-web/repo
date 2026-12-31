"""Motor de minidocumentário "Por Trás de Tudo" 3.0: câmera 2.5D sobre foto real, recortes, impressos, mapas reais, legendas por palavra."""
import cv2,numpy as np,skia,json,math,os,re,unicodedata,glob,random,urllib.parse
cv2.setNumThreads(1)
W,H,FPS=1080,1920,30
D=os.path.dirname(os.path.abspath(__file__))
VERDE=(11,42,30);OURO=(236,184,64);CREME=(243,236,221);PRETO=(9,12,11);BRANCO=(255,255,255)
_f={}
def fonte(n,s):
    if n not in _f: _f[n]=skia.Typeface.MakeFromFile(f'{D}/fonts/ttf/{n}.ttf')
    f=skia.Font(_f[n],s); f.setEdging(skia.Font.Edging.kAntiAlias); f.setSubpixel(True); return f
ANTON='Anton-Regular';BC='barlow-condensed-700-normal';BCX='barlow-condensed-800-normal';AR='archivo-800-normal';AR6='archivo-600-normal';SER='dm-serif-display-400-normal';SERI='instrument-serif-400-italic';MAQ='special-elite-400-normal'
def cor(c,a=1.): return skia.Color(int(c[0]),int(c[1]),int(c[2]),int(max(0,min(1,a))*255))
def P(c,a=1.,**k): return skia.Paint(Color=cor(c,a),AntiAlias=True,**k)
# --- curvas
cl=lambda x,a=0.,b=1.:max(a,min(b,x))
def out(x,p=3): return 1-(1-cl(x))**p
def io(x): x=cl(x); return x*x*(3-2*x)
def io5(x): x=cl(x); return x**3*(x*(6*x-15)+10)
def mola(x): x=cl(x); return 1+(-math.exp(-7*x)*math.cos(9*x)) if x<1 else 1.
def rampa(t,a,d): return cl((t-a)/d)
lerp=lambda a,b,u:a+(b-a)*u
# --- palavras
def nz(s): return re.sub('[^a-z0-9]','',''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c)!='Mn'))
class Tempo:
    def __init__(s,ep): s.J=json.load(open(f'{D}/ep/{ep}/words.json')); s.dur=s.J['dur']; s.P=s.J['paras']
    def __call__(s,q,n=0,fim=False): return [w for w in s.J['words'] if nz(w['w'])==nz(q)][n]['e' if fim else 's']
# --- cor
def lut3(img,r,g,b): return np.dstack([cv2.LUT(img[...,0],r),cv2.LUT(img[...,1],g),cv2.LUT(img[...,2],b)])
_x=np.arange(256)/255.
def _u(y): return np.clip(y*255,0,255).astype(np.uint8)
def _s(x,k): return x+k*(x-.5)*(1-(2*x-1)**2)*1.0 if k else x
def grade(im,modo='natural'):
    im=im.copy()
    if isinstance(modo,tuple):                      # duotone (escuro, claro)
        g=cv2.cvtColor(im,cv2.COLOR_RGB2GRAY); g=_u(_s(_x,.5))[g]; a,b=np.array(modo[0])/255,np.array(modo[1])/255
        L=[_u(a[k]+(b[k]-a[k])*_x**.95) for k in range(3)]; return np.dstack([L[k][g] for k in range(3)])
    sat={'natural':.92,'frio':.72,'quente':.95,'arquivo':0.,'noite':.6,'verde':.7}[modo]
    g=cv2.cvtColor(cv2.cvtColor(im,cv2.COLOR_RGB2GRAY),cv2.COLOR_GRAY2RGB); im=cv2.addWeighted(im,sat,g,1-sat,0)
    c=_s(_x,.42)
    T={'natural':((.00,.02,.012),(1.0,.985,.945)),'frio':((.0,.025,.05),(.93,.98,1.0)),'quente':((.03,.012,.0),(1.0,.95,.84)),'arquivo':((.045,.035,.02),(.97,.925,.83)),'noite':((.0,.02,.055),(.62,.74,.92)),'verde':((.0,.045,.025),(.90,.98,.88))}[modo]
    return lut3(im,*[_u(T[0][k]+c*(T[1][k]-T[0][k])) for k in range(3)])
# --- acervo
META=json.load(open(f'{D}/img/meta.json')); WMETA=json.load(open(f'{D}/wit/meta.json')) if os.path.exists(f'{D}/wit/meta.json') else {}
LIC=json.load(open(f'{D}/wit/lic.json')); pass
def credito(i):
    m=META.get(str(i))
    if m: return 'Foto: '+urllib.parse.unquote_plus(m['unickname'])+' · CC BY'
    l=LIC.get(str(i))
    return f'Foto: {l[0]}, {l[2]} · {l[1]}' if l else ''
def ilu(i): return 'Imagem ilustrativa · '+credito(i)
BORDA={'2500847079','2500846217','2501676310','2500846363','2501675960'}
def ler(i):
    for p in (f'{D}/img/{i}.jpg',f'{D}/sr/{i}.png',f'{D}/wit/{i}.png',f'{D}/pd/{i}.jpg'):
        if os.path.exists(p):
            im=cv2.cvtColor(cv2.imread(p),cv2.COLOR_BGR2RGB)
            if str(i) in BORDA: b=int(im.shape[0]*.022); im=im[b:-b,b:-b].copy()
            return im
    raise FileNotFoundError(i)
_gx,_gy=np.meshgrid(np.arange(W,dtype=np.float32)-W/2,np.arange(H,dtype=np.float32)-H/2)
_gxh,_gyh=np.meshgrid(np.arange(0,W,4,dtype=np.float32)-W/2,np.arange(0,H,4,dtype=np.float32)-H/2)
USADAS=[]
class Foto:
    """Foto em tela cheia com câmera e profundidade. a/b=(cx,cy,zoom) no começo e no fim; par=px de paralaxe."""
    def __init__(s,i,a,b=None,modo='natural',par=22,flip=False,rot=0,esc=0.,cred=True,suave=io,vel=1.,pre=None):
        s.i=i; im=ler(i); USADAS.append(str(i))
        if pre: im=pre(im)
        if rot: im=np.rot90(im,rot).copy()
        h,w=im.shape[:2]; s.cov=max(W/w,H/h); mz=max(a[2],(b or a)[2]); f=min(s.cov*mz*1.0,1.6)
        dp=f'{D}/depth/{i}.png'
        dep=cv2.imread(dp,0) if os.path.exists(dp) and par else None
        if dep is not None and rot: dep=np.rot90(dep,rot).copy()
        im=cv2.resize(im,(max(1,int(w*f)),max(1,int(h*f))),interpolation=cv2.INTER_AREA if f<1 else cv2.INTER_CUBIC)
        if f>1: im=cv2.addWeighted(im,1.35,cv2.GaussianBlur(im,(0,0),1.6),-.35,0)
        im=grade(im,modo)
        if esc: im=cv2.convertScaleAbs(im,alpha=1-esc)
        if flip: im=im[:,::-1].copy(); dep=dep[:,::-1].copy() if dep is not None else None
        s.im=np.dstack([im,np.full(im.shape[:2],255,np.uint8)]); s.h,s.w=im.shape[:2]; s.c=s.cov/f
        s.dep=cv2.GaussianBlur(dep,(0,0),2) if dep is not None else None
        s.a,s.b,s.par,s.cred,s.suave,s.vel=a,b or a,par,credito(i) if cred is True else (cred or ''),suave,vel
    def cam(s,u):
        e=s.suave(u) if s.suave else u; e=.25*u+.75*e
        cx,cy,k=[lerp(s.a[j],s.b[j],e) for j in range(3)]; q=s.c*k
        hw,hh=W/2/q,H/2/q; X=cl(cx*s.w,hw,s.w-hw) if s.w>2*hw else s.w/2; Y=cl(cy*s.h,hh,s.h-hh) if s.h>2*hh else s.h/2
        return X,Y,q
    def __call__(s,t,d):
        u=cl(t/d*s.vel) if d else 0; X,Y,q=s.cam(u)
        if s.dep is None: M=np.float32([[q,0,W/2-X*q],[0,q,H/2-Y*q]]); return cv2.warpAffine(s.im,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
        rx,ry=s.dep.shape[1]/s.w,s.dep.shape[0]/s.h
        z=cv2.remap(s.dep,(_gxh/q+X)*rx,(_gyh/q+Y)*ry,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)/255-.45
        z=cv2.resize(z,(W,H),interpolation=cv2.INTER_LINEAR); am=s.par*(1-2*u)/q
        return cv2.remap(s.im,_gx/q+X+z*am,_gy/q+Y+z*am*.35,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
def skimg(rgba): return skia.Image.fromarray(np.ascontiguousarray(rgba),colorType=skia.kRGBA_8888_ColorType)
SAMP=skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)
def reticula(im,pt=5,cor1=(28,30,26),cor2=(240,233,216)):
    """Meio-tom de jornal, honesto com fotos pequenas."""
    g=cv2.cvtColor(im,cv2.COLOR_RGB2GRAY).astype(np.float32)/255; g=np.clip((g-.06)*1.12,0,1); h,w=g.shape; y,x=np.mgrid[0:h,0:w].astype(np.float32); a=math.radians(38)
    u=(x*math.cos(a)+y*math.sin(a))*math.pi/pt; v=(-x*math.sin(a)+y*math.cos(a))*math.pi/pt; th=(np.cos(u)*np.cos(v)+1)/2
    if cor1 is None:                                # meio-tom colorido
        k=np.clip((g-(th*.8+.05))*4+.6,0,1)[...,None]; return np.clip(im*(.70+.42*k)+6,0,255).astype(np.uint8)
    m=np.clip((g-(th*.86+.07))*5+.5,0,1)[...,None]*.62+g[...,None]*.38; return (np.array(cor1)*(1-m)+np.array(cor2)*m).astype(np.uint8)
class Impresso:
    """Foto como peça física: cópia com borda, sombra e inclinação."""
    def __init__(s,i,larg,crop=None,modo='natural',ret=0,borda=18,papel=(246,241,230),cred=True,recorte=False):
        im=ler(i); USADAS.append(str(i)); h,w=im.shape[:2]
        if crop: x0,y0,x1,y1=crop; im=im[int(y0*h):int(y1*h),int(x0*w):int(x1*w)]; h,w=im.shape[:2]
        f=larg*1.15/w; im=cv2.resize(im,(int(w*f),int(h*f)),interpolation=cv2.INTER_AREA if f<1 else cv2.INTER_LANCZOS4)
        if f>1.3: im=cv2.addWeighted(im,1.5,cv2.GaussianBlur(im,(0,0),2.4),-.5,0)
        im=(reticula(grade(im,'natural'),-ret,None) if ret<0 else reticula(im,ret)) if ret else grade(im,modo); b=int(borda*1.15); im=cv2.copyMakeBorder(im,b,b,b,b,cv2.BORDER_CONSTANT,value=papel)
        s.img=skimg(np.dstack([im,np.full(im.shape[:2],255,np.uint8)])); s.w=larg+2*borda; s.h=s.w*im.shape[0]/im.shape[1]; s.cred=credito(i) if cred is True else (cred or '')
    def des(s,c,x,y,rot=0,k=1.,a=1.,sombra=1.):
        c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k); r=skia.Rect.MakeXYWH(-s.w/2,-s.h/2,s.w,s.h)
        if sombra: c.drawRect(r.makeOffset(0,16),skia.Paint(Color=cor((0,0,0),.55*a*sombra),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,26)))
        p=skia.Paint(AntiAlias=True); p.setAlphaf(cl(a)); c.drawImageRect(s.img,r,SAMP,p); c.restore()
class Corte:
    """Recorte real da pessoa/objeto (máscara em cut/)."""
    def __init__(s,i,alt,crop=None,modo='natural',contorno=0,ret=0,flip=False):
        im=ler(i); USADAS.append(str(i)); m=cv2.imread(f'{D}/cut/{i}.png',0); m=cv2.resize(m,(im.shape[1],im.shape[0])); h,w=m.shape
        if crop: x0,y0,x1,y1=[int(v) for v in (crop[0]*w,crop[1]*h,crop[2]*w,crop[3]*h)]; im=im[y0:y1,x0:x1]; m=m[y0:y1,x0:x1]
        ys,xs=np.where(m>90); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1; im=im[y0:y1,x0:x1]; m=m[y0:y1,x0:x1]; f=alt*1.1/im.shape[0]
        sz=(max(1,int(im.shape[1]*f)),int(alt*1.1)); it=cv2.INTER_AREA if f<1 else cv2.INTER_LANCZOS4; im=cv2.resize(im,sz,interpolation=it); m=cv2.resize(m,sz,interpolation=cv2.INTER_LINEAR)
        im=(reticula(grade(im,'natural'),-ret,None) if ret<0 else reticula(im,ret)) if ret else grade(im,modo)
        if flip: im=im[:,::-1]; m=m[:,::-1]
        if contorno:
            q=contorno; im=cv2.copyMakeBorder(im,q*2,q*2,q*2,q*2,cv2.BORDER_REPLICATE); m=cv2.copyMakeBorder(m,q*2,q*2,q*2,q*2,cv2.BORDER_CONSTANT,value=0)
            M=cv2.GaussianBlur(cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*q+1,2*q+1))),(0,0),1.5); a=(m/255.)[...,None]; im=(im*a+np.array(CREME)*(1-a)).astype(np.uint8); m=M
        a=m.astype(np.float32)[...,None]/255; s.img=skimg(np.dstack([(im*a).astype(np.uint8),m])); s.h=alt; s.w=alt*im.shape[1]/im.shape[0]; s.cred=credito(i)
    def des(s,c,x,y,k=1.,rot=0,a=1.,base=True,sombra=.6):
        """x,y = centro da base"""
        c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k); r=skia.Rect.MakeXYWH(-s.w/2,-s.h if base else -s.h/2,s.w,s.h); p=skia.Paint(AntiAlias=True); p.setAlphaf(cl(a))
        if sombra: p.setImageFilter(skia.ImageFilters.DropShadow(0,14,24,24,cor((0,0,0),sombra)))
        c.drawImageRect(s.img,r,SAMP,p); c.restore()
# --- texto
def larg(txt,f,ls=0): return f.measureText(txt)+ls*max(0,len(txt)-1)
def texto(c,txt,x,y,f,col=BRANCO,a=1.,al='l',ls=0,sombra=0.,contorno=0):
    w=larg(txt,f,ls); x-={'l':0,'c':w/2,'r':w}[al]
    def go(p,dx=0,dy=0):
        if not ls: c.drawString(txt,x+dx,y+dy,f,p); return
        q=x
        for ch in txt: c.drawString(ch,q+dx,y+dy,f,p); q+=f.measureText(ch)+ls
    if sombra: go(skia.Paint(Color=cor((0,0,0),.75*a*sombra),AntiAlias=True,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,10)),0,4)
    if contorno: go(skia.Paint(Color=cor((0,0,0),.85*a),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=contorno,StrokeJoin=skia.Paint.kRound_Join))
    go(P(col,a)); return w
def revela(c,txt,x,y,f,u,col=BRANCO,al='l',ls=0,sombra=.8):
    """Texto que sobe de trás de uma linha."""
    if u<=0: return
    e=out(u,4); m=f.getMetrics(); h=m.fDescent-m.fAscent; w=larg(txt,f,ls); xx=x-{'l':0,'c':w/2,'r':w}[al]
    c.save(); c.clipRect(skia.Rect.MakeLTRB(xx-30,y+m.fAscent-20,xx+w+40,y+m.fDescent+14)); texto(c,txt,xx,y+h*(1-e),f,col,cl(u*3),'l',ls,sombra); c.restore()
def etiqueta(c,t,lugar,data,x=76,y=250,d=9.,col=OURO,cx=None):
    """Lugar + data, sempre no mesmo canto: assinatura do canal."""
    a=out(rampa(t,.05,.45)); s=1-rampa(t,d-.25,.25); 
    if a<=0 or s<=0: return
    c.saveLayerAlpha(None,int(255*s)); hh=150 if data else 64
    c.drawRect(skia.Rect.MakeXYWH(x,y-58,9,hh*a),P(col)); revela(c,lugar.upper(),x+30,y-14,fonte(BC,46),rampa(t,.12,.5),CREME,ls=3)
    if data: revela(c,data,x+28,y+88,fonte(ANTON,96),rampa(t,.22,.55),BRANCO)
    c.restore()
def veu(c,topo=.0,base=.62,cor_=(4,10,8)):
    """Escurece topo/base pra dar contraste ao texto."""
    if topo: c.drawRect(skia.Rect.MakeWH(W,560),skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0,0),skia.Point(0,560)],[cor(cor_,topo),cor(cor_,0)])))
    if base: c.drawRect(skia.Rect.MakeXYWH(0,1040,W,880),skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0,1040),skia.Point(0,1920)],[cor(cor_,0),cor(cor_,base),cor(cor_,min(1,base*1.25))],[0,.55,1])))
class Legenda:
    def __init__(s,caps): s.c=caps; s.f=fonte(AR,70)
    def des(s,c,t,y=1410):
        for q in s.c:
            if q['s']-.06<=t<q['e']:
                f=s.f; ws=[w['w'] for w in q['w']]; sp=20; tot=sum(f.measureText(w) for w in ws)+sp*(len(ws)-1)
                if tot>880: f=fonte(AR,70*880/tot); tot=sum(f.measureText(w) for w in ws)+sp*(len(ws)-1)
                e=out(rampa(t,q['s']-.06,.14)); x=W/2-tot/2; c.save(); c.translate(W/2,y); c.scale(.94+.06*e,.94+.06*e); c.translate(-W/2,-y)
                r=skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x-26,y-72,x+tot+26,y+28),16,16); c.drawRRect(r,skia.Paint(Color=cor((4,10,8),.50*e),AntiAlias=True))
                for i,w in enumerate(q['w']):
                    prox=q['w'][i+1]['s'] if i+1<len(q['w']) else q['e']; on=w['s']-.04<=t<prox-.04
                    texto(c,w['w'],x,y,f,OURO if on else BRANCO,e,sombra=.7); x+=f.measureText(w['w'])+sp
                c.restore(); return
# --- acabamento
_rg=np.random.default_rng(3); _gr=[]
for _ in range(6):
    n=_rg.normal(0,1,(H//2+40,W//2+40)).astype(np.float32); n=cv2.GaussianBlur(n,(0,0),.7); n=cv2.resize(n,(W+80,H+80),interpolation=cv2.INTER_LINEAR); n/=n.std(); _gr.append(n)
_yy,_xx=np.mgrid[0:H,0:W].astype(np.float32); _v=1-.27*np.clip((((_xx/W-.5)*1.25)**2+((_yy/H-.5)*1.05)**2)*2.0-.12,0,1)
_vig=(np.dstack([_v]*3+[np.ones_like(_v)])*255).astype(np.uint8)
_gp=[cv2.merge([np.clip(n[:H,:W]*3.1,0,40).astype(np.uint8)]*3+[np.zeros((H,W),np.uint8)]) for n in _gr]; _gn=[cv2.merge([np.clip(-n[:H,:W]*3.1,0,40).astype(np.uint8)]*3+[np.zeros((H,W),np.uint8)]) for n in _gr]
def acaba(a,i): 
    a=cv2.multiply(a,_vig,scale=1/255.); k=(i//2)%6; a=cv2.add(a,_gp[k]); return cv2.subtract(a,_gn[k])
def tela(a): return skia.Surface(a,colorType=skia.kRGBA_8888_ColorType)
def fundo(c1=(16,40,31),c2=(6,14,11),cx=.5,cy=.42):
    r=np.sqrt(((_xx/W-cx)*1.1)**2+((_yy/H-cy)*1.3)**2); r=np.clip(r/.95,0,1)[...,None]; a=np.array(c1)*(1-r)+np.array(c2)*r+_gr[1][:H,:W,None]*1.6
    return np.dstack([np.clip(a,0,255).astype(np.uint8),np.full((H,W),255,np.uint8)])
def desfoque(i,modo='verde',esc=.62,s=26,crop=(.5,.5)):
    im=ler(i); USADAS.append(str(i)); h,w=im.shape[:2]; f=max(W/w,H/h)*1.12; im=cv2.resize(im,None,fx=f/4,fy=f/4,interpolation=cv2.INTER_AREA); im=cv2.GaussianBlur(im,(0,0),s/4); im=(grade(im,modo)*(1-esc)).astype(np.uint8); im=cv2.resize(im,None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC)
    y=int(cl(crop[1]*im.shape[0]-H/2,0,im.shape[0]-H)); x=int(cl(crop[0]*im.shape[1]-W/2,0,im.shape[1]-W)); im=im[y:y+H,x:x+W]; return np.dstack([im,np.full((H,W),255,np.uint8)]).copy()
# --- mapas reais (Natural Earth)
def _topo(n):
    j=json.load(open(f'{D}/fonts/wa/package/{n}.json')); s,t=j['transform']['scale'],j['transform']['translate']; A=[]
    for a in j['arcs']: p=np.cumsum(np.array(a,float),0); A.append(p*s+t)
    def anel(q): return np.concatenate([(A[i] if i>=0 else A[~i][::-1])[0 if k==0 else 1:] for k,i in enumerate(q)])
    O=[]
    for g in j['objects']['countries']['geometries']:
        ar=g.get('arcs') or []; ar=[ar] if g['type']=='Polygon' else ar; O.append((g['properties']['name'],[anel(r) for pol in ar for r in pol]))
    return O
_mp={}
class Mapa:
    """Mercator com câmera. cam=(lon,lat,graus de largura visível)."""
    def __init__(s,res='countries-50m',destaque=(),centro=0,mar=(9,30,26),terra=(38,72,56),dcor=(196,150,48),linha=(120,150,130)):
        if res not in _mp: _mp[res]=_topo(res)
        s.ce=centro; s.mar,s.terra,s.dcor,s.linha=mar,terra,dcor,linha; s.pt=skia.Path(); s.pd=skia.Path()
        for n,rs in _mp[res]:
            alvo=s.pd if n in destaque else s.pt
            for r in rs:
                lon=(r[:,0]-centro+540)%360-180
                if np.abs(np.diff(lon)).max(initial=0)>180: lon=np.where(lon-np.median(lon)>180,lon-360,np.where(lon-np.median(lon)<-180,lon+360,lon))
                x=lon; y=s.my(np.clip(r[:,1],-84,84)); alvo.addPoly([skia.Point(float(a),float(b)) for a,b in zip(x,y)],True)
    @staticmethod
    def my(lat): return -np.degrees(np.log(np.tan(np.pi/4+np.radians(lat)/2)))
    def xy(s,lon,lat,cam): k=W/cam[2]; return ((lon-s.ce+540)%360-180-((cam[0]-s.ce+540)%360-180))*k+W/2,(float(s.my(lat))-float(s.my(cam[1])))*k+H*.44
    def des(s,c,cam):
        k=W/cam[2]; c.clear(cor(s.mar)); c.save(); c.translate(W/2,H*.44); c.scale(k,k); c.translate(-((cam[0]-s.ce+540)%360-180),-float(s.my(cam[1])))
        p=skia.Paint(Color=cor((0,0,0),.35),AntiAlias=True,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,14/k)); c.drawPath(s.pt,p); c.drawPath(s.pd,p)
        c.drawPath(s.pt,P(s.terra)); c.drawPath(s.pd,P(s.dcor)); q=skia.Paint(Color=cor(s.linha,.45),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=1.4/k); c.drawPath(s.pt,q); c.drawPath(s.pd,q); c.restore()
    def rota(s,c,pts,u,cam,col=OURO,esp=9,arco=.18,trac=False):
        """Rota animada entre pontos lon/lat, com leve arco."""
        q=[]; 
        for (a,b) in zip(pts,pts[1:]):
            x0,y0=s.xy(*a,cam); x1,y1=s.xy(*b,cam); mx,my_=(x0+x1)/2+(y1-y0)*arco,(y0+y1)/2-(x1-x0)*arco
            for i in range(41): v=i/40; q.append(((1-v)**2*x0+2*v*(1-v)*mx+v*v*x1,(1-v)**2*y0+2*v*(1-v)*my_+v*v*y1))
        n=max(1,int(len(q)*cl(u))); pa=skia.Path(); pa.moveTo(*q[0]); [pa.lineTo(*z) for z in q[1:n]]
        pt=skia.Paint(Color=cor(col),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=esp,StrokeCap=skia.Paint.kRound_Cap)
        if trac: pt.setPathEffect(skia.DashPathEffect.Make([22,20],0))
        sh=skia.Paint(Color=cor((0,0,0),.4),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=esp+6,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,6)); c.drawPath(pa,sh); c.drawPath(pa,pt); return q[n-1]
    def pino(s,c,lon,lat,cam,t,nome='',col=OURO,al='l',dy=0,tam=46):
        x,y=s.xy(lon,lat,cam); e=mola(rampa(t,0,.7)); 
        if t<=0: return x,y
        r=(t*.8)%1; c.drawCircle(x,y,16+60*r,skia.Paint(Color=cor(col,.7*(1-r)),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=4)); c.drawCircle(x,y,15*e,P(BRANCO)); c.drawCircle(x,y,9.5*e,P(col))
        if nome: revela(c,nome,x+(34 if al=='l' else -34),y+tam*.35+dy,fonte(BCX,tam),rampa(t,.1,.45),BRANCO,al)
        return x,y
# --- motor
class Cena:
    def __init__(s,ini,base,over=None,tr='corte',td=.27,cred=None,leg=1410,veu_=(.45,.62)): s.ini,s.base,s.over,s.tr,s.td,s.cred,s.leg,s.veu=ini,base,over,tr,td,cred,leg,veu_
def quadro(cs,i,n,t):
    s=cs[i]; fim=cs[i+1].ini if i+1<len(cs) else n; d=fim-s.ini; lt=t-s.ini
    b=s.base(lt,d) if callable(s.base) else s.base.copy(); b=np.ascontiguousarray(b); 
    if s.veu or s.over:
        with tela(b) as c:
            if s.veu: veu(c,*s.veu)
            if s.over: s.over(c,lt,d)
    return b
def quad_final(cs,leg,dur,k):
    t=k/FPS; i=max(j for j,s in enumerate(cs) if s.ini<=t+1e-6); s=cs[i]; a=quadro(cs,i,dur,t); u=(t-s.ini)/s.td
    if i and s.tr!='corte' and u<1:
        if s.tr=='flash': a=cv2.addWeighted(a,1,np.full_like(a,255),.75*(1-u)**2,0)
        else:
            p=quadro(cs,i-1,dur,t) ; e=io5(u)
            if s.tr=='fusao': a=cv2.addWeighted(p,1-e,a,e,0)
            elif s.tr in('chicote','chicoteV'):
                v=s.tr=='chicoteV'; L=H if v else W; o=int(L*e); q=np.concatenate([p,a],0 if v else 1); a=q[o:o+H] if v else q[:,o:o+W]; bl=int(170*math.sin(math.pi*u))|1
                if bl>3: a=cv2.blur(a,(1,bl) if v else (bl,1))
            elif s.tr=='zoom':
                z=1+.55*e; M=np.float32([[z,0,W/2*(1-z)],[0,z,H/2*(1-z)]]); p=cv2.warpAffine(p,M,(W,H)); z=1.18-.18*e; M=np.float32([[z,0,W/2*(1-z)],[0,z,H/2*(1-z)]]); a=cv2.warpAffine(a,M,(W,H)); w=io(u*1.4-.2); a=cv2.addWeighted(p,1-w,a,w,0)
            elif s.tr=='cortina':
                x=int(W*e); q=a.copy(); q[:,x:]=p[:,x:]; q[:,max(0,x-5):x+5]=(*OURO,255); a=q
        a=np.ascontiguousarray(a)
    a=np.ascontiguousarray(acaba(a,k)); cr=s.cred if s.cred is not None else getattr(s.base,'cred','')
    with tela(a) as c:
        if cr: texto(c,cr,W/2,1500 if s.leg==1410 else 1500,fonte('archivo-600-normal',23),BRANCO,.62,'c',sombra=.6)
        leg.des(c,t,s.leg)
    return a

def carimbo(c,txt,x,y,t,rot=-8,col=(214,52,44),tam=120,al=.95):
    if t<0: return
    e=rampa(t,0,.13); k=lerp(1.9,1,out(e,3)); f=fonte(ANTON,tam); w=larg(txt,f,4); c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k); a=al*cl(e*2)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w/2-34,-tam*.72,w+68,tam*1.36),12,12),skia.Paint(Color=cor((250,244,230),.93*a),AntiAlias=True)); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w/2-34,-tam*.72,w+68,tam*1.36),12,12),skia.Paint(Color=cor(col,a),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=9))
    texto(c,txt,0,tam*.40,f,col,a,'c',4); c.restore()
def cartao(c,x,y,w,h,a=1.,col=CREME,r=18,som=1.):
    q=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x,y,w,h),r,r)
    if som: c.drawRRect(q.makeOffset(0,12),skia.Paint(Color=cor((0,0,0),.45*a*som),AntiAlias=True,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,20)))
    c.drawRRect(q,P(col,a))
def seta(c,x0,y0,x1,y1,u,col=OURO,esp=10,cab=30):
    u=io(u); 
    if u<=0: return
    x,y=lerp(x0,x1,u),lerp(y0,y1,u); p=skia.Paint(Color=cor(col),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=esp,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join); c.drawLine(x0,y0,x,y,p); a=math.atan2(y1-y0,x1-x0); q=skia.Path(); q.moveTo(x+cab*math.cos(a+2.5),y+cab*math.sin(a+2.5)); q.lineTo(x,y); q.lineTo(x+cab*math.cos(a-2.5),y+cab*math.sin(a-2.5)); c.drawPath(q,p)
def slam(c,txt,x,y,t,tam=190,col=BRANCO,al='c',f=ANTON,ls=0,placa=None):
    """Palavra que chega grande e assenta."""
    if t<0: return
    e=out(rampa(t,0,.22),4); k=lerp(1.35,1,e); fo=fonte(f,tam); w=larg(txt,fo,ls)
    if w>960: fo=fonte(f,tam*960/w); w=larg(txt,fo,ls)
    c.save(); c.translate(x,y); c.scale(k,k)
    if placa: z=fo.getSize(); c.drawRect(skia.Rect.MakeXYWH(-w/2-z*.16,-z*.93,w+z*.32,z*1.10),P(placa,cl(e*1.6)))
    texto(c,txt,0,0,fo,col,cl(e*1.6),al,ls,sombra=0 if placa else 1); c.restore()
def cadeado(c,x,y,s,col=OURO,ab=0.):
    p=skia.Paint(Color=cor(col),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=s*.16); c.save(); c.translate(x,y); c.drawArc(skia.Rect.MakeXYWH(-s*.3,-s*.62-ab*s*.2,s*.6,s*.7),180,180,False,p); c.drawLine(-s*.3,-s*.27-ab*s*.2,-s*.3,0-ab*s*.2,p); c.drawLine(s*.3,-s*.27,s*.3,0,p) if not ab else None; c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-s*.45,-s*.06,s*.9,s*.68),s*.1,s*.1),P(col)); c.drawCircle(0,s*.24,s*.09,P((20,30,24))); c.restore()
def visto(c,x,y,s,u,col=(74,190,120)):
    if u<=0: return
    q=skia.Path(); q.moveTo(x-s*.4,y); q.lineTo(x-s*.1,y+s*.3); q.lineTo(x+s*.45,y-s*.35); pt=skia.Paint(Color=cor(col),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=s*.18,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join); L=skia.PathMeasure(q,False); d=skia.Path(); L.getSegment(0,L.getLength()*io(u),d,True); c.drawPath(d,pt)
def lista(*fs):
    def g(c,t,d):
        for f in fs: f(c,t,d)
    return g

def azul_vermelho(im):
    """Troca só o azul da foto por vermelho (efeito ilustrativo, avisado na tela)."""
    h=cv2.cvtColor(im,cv2.COLOR_RGB2HSV).astype(np.float32); H_,S_=h[...,0],h[...,1]; m=np.clip((H_-94)/8,0,1)*np.clip((136-H_)/8,0,1)*np.clip((S_-55)/45,0,1); m=cv2.GaussianBlur(m,(0,0),1.2)[...,None]
    r=h.copy(); r[...,0]=178; r[...,1]=np.clip(S_*1.05,0,255); r[...,2]=np.clip(h[...,2]*1.02,0,255); v=cv2.cvtColor(r.astype(np.uint8),cv2.COLOR_HSV2RGB); return (im*(1-m)+v*m).astype(np.uint8)
def vulto(c,x,y,s,col=(58,66,62),a=1.):
    """Silhueta genérica, sem retratar ninguém."""
    c.drawCircle(x,y-s*.52,s*.30,P(col,a)); p=skia.Path(); p.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x-s*.56,y-s*.14,s*1.12,s*.95),s*.42,s*.42)); c.save(); c.clipRect(skia.Rect.MakeXYWH(x-s,y-s,2*s,s*1.42)); c.drawPath(p,P(col,a)); c.restore()
def ficha(c,t,d,nome,linhas,y=780,cor_=(238,228,204),dest=OURO):
    """Ficha do personagem com silhueta (nunca foto de pessoa pública)."""
    e=out(rampa(t,-.04,.4),4); c.save(); c.translate(W/2,y+(1-e)*900); c.rotate(-2.4+1.4*t/max(d,.1)); cartao(c,-400,-440,800,880,1,cor_,8); c.save(); c.clipRect(skia.Rect.MakeXYWH(-340,-390,680,430)); c.drawRect(skia.Rect.MakeXYWH(-340,-390,680,430),P((172,178,164))); vulto(c,0,-60,330,(70,82,76)); c.restore()
    f=fonte(ANTON,120); w=larg(nome,f); f=fonte(ANTON,min(120,120*690/w)); texto(c,nome,0,178,f,(28,34,30),1,'c')
    for i,l in enumerate(linhas): texto(c,l,0,262+i*72,fonte(MAQ,46),(96,62,38),rampa(t,.35+i*.25,.3),'c')
    c.restore()
