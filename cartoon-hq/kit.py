"""KIT: cenas prontas. Um episódio vira uma lista curta de cenas e elementos; câmera, movimento, tremor e sons saem sozinhos.
  from kit import *;K=Kit('espeto',trilha='golpe',amar='dez cem',verms='chove');T,E=K.T,K.E
  K.cena(0,'f_rua_n',[Pers('beto',540,1460,.95,0),Etq('E SE...',540,260,170,T('se'))],trans=None)
  ...  K.fim(globals())
Tempo de elemento: t0 = entra, t1 = sai (None = fica até o fim da cena). Cena própria: passe uma função f(c,t) no lugar de um elemento."""
from palco import *
from efeitos import _tufo;from numeros import _etq
AVISOS=[]
TELA=None                                              # camada de tela: não mexe com a câmera (textos)
class El:
    """Elemento: camada (profundidade da câmera ou TELA), desenho(c,t), sons [(t,nome,vol)], impactos [(t,força)]."""
    def __init__(s,f,cam=1.,sons=(),bate=()): s.f,s.cam,s.sons,s.bate=f,cam,list(sons),list(bate)
def _viv(t,t0,t1,d=.45): return t>=t0 and(t1 is None or t<t1+d)
def _ent(t,t0,t1,x,y,de,d=.38):
    """Entrada e saída com antecipação. Devolve dx,dy."""
    q=1-volta(pr(t,t0,d),1.5);s=antecipa(pr(t,t1,.42),1.6) if t1 is not None and t>t1 else 0;k=q+s
    return {'baixo':(0,k*1500),'esq':(-k*(x+700),0),'dir':(k*(W-x+700),0),'cima':(0,-k*(y+700)),'fica':(0,0)}[de]
# ---------------------------------------------------------------- personagens e objetos
def Pers(nome,x,y,esc=.95,t0=0,t1=None,de='baixo',olhar=(0,0),gestos=(),humor='normal',fala=None,esp=False,cam=1.,s=None):
    """Personagem vivo. gestos = instantes em que ele reage. humor: normal | feliz | triste | susto. olhar = (x,y) ou [(t,(x,y)),...]. fala=(ini,fim): boca acompanha a voz."""
    s=sum(map(ord,nome)) if s is None else s;L=olhar if isinstance(olhar,list) else [(0,olhar)]
    def f(c,t):
        if not _viv(t,t0,t1): return
        dx,dy=_ent(t,t0,t1,x,y,de);v={'normal':1,'feliz':1.6,'triste':.5,'susto':.7}[humor];g=sum(balanco(t-k,2.0,4.2) for k in gestos);p=abs(math.sin(t*5.2+s))*26 if humor=='feliz' else 0
        m=boca_da_fala(KIT.F.letras,t,'X',[fala]) if fala else None
        pose={'cabeca':ruido(t*1.25,s)*6*v+g*9+(5 if humor=='triste' else 0),'cabeca_y':(16 if humor=='triste' else 0)-abs(g)*16-(m[1]*8 if m else 0),'tronco':ruido(t*.8,s+3)*2*v,'bracos':((ruido(t*1.1,s+5)*7*v+g*16,0),(ruido(t*1.1,s+9)*7*v-g*16,0)),'ombros':max(0,g)*20+(math.sin(t*40)*2 if humor=='susto' else 0)}
        boneco(c,nome,t+s,x+dx,y+dy-p,esc,pose,olhar=chaves(t,L) if len(L)>1 else L[0][1],boca=m,piscar=humor!='susto',palpebra=.35 if humor=='triste' else 0,esp=esp)
    return El(f,cam,[] if de=='fica' else [(t0+.05,'whoosh',.55)]+[(k,'pop',.45) for k in gestos[:3]])
