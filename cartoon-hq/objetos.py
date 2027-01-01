"""Objetos de cena desenhados por código no mesmo traço: nota que ondula, contrato que desenrola, balão, grade, moeda, castelo de notas, envelope."""
from motor import *
from efeitos import _tufo,baque,FUM
from numeros import serrilha
@functools.lru_cache(64)
def nota(serie='',w=640,marca=None,h_=NOTA):
    """Cédula fictícia de desenho (não copia a original). O número de série é texto do código."""
    h=int(w*.5);e=w/640
    def f(c):
        c.scale(e,e);r=skia.Rect.MakeXYWH(5,5,630,310);c.drawRect(r,P(h_));q=skia.Path();q.addRect(r);hachura(c,q,35,10,'#5d8a4f',.20,2);c.drawRect(skia.Rect.MakeXYWH(24,24,592,272),P('#3f6b45',1,5));c.drawRect(skia.Rect.MakeXYWH(34,34,572,252),P('#3f6b45',.6,2))
        for k in range(18): c.save();c.translate(320,160);c.rotate(k*10);c.drawOval(skia.Rect.MakeXYWH(-168,-52,336,104),P('#3f6b45',.28,2));c.restore()
        for x in(96,544):
            c.drawCircle(x,92,40,P('#e4eccd'));c.drawCircle(x,92,40,P('#3f6b45',1,4));texto(c,'500',x,105,34,'#2c4f33')
        c.drawOval(skia.Rect.MakeXYWH(232,62,176,176),P('#e4eccd'));c.drawOval(skia.Rect.MakeXYWH(232,62,176,176),P('#2c4f33',1,5))
        # caravela genérica
        c.drawPath(poli([(262,186),(378,186),(362,212),(280,212)]),P('#2c4f33'));c.drawLine(320,186,320,92,P('#2c4f33',1,5));c.drawPath(poli([(324,98),(372,172),(324,172)]),P('#f4ecd6'));c.drawPath(poli([(324,98),(372,172),(324,172)]),P('#2c4f33',1,4));c.drawPath(poli([(316,106),(272,172),(316,172)]),P('#f4ecd6'));c.drawPath(poli([(316,106),(272,172),(316,172)]),P('#2c4f33',1,4))
        texto(c,'500 ESCUDOS',320,274,30,'#2c4f33')
        if serie: texto(c,serie,130,206,31,'#a3203c',n='ArchivoBlack');texto(c,serie,510,206,31,'#a3203c')
        c.drawRect(r,P(TINTA,1,9))
    return pintado(w,h,f)
def tecido(c,i,x,y,w,rot=0,fase=0.,onda=.10,sx=1.,sy=1.,a=1.,som=True,nx=10):
    """Papel que ondula de verdade (malha), com luz e sombra na dobra."""
    h=w*i.height()/i.width();V=[];Tx=[];C=[]
    for r in(0,1):
        for k in range(nx+1):
            u=k/nx;z=math.sin(u*4.2+fase)*onda*w;V.append(skia.Point((u-.5)*w*(1-abs(onda)*.35),(r-.5)*h+z));Tx.append(skia.Point(u*i.width(),r*i.height()));g=int(cl(228+math.cos(u*4.2+fase)*onda*420,120,255));C.append(skia.Color(g,g,g,255))
    I=[]
    for k in range(nx): I+=[k,k+1,k+nx+1,k+1,k+nx+2,k+nx+1]
    c.save();c.translate(x,y);c.rotate(rot);c.scale(sx if abs(sx)>.06 else .06,sy if abs(sy)>.06 else .06);vt=skia.Vertices(skia.Vertices.kTriangles_VertexMode,V,Tx,C,I);sh=i.makeShader(skia.TileMode.kClamp,skia.TileMode.kClamp,LIN)
    if som: c.save();c.translate(12,16);c.drawVertices(vt,skia.Paint(Shader=sh,ColorFilter=skia.ColorFilters.Blend(cor('#120818'),skia.BlendMode.kSrcIn),Alphaf=.35*a));c.restore()
    c.drawVertices(vt,skia.Paint(Shader=sh,Alphaf=a),skia.BlendMode.kModulate);c.restore()
