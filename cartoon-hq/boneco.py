"""Marionete 2D: uma ilustração só vira personagem que respira, vira a cabeça, mexe os braços, pisca, olha para as coisas e fala.
Como: a figura é esticada numa malha de triângulos presa a ossos (pescoço, ombros, cotovelos). Pupilas, pálpebras e boca são desenhadas por cima, no mesmo traço.
O rosto é sempre o MESMO desenho: não existe risco de a feição mudar de uma cena para outra. Medidas de cada personagem em rigs.json."""
import skia,numpy as np,math,json,os,cv2,functools
from motor import *
def _esc(o,k,ch=''):                       # medidas anotadas na resolução da arte -> tudo em base 832
    if isinstance(o,dict): return {a:_esc(b,k,a) for a,b in o.items()}
    if isinstance(o,list): return [_esc(b,k,ch) for b in o]
    return o*k if isinstance(o,(int,float)) and ch not in('fase','rot','lado','inpaint') else o
RIGS={n:_esc(g,832/g['base']) for n,g in json.load(open(f'{AQ}/rigs.json')).items()}
CONT={};SOLTO={}
def _contorno(rgb,o,S):
    """Formato exato do olho desenhado (branco + pupila), para a pupila nova nunca sair dele."""
    cx,cy=o['c'];rx,ry=o['r'];m=(rgb.min(-1)>222).astype(np.uint8);e=np.zeros_like(m);cv2.ellipse(e,(int(cx*S),int(cy*S)),(int(rx*S*1.35),int(ry*S*1.35)),0,0,360,1,-1);m&=e;k,lab,st,_=cv2.connectedComponentsWithStats(m);
    if k<2: return None
    i=1+st[1:,4].argmax();q,_=cv2.findContours((lab==i).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);q=cv2.convexHull(max(q,key=cv2.contourArea))[:,0,:];return q
# ---- bocas: (largura, abertura, arredondada, dentes de cima, língua, sorriso)
VIS={'T':(.72,0,0,0,0,-1.5),'X':(1.,0,0,0,0,1.),'M':(.86,0,0,0,0,.25),'A':(.92,1.,.15,1,1,.35),'E':(1.05,.58,0,1,.7,.5),'I':(1.12,.34,0,1,.2,.65),'O':(.62,.86,1.,.3,.5,0),'U':(.44,.5,1.,0,0,0),'F':(.9,.2,0,1.6,0,.1),'L':(.9,.44,.1,1,1.2,.25),'S':(1.,.24,0,1.5,0,.3),'R':(.84,.36,.25,.8,.5,.2)}
LET={**dict.fromkeys('aáàâã','A'),**dict.fromkeys('eéê','E'),**dict.fromkeys('ií','I'),**dict.fromkeys('oóôõ','O'),**dict.fromkeys('uúü','U'),**dict.fromkeys('mbp','M'),**dict.fromkeys('fv','F'),**dict.fromkeys('lnt d','L'),**dict.fromkeys('szcçxj','S'),**dict.fromkeys('rgkqh','R')}
def boca_da_fala(letras,t,repouso='X',trechos=None):
    """Forma da boca no instante t, a partir do tempo de cada letra medido no áudio. Antecipa 50 ms, como na fala real."""
    t+=.05
    if trechos and not any(a-.05<=t<=b+.12 for a,b in trechos): return VIS[repouso]
    ks=[];ant=None
    for l,a,b in letras:
        if b<t-.5: ant=(l,a,b);continue
        if a>t+.5: break
        v=LET.get(l)
        if v is None: continue
        if ks and a-ks[-1][2]>.16: ks.append(('M' if a-ks[-1][2]<.3 else repouso,ks[-1][2]+.07,a-.06))
        ks.append((v,a,b))
    if not ks: return VIS[repouso]
    if t<ks[0][1]: return tuple(mix(p,q,suave(pr(t,ks[0][1]-.09,.09))) for p,q in zip(VIS[repouso],VIS[ks[0][0]]))
    for (v,a,b),(v2,a2,b2) in zip(ks,ks[1:]):
        if t<a2:
            u=suave(cl((t-max(a,a2-.075))/(a2-max(a,a2-.075)+1e-6)));return tuple(mix(p,q,u) for p,q in zip(VIS[v],VIS[v2]))
    return tuple(mix(p,q,suave(pr(t,ks[-1][2],.12))) for p,q in zip(VIS[ks[-1][0]],VIS[repouso]))