def Obj(nome,x,y,w,t0=0,t1=None,de='mola',rot=0,cam=1.,ay=1.,balanca=1.,som='pop',treme=0,esp=False):
    """Objeto recortado. de: mola | fica | baixo | esq | dir | cima."""
    def f(c,t):
        if not _viv(t,t0,t1): return
        z=1;dx=dy=0
        if de=='mola': z=max(.01,mola(t-t0,2.6,7))*(1-entra(pr(t,t1,.2)) if t1 is not None else 1)
        else: dx,dy=_ent(t,t0,t1,x,y,de)
        figura(c,nome,x+dx+(math.sin(t*55)*treme),y+dy,w*z,rot+math.sin(t*2+x)*1.1*balanca,ay=ay,esp=esp)
    return El(f,cam,[(t0,som,.8)] if som and de!='fica' else [])
def Frente(f,y=None,cam=1.): return El(lambda c,t:fundo(c,f,abaixo=y),cam)
def Fila(nomes,x0,x1,y,esc,t0,cad=.22,cam=.8,anda=True):
    """Gente chegando em fila, cada um pulando no próprio ritmo. Repete os nomes até encher."""
    n=len(nomes)
    def f(c,t):
        for i in range(n-1,-1,-1):
            a=t0+i*cad
            if t<a: continue
            x=mix(x0,x1,i/max(1,n-1));q=volta(pr(t,a,.4),1.3);d=(1-q)*900*(1 if x1>=x0 else -1);b=abs(math.sin(t*(4.2+i%3*.5)+i*1.7))*16;z=esc*(1-.05*i);figura(c,nomes[i],x+d,y-b+i*-6,832*z,math.sin(t*2.1+i*2)*2.4,ay=1,esp=i%2==1)
    return El(f,cam,[(t0+i*cad,'pop',.6) for i in range(min(n,6))])
def Etq(tx,x,y,s=90,t0=0,t1=None,cor_='amarela',ent='cai',sai_='arranca',rot=-3,som=None):
    so={'carimbo':'carimbo','cai':'baque','lado':'whoosh','salta':'pop'}[ent];i,w,h=_etq(tx,s,cor_,'','','')
    if w>1010: s=int(s*1010/w);i,w,h=_etq(tx,s,cor_,'','','')                     # encolhe sozinha para caber
    if x-w/2<8 or x+w/2>W-8 or y-h/2<60 or 1290<y<1500: AVISOS.append(f'{t0:5.1f}s etiqueta "{tx}" vai de {x-w/2:.0f} a {x+w/2:.0f} (tela 0 a 1080), altura {y}')
    return El(lambda c,t:etiqueta(c,t,tx,x,y,s,cor_,t0,t1,ent,sai_,rot),TELA,[(t0+(.12 if ent=='carimbo' else .2),som or so,.9 if ent=='carimbo' else .6)],[(t0+.12,1.2)] if ent=='carimbo' else [])
def Placa(linhas,x,y,w,h,t0,t1=None,bg=PAPEL): return El(lambda c,t:placa(c,t,linhas,x,y,w,h,t0,t1,bg),TELA,[(t0+.1,'corrente',.9)])
# ---------------------------------------------------------------- números
def Num(valor,x,y,s,t0,t1=None,casas=None,dur=.7,de=0,pre='R$',moedas=True,y_in=True):
    """Número que rola de `de` até `valor`. valor=[(t,v),...] para mudar no meio da cena."""
    V=valor if isinstance(valor,list) else [(t0+.08,valor)];n=casas or max(len(str(int(v))) for _,v in V)
    def f(c,t):
        if not _viv(t,t0-.1,t1): return
        v=de
        for a,b in V: v=mix(v,b,suave(pr(t,a,dur)))
        u=volta(pr(t,t0-.1,.33)) if y_in else 1;o=antecipa(pr(t,t1,.35),1.6)*900 if t1 is not None and t>t1 else 0;yy=mix(-220,y,u)-o
        odometro(c,t,v+1e-6,x+(s*.62 if pre else 0),yy,n,s,rot=-1.5)
        if pre: texto(c,pre,x-(n*s*.80+(n>3)*s*.3)/2-s*.30,yy+s*.34,s*.78,'#ffd257',borda=s*.17,sombra=7)
        if moedas:
            for a,_ in V:
                for i in range(12):
                    w=t-a-dur*.5-i*.03
                    if 0<w<1.3: r=sorte(i,int(a*10));moeda(c,x+(r.random()-.5)*1300*w,yy-(300+700*r.random())*w+1700*w*w,24+16*r.random(),w*9+i)
    L=[(a+i*.07,'tique',.8) for a,_ in V for i in range(int(dur/.07))]+([(a+dur*.8,'moedas',1.1) for a,_ in V] if moedas else []);return El(f,TELA,L)
