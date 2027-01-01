"""Números e etiquetas com peso de objeto: entram caindo, batendo ou puxados por corrente; giram dígito a dígito; saem rasgados, arrancados ou estourados.
O texto é sempre tipografia desenhada pelo código. Nenhum número vem de gerador de imagem."""
from motor import *
EST={'amarela':('#e0b548',TINTA),'vermelha':(VERM,'#fff6e6'),'branca':(PAPEL,TINTA),'verde':('#5fc58d',TINTA),'azul':(AZUL,'#fff6e6')}
def serrilha(w,h,am=7,ps=17,s=1):
    r=sorte(s);p=[]
    def lado(x0,y0,x1,y1):
        L=math.hypot(x1-x0,y1-y0);n=max(2,int(L/ps));nx,ny=(y1-y0)/L,-(x1-x0)/L
        for i in range(n): u=i/n;d=(am if i%2 else -am*.35)*(.75+.5*r.random());p.append((x0+(x1-x0)*u+nx*d,y0+(y1-y0)*u+ny*d))
    a,b=w/2,h/2;lado(-a,-b,a,-b);lado(a,-b,a,b);lado(a,b,-a,b);lado(-a,b,-a,-b);return poli(p)
@functools.lru_cache(256)
def _etq(tx,s,estilo,pre,pos,topo):
    bg,fg=EST[estilo];wa=larg(pre,s*.5) if pre else 0;wb=larg(tx,s);wc=larg(pos,s*.5) if pos else 0;g=s*.12;tw=wa+wb+wc+g*(bool(pre)+bool(pos));w=max(tw,larg(topo,s*.42) if topo else 0)+s*.72;h=s*(1.28 if not topo else 1.75);m=40
    def f(c):
        c.translate(w/2+m,h/2+m);q=serrilha(w,h,max(5,s*.07),max(13,s*.15),len(tx)+int(s));c.save();c.translate(9,11);c.drawPath(q,P('#120818',.55));c.restore();c.drawPath(q,P(bg));hachura(c,q,-32,max(9,s*.11),'#ffffff' if estilo=='vermelha' else '#7a5310' if estilo=='amarela' else '#8d8577',.13,2.5)
        c.save();c.clipPath(q,True);c.drawRect(skia.Rect.MakeLTRB(-w,h*.5-s*.13,w,h),P('#000000',.13));c.restore();c.drawPath(q,P(TINTA,1,max(5,s*.06)))
        x=-tw/2;y=s*.36+(s*.24 if topo else 0);bd=s*.09 if estilo in('vermelha','azul') else 0
        if topo: texto(c,topo,0,-h/2+s*.55,s*.42,fg)
        if pre: texto(c,pre,x,y-s*.24,s*.5,fg,'e',borda=bd*.7);x+=wa+g
        texto(c,tx,x,y,s,fg,'e',borda=bd);x+=wb+g
        if pos: texto(c,pos,x,y,s*.5,fg,'e',borda=bd*.7)
    return pintado(w+2*m,h+2*m,f),w,h
def etiqueta(c,t,tx,x,y,s=90,estilo='amarela',t0=0,t1=None,entra_='cai',sai_='arranca',rot=-3,pre='',pos='',topo='',mov=True):
    """entra_: cai | lado | carimbo | salta.  sai_: arranca | rasga | cai | encolhe."""
    if t<t0 or(t1 is not None and t>t1+.7): return
    i,w,h=_etq(tx,s,estilo,pre,pos,topo);u=t-t0;dx=dy=0;r=rot;sx=sy=1.;a=1
    if entra_=='cai': q=pr(t,t0,.26);dy=-(1-entra(q))*900;r+=(1-q)*14+balanco(u-.26,2.6,7)*7;k=balanco(u-.26,5,11)*.22;sx,sy=1+k,1-k
    elif entra_=='lado': q=volta(pr(t,t0,.34),1.4);dx=(1-q)*1100*(1 if x>W/2 else -1);r+=(1-q)*10;k=.25*(1-pr(t,t0,.34));sx=1+k
    elif entra_=='carimbo': q=pr(t,t0,.13);k=mix(2.7,1,entra(q));b=balanco(u-.13,5,10)*.12;sx=sy=k-b;a=cl(q*3)
    else: k=mola(u,2.7,7.5);sx=sy=max(.01,k);r+=(1-pr(t,t0,.4))*-16
    if mov: r+=math.sin(t*2.1+x*.01)*.8;dy+=math.sin(t*1.7+y*.01)*2.5
    if t1 is not None and t>t1:
        v=(t-t1)/.55
        if sai_=='rasga':
            if v>=1: return
            for l in(-1,1):
                c.save();c.translate(x+dx+l*v*260,y+dy+v*v*1300);c.rotate(r+l*v*48);z=sorte(3);ps=[(0+(z.random()-.5)*44,yy) for yy in np.linspace(-h,h,11)];c.clipPath(poli(ps+[(l*w*2,h),(l*w*2,-h)]),True);c.drawImageRect(i,skia.Rect.MakeXYWH(-i.width()/2,-i.height()/2,i.width(),i.height()),LIN);c.restore()
            return
        if sai_=='arranca': k=antecipa(cl(v),2.2);dx+=k*900*(1 if x>W/2 else -1);dy-=k*700;r+=k*60
        elif sai_=='cai': k=antecipa(cl(v),1.4);dy+=k*1700;r+=k*35
        else: sx=sy=max(0,1-entra(cl(v*1.6)))
    c.save();c.translate(x+dx,y+dy);c.rotate(r);c.scale(sx,sy);c.drawImageRect(i,skia.Rect.MakeXYWH(-i.width()/2,-i.height()/2,i.width(),i.height()),LIN,skia.Paint(Alphaf=a));c.restore()
