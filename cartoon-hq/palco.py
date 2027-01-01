"""Palco: tudo o que um episódio novo precisa, num import só. Transições, montagem das cenas, corrida em 2 desenhos, jornal, relógio, tiros, água.
Episódio = ep_<nome>.py com  F=Fala('<nome>')  ·  cenas cN(c,t)  ·  CENAS  ·  TRANS  ·  SONS  ·  MUSICA  ·  DUR  ·  quadro=monta(globals())"""
from motor import *;from boneco import *;from numeros import *;from objetos import *;from efeitos import *;from legenda import legenda
# ---------------------------------------------------------------- objetos novos
def corre(c,t,nomes,x,y,w,passo=.11,pulo=26,rot=3,esp=False,fase=0.,a=1.,poe=True):
    """Corrida de desenho animado: alterna os desenhos do passo, sobe e desce, estica. (x,y)=chão."""
    q=(t+fase)/passo;k=int(q)%len(nomes);u=q%1;s=math.sin(u*math.pi);sq=1+.05*s*(1 if k==0 else -1)
    if poe:
        for i in range(3):
            v=((t+fase)*2.6+i/3)%1;r=(10+26*v)*w/420*(1-v)**.4
            if r>3: d=(1 if esp else -1)*(w*.10+v*w*.42);c.drawCircle(x+d,y-8-v*26,r+4,P(TINTA,a));c.drawCircle(x+d,y-8-v*26,r,P('#d9b98a',a))
    figura(c,nomes[k],x,y-s*pulo*w/420,w,(rot if k==0 else -rot*.4)*(-1 if esp else 1),a=a,ay=1,sx=2-sq,sy=sq,esp=esp)
@functools.lru_cache(32)
def _jornal(manchete,sub,w,h):
    def f(c):
        m=24;c.translate(m,m);q=serrilha(w,h,4,40,len(sub));c.translate(w/2,h/2);c.save();c.translate(12,14);c.drawPath(q,P('#120818',.5));c.restore();c.drawPath(q,P('#e9e0c8'));c.drawPath(q,P(TINTA,1,8));c.translate(-w/2,-h/2)
        texto(c,'O DIÁRIO',w/2,82,64,TINTA);c.drawLine(36,104,w-36,104,P(TINTA,1,6));c.drawLine(36,114,w-36,114,P(TINTA,1,2.5));y=114
        for l in manchete: s=min(118,118*(w-90)/larg(l,118));y+=s*1.04;texto(c,l,w/2,y,s,TINTA)
        if sub: y+=62;texto(c,sub,w/2,y,min(44,44*(w-90)/larg(sub,44)),VERM)
        y+=34
        for k in range(3):
            for i in range(int((h-y-30)/24)): x=40+k*(w-80)/3;c.drawLine(x,y+i*24,x+(w-80)/3-26-(i*37+k*11)%40*(i%4==3),y+i*24,P('#6d6570',.7,6))
    return pintado(w+48,h+48,f)
def jornal(c,t,t0,manchete,sub,x,y,w=800,h=760,rot=-4,voltas=2):
    """Jornal que vem girando e estaciona."""
    if t<t0: return
    q=pr(t,t0,.45);z=mix(.08,1,sai(q))-balanco(t-t0-.45,3,7)*.05;c.save();c.translate(x,y);c.rotate(rot+(1-sai(q))*360*voltas+math.sin(t*1.6)*.7);c.scale(z,z);i=_jornal(tuple(manchete),sub,w,h);c.drawImage(i,-i.width()/2,-i.height()/2,LIN);c.restore()
def relogio(c,t,x,y,r,horas):
    """Relógio de parede: `horas` = hora corrida (float, já animada)."""
    c.save();c.translate(x,y);c.drawCircle(12,14,r,P('#120818',.45));c.drawCircle(0,0,r,P('#6d2f26'));c.drawCircle(0,0,r,P(TINTA,1,9));c.drawCircle(0,0,r*.84,P('#f6efdd'));c.drawCircle(0,0,r*.84,P(TINTA,1,6))
    for i in range(12): a=i*math.pi/6;k=.70 if i%3 else .62;c.drawLine(math.sin(a)*r*.77,-math.cos(a)*r*.77,math.sin(a)*r*k,-math.cos(a)*r*k,P(TINTA,1,10 if i%3==0 else 5))
    for a,l,e,h in((horas/12,.42,17,TINTA),(horas%1,.62,11,TINTA)): a*=2*math.pi;c.drawLine(-math.sin(a)*r*.12,math.cos(a)*r*.12,math.sin(a)*r*l,-math.cos(a)*r*l,P(h,1,e))
    c.drawCircle(0,0,r*.07,P(VERM));c.drawCircle(0,0,r*.07,P(TINTA,1,4));c.restore()