def Semana(dias,x,y,t,valor=None,w=285,t1=None):
    """Folhas de calendário lado a lado. dias=[(instante,'SEX','+ R$ 200'),...]."""
    n=len(dias)
    def f(c,t_):
        for i,(a,d,v) in enumerate(dias):
            if not _viv(t_,a,t1): continue
            z=max(.01,mola(t_-a,2.7,7.5));X=x+(i-(n-1)/2)*(w+30);o=antecipa(pr(t_,t1,.35),1.6)*1200 if t1 is not None else 0;c.save();c.translate(X,y-o);c.rotate([-4,2,5][i%3]+math.sin(t_*1.8+i)*1.2);c.scale(z,z);h=w*1.12;r=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w/2,-h/2,w,h),16,16);c.save();c.translate(10,13);c.drawRRect(r,P('#120818',.5));c.restore();c.drawRRect(r,P(PAPEL));c.save();c.clipRRect(r,True);c.drawRect(skia.Rect.MakeXYWH(-w/2,-h/2,w,h*.26),P(VERM));c.restore();c.drawRRect(r,P(TINTA,1,9));c.drawLine(-w/2,-h*.24,w/2,-h*.24,P(TINTA,1,6));texto(c,d,0,h*.10,w*.36,TINTA)
            if v: s=min(w*.20,w*.20*w*.86/larg(v,w*.20));texto(c,v,0,h*.37,s,'#14633f')
            c.restore()
    return El(f,TELA,[(a,'papel',1) for a,_,_ in dias]+[(a+.03,'pop',.8) for a,_,_ in dias])