def desenha_boca(c,w,v,pele,lado=0,esp=6.):
    """Boca no traço do canal. Origem no centro da boca; w = largura em repouso."""
    la,ab,red,den,lin,sor=v;L=w/2*la;h=w*.62*ab;cur=w*.16*sor
    if h<w*.045:
        pts=[(x*L,cur*(1-x*x)*1.0+lado*x*w*.05-cur*.5) for x in np.linspace(-1,1,17)];linha_tinta(c,pts,esp*1.25)
        for s in(-1,1): linha_tinta(c,[(s*L*1.0,-cur*.5-w*.035+lado*s*w*.05),(s*L*1.06,-cur*.5+lado*s*w*.05),(s*L*1.0,-cur*.5+w*.035+lado*s*w*.05)],esp*.8)
        linha_tinta(c,[(-w*.13,w*.19+cur*.6),(0,w*.215+cur*.6),(w*.13,w*.19+cur*.6)],esp*.6,a=.75);return
    q=skia.Path();k=.55+.2*red;yc=-cur*.5*(1-red)
    q.moveTo(-L,yc);q.cubicTo(-L*k,yc-h*(.30+.25*red),L*k,yc-h*(.30+.25*red),L,yc);q.cubicTo(L*(.86+.1*red),yc+h*1.02+cur*.6,-L*(.86+.1*red),yc+h*1.02+cur*.6,-L,yc);q.close()
    c.drawPath(q,P('#3b0f17'));c.save();c.clipPath(q,True)
    if lin>.05: c.drawOval(skia.Rect.MakeXYWH(-L*.62,yc+h*(.78-.28*min(1,lin)),L*1.24,h*.8),P('#c4444c'))
    if den>.05: c.drawRect(skia.Rect.MakeLTRB(-L*1.1,yc-h,L*1.1,yc-h*.16+min(h*.30,w*.075)*min(den,1.3)),P('#fbf4e4'));c.drawLine(-L,yc-h*.16+min(h*.30,w*.075)*min(den,1.3),L,yc-h*.16+min(h*.30,w*.075)*min(den,1.3),P(TINTA,.8,esp*.4))
    c.restore();c.drawPath(q,P(TINTA,1,esp))
    linha_tinta(c,[(-L*.35,yc+h*.9+w*.13),(0,yc+h*.94+w*.15),(L*.35,yc+h*.9+w*.13)],esp*.6,a=.7)
@functools.lru_cache(None)
def _base(nome):
    """Apaga pupilas e boca do desenho original (viram peças animadas)."""
    from PIL import Image
    g=RIGS[nome];a=np.asarray(Image.open(f'{ARTE}/{nome}.webp').convert('RGBA')).copy();S=a.shape[1]/g['base'];rgb=a[...,:3].copy()
    CONT[nome]=[]
    for o in g.get('olhos',[]):
        q=_contorno(rgb,o,S);m=np.zeros(a.shape[:2],np.uint8);cv2.fillPoly(m,[q.astype(np.int32)],255);rgb[m>0]=(253,250,244);x,y,w,h=cv2.boundingRect(q.astype(np.int32));CONT[nome].append(((q/S-np.array(o['c'])).tolist(),(w/S/2,h/S/2),((x+w/2)/S-o['c'][0],(y+h/2)/S-o['c'][1])))
    b=g.get('boca')
    if b and b.get('apaga'):
        m=np.zeros(a.shape[:2],np.uint8)
        for pg in b['apaga']: cv2.fillPoly(m,[(np.array(pg)*S).astype(np.int32)],255)
        ps=tuple(int(g['pele'].lstrip('#')[i:i+2],16) for i in(0,2,4));bl=cv2.GaussianBlur(m.astype(np.float32)/255,(0,0),2.5)[...,None];m2=cv2.dilate(m,np.ones((3,3),np.uint8));rep=cv2.inpaint(rgb,m2,5,cv2.INPAINT_TELEA)
        plano=np.full_like(rgb,ps);rgb=(rgb*(1-bl)+(rep if b.get('inpaint') else plano)*bl).astype(np.uint8)
    a[...,:3]=rgb
    def sk(z): f=f'/tmp/_rig_{nome}_{os.getpid()}.png';Image.fromarray(z).save(f);i=skia.Image.open(f).convert(colorType=skia.kN32_ColorType,alphaType=skia.kPremul_AlphaType).withDefaultMipmaps();os.remove(f);return i
    SOLTO[nome]=[]
    for b in g.get('bracos',[]):              # braço "solto": vira camada própria, na frente do corpo
        if b.get('solto'):
            m=np.zeros(a.shape[:2],np.uint8);cv2.fillPoly(m,[(np.array(b['solto'])*S).astype(np.int32)],255);z=a.copy();z[...,3]=np.minimum(z[...,3],m);SOLTO[nome].append(sk(z));j=np.zeros_like(m);cv2.circle(j,(int(b['ombro'][0]*S),int(b['ombro'][1]*S)),int(b.get('junta',230)*S),255,-1);a[...,3]=np.minimum(a[...,3],255-np.where(j>0,cv2.erode(m,np.ones((13,13),np.uint8)),cv2.dilate(m,np.ones((7,7),np.uint8))))
        else: SOLTO[nome].append(None)
    return sk(a),S