def clarao(c,t,x,y,r=90,ang=0,s=1,cad=.075):
    """Fogo na boca da arma, um desenho por disparo."""
    k=int(t/cad)
    if k%2: return
    z=sorte(k,s);c.save();c.translate(x,y);c.rotate(ang+(z.random()-.5)*14)
    for e,h in((1,VERM),(.72,'#f0c24d'),(.42,'#fff6dc')): p=[(0,-r*.22*e),(r*.55*e,-r*(.5+.2*z.random())*e),(r*.75*e,-r*.16*e),(r*1.7*e*(.85+.3*z.random()),0),(r*.75*e,r*.16*e),(r*.55*e,r*(.5+.2*z.random())*e),(0,r*.22*e)];q=poli(p);c.drawPath(q,P(h));(e==1 and c.drawPath(q,P(TINTA,1,7)))
    c.restore()
def balas(c,t,x0,y0,x1,y1,cad=.15,dur=.34,abre=90,s=1,esp=9):
    """Riscos de bala."""
    for k in range(int((t-dur)/cad),int(t/cad)+1):
        u=(t-k*cad)/dur
        if 0<u<1: z=sorte(k,s);Y=y1+(z.random()-.5)*2*abre;f=lambda v:(mix(x0,x1,v),mix(y0,Y,v));a,b=f(u),f(max(0,u-.16));linha_tinta(c,[(mix(b[0],a[0],i/6),mix(b[1],a[1],i/6)) for i in range(7)],esp+6);linha_tinta(c,[(mix(b[0],a[0],i/6),mix(b[1],a[1],i/6)) for i in range(7)],esp,'#ffd257')
def penas(c,t,t0,x,y,n=18,s=1,h='#5b4334',forca=700,d=2.6):
    """Penas que saltam e caem balançando."""
    u=t-t0
    if u<=0 or u>d: return
    r=sorte(s,n)
    for k in range(n):
        a=r.random()*2*math.pi;v=forca*(.3+.8*r.random());px=x+math.cos(a)*v*(1-math.exp(-2.4*u))/2.4*1.5+math.sin(u*4+k)*34;py=y+math.sin(a)*v*(1-math.exp(-2.4*u))/2.4*1.3-120*min(u,.5)+210*u*u*(.5+.5*r.random());l=26+40*r.random();c.save();c.translate(px,py);c.rotate(r.random()*360+math.sin(u*4+k)*50);q=skia.Path();q.moveTo(-l,0);q.quadTo(0,-l*.42,l,0);q.quadTo(0,l*.42,-l,0);q.close();c.drawPath(q,P(h));c.drawPath(q,P(TINTA,1,5));c.drawLine(-l*1.25,0,l*.8,0,P(TINTA,1,3.5));c.restore()
def agua(c,t,y,h='#2f4a63',a=.93,crista='#8fb3bf',am=16,ate=H+300,prof=None):
    """Massa de água com crista ondulando. y = nível."""
    p=[(x,y+math.sin(x*.011+t*3.1)*am+math.sin(x*.023-t*2.2)*am*.45) for x in range(-200,W+241,40)];q=poli(p+[(W+240,ate),(-200,ate)]);c.drawPath(q,P(h,a));linha=poli(p,False);c.drawPath(linha,P(TINTA,1,13));c.drawPath(linha,P(crista,1,6))
    for k in range(1,5):
        yy=y+58*k+10*k*k
        if yy<ate-20:
            for i in range(5): x0=((i*260+k*97+math.sin(t*.9+k)*60+t*22*(k%2*2-1))%1500)-200;linha_tinta(c,[(x0+z*17,yy+math.sin(z*.9+t*2)*6) for z in range(9)],7,crista,.55)