def Grade(nome,n,x,y,w,cols,t0,cad=.02,dx=None,dy=None,saem=0,ts=None,cad_s=.03,t1=None,rot=0,frios=None):
    """n objetos iguais numa grade; `saem` deles voam embora a partir de ts; `frios` = instante em que os que sobram escurecem."""
    dx=dx or w*1.05;dy=dy or w*.42;lin=-(-n//cols)
    def f(c,t):
        for i in range(n):
            a=t0+i*cad
            if not _viv(t,a,t1): continue
            l,q=divmod(i,cols);X=x+(q-(cols-1)/2)*dx;Y=y+(l-(lin-1)/2)*dy;z=max(.01,mola(t-a,2.8,9));g=rot
            if ts is not None and i<saem:
                u=t-ts-i*cad_s
                if u>0:
                    if u>.8: continue
                    r=sorte(i,7);X+=(r.random()-.5)*1900*u;Y-=900*u-300*u*u;g+=u*300*(r.random()-.5)
            if t1 is not None and t>t1: Y+=antecipa(cl((t-t1)/.4),1.5)*1500
            figura(c,nome,X,Y,w*z,g+math.sin(t*3+i)*1.5,tinta=('#1b1a2c',.38*pr(t,frios,.5)) if frios and t>frios+.03 and i>=saem else None)
    return El(f,TELA,[(t0+k*max(cad*n/10,.05),'tique',.9) for k in range(10)]+([(ts+k*max(cad_s*saem/8,.06),'pop',.5) for k in range(8)] if ts is not None and saem else []))
def Conta(itens,total,x=540,y=560,t1=None):
    """Conta sendo montada. itens=[(instante,'imagem ou função(c,w)','nome'),...]; total=(instante,'CUSTO','R$ 5')."""
    n=len(itens)
    def f(c,t):
        for i,(a,im,nm) in enumerate(itens):
            if not _viv(t,a,t1): continue
            X=x+(i%2-.5)*470;Y=y+(i//2)*400;z=max(.01,mola(t-a,2.6,7));k=antecipa(pr(t,t1,.35),1.4)*1600 if t1 is not None else 0;c.save();c.translate(X,Y+k);c.rotate(math.sin(t*1.9+i*2)*2);c.scale(z,z);c.drawCircle(0,0,165,P('#f4ecd6'));c.drawCircle(0,0,165,P(TINTA,1,9))
            if callable(im): im(c,250)
            else: figura(c,im,0,0,250)
            c.restore();etiqueta(c,t,nm,X,Y+165+k,58,'branca',a+.08,None,'salta',rot=[-4,3,4,-3][i%4])
        if total and t>=total[0]: etiqueta(c,t,total[1],x,y-395,76,'branca',total[0],t1,'cai',rot=-2)
    return El(f,TELA,[(a,'pop',.9) for a,_,_ in itens]+([(total[0]+.2,'baque',.8)] if total else []))
def Pilhas(pares,t1=None,base=1230,alt=560,x=540,w=250,gap=190,s=86):
    """Comparação em pilhas de dinheiro. pares=[(instante,'rótulo de baixo',valor,'texto do valor','cor'),...]."""
    M=max(p[2] for p in pares);n=len(pares)
    def f(c,t):
        for i,(a,rb,v,tx,h) in enumerate(pares):
            if t<a: continue
            X=x+(i-(n-1)/2)*(w+gap);q=sai(pr(t,a+.05,.6));pilha(c,X,base,w,alt*v/M*q,t,NOTA if h!='vermelha' else '#d9b39a',s=i+3);etiqueta(c,t,tx,X,base-alt*v/M-70,s,h,a+.5,None,'carimbo',rot=-4+8*(i%2));etiqueta(c,t,rb,X,base+44,50,'branca',a,None,'salta',rot=2)
    return El(f,TELA,[(a+.1,'papel',1.3) for a,*_ in pares]+[(a+.62,'carimbo',.8) for a,*_ in pares],[(a+.62,1) for a,*_ in pares])
def Lista(titulo,itens,t0,x=540,y=720,w=800,h=900,rot=-2):
    """Folha de papel com itens marcados um a um. itens=[(instante,'texto'),...]."""
    def f(c,t):
        d=volta(pr(t,t0,.4))
        def g(c):
            texto(c,titulo,w/2,130,min(84,84*(w-90)/larg(titulo,84)),VERM);c.drawLine(60,165,w-60,165,P(TINTA,1,6));pas=(h-230)/len(itens)
            for i,(a,tx) in enumerate(itens):
                yy=230+pas*(i+.5);r=skia.Rect.MakeXYWH(56,yy-44,80,80);c.drawRect(r,P('#ffffff'));c.drawRect(r,P(TINTA,1,8));
                if t>=a:
                    visto(c,t,a,98,yy-8,.82);L_=tx.split('\n');s=min(66,*(66*(w-230)/larg(z,66) for z in L_))
                    for k,z in enumerate(L_): texto(c,z,172,yy+s*.3+(k-(len(L_)-1)/2)*s*1.1,s,TINTA,'e')
                else: [c.drawLine(176,yy-16+k*34,w-90-k*120,yy-16+k*34,P('#6d6570',.35,8)) for k in(0,1)]
        folha(c,x,mix(-900,y,d),w,h,rot+(1-d)*12,1,f=g)
    return El(f,1.,[(t0+.1,'papel',1.2)]+[(a,'ding',.8) for a,_ in itens]+[(a,'pop',.8) for a,_ in itens])
def Relogio(x,y,r,t0,t1,h0,h1,ate=None): return El(lambda c,t:relogio(c,t,x,y,r*max(.01,mola(t-t0+.05,2.6,7)),mix(h0,h1,suave(pr(t,t0,t1-t0)))) if _viv(t,t0-.05,ate,0) else None,TELA,[(t0+i*.5,'tictac',1) for i in range(int((t1-t0)/.5)+1)])
# ---------------------------------------------------------------- celular, cédula, balão (02/01/2027)
def Celular(x,y,w,telas,t0=0,t1=None,de='baixo',rot=-4,cam=TELA):
    """Celular que muda de tela. telas=[(instante,'título','texto grande','verde|vermelha|branca|gira'),...]. 'gira' = carregando."""
    h=w*1.86;CO={'verde':'#2f8f63','vermelha':VERM,'branca':'#3c3550','gira':'#3c3550'}
    def f(c,t):
        if not _viv(t,t0,t1): return
        dx,dy=_ent(t,t0,t1,x,y,de);n=[z for z in telas if t>=z[0]] or [telas[0]];a,ti,tx,co=n[-1];k=balanco(t-a,3.6,7);c.save();c.translate(x+dx,y+dy);c.rotate(rot+math.sin(t*1.7)*1.6+(k*7 if co=='vermelha' else 0));c.scale(1+abs(k)*.05,1+abs(k)*.05)
        r=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w/2,-h/2,w,h),w*.13,w*.13);c.save();c.translate(12,16);c.drawRRect(r,P('#120818',.5));c.restore();c.drawRRect(r,P('#211a2c'));c.drawRRect(r,P(TINTA,1,11));q=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w*.43,-h*.45,w*.86,h*.90),w*.08,w*.08);c.drawRRect(q,P(PAPEL));c.save();c.clipRRect(q,True);c.drawRect(skia.Rect.MakeXYWH(-w*.43,-h*.45,w*.86,h*.20),P(CO[co]));c.restore();c.drawRRect(q,P(TINTA,1,7));s1=min(w*.16,w*.16*w*.74/larg(ti,w*.16));texto(c,ti,0,-h*.30,s1,'#ffffff')
        L=tx.split('\n');s2=min(w*.17,*(w*.17*w*.76/larg(z,w*.17) for z in L))
        for i,z in enumerate(L): texto(c,z,0,h*.04+(i-(len(L)-1)/2)*s2*1.15+(h*.14 if co in('gira','vermelha') else 0),s2,TINTA)
        if co=='gira':
            for i in range(8): g=i*math.pi/4;c.drawCircle(math.cos(g)*w*.16,-h*.09+math.sin(g)*w*.16,w*.032,P(TINTA,.15+.85*((i/8-t*1.4)%1)))
        if co=='vermelha': z=w*.13*max(.01,mola(t-a,3,8));[c.drawLine(-z*u,-h*.09-z,z*u,-h*.09+z,P(TINTA,1,w*.085)) for u in(1,-1)];[c.drawLine(-z*u,-h*.09-z,z*u,-h*.09+z,P(VERM,1,w*.055)) for u in(1,-1)]
        if co=='verde': visto(c,t,a,0,h*.24,w/260)
        c.restore()
    return El(f,cam,[(t0+.05,'whoosh',.5)]+[(a,{'vermelha':'baque','verde':'ding'}.get(co,'pop'),.8) for a,_,_,co in telas if a>t0+.2],[(a,.8) for a,_,_,co in telas if co=='vermelha'])