@functools.lru_cache(None)
def _malha(nome,nx=30,ny=38):
    g=RIGS[nome];i,S=_base(nome);w,h=i.width()/S,i.height()/S;X,Y=np.meshgrid(np.linspace(0,w,nx+1),np.linspace(0,h,ny+1));V=np.stack([X.ravel(),Y.ravel()],1).astype(np.float32);idx=[]
    for r in range(ny):
        for q in range(nx): a=r*(nx+1)+q;idx+=[a,a+1,a+nx+1,a+1,a+nx+2,a+nx+1]
    return V,idx,S,w,h
def _dseg(V,a,b): u=np.clip((V-a)@(b-a)/((b-a)@(b-a)),0,1)[:,None];return np.hypot(*(V-(a+u*(b-a))).T)
def _pesos(nome,V):
    g=RIGS[nome];ss=lambda u:(lambda z:z*z*(3-2*z))(np.clip(u,0,1));y0,y1=g['cabeca'];wc=ss((y1-V[:,1])/(y1-y0))
    if 'cabeca_x' in g: cx,rx=g['cabeca_x'];wc=wc*ss(1.9-np.abs(V[:,0]-cx)/rx)
    br=[]
    for b in g.get('bracos',[]):
        if b.get('solto'): br.append((np.zeros(2),np.zeros(2),np.zeros(len(V)),np.zeros(len(V))));continue
        pg=np.array(b['area'],np.float32);d=np.array([cv2.pointPolygonTest(pg,(float(x),float(y)),True) for x,y in V]);dentro=ss((d+b.get('pena',26))/(2*b.get('pena',26)))
        so=np.hypot(*(V-np.array(b['ombro'])).T);w1=dentro*ss((so-b.get('r0',20))/b.get('r1',90));co=np.array(b['cotovelo'],float);mo=np.array(b['mao'],float);om=np.array(b['ombro'],float);do=b.get('dobra',40);w2=dentro*ss((_dseg(V,om,co)-_dseg(V,co,mo)+do*.6)/(2*do));br.append((np.array(b['ombro'],float),co,w1,w2))
    return wc,br
_pc=functools.lru_cache(None)(lambda n:_pesos(n,_malha(n)[0]))
def _rot(V,c,a): a=np.radians(a);co,si=np.cos(a),np.sin(a);D=V-c;return np.stack([c[0]+D[:,0]*co-D[:,1]*si,c[1]+D[:,0]*si+D[:,1]*co],1)
def _deforma(nome,V,pesos,t,pose):
    g=RIGS[nome];w,h=g['base'],g['alt'];wc,br=pesos;V=V.astype(float).copy()
    for k,(om,co,w1,w2) in enumerate(br):
        a,b=pose.get('bracos',((0,0),)*4)[k] if k<len(pose.get('bracos',())) else (0,0)
        if b: V=_rot(V,co,b*w2)
        if a: V=_rot(V,om,a*w1)
    pe=np.array(g['pescoco'],float);V=_rot(V,pe,pose.get('cabeca',0)*wc);V[:,1]+=pose.get('cabeca_y',0)*wc;V[:,0]+=pose.get('cabeca_x',0)*wc
    u=np.clip((h-V[:,1])/h,0,1.2);r=math.sin(t*2.1+g.get('fase',0));V[:,1]-=(r*3.2+pose.get('ombros',0))*np.clip(u*1.5,0,1);V=_rot(V,np.array([w/2,h*1.05]),pose.get('tronco',0)*u**.7)
    s=pose.get('estica',1.);V[:,1]=h-(h-V[:,1])*s;V[:,0]=w/2+(V[:,0]-w/2)/max(.5,s)**.7;return V
def _pisca(t,s):
    k=int(t/2.7);b=k*2.7+.4+sorte(k,s).random()*1.7;d=abs(t-b-.08);return cl(1-(d-.02)/.06) if d<.09 else 0.