def bolhas(c,t,n=26,s=1,x0=0,x1=W,y0=H,vel=260,a=.9):
    r=sorte(s,n)
    for k in range(n): v=vel*(.5+r.random());b=6+22*r.random()**2;y=y0-((t*v+r.random()*2200)%2200);x=mix(x0,x1,r.random())+math.sin(t*3+k)*16;c.drawCircle(x,y,b,P('#bfe0e0',a*.22));c.drawCircle(x,y,b,P('#d6ecec',a,3.5));c.drawArc(skia.Rect.MakeXYWH(x-b*.6,y-b*.6,b*1.2,b*1.2),200,70,False,P('#ffffff',a,3))
def chuva_papel(c,t,n=18,s=1,w=(70,150),v=(260,520),cor_=NOTA,area=(-60,W+60)):
    """Papéis lisos caindo sem parar."""
    r=sorte(s,n)
    for k in range(n): l=mix(*w,r.random());ve=mix(*v,r.random());y=((t*ve+r.random()*2400)%2400)-240;x=mix(*area,r.random())+math.sin(t*1.5+k)*46;c.save();c.translate(x,y);c.rotate(r.random()*360+t*(r.random()-.5)*200);c.scale(1,max(.2,abs(math.cos(t*(1.5+r.random()*2)+k))));R=skia.Rect.MakeXYWH(-l/2,-l*.26,l,l*.52);c.drawRect(R,P(cor_));c.drawRect(skia.Rect.MakeXYWH(-l*.42,-l*.19,l*.84,l*.38),P('#3f6b45',.7,3));c.drawRect(R,P(TINTA,1,5));c.restore()
def riscado(c,t,t0,x0,y0,x1,y1,esp=26,h=VERM,d=.18):
    g=sai(pr(t,t0,d))
    if g>0: p=[(mix(x0,mix(x0,x1,g),z),mix(y0,mix(y0,y1,g),z)+math.sin(z*9)*6) for z in np.linspace(0,1,16)];linha_tinta(c,p,esp+16);linha_tinta(c,p,esp,h)
def visto(c,t,t0,x,y,s=1.,ok=True):
    """Certo verde ou X vermelho que salta."""
    if t<t0: return
    z=max(.01,mola(t-t0,3,8))*s;c.save();c.translate(x,y);c.scale(z,z);L=[[(-44,-4),(-28,16),(-10,36),(14,0),(40,-36),(62,-58)]] if ok else [[(-48,-48),(-16,-16),(16,16),(48,48)],[(48,-48),(16,-16),(-16,16),(-48,48)]]
    for p in L: linha_tinta(c,p,44)
    for p in L: linha_tinta(c,p,26,'#5fc58d' if ok else VERM)
    c.restore()
# ---------------------------------------------------------------- transições extras
def _tr_cruza(c,t,u,nome,esp=False):
    """Uma figura enorme atravessa a tela e leva a cena junto."""
    i=img(nome);w=2700*max(1,i.width()/i.height()*.8);x=mix(-w*.62,W+w*.62,u);x=W-x if esp else x
    for k in range(7): c.drawCircle(x+(-1 if not esp else 1)*(k-3)*210,H*.62+math.sin(k*2+t*9)*420,420,P(TINTA));
    for k in range(7): c.drawCircle(x+(-1 if not esp else 1)*(k-3)*210,H*.62+math.sin(k*2+t*9)*420,404,P('#d9b98a'))
    for k in range(5): c.drawCircle(x+(k-2)*240,H*.20,380,P(TINTA));c.drawCircle(x+(k-2)*240,H*.20,366,P('#d9b98a'))
    figura(c,nome,x,H*.5,w*.72,math.sin(t*30)*2,esp=esp);velocidade(c,t,1-abs(u*2-1))