def Cedula(valor,x,y,w,t0,t1=None,de='mola',rot=-6,h_='#e6c877',cam=TELA):
    """Nota de dinheiro genérica (desenho do canal, não é a cédula real)."""
    def f(c,t):
        if not _viv(t,t0,t1): return
        dx=dy=0;z=1
        if de=='mola': z=max(.01,mola(t-t0,2.6,7))*(1-entra(pr(t,t1,.2)) if t1 is not None else 1)
        else: dx,dy=_ent(t,t0,t1,x,y,de)
        H_=w*.47;c.save();c.translate(x+dx,y+dy);c.rotate(rot+math.sin(t*2.1)*2);c.scale(z,z);r=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w/2,-H_/2,w,H_),w*.02,w*.02);c.save();c.translate(9,12);c.drawRRect(r,P('#120818',.5));c.restore();c.drawRRect(r,P(h_));c.drawRRect(r,P(TINTA,1,10));c.drawRect(skia.Rect.MakeXYWH(-w*.46,-H_*.42,w*.92,H_*.84),P('#7a5a1e',.8,5));c.drawCircle(0,0,H_*.33,P('#fff3cf',.75));c.drawCircle(0,0,H_*.33,P('#7a5a1e',1,6));texto(c,str(valor),0,H_*.14,H_*.40,TINTA);[texto(c,str(valor),u*w*.38,v*H_*.28+H_*.06,H_*.17,'#5b4216') for u in(-1,1) for v in(-1,1)];c.restore()
    return El(f,cam,[(t0,'papel',1.2)])