def chuva_notas(c,t,t0,n=22,t1=None,s=1,w=(150,330),v=(420,900),area=(-60,W+60)):
    r=sorte(s,n)
    for k in range(n):
        vv=mix(*v,r.random());x=mix(*area,r.random());d=r.random()*2.2;q=t-t0-d;ww=mix(*w,r.random());f=r.random()*6
        if t1 is not None and q>t1-t0-d+2.4: continue
        y=-200+q*vv
        if t1 is None: y=(y+200)%(H+500)-200 if q>0 else -300
        if q<=0 or y>H+200 or(t1 is not None and t-q*0>t1 and y<-150): continue
        tecido(c,nota('',320),x+math.sin(q*2.2+f)*80,y,ww,math.sin(q*1.9+f)*38,q*6+f,.11,math.cos(q*1.6+f))
def grade(c,y0,y1,xs,esp=34,dx=0,dy=0):
    for x in xs:
        r=skia.Rect.MakeLTRB(x-esp/2+dx,y0+dy,x+esp/2+dx,y1+dy);c.drawRect(r,skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(r.left(),0),skia.Point(r.right(),0)],[cor('#c9a85c'),cor('#6d6878'),cor('#3a3544'),cor('#241f2c')],[0,.25,.7,1])));c.drawRect(r,P(TINTA,1,8))
        for k in range(int((y1-y0)/170)): yy=y0+dy+60+k*170+((x*7)%90);c.drawLine(x-esp*.2,yy,x-esp*.2,yy+46,P(TINTA,.5,3))
def balao(c,t,t0,linhas,x,y,w,h,bico,t1=None,bg='#fbf6e9',fg=TINTA,treme=0):
    """Balão de fala: estica com mola; as palavras entram no tempo em que são ditas. linhas=[[(instante,'palavra'),...],...]"""
    if t<t0 or(t1 is not None and t>t1+.18): return
    k=mola(t-t0,2.4,11)*(1-entra(pr(t,t1,.18)) if t1 is not None else 1);c.save();c.translate(*bico);c.scale(max(.01,k),max(.01,k));c.rotate(math.sin(t*2)*.8);c.translate(-bico[0],-bico[1])
    if treme: q=sorte(int(t*16));c.translate((q.random()-.5)*treme,(q.random()-.5)*treme)
    pt=skia.Path();
    if treme: pt=poli([(x+math.cos(i*math.pi/14)*w*.60*(1.05 if i%2 else .88),y+math.sin(i*math.pi/14)*h*.72*(1.10 if i%2 else .86)) for i in range(28)])
    else: pt.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x-w/2,y-h/2,w,h),h*.42,h*.42))
    ax=cl(bico[0],x-w*.25,x+w*.25);sy=1 if bico[1]>y else -1;rab=poli([(ax-34,y+sy*h*.40),(ax+34,y+sy*h*.40),bico]);pt=skia.Op(pt,rab,skia.PathOp.kUnion_PathOp) or pt
    c.save();c.translate(10,13);c.drawPath(pt,P('#120818',.45));c.restore();c.drawPath(pt,P(bg));c.drawPath(pt,P(TINTA,1,8))
    n=len(linhas);s=min(h*.74/n/1.05,*(w*.84/max(1,larg(' '.join(p for _,p in l),100))*100 for l in linhas))
    for i,l in enumerate(linhas):
        xx=x-larg(' '.join(p for _,p in l),s)/2;yy=y+(i-(n-1)/2)*s*1.08+s*.36
        for tp,p in l:
            ww=larg(p,s)
            if t>=tp: z=1+balanco(t-tp,4,11)*.22;c.save();c.translate(xx+ww/2,yy);c.scale(z,z);texto(c,p,0,0,s,fg);c.restore()
            xx+=ww+larg(' ',s)
    c.restore()