def _tr_agua(c,t,u): y=mix(H+200,-260,sai(u*2)) if u<.5 else -260;ate=H+300 if u<.5 else mix(H+300,-400,entra(u*2-1));agua(c,t*1.6,y,'#27425c',1.,am=34,ate=ate) if u<.5 else _desce(c,t,ate)
def _desce(c,t,y): p=[(x,y+math.sin(x*.011+t*5)*34+math.sin(x*.023-t*4)*15) for x in range(-200,W+241,40)];q=poli([(-200,-900)]+p+[(W+240,-900)]);c.drawPath(q,P('#27425c'));l=poli(p,False);c.drawPath(l,P(TINTA,1,16));c.drawPath(l,P('#8fb3bf',1,8))
def _tr_iris(c,t,u,x=W/2,y=800):
    r=mix(1500,0,sai(u*2)) if u<.5 else mix(0,1500,entra(u*2-1)**.7);q=skia.Path();q.addRect(skia.Rect.MakeLTRB(-50,-50,W+50,H+50));q.addCircle(x,y,max(1,r));q.setFillType(skia.PathFillType.kEvenOdd);c.drawPath(q,P('#120818'));c.drawCircle(x,y,max(1,r),P(AMBAR,1,18));c.drawCircle(x,y,max(1,r)+12,P(TINTA,1,10))
def _tr_rasga(c,t,u,cena):
    """A cena velha é rasgada ao meio como papel."""
    q=entra(cl(u));z=sorte(7);ps=[(W/2+(z.random()-.5)*120,yy) for yy in np.linspace(-60,H+60,22)]
    for l in(-1,1): c.save();c.translate(l*q*900,q*q*500);c.rotate(l*q*16);pa=poli(ps+[(W/2+l*900,H+60),(W/2+l*900,-60)]);c.save();c.clipPath(pa,True);cena(c);c.restore();b=poli(ps,False);c.drawPath(b,P('#f6efdd',1,26));c.drawPath(b,P(TINTA,1,7));c.restore()
SOM_TR={'fumaca':[(-.35,'fumaca',1)],'papeis':[(-.3,'papel',1.4),(-.25,'whoosh_g',.7)],'chicote':[(-.18,'whoosh',.9)],'chicoteV':[(-.18,'whoosh',.9)],'zoom':[(-.18,'whoosh',.9)],'grade':[(-.05,'ferro',1)],'cruza':[(-.3,'whoosh_g',1),(-.1,'baque',.6)],'agua':[(-.35,'agua',1)],'iris':[(-.3,'whoosh_g',.7)],'rasga':[(0,'rasgo',1.5)],'estouro':[(-.2,'estouro',1)]}
def monta(g):
    """Recebe o globals() do episódio e devolve quadro(c,t)."""
    CENAS,TRANS,F,SONS=g['CENAS'],g['TRANS'],g['F'],g['SONS'];AM,VE=g.get('AMAR',()),g.get('VERMS',())
    for x in TRANS: SONS+=[(x[0]+d,n,v) for d,n,v in SOM_TR.get(x[1],[])]
    def cena(c,t,tt,quem=None): a,b,f=quem or next(x for x in CENAS if x[0]<=t<x[1]);c.save();f(c,tt);c.restore()
    def quadro(c,t):
        c.clear(cor('#120818'));tr=next((x for x in TRANS if x[2] and(abs(t-x[0])<x[2]/2 if x[1]!='rasga' else 0<=t-x[0]<x[2])),None)
        if tr is None: cena(c,t,t)
        else:
            a,k,d=tr[:3];ex=tr[3:];u=(t-a)/d+.5;v=1-abs(u*2-1)
            if k in('chicote','chicoteV'): e=(entra(u*2)*-1.0) if u<.5 else (1-sai(u*2-1));c.save();c.translate(*((e*W*1.05,0) if k=='chicote' else (0,e*H*1.05)));cena(c,t,t);c.restore();velocidade(c,t,v*1.1,0 if k=='chicote' else 90)
            elif k=='zoom': z=1+entra(u*2)*.9 if u<.5 else 1.5-.5*sai(u*2-1);c.save();c.translate(W/2,H*.42);c.scale(z,z);c.translate(-W/2,-H*.42);cena(c,t,t);c.restore();raios(c,t,W/2,H*.42,v,r0=300)
            elif k=='rasga': cena(c,t,t);i=next(j for j,x in enumerate(CENAS) if x[0]<=t<x[1]);_tr_rasga(c,t,(t-a)/d,lambda q:cena(q,a-.02,a-.02,CENAS[i-1]))
            else:
                cena(c,t,t)
                if k=='cruza': _tr_cruza(c,t,u,*ex)
                elif k=='agua': _tr_agua(c,t,u)
                elif k=='iris': _tr_iris(c,t,u,*ex)
                elif k=='grade':
                    for i in range(7): X=77+i*154;q=quique(cl(u*2-i*.03)) if u<.5 else 1;y=mix(-2100,0,q)+(entra(cl(u*2-1))*2200 if u>=.5 else 0);grade(c,-50,2000,[X],156,dy=y)
                else: TR[k](c,u)
        acabamento(c,t);legenda(c,t,F,AM,VE)
    return quadro