def Balao(linhas,x,y,w,h,bico,t0,t1=None): return El(lambda c,t:balao(c,t,t0,linhas,x,y,w,h,bico,t1) if t>=t0 else None,TELA,[(t0,'pop',.9)])
def Carro(nome,x,y,w,t0=0,t1=None,de='esq',anda=True,cam=1.,esp=False):
    """Carro de lado, balançando; anda=True solta fumacinha atrás."""
    def f(c,t):
        if not _viv(t,t0,t1): return
        dx,dy=_ent(t,t0,t1,x,y,de);b=abs(math.sin(t*9+x))*5 if anda else 0
        if anda:
            for i in range(4): u=(t*2+i/4)%1;c.drawCircle(x+dx-w*.5-u*w*.22,y+dy-w*.05-u*30,w*(.018+.035*u),P('#cfc4cf',.55*(1-u)))
        figura(c,nome,x+dx,y+dy-b,w,math.sin(t*9+x)*.5 if anda else 0,ay=1,esp=esp)
    return El(f,cam,[] if de=='fica' else [(t0,'whoosh',.8)])
# ---------------------------------------------------------------- clima e efeitos
def Chuva(t0,t1=None,raio=(),forca=1.):
    """Chuva de HQ: escurece, risca a tela, respinga; raio=[instantes]."""
    def f(c,t):
        if t<t0: return
        q=pr(t,t0,.5)*(1-pr(t,t1,.4) if t1 is not None else 1);c.drawRect(skia.Rect.MakeLTRB(-60,-60,W+60,H+60),P('#1b2450',.34*q));r=sorte(91)
        for i in range(int(90*forca)):
            v=1900+900*r.random();l=90+90*r.random();x=(r.random()*1500-t*330)%1500-200;y=(r.random()*2300+t*v)%2300-200;e=4+3*r.random()
            if r.random()<q: c.drawLine(x,y,x-l*.17,y+l,P(TINTA,.55,e+5));c.drawLine(x,y,x-l*.17,y+l,P('#bcd6ea',.9,e))
        for i in range(14):
            u=(t*2.2+i*.37)%1;x=(i*263+int(t*2.2+i*.37)*131)%1080;y=1290+(i*97)%420;c.drawOval(skia.Rect.MakeXYWH(x-44*u,y-12*u,88*u,24*u),P('#bcd6ea',.8*(1-u)*q,5))
        for a in raio:
            u=t-a
            if 0<=u<.34: c.drawRect(skia.Rect.MakeLTRB(-60,-60,W+60,H+60),P('#eef3ff',.42*(1-u/.34)))
    return El(f,TELA,[(t0,'trovao',1.4)]+[(a,'trovao',1.5) for a in raio]+[(t0+i*2.2,'agua',.35) for i in range(int(((t1 or t0+6)-t0)/2.2)+1)],[(a,1.6) for a in raio])