def corrente(c,x0,y0,x1,y1,g=17):
    L=math.hypot(x1-x0,y1-y0);n=int(L/(g*1.5))+1;an=math.degrees(math.atan2(y1-y0,x1-x0));c.save();c.translate(x0,y0);c.rotate(an)
    for k in range(n):
        x=k*g*1.5;rr=skia.Rect.MakeXYWH(x-2,-g*.45,g*1.9,g*.9) if k%2==0 else skia.Rect.MakeXYWH(x,-g*.16,g*1.7,g*.32);q=skia.RRect.MakeRectXY(rr,g*.45,g*.45);c.drawRRect(q,P(TINTA,1,10));c.drawRRect(q,P('#8c8794',1,4.5))
    c.restore()
@functools.lru_cache(64)
def _placa(linhas,w,h,bg,fg,madeira):
    m=30
    def f(c):
        c.translate(m,m);r=skia.RRect.MakeRectXY(skia.Rect.MakeWH(w,h),14,14);c.save();c.translate(10,12);c.drawRRect(r,P('#120818',.5));c.restore();c.drawRRect(r,P(bg));q=skia.Path();q.addRRect(r);hachura(c,q,-30,15,'#8d8577' if not madeira else TINTA,.16,2.5);c.drawRRect(r,P(TINTA,1,8));c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(13,13,w-26,h-26),8,8),P(TINTA,.55,3))
        for x in(30,w-30): c.drawCircle(x,28,9,P('#6f6a78'));c.drawCircle(x,28,9,P(TINTA,1,3.5));c.drawLine(x-5,24,x+5,32,P(TINTA,1,3))
        tot=sum(s*1.12 for _,s in linhas);y=(h-tot)/2
        for tx,s in linhas: y+=s*1.12;texto(c,tx,w/2,y-s*.26,s,fg)
    return pintado(w+2*m,h+2*m,f)
def placa(c,t,linhas,x,y,w,h,t0,t1=None,bg=PAPEL,fg=TINTA,teto=-60,madeira=False,giro=5,desce=.5):
    """Placa pendurada em duas correntes: desce, balança como pêndulo e é puxada de volta para cima. linhas=((texto,tamanho),...)"""
    if t<t0 or(t1 is not None and t>t1+.5): return
    d=volta(pr(t,t0,desce),1.5);dy=(d-1)*(y+h+200)
    if t1 is not None and t>t1: dy-=antecipa(pr(t,t1,.45),1.8)*(y+h+220)
    an=balanco(t-t0-desce*.6,1.1,1.5)*giro+math.sin(t*1.3)*.7;c.save();c.translate(x,teto);c.rotate(an);yy=y-teto+dy
    for s in(-1,1): corrente(c,s*(w/2-30),min(-300,yy-900),s*(w/2-30),yy-h/2+26)
    i=_placa(tuple(linhas),w,h,bg,fg,madeira);c.drawImageRect(i,skia.Rect.MakeXYWH(-i.width()/2,yy-i.height()/2,i.width(),i.height()),LIN);c.restore()