def bala(c,x,y,l,rot=0,a=1.):
    """Cartucho de latão."""
    c.save();c.translate(x,y);c.rotate(rot);q=skia.Path();q.moveTo(-l*.5,-l*.15);q.lineTo(l*.18,-l*.15);q.quadTo(l*.48,-l*.12,l*.55,0);q.quadTo(l*.48,l*.12,l*.18,l*.15);q.lineTo(-l*.5,l*.15);q.close();c.drawPath(q,P('#d6a84b',a));c.save();c.clipPath(q,True);c.drawRect(skia.Rect.MakeLTRB(l*.18,-l,l,l),P('#b4593a',a));c.drawRect(skia.Rect.MakeLTRB(-l,l*.04,l,l),P('#000000',.16*a));c.restore();c.drawPath(q,P(TINTA,a,max(3,l*.07)));c.drawLine(-l*.38,-l*.15,-l*.38,l*.15,P(TINTA,a,max(2,l*.045)));c.restore()
def chuva_balas(c,t,t0,n=40,s=1,l=(54,92),area=(0,W),chao=1330):
    """Cartuchos que caem, quicam e ficam no chão."""
    r=sorte(s,n)
    for k in range(n):
        u=t-t0-k*.05;x=mix(*area,r.random());L_=mix(*l,r.random());g=r.random()*360;ch=chao-r.random()*130
        if u>0: q=min(1,u/.5);y=mix(-120,ch,quique(q));bala(c,x+u*0,y,L_,g+(1-q)*500)
@functools.lru_cache(64)
def cedula(valor,nome='',w=900,h_='#b9d69a',t_='#2c4f33',prop=.5):
    """Cédula fictícia com qualquer valor. O valor é texto do código e encolhe para caber."""
    h=int(w*prop);e=w/640;HH=640*prop
    def f(c):
        c.scale(e,e);r=skia.Rect.MakeXYWH(5,5,630,HH-10);c.drawRect(r,P(h_));q=skia.Path();q.addRect(r);hachura(c,q,35,10,t_,.13,2);c.drawRect(skia.Rect.MakeXYWH(22,22,596,HH-44),P(t_,1,5));c.drawRect(skia.Rect.MakeXYWH(32,32,576,HH-64),P(t_,.6,2));m=HH/2
        for k in range(18): c.save();c.translate(320,m);c.rotate(k*10);c.drawOval(skia.Rect.MakeXYWH(-230,-HH*.17,460,HH*.34),P(t_,.24,2));c.restore()
        for x,y in((66,62),(574,62),(66,HH-62),(574,HH-62)): c.drawCircle(x,y,24,P('#eef0d8'));c.drawCircle(x,y,24,P(t_,1,4));z=poli([(x+math.cos(v*math.pi/5-math.pi/2)*(17 if v%2==0 else 7),y+math.sin(v*math.pi/5-math.pi/2)*(17 if v%2==0 else 7)) for v in range(10)]);c.drawPath(z,P(t_))
        s=min(112,112*500/larg(valor,112));texto(c,valor,320,m+s*.36-(18 if nome else 0),s,t_,borda=s*.16,hb='#eef0d8')
        if nome: s2=min(44,44*430/larg(nome,44));texto(c,nome,320,m+s*.36+34,s2,t_)
        c.drawRect(r,P(TINTA,1,9))
    return pintado(w,h,f)