def moeda(c,x,y,r,g=0,h='#e9bd5b'):
    k=math.cos(g);k=k if abs(k)>.1 else .1;c.save();c.translate(x,y);c.scale(k,1);c.drawCircle(0,0,r,P(h));c.drawCircle(0,0,r,P(TINTA,1,max(4,r*.14)));c.drawCircle(0,0,r*.68,P('#8a6420',1,max(2,r*.07)));texto(c,'$',0,r*.36,r,'#8a6420');c.restore()
def castelo(andares=4,l=210,x=540,base=1180):
    """Castelo de cartas feito de notas: devolve [(x,y,rot,ordem)]."""
    o=[];al=l*.86;k=0
    for a in range(andares):
        n=andares-a;yb=base-a*al
        for i in range(n):
            cx=x+(i-(n-1)/2)*l*.98
            for s in(-1,1): o.append((cx+s*l*.24,yb-al*.47,s*-27+ (90 if 0 else 0),k));k+=1
        for i in range(n-1): o.append((x+(i-(n-2)/2)*l*.98,yb-al*.97,90,k));k+=1
    return o
def folha(c,x,y,w,h,rot=0,abre=1.,bg=PAPEL,f=None,s=4,rolo=True):
    """Folha de papel que se desenrola de cima para baixo; f(c) desenha o conteúdo em coordenadas (0..w, 0..h)."""
    hh=h*abre;c.save();c.translate(x,y);c.rotate(rot);c.translate(-w/2,-h/2);r=sorte(s);b=[(0,0)]+[(w*u,(r.random()-.5)*8) for u in np.linspace(.1,.9,8)]+[(w,0),(w,hh),(0,hh)];q=poli(b);c.save();c.translate(14,16);c.drawPath(q,P('#120818',.45));c.restore();c.drawPath(q,P(bg));hachura(c,q,-28,17,'#8d8577',.12,2.5);c.save();c.clipPath(q,True)
    if f: f(c)
    c.restore();c.drawPath(q,P(TINTA,1,8))
    if rolo and abre<1: rr=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-14,hh-26,w+28,58),28,28);c.drawRRect(rr,P('#ddd3bd'));c.drawRRect(rr,P(TINTA,1,8));c.drawLine(10,hh+10,w-10,hh+10,P(TINTA,.5,4))
    c.restore()
def rabisco(w,h):
    """Assinatura inventada: uma linha só, para ser escrita no tempo da palavra."""
    u=np.linspace(0,1,150);x=u*w+np.sin(u*34)*w*.035;y=-np.sin(u*34+.6)*h*.42*(1-.55*u)-np.sin(u*7)*h*.16;x=np.r_[x,np.linspace(w,w*.12,30)];y=np.r_[y,h*.42+np.sin(np.linspace(0,3,30))*-h*.12];return np.stack([x,y],1)
def carimbo(c,t,t0,tx,x,y,s=64,rot=-12,h=VERM,a=.92,sub=''):
    """Marca de carimbo que aparece com a batida; tinta falhada."""
    if t<t0: return
    u=pr(t,t0,.1);k=mix(1.5,1,u);w=larg(tx,s)+s*.8;hh=s*(1.5 if not sub else 2.1);c.saveLayerAlpha(None,int(255*a*u));c.translate(x,y);c.rotate(rot);c.scale(k,k);r=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w/2,-hh/2,w,hh),12,12);c.drawRRect(r,P(h,1,s*.11));c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w/2+s*.16,-hh/2+s*.16,w-s*.32,hh-s*.32),8,8),P(h,1,s*.045));texto(c,tx,0,s*.36-(s*.3 if sub else 0),s,h)
    if sub: texto(c,sub,0,s*.8,s*.36,h)
    z=sorte(len(tx),5)
    for _ in range(70): c.drawCircle((z.random()-.5)*w*1.05,(z.random()-.5)*hh*1.1,1+z.random()*s*.055,skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kClear))
    c.restore()