def boneco(c,nome,t,x,y,esc=1.,pose=None,olhar=(0,0),boca=None,piscar=True,palpebra=0.,esp=False,a=1.,sombra=True,rot=0,pupila=1.):
    """(x,y) = meio da base do personagem. pose: cabeca, cabeca_x/y, tronco, ombros, estica, bracos=((ombro,cotovelo),...) em graus."""
    if os.environ.get('RASCUNHO') and (nome not in RIGS or not os.path.exists(f'{ARTE}/{nome}.webp')): nome='reis'
    g=RIGS[nome];im,S=_base(nome);V,idx,S,w,h=_malha(nome);pose=dict(pose or {});pose['cabeca']=pose.get('cabeca',0)+ruido(t,g.get('fase',0))*1.3;pose['tronco']=pose.get('tronco',0)+ruido(t*.7,3+g.get('fase',0))*.6
    D=_deforma(nome,V,_pc(nome),t,pose);c.save();c.translate(x,y);c.rotate(rot);c.scale((-1 if esp else 1)*esc,esc);c.translate(-w/2,-h)
    sh=im.makeShader(skia.TileMode.kDecal,skia.TileMode.kDecal,LIN);pts=[skia.Point(float(p),float(q)) for p,q in D];tx=[skia.Point(float(p*S),float(q*S)) for p,q in V]
    vt=skia.Vertices(skia.Vertices.kTriangles_VertexMode,pts,tx,None,idx)
    if sombra: c.save();c.translate(16,12);c.drawVertices(vt,skia.Paint(Shader=sh,ColorFilter=skia.ColorFilters.Blend(cor('#120818',1),skia.BlendMode.kSrcIn),Alphaf=.38*a));c.restore()
    c.drawVertices(vt,skia.Paint(Shader=sh,Alphaf=a,AntiAlias=True))
    def quadro(px,py):
        Q=np.array([[px,py],[px+10,py],[px,py+10]],float);R=_deforma(nome,Q,(np.ones(3),[]),t,pose);e1=(R[1]-R[0])/10;e2=(R[2]-R[0])/10;return skia.Matrix.MakeAll(float(e1[0]),float(e2[0]),float(R[0][0]),float(e1[1]),float(e2[1]),float(R[0][1]),0,0,1)
    def quadro_corpo(px,py):
        Q=np.array([[px,py],[px+10,py],[px,py+10]],float);R=_deforma(nome,Q,(np.zeros(3),[]),t,pose);e1=(R[1]-R[0])/10;e2=(R[2]-R[0])/10;return skia.Matrix.MakeAll(float(e1[0]),float(e2[0]),float(R[0][0]),float(e1[1]),float(e2[1]),float(R[0][1]),0,0,1)
    fe=max(_pisca(t,g.get('fase',0)) if piscar else 0,palpebra)
    for o,(ct,(rx,ry),(ox,oy)) in zip(g.get('olhos',[]),CONT[nome]):
        c.save();c.concat(quadro(*o['c']));cp=poli(ct);c.save();c.clipPath(cp,True);pu=o.get('p',rx*.3)*pupila;dx,dy=cl(olhar[0],-1,1)*(rx-pu*.9)*(-1 if esp else 1),cl(olhar[1],-1,1)*(ry-pu*.8);dx+=ox;dy+=oy
        c.drawCircle(dx,dy,pu,P('#120b12'));c.drawCircle(dx-pu*.35,dy-pu*.4,pu*.28,P('#ffffff'));c.restore()
        if fe>.02:
            m=rx*1.10;c.save();c.translate(ox,oy);c.save();cp2=poli([((x-ox)*1.07,(y-oy)*1.10) for x,y in ct]);c.clipPath(cp2,True);yb=-ry*1.12+2.2*ry*fe;c.drawRect(skia.Rect.MakeLTRB(-m,-ry*1.3,m,yb),P(o.get('pele',g['pele'])));c.restore()
            f=math.sqrt(max(0,1-(yb/(ry*1.12))**2));linha_tinta(c,[(z*m*max(f,.5),yb+(1-z*z)*ry*.16*(fe-.3)) for z in np.linspace(-1,1,9)],5.5);c.restore()
        c.restore()
    b=g.get('boca')
    if b and b.get('apaga'): c.save();c.concat(quadro(*b['c']));c.rotate(b.get('rot',0));desenha_boca(c,b['w'],boca or VIS['X'],g['pele'],b.get('lado',0),b.get('esp',5.5));c.restore()
    for k,i in enumerate(SOLTO[nome]):
        if i is not None:
            o=g['bracos'][k]['ombro'];q=pose.get('bracos',())[k][0] if k<len(pose.get('bracos',())) else 0;M=quadro_corpo(*o);c.save();c.concat(M);c.rotate(q+ruido(t*1.1,k+7)*1.2);c.drawImageRect(i,skia.Rect.MakeXYWH(-o[0],-o[1],w,h),LIN);c.restore()
    c.restore()
    return lambda px,py:(x+(-1 if esp else 1)*esc*(px-w/2),y+esc*(py-h))