def zeros(c,t,t0,lider,n,x,y,s=84,col=10,cad=.05,h='#ffd257',passo=None):
    """Número comprido que cai dígito por dígito numa grade: `lider` seguido de n zeros."""
    D=list(lider)+['0']*n;cw=s*.80;ln=s*1.10
    for i,d in enumerate(D):
        u=t-t0-i*cad
        if u>0: k=mix(2.4,1,entra(pr(t,t0+i*cad,.12)))-balanco(u-.12,5,10)*.12;l,q=divmod(i,col);X=x+(q-(col-1)/2)*cw;Y=y+l*ln;c.save();c.translate(X,Y);c.scale(k,k);texto(c,d,0,s*.36,s,VERM if i<len(lider) else h,borda=s*.24,sombra=7);c.restore()
def cofre(c,t,x,y,w,abre=0.):
    """Cofre de ferro visto de frente; abre=1 mostra o vazio."""
    h=w*.94;c.save();c.translate(x,y-h/2);r=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w/2,-h/2,w,h),22,22);c.save();c.translate(16,12);c.drawRRect(r,P('#120818',.45));c.restore();c.drawRRect(r,P('#4b4654'));c.drawRRect(r,P(TINTA,1,14));i=skia.Rect.MakeXYWH(-w*.38,-h*.37,w*.76,h*.74);c.drawRect(i,P('#150a1c'));c.drawRect(i,P(TINTA,1,10));c.drawLine(-w*.38,h*.04,w*.38,h*.04,P('#3a3344',1,14));c.drawLine(-w*.38,h*.04,w*.38,h*.04,P(TINTA,1,4))
    for s,p in((60,(w*.38,-h*.37)),(48,(w*.38,-h*.37))):
        for a in(95,130,165): g=math.radians(a);linha_tinta(c,[(p[0],p[1]),(p[0]+math.cos(g)*s*2.2,p[1]+math.sin(g)*s*2.2)],3,CREME,.6)
    for k in range(3): u=t*1.7+k*2.1;X,Y=math.sin(u)*w*.22+math.sin(u*2.3)*w*.07,-h*.10+math.cos(u*1.3)*h*.16;b=abs(math.sin(t*22+k));[c.drawOval(skia.Rect.MakeXYWH(X+(0 if l>0 else -26*b),Y-15,26*b+2,24),P(CREME)) for l in(-1,1)];c.drawLine(X,Y-12,X,Y+12,P(TINTA,1,6))
    d=mix(1,.16,abre);c.save();c.translate(-w*.40,0);c.scale(d,1);p=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(0,-h*.40,w*.80,h*.80),14,14);c.drawRRect(p,P('#6f6a78'));q=skia.Path();q.addRRect(p);hachura(c,q,-32,15,TINTA,.16,2.5);c.drawRRect(p,P(TINTA,1,12));c.drawCircle(w*.40,0,w*.16,P('#d6a84b'));c.drawCircle(w*.40,0,w*.16,P(TINTA,1,10))
    for a in range(4): g=a*math.pi/2+t*.0+abre*5;c.drawLine(w*.40,0,w*.40+math.cos(g)*w*.22,math.sin(g)*w*.22,P(TINTA,1,20));c.drawLine(w*.40,0,w*.40+math.cos(g)*w*.22,math.sin(g)*w*.22,P('#d6a84b',1,10))
    c.restore();c.restore()
def parapeito(c,y=1400,topo='#a5622f',frente='#6d2f26'):
    """Amurada de madeira em primeiro plano (navio antigo): esconde o corte do personagem."""
    r=sorte(44);c.drawRect(skia.Rect.MakeLTRB(-500,y+40,W+500,H+700),P(frente))
    for l in range(8):
        yy=y+96+l*92;c.drawLine(-500,yy,W+500,yy+(r.random()-.5)*6,P(TINTA,.9,7))
        for j in range(7): x=-420+j*270+(l%2)*130+r.random()*50;linha_tinta(c,[(x+z*24,yy-44+math.sin(z*.9+j)*6) for z in range(8)],5,a=.5)
        for j in range(5): c.drawCircle(-300+j*400+(l%2)*200,yy-46,8,P(TINTA,.85))
    c.drawRect(skia.Rect.MakeLTRB(-500,y+40,W+500,y+72),P('#000000',.35));q=skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-500,y-16,W+500,y+44),20,20);c.drawRRect(q,P(topo));c.drawLine(-500,y-2,W+500,y-2,P('#f0c27a',.8,8));c.drawRRect(q,P(TINTA,1,9))