def ondas(c,t,y,n=3,cores=('#3b2350','#2f1a44','#241238'),s=1):
    for k in range(n):
        yy=y+k*95;v=(60+50*k)*(1 if k%2 else -1);p=[(x,yy+math.sin((x+t*v)/120+k*1.3)*20+math.sin((x-t*v*.6)/57+k)*7) for x in range(-500,W+520,24)];q=poli(p+[(W+500,H+500),(-500,H+500)]);c.drawPath(q,P(cores[k%len(cores)]));linha_tinta(c,p,9)
        for i in range(-2,6): xx=(i*260+t*v*.8+k*90)%(W+600)-300;linha_tinta(c,[(xx+j*16,yy+52+math.sin(j*.7)*7+math.sin(t*2+i)*6) for j in range(8)],6,'#a79bab',.55)
def mureta(c,y=1225,topo='#b7a6b4',frente='#5b3a5a'):
    """Muro de pedra em primeiro plano: esconde o corte do personagem e dá a área calma da legenda."""
    r=sorte(21);q=skia.Rect.MakeLTRB(-400,y+58,W+400,H+500);c.drawRect(q,P(frente))
    for l in range(7):
        yy=y+58+l*118;c.drawLine(-400,yy,W+400,yy+(r.random()-.5)*8,P(TINTA,.85,6));x=-400+(l%2)*130
        while x<W+400: x+=230+r.random()*70;c.drawLine(x,yy,x+(r.random()-.5)*10,yy+118,P(TINTA,.85,5));[c.drawLine(x-40-k*13,yy+96,x-22-k*13,yy+112,P(TINTA,.35,3)) for k in range(5)]
    c.drawRect(skia.Rect.MakeLTRB(-400,y+58,W+400,y+86),P('#000000',.35));t=skia.Rect.MakeLTRB(-400,y,W+400,y+60);c.drawRect(t,P(topo));c.drawRect(skia.Rect.MakeLTRB(-400,y,W+400,y+14),P('#f0d9a8',.8));c.drawRect(t,P(TINTA,1,8));x=-330
    while x<W+400: x+=300+r.random()*90;c.drawLine(x,y+4,x+8,y+58,P(TINTA,.9,5));linha_tinta(c,[(x-150+k*12,y+30+math.sin(k)*3) for k in range(6)],4,a=.5)
    c.drawRect(skia.Rect.MakeLTRB(-400,y+300,W+400,H+500),skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0,y+250),skia.Point(0,H)],[cor('#1a0b22',0),cor('#1a0b22',.75)])))
def amurada(c,t,dy=0,y=1150):
    """Convés do navio em primeiro plano: corrimão, colunas, boia e tábuas."""
    c.save();c.translate(0,dy);r=sorte(5);c.drawRect(skia.Rect.MakeLTRB(-400,y+104,W+400,H+600),P('#6d2f26'))
    for k in range(12):
        yy=y+104+k*74;c.drawLine(-400,yy,W+400,yy,P(TINTA,.9,6))
        for j in range(9): x=-380+j*210+(k%2)*100+r.random()*30;linha_tinta(c,[(x+z*26,yy+24+math.sin(z+j)*5) for z in range(6)],4,a=.45)
    c.drawRect(skia.Rect.MakeLTRB(-400,y+104,W+400,y+134),P('#000000',.35))
    for x in range(-240,W+400,270): q=skia.Rect.MakeXYWH(x-15,y,30,112);c.drawRect(q,P('#efe9dc'));c.drawRect(skia.Rect.MakeXYWH(x+3,y,12,112),P('#8c8794',.6));c.drawRect(q,P(TINTA,1,7))
    for yy,e in((y,34),(y+58,18)): q=skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-400,yy-e/2,W+400,yy+e/2),e/2,e/2);c.drawRRect(q,P('#efe9dc' if e<30 else '#b5773f'));c.drawLine(-400,yy-e*.18,W+400,yy-e*.18,P('#ffffff',.5,4));c.drawRRect(q,P(TINTA,1,8))
    c.translate(905,y+34);c.rotate(math.sin(t*1.9)*6);c.scale(.82,.82);c.drawCircle(0,0,84,P(TINTA,1,62));c.drawCircle(0,0,84,P('#f4ecd6',1,46))
    for a in range(0,360,90): c.drawArc(skia.Rect.MakeXYWH(-84,-84,168,168),a+20,42,False,skia.Paint(AntiAlias=True,Color=cor(VERM),Style=skia.Paint.kStroke_Style,StrokeWidth=46))
    c.drawCircle(0,0,61,P(TINTA,1,6));c.drawCircle(0,0,107,P(TINTA,1,6));c.restore()