def Fumaca(x,y,t0=0,esc=1.5,taxa=.18,cam=1.): return El(lambda c,t:fumaca_sobe(c,t,x,y,s=3,taxa=taxa,vida=2.2,esc=esc) if t>=t0 else None,cam)
def Festa(t0,x=540,y=700,n=46): return El(lambda c,t:(estouro(c,t,t0,x,y,520,.45),confete(c,t,t0,x,y,n,1400)) and None,TELA,[(t0,'estouro',.8),(t0+.1,'torcida',1)],[(t0,1.5)])
def Raios(a=.5): return El(lambda c,t:raios(c,t,540,800,a),TELA)
def Som(*L): return El(lambda c,t:None,TELA,L)
# ---------------------------------------------------------------- montagem
KIT=None
class Kit:
    def __init__(s,ep,trilha='golpe',amar='',verms='',dur=None):
        global KIT;KIT=s;s.F=Fala(ep);s.T,s.E=s.F.T,s.F.F;s.C=[];s.trilha=trilha;s.am={nz(x) for x in amar.split()};s.ve={nz(x) for x in verms.split()};s.dur=dur or round(s.F.dur+1.2,1)
    def cena(s,t0,fundo_,els,trans='chicote',dt=.36,zoom=None,cor_=None,x=0,escuro=0,y=0):
        """zoom=[(t,z),...] opcional. trans: None chicote chicoteV zoom fumaca papeis estouro iris rasga agua grade."""
        s.C.append(dict(a=max(0,t0),f=fundo_,els=[e if isinstance(e,El) else El(e) for e in els],tr=trans,dt=dt,z=zoom,x=x,y=y,esc=escuro))
    def fim(s,g):
        CEN=[];TR=[];SO=[]
        for i,d in enumerate(s.C):
            a=d['a'];b=s.C[i+1]['a'] if i+1<len(s.C) else s.dur+.3;r=sorte(i,77);la=1 if i%2 else -1;Z=d['z'] or [(a,1.13),(a+.6,1.02),(b,1.10+.03*(i%3))];bt=[(u,f) for e in d['els'] for u,f in e.bate if u<b]
            def f(c,t,d=d,a=a,b=b,Z=Z,bt=bt,la=la):
                k=Cam(chaves(t,[(a,la*50),(a+.7,0),(b,-la*22)]),0,chaves(t,Z));x,y=tremor(t,bt);c.save();c.translate(x,y)
                if d['f']: k.camada(c,.45);fundo(c,d['f'],x=d['x'],y=d['y'],folga=1.24);c.restore();poeira(c,t,16)
                if d['esc']: c.drawRect(skia.Rect.MakeLTRB(-90,-90,W+90,H+90),P('#120818',d['esc']))
                for e in d['els']:
                    c.save()
                    if e.cam is not TELA: k.camada(c,e.cam)
                    e.f(c,t)
                    if e.cam is not TELA: c.restore()
                    c.restore()
                c.restore()
            CEN.append((a,b,f));SO+=[x for e in d['els'] for x in e.sons if a-.1<=x[0]<b]
            if d['tr'] and i: TR.append((a,d['tr'],d['dt'])+((540,800) if d['tr']=='iris' else ()))
        g.update(F=s.F,CENAS=CEN,TRANS=TR,SONS=SO,AMAR=s.am,VERMS=s.ve,DUR=s.dur,TRILHA=s.trilha);g.setdefault('MUSICA',(112,[[45,52,57,60],[41,48,57,60],[43,50,55,59],[40,47,55,59]],[.9,.6,.8,.95,.5,.85,1]));g['quadro']=monta(g)