def odometro(c,t,valor,x,y,casas,s=110,pontos=True,rotulo='',rot=0,esc=1.,fundo_='#1c1622'):
    """Dígitos que rolam um a um, como no painel do carro. `valor` já vem animado (float)."""
    cw,ch=s*.74,s*1.18;gr=[k for k in range(casas)];sep=s*.3;n3=(casas-1)//3 if pontos else 0;lw=larg(rotulo,s*.4)+s*.4 if rotulo else 0;tw=casas*(cw+6)+n3*sep+lw;c.save();c.translate(x,y);c.rotate(rot);c.scale(esc,esc);r=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-tw/2-24,-ch/2-22,tw+48,ch+44),20,20)
    c.save();c.translate(10,12);c.drawRRect(r,P('#120818',.5));c.restore();c.drawRRect(r,P(fundo_));c.drawRRect(r,P(TINTA,1,9));c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-tw/2-16,-ch/2-14,tw+32,ch+28),14,14),P('#7f7889',1,4));xx=-tw/2
    fr_=[valor%1]                                   # cada casa só vira quando TODAS as de baixo estão passando de 9 para 0
    for e in range(1,casas): fr_.append(fr_[-1] if int(valor/10**(e-1))%10==9 else 0.)
    for k in range(casas):
        e=casas-1-k;base=math.floor(valor/10**e+1e-9);fr=fr_[e]
        dg=int(base)%10;rc=skia.Rect.MakeXYWH(xx,-ch/2,cw,ch);c.save();c.clipRect(rc,True);c.drawRect(rc,P('#f3ecdc'))
        ap=.28 if valor<10**e and e>0 else 1
        for d,o in((dg,0),((dg+1)%10,1)): texto(c,str(d),xx+cw/2,s*.36+(o-fr)*ch,s,a=ap if d==0 else 1)
        c.drawRect(rc,skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0,-ch/2),skia.Point(0,ch/2)],[cor('#000000',.5),cor('#000000',0),cor('#000000',0),cor('#000000',.5)],[0,.25,.75,1])));c.restore();c.drawRect(rc,P(TINTA,1,4));xx+=cw+6
        if pontos and e and e%3==0: texto(c,'.',xx+sep/2-3,s*.36,s,CREME);xx+=sep
    if rotulo: texto(c,rotulo,xx+s*.24,s*.15,s*.4,AMBAR,'e')
    c.restore()
def folhinha(c,t,anos,x,y,s=1.):
    """Calendário de mesa: a folha do ano é arrancada quando o tempo passa. anos=[(instante,'1924'),...]"""
    w,h=210,190;c.save();c.translate(x,y);c.scale(s,s);c.rotate(math.sin(t*1.4)*.8-2);r=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w/2,-h/2,w,h),12,12);c.save();c.translate(8,10);c.drawRRect(r,P('#120818',.5));c.restore()
    def fl(tx): c.drawRRect(r,P(PAPEL));c.drawRect(skia.Rect.MakeXYWH(-w/2+3,-h/2+6,w-6,46),P(VERM));c.drawRRect(r,P(TINTA,1,7));c.drawLine(-w/2,-h/2+52,w/2,-h/2+52,P(TINTA,1,5));texto(c,tx,0,62,min(70,70*(w-26)/larg(tx,70)))
    k=max([i for i,(a,_) in enumerate(anos) if t>=a] or [0]);fl(anos[k][1]);u=t-anos[k][0]
    if k and u<.6: c.save();v=u/.6;c.translate(v*260,-v*120+v*v*700);c.rotate(v*80);c.scale(1,1-.5*v);fl(anos[k-1][1]);c.restore()
    for q in(-50,50): c.drawCircle(q,-h/2,11,P(TINTA));c.drawArc(skia.Rect.MakeXYWH(q-11,-h/2-26,22,34),150,240,False,P(TINTA,1,11));c.drawArc(skia.Rect.MakeXYWH(q-11,-h/2-26,22,34),150,240,False,P('#8c8794',1,5))
    c.restore()
def pilha(c,x,base,w,h,t,cor_=PAPEL,s=1,passo=11):
    """Pilha de papéis que cresce (serve de barra de gráfico)."""
    r=sorte(s);n=int(h/passo)
    if n<1: return
    pts=[];J=r.random(400)*9-4.5
    for k in range(n+1): pts.append((x-w/2+J[k],base-k*passo))
    for k in range(n,-1,-1): pts.append((x+w/2+J[k+200],base-k*passo))
    q=poli(pts);c.save();c.translate(12,0);c.drawPath(q,P('#120818',.4));c.restore();c.drawPath(q,P(cor_))
    for k in range(n): a=.55 if k%7 else .9;c.drawLine(x-w/2+J[k]+3,base-k*passo,x+w/2+J[k+200]-3,base-k*passo,P('#5d5560',a,2.2 if k%7 else 3.5))
    c.save();c.clipPath(q,True);c.drawRect(skia.Rect.MakeLTRB(x+w*.28,base-h-20,x+w,base),P('#000000',.13));c.restore();c.drawPath(q,P(TINTA,1,7))
def selo(c,t,linhas,x,y,r=150,t0=0,h='#e0b548',fg=TINTA,rot=-8):
    if t<t0: return
    q=pr(t,t0,.14);k=mix(2.6,1,entra(q))-balanco(t-t0-.14,5,10)*.12;c.save();c.translate(x,y);c.scale(k,k);p=[]
    for i in range(44): a=i/44*2*math.pi+t*.25;rr=r*(1 if i%2 else .89);p.append((math.cos(a)*rr,math.sin(a)*rr))
    pa=poli(p);c.save();c.translate(10,12);c.drawPath(pa,P('#120818',.5));c.restore();c.drawPath(pa,P(h));hachura(c,pa,-30,13,'#7a5310',.16);c.drawPath(pa,P(TINTA,1,8));c.drawCircle(0,0,r*.76,P(TINTA,.8,4));c.rotate(rot);tot=sum(s*1.05 for _,s in linhas);yy=-tot/2
    for tx,s in linhas: yy+=s*1.05;texto(c,tx,0,yy-s*.2,s,fg)
    c.restore()