def _roda(c,cx,cy,rx,ry,inc,ang,n=6,esp=.15):
    c.save();c.translate(cx,cy);c.rotate(inc);c.scale(rx/100,ry/100);p=skia.Path();p.addCircle(0,0,100);c.save();c.clipPath(p,True);c.drawCircle(0,0,100,P('#221a2b'))
    for k in range(n):
        c.save();c.rotate(ang+k*360/n);q=poli([(-100*esp,0),(-100*esp*.6,-104),(100*esp*.6,-104),(100*esp,0)]);c.drawPath(q,P('#5f6679'));c.drawRect(skia.Rect.MakeLTRB(100*esp*.1,-104,100*esp*.5,0),P('#3d4355'));c.drawPath(q,P(TINTA,1,6));c.restore()
    c.restore();c.drawCircle(0,0,27,P('#5f6679'));c.drawCircle(0,0,27,P(TINTA,1,6));c.drawCircle(0,0,15,P('#d89a3c'));c.drawCircle(0,0,15,P(TINTA,1,5));c.drawLine(-7,0,7,0,P(TINTA,1,4));c.drawCircle(0,0,100,P(TINTA,1,5));c.restore()
def prensa(c,t,x,y,w,vel=420,rot=0):
    """Prensa com os volantes girando de verdade. (x,y) = meio da base."""
    i=img('prensa');k=w/i.width();figura(c,i,x,y,w,rot,ay=1);c.save();c.translate(x,y);c.rotate(rot);c.scale(k,k);c.translate(-i.width()/2,-i.height());_roda(c,550,221,109,181,-7,t*vel,6);_roda(c,766,523,62,97,-6,-t*vel*1.6,6,.12);c.restore()
def mao(c,n,x,y,w,rot=0,ax=.5,ay=1.,L=1400):
    """Mão que entra de fora do quadro: prolonga a manga até sair da tela (a arte termina no punho)."""
    i=img(n);h=w*i.height()/i.width();c.save();c.translate(x,y);c.rotate(rot);c.translate(-w*ax,-h*ay)
    if n=='mao_lupa': a,b,d,hh=(w*-.04,h*.985),(w*.60,h*.985),(-L*.62,L),'#2c3f66'
    else: a,b,d,hh=(w*.645,h*.985),(w*.985,h*.63),(L,L*.95),'#0b8a55'
    q=poli([a,b,(b[0]+d[0],b[1]+d[1]),(a[0]+d[0],a[1]+d[1])]);c.save();c.translate(12,14);c.drawPath(q,P('#120818',.4));c.restore();c.drawPath(q,P(hh));c.save();c.clipPath(q,True);hachura(c,q,20,26,TINTA,.28,4);c.drawPath(poli([b,(b[0]+d[0],b[1]+d[1]),(b[0]+d[0]-w*.16,b[1]+d[1]+w*.05),(b[0]-w*.16,b[1]+w*.05)]),P('#000000',.28));c.restore();c.drawPath(q,P(TINTA,1,9))
    c.drawImageRect(i,skia.Rect.MakeWH(w,h),LIN);c.restore()
