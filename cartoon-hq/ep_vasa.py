"""Episódio 3 (cartoon): o navio Vasa, Suécia, 1628. Todo tempo sai da narração."""
from palco import *
F=Fala('vasa');T,E=F.T,F.F;DUR=70.9;TRILHA='mar'
fala=lambda t,a,b,r='X':boca_da_fala(F.letras,t,r,[(a,b)])
SONS=[];som=lambda *a:SONS.append(a)
MUSICA=(168,[[50,57,62,65],[48,55,60,64],[50,57,62,65],[45,52,57,61],[46,53,58,62],[48,55,60,64],[45,52,57,61],[50,57,62,65]],[1,.7,.85,.9,.5,1,.6,.3,.9,.7])
AMAR={'dois','vinte','minutos','anos','sessenta','quatro','canhoes','lindo','trinta','homens','agosto','trezentos','mil','metros','tres','inteiro','museu','milhoes','quarenta','cinco','ontem','esculturas','rei','visitas'}
VERMS={'afundar','afundou','pesado','para','virar','nada','ninguem','inclinou','vento','culpado','silencio','fiasco','guerra','morreram'}
MAR='#2f4a63'
def porto(c,k,t,x=0,prof=.35): k.camada(c,prof);fundo(c,'f_porto',x=x,folga=1.2);poeira(c,t,14,area=(0,100,W,700));c.restore()
def navio(c,t,x,y,w,inc=0.,n='vasa',amp=1.): figura(c,n,x,y+math.sin(t*1.9)*9*amp,w,inc+math.sin(t*1.5)*1.6*amp,ay=.86)
def multidao(c,t,y,n=9,pulo=1.,chap=.55):
    """Plateia de costas em duas fileiras: ombros, cabeça, chapéu de época e braço erguido."""
    for f,(h,dy) in enumerate((('#3a2145',-70),('#1d1124',0))):
        for i in range(n):
            r=sorte(i,f,77);x=-30+(i+(.5 if f==0 else 0))*(W+60)/(n-1);yy=y+dy-abs(math.sin(t*(4+r.random()*2)+i*1.7+f))*24*pulo+r.random()*26;q=52+r.random()*12
            if r.random()<.4*pulo: linha_tinta(c,[(x+q*.9,yy+q*1.5),(x+q*1.35+math.sin(t*9+i)*10,yy+q*.2),(x+q*1.3+math.sin(t*9+i)*26,yy-q*1.5)],36,h)
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x-q*1.35,yy+q*.95,q*2.7,1200),q*1.1,q*1.1),P(h));c.drawRect(skia.Rect.MakeXYWH(x-q*.35,yy+q*.5,q*.7,q),P(h));c.drawOval(skia.Rect.MakeXYWH(x-q*.82,yy-q,q*1.64,q*2),P(h))
            if r.random()<chap: c.drawOval(skia.Rect.MakeXYWH(x-q*1.45,yy-q*.72,q*2.9,q*.42),P(h));c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x-q*.72,yy-q*1.5,q*1.44,q),14,14),P(h))
            c.drawArc(skia.Rect.MakeXYWH(x-q*.82,yy-q,q*1.64,q*2),300,60,False,P('#e0b548',.55,5))
# ---------------------------------------------------------------- 1. gancho
def c1(c,t):
    do,vi,af=T('dois'),T('vinte'),T('afundar.');k=Cam(chaves(t,[(0,-50),(2,0),(3.6,20)]),chaves(t,[(0,0),(3.5,0),(4.3,60)]),chaves(t,[(0,1.15),(.6,1.02),(2.6,1.06),(3.5,1.05),(3.9,1.18)]));x,y=tremor(t,[.2,(af+.05,1.8)]);c.translate(x,y);porto(c,k,t);s=entra(pr(t,af-.05,.75));k.camada(c);navio(c,t,560-s*40,1120+s*600,1010,chaves(t,[(0,0),(3.1,0),(3.55,10),(4.2,38)]));splash(c,t,af+.05,540,1190);agua(c,t,1150,MAR,.94);c.restore()
    etiqueta(c,t,'2 ANOS',540,240,170,'amarela',do-.05,vi-.12,'carimbo','arranca',-4,topo='pra construir');etiqueta(c,t,'20 MINUTOS',540,240,140,'vermelha',vi,None,'carimbo','cai',-4,topo='pra afundar')
def splash(c,t,t0,x,y,n=22,f=1.,s=5):
    u=t-t0
    if 0<u<1.4:
        r=sorte(s)
        for i in range(n): v=(r.random()-.5)*2000*f;h=(700+1000*r.random())*f;X=x+v*u;Y=y-h*u+1500*u*u;q=(14+26*r.random())*(1-u/1.5);c.save();c.translate(X,Y);c.rotate(math.degrees(math.atan2(-h+3000*u,v)));k_=1+min(1.4,math.hypot(v,-h+3000*u)/900);[c.drawOval(skia.Rect.MakeXYWH(-e*k_,-e/k_**.5,2*e*k_,2*e/k_**.5),P(hh)) for e,hh in((q*.8+5,TINTA),(q*.8,'#bfe0e0'))];c.restore()
som(0,'mar',1.1,0,4.);som(.1,'gaivota',.9);som(1.2,'carimbo',1);som(2.85,'carimbo',1);som(3.3,'whoosh',.6);som(3.65,'splash',1.5);som(3.66,'impacto',.9)
# ---------------------------------------------------------------- 2. o rei
def c2(c,t):
    su,re_,na,on=T('suécia,'),T('rei'),T('navio',1),T('ontem.');k=Cam(chaves(t,[(4.3,-40),(6.6,0),(9.2,0)]),0,chaves(t,[(4.3,1.1),(5,1.02),(9.2,1.06),(9.75,1.2),(10.5,1.24)]));x,y=tremor(t,[(re_+.15,.9),(on+.05,1.7)]);c.translate(x,y);k.camada(c,1);fundo(c,'f_conselho',y=-220,folga=1.25);cone(c,t,540,150,90,60,1500,a=.10);poeira(c,t);c.restore();k.camada(c);m=fala(t,T('queria',1)-.03,E('ontem.')+.08);boneco(c,'rei',t,540,mix(2300,1440,volta(pr(t,4.95,.4))),1.0,{'cabeca':chaves(t,[(6.6,-7),(7.2,4),(8.0,-5),(8.8,3),(9.35,-4),(9.95,8),(10.4,-3)]),'cabeca_y':m[1]*-10,'ombros':chaves(t,[(9.9,0),(10.02,20),(10.4,6)])},olhar=chaves(t,[(6.7,(0,0)),(7.4,(.5,-.9)),(8.9,(.5,-.9)),(9.3,(0,0))]),boca=m,palpebra=chaves(t,[(7.3,0),(7.6,.3),(8.9,.3),(9.2,0)]));c.restore();k.camada(c);fundo(c,'f_conselho',y=-220,folga=1.25,abaixo=1352);c.restore()
    placa(c,t,(('SUÉCIA',104),('1628',84)),540,270,560,290,su-.1,re_-.15,bg='#33568c',fg='#ffe2a0')
    if na-.1<t<T('queria',1)+.05:
        q=mola(t-na+.1,2.6,7)*(1-entra(pr(t,T('queria',1)-.15,.2)))
        for a,b,r in((560,650,16),(600,590,26)): nuvem(c,a,b,r*min(1,q),'#fbf6e9')
        c.save();c.translate(560,310);c.scale(max(.01,q),max(.01,q));from efeitos import _tufo;_tufo(c,[(math.cos(z/10*6.283)*260,math.sin(z/10*6.283)*120,112+7*math.sin(t*3+z)) for z in range(10)]+[(0,0,190),(-140,0,140),(140,0,140)],'#fbf6e9',8);c.drawOval(skia.Rect.MakeXYWH(-300,-150,600,300),P('#fbf6e9'));figura(c,'vasa',0,150,430+20*math.sin(t*3),math.sin(t*2)*3,ay=.9);c.restore()
    balao(c,t,T('queria',1)-.05,[[(T('queria',1),'EU QUERO')],[(T('pra',2),'PRA ONTEM!')]],540,255,800,320,(545,470),treme=8)
som(4.45,'corrente',.9);som(4.9,'baque',.6);som(4.95,'whoosh',.8);som(5.3,'baque',1);som(6.85,'pop',.7);som(7.25,'pop',.9);som(9.35,'pop',1);som(9.98,'impacto',1)
# ---------------------------------------------------------------- 3. canhões e enfeites
def c3(c,t):
    bo,se,do,an=T('botaram'),T('sessenta'),T('dois',1),T('andares.');k=Cam(chaves(t,[(10.4,60),(13.1,-20)]),chaves(t,[(10.4,-60),(12.0,-40),(12.4,40)]),chaves(t,[(10.4,1.1),(11,1.02),(13.1,1.08)]));x,y=tremor(t,[(se+.1,.8),(do+.25,1.3)]);c.translate(x,y);k.camada(c,.6);c.drawRect(skia.Rect.MakeLTRB(-400,-400,W+400,H+400),P('#4a2a22'))
    for i in range(18): Y=-200+i*128;c.drawLine(-400,Y,W+400,Y,P(TINTA,1,9));[linha_tinta(c,[(j*300+(i*131)%260+z*26,Y+50+math.sin(z+i)*6) for z in range(8)],7,'#2c1713') for j in range(-1,5)]
    c.restore();k.camada(c)
    for l,(Y,t0) in enumerate(((760,se-.1),(1235,do-.05))):
        for i in range(3):
            X=190+i*385;c.drawRect(skia.Rect.MakeXYWH(X-150,Y-210,300,270),P(TINTA));c.drawRect(skia.Rect.MakeXYWH(X-136,Y-196,272,242),P('#150a10'));c.drawRect(skia.Rect.MakeXYWH(X-165,Y-292,330,80),P('#8a2f2a'));c.drawRect(skia.Rect.MakeXYWH(X-165,Y-292,330,80),P(TINTA,1,10))
            q=volta(pr(t,t0+i*.11,.28))
            if q>0: c.save();c.clipRect(skia.Rect.MakeXYWH(X-136,Y-196,900,300));figura(c,'canhao',X-330+q*300,Y+30,360,0,ay=1);c.restore()
    c.restore()
    u=volta(pr(t,se-.1,.32));odometro(c,t,64*suave(pr(t,se,.8)),540,mix(-200,265,u),2,200,rotulo='canhões',rot=-2);etiqueta(c,t,'2 andares',540,1290,100,'amarela',do-.02,None,'carimbo','cai',-3)
som(10.5,'whoosh',.7)
for i in range(3): som(10.95+i*.11,'baque',.8);som(12.18+i*.11,'baque',.9)
for i in range(12): som(10.95+i*.06,'tique',.7,.3*math.sin(i))
som(12.22,'carimbo',.9)
def c3b(c,t):
    ce,es,li,pe,ci=T('centenas'),T('esculturas.'),T('lindo.'),T('pesado'),T('cima.');k=Cam(0,0,chaves(t,[(13,1.25),(13.7,1.02),(15.2,1.05),(16.9,1.10)]));x,y=tremor(t,[(li+.1,.8),(pe+.1,1.7)]);c.translate(x,y);porto(c,k,t,20);k.camada(c);g=chaves(t,[(15.3,0),(15.6,-9),(16.0,8),(16.4,-11),(16.9,10)]);navio(c,t,540,1160,1020,g,amp=.6)
    for i in range(9):
        q=mola(t-ce-.05-i*.09,3,8);a,b=[(190,880),(330,1010),(470,960),(640,1000),(800,1010),(250,720),(900,930),(400,830),(720,860)][i]
        if t>ce+.05+i*.09 and t<pe: c.save();c.translate(a,b);c.rotate(t*60+i*30);c.scale(max(.01,q),max(.01,q));z=poli([(math.cos(v*math.pi/5-math.pi/2)*(44 if v%2==0 else 18),math.sin(v*math.pi/5-math.pi/2)*(44 if v%2==0 else 18)) for v in range(10)]);c.drawPath(z,P('#ffd257'));c.drawPath(z,P(TINTA,1,6));c.restore()
    agua(c,t,1190,MAR,.94);c.restore();etiqueta(c,t,'centenas de esculturas',540,230,66,'branca',es-.1,li-.1,'cai','arranca',-3);etiqueta(c,t,'LINDO!',540,250,140,'amarela',li-.02,pe-.1,'salta','arranca',3);confete(c,t,li,540,700,36,1200,s=3)
    if t>pe-.15: d=quique(pr(t,pe-.15,.45));peso(c,540+g*6,mix(-400,560,d),300,g);etiqueta(c,t,'pesado em cima',540,255,98,'vermelha',pe,None,'carimbo','cai',-4)
def peso(c,x,y,w,rot=0):
    """Peso de ferro de desenho animado."""
    c.save();c.translate(x,y);c.rotate(rot);q=poli([(-w*.34,-w*.55),(w*.34,-w*.55),(w*.5,0),(-w*.5,0)]);c.drawCircle(0,-w*.64,w*.15,P(TINTA,1,w*.16));c.drawCircle(0,-w*.64,w*.15,P('#6f6a78',1,w*.09));c.drawPath(q,P('#4b4654'));hachura(c,q,-32,14,'#000000',.25);c.drawPath(q,P(TINTA,1,12));texto(c,'PESO',0,-w*.16,w*.25,CREME);c.restore()
som(13.1,'whoosh',.6)
for i in range(9): som(13.2+i*.09,'ding' if i%4==0 else 'pop',.5)
som(14.75,'ding',1);som(14.8,'torcida',1);som(15.45,'impacto',1.1);som(15.5,'ferro',.9);som(15.9,'boing',.6);som(16.4,'boing',.6)
# ---------------------------------------------------------------- 4. o teste
def conves(c,k,t,g):
    k.camada(c,1);c.translate(W/2,1250);c.rotate(g);c.translate(-W/2,-1250);fundo(c,'f_conves',folga=1.62)
def marujos(c,t,x0,x1,t0,t1,n=10,y=1300,s=1):
    """Turma que corre de x0 a x1 e freia."""
    L=sorted((sorte(i,s).random(),i) for i in range(n));d=x1<x0
    for p,i in L:
        u=pr(t,t0+i*.02,t1-t0);X=mix(x0,x1,suave(u))+(i-n/2)*92*(1 if not d else -1);w=mix(270,400,p);Y=y-30+p*150
        if 0<u<1: corre(c,t,('marujo_a','marujo_b'),X,Y,w,.095,30,esp=d,fase=i*.13)
        else: figura(c,'marujo_b',X,Y-abs(math.sin(t*14+i))*8,w,(-5 if d else 5),ay=1,esp=d)
def c4(c,t):
    te,tr,ho=T('teste:'),T('trinta'),T('homens');g=chaves(t,[(16.9,0),(19.4,0),(20.3,7),(20.8,7),(21.9,-8)]);k=Cam(0,0,chaves(t,[(16.9,1.1),(17.6,1.02),(21.9,1.06)]));x,y=tremor(t,[(te+.05,.8)]);c.translate(x,y);conves(c,k,t,g);u=pr(t,19.0,0.01)
    if t<20.55: marujos(c,t,-900,800,18.75,20.1)
    else: marujos(c,t,800,250,20.6,21.9)
    c.restore();placa(c,t,(('TESTE DE',66),('ESTABILIDADE',74)),540,250,680,230,17.0,tr-.05);
    if t>tr-.1: q=volta(pr(t,tr-.1,.3));odometro(c,t,30*suave(pr(t,tr,.4)),540,mix(-200,260,q),2,180,rotulo='homens',rot=-2)
def c4b(c,t):
    um,du,ter=T('uma'),T('duas'),T('terceira,');g=chaves(t,[(21.9,-8),(22.7,12),(23.6,-16),(24.3,-16),(25.3,23)]);k=Cam(0,0,chaves(t,[(21.9,1.05),(25.3,1.16)]));x,y=tremor(t,[(um+.1,1),(du+.1,1.4),(ter+.1,1.8)]);c.translate(x,y);conves(c,k,t,g)
    if t<22.85: marujos(c,t,200,850,21.9,22.7)
    elif t<24.1: marujos(c,t,850,230,22.9,23.75)
    else: marujos(c,t,230,960,24.1,25.25)
    c.restore();etiqueta(c,t,'1',540,300,250,'branca',um-.02,du-.1,'carimbo','cai',-4);etiqueta(c,t,'2',540,300,290,'amarela',du-.02,ter-.25,'carimbo','cai',4);etiqueta(c,t,'3',540,310,340,'vermelha',ter-.12,None,'carimbo','cai',-6)
som(17.0,'corrente',.9);som(18.9,'correria',1.4);som(19.0,'baque',.7);som(20.4,'boing',.5);som(20.7,'correria',1.4);som(21.95,'carimbo',1);som(22.0,'correria',1.2);som(22.85,'carimbo',1.1);som(23.0,'correria',1.3);som(24.0,'carimbo',1.3);som(24.1,'correria',1.4);som(24.4,'sobe',.8)
def c4c(c,t):
    pa=T('para!');z=t>=pa-.06;k=Cam(0,0,chaves(t,[(25.3,1.04),(25.95,1.08),(26.15,1.28),(26.7,1.32)]));x,y=tremor(t,[(pa+.05,2.4),(pa+.25,1.2)]);c.translate(x,y);conves(c,k,t,chaves(t,[(25.3,23),(26.0,20),(26.6,8)]));c.restore();z and raios(c,t,540,800,.6,r0=480);k.camada(c)
    if z: boneco(c,'alm_choque',t,540,1460+balanco(t-pa,4,6)*-30,1.04,{'estica':1+balanco(t-pa+.06,4,6)*.09,'cabeca':math.sin(t*30)*1.4},piscar=False)
    else: boneco(c,'alm',t,540,1460,1.0,{'cabeca':chaves(t,[(25.3,-8),(25.6,8),(25.95,-6)]),'tronco':chaves(t,[(25.3,9),(26,-7)])},olhar=chaves(t,[(25.3,(-.9,.2)),(25.6,(.9,.2)),(25.95,(0,-.4))]),boca=fala(t,pa-.05,pa) if 0 else VIS['T'])
    c.restore();k.camada(c,1.1);parapeito(c,1385);c.restore();balao(c,t,pa-.05,[[(pa,'PARA!')]],540,255,660,290,(545,470),treme=14)
def c4d(c,t):
    vi=T('virar');k=Cam(0,0,chaves(t,[(26.6,1.02),(28.3,1.10)]));x,y=tremor(t,[(vi,.9)]);c.translate(x,y);porto(c,k,t,-20);k.camada(c);g=chaves(t,[(26.6,6),(27.1,-13),(27.5,20),(28.0,-9),(28.4,7)]);navio(c,t,540,1140,960,g);agua(c,t,1170,MAR,.94);c.restore();etiqueta(c,t,'quase virou!',540,250,118,'vermelha',vi-.03,None,'carimbo','cai',-4);etiqueta(c,t,'ainda no cais',540,420,64,'branca',T('ali'),None,'salta',rot=3)
som(25.4,'boing',.6);som(26.08,'impacto',1.3);som(26.1,'pop',1);som(26.75,'agua',.8);som(27.25,'carimbo',1);som(27.4,'splash',.9)
# ---------------------------------------------------------------- 5. nada
def c5(c,t):
    sa,na=T('sabe'),T('nada.');k=Cam(0,0,chaves(t,[(28.2,1.1),(28.8,1.02),(29.5,1.08),(29.7,1.2),(30.2,1.22)]));x,y=tremor(t,[(na+.1,1)]);c.translate(x,y);conves(c,k,t,math.sin(t*1.4)*1.5);c.restore();k.camada(c);boneco(c,'alm',t,540,1450,1.0,{'cabeca':chaves(t,[(28.3,-6),(28.8,5),(29.4,-3),(29.7,7),(30.1,7)]),'bracos':((chaves(t,[(28.3,0),(28.8,8),(29.4,-2),(29.65,11)]),0),(chaves(t,[(28.3,0),(28.8,-8),(29.4,2),(29.65,-11)]),0)),'ombros':chaves(t,[(29.5,0),(29.7,20),(30.1,14)])},olhar=chaves(t,[(28.3,(0,0)),(28.9,(-.9,0)),(29.3,(.9,0)),(29.6,(.9,-.8)),(30.2,(.9,-.8))]),boca=VIS['U'] if t>na+.3 else VIS['T']);c.restore();k.camada(c,1.1);parapeito(c,1385);c.restore();etiqueta(c,t,'e ele fez o quê?',540,230,84,'branca',sa,na-.1,'cai','arranca',-3);etiqueta(c,t,'NADA',540,270,200,'vermelha',na-.02,None,'carimbo','cai',-5)
def c5b(c,t):
    re_,gu,pr_,ca=T('rei',1),T('guerra',1),T('pressa.'),T('cancelou');k=Cam(0,0,chaves(t,[(30.1,1.08),(30.8,1.02),(32.0,1.06),(33.9,1.10)]));x,y=tremor(t,[(ca+.35,1.6)]);c.translate(x,y)
    if t<32.0:
        k.camada(c,.5);fundo(c,'f_rua' if 0 else 'f_lagoa',folga=1.2);fumaca_sobe(c,t,180,900,s=2,taxa=.3,vida=2,esc=1.3);fumaca_sobe(c,t,930,880,s=6,taxa=.3,vida=2,esc=1.2);c.restore();z=int(t/.33);r=sorte(z,4);estouro(c,t,z*.33,150+r.random()*780,760+r.random()*120,150,.3);k.camada(c);boneco(c,'rei',t,540,1450,.98,{'cabeca':chaves(t,[(30.2,-6),(30.7,6),(31.2,-5),(31.5,7),(31.9,-5)]),'ombros':abs(math.sin(t*9))*9},olhar=chaves(t,[(30.2,(0,0)),(30.9,(-.8,0)),(31.3,(.8,0)),(31.7,(0,0))]));c.restore();k.camada(c,1.1);mureta(c,1360);c.restore();placa(c,t,(('NA GUERRA',88),('e com pressa',52)),540,250,660,230,gu-.25,None)
    else:
        k.camada(c);fundo(c,'f_madeira',folga=1.35);cone(c,t,1150,-150,130,50,2100,a=.13,pisca=False);d=volta(pr(t,32.0,.3));folha(c,540,mix(-700,700,d),720,820,-3,1,f=_viagem);c.save();c.translate(540,700);c.rotate(-3);carimbo(c,t,ca+.33,'MANTIDA',0,190,110,-9,VERM,1.);c.restore();u=pr(t,ca+.03,.34);h_=-1100*(1-entra(u)) if t<ca+.36 else -antecipa(pr(t,ca+.46,.3),1.2)*1400;t>ca+.03 and t<ca+.8 and figura(c,'mao_carimbo',600,1010+h_,540,-8,ay=1);c.restore();etiqueta(c,t,'ninguém cancelou',540,205,88,'branca',T('ninguém'),None,'cai',rot=-3)
def _viagem(c):
    texto(c,'VIAGEM DE',360,120,76,TINTA);texto(c,'ESTREIA',360,206,92,TINTA);c.drawLine(70,240,650,240,P(TINTA,1,6));figura(c,'vasa',360,520,330,0,ay=1)
    for i in range(3): c.drawLine(80,720+i*34,640-i*60,720+i*34,P('#6d6570',.75,7))
som(28.4,'pop',.8);som(29.55,'impacto',.7);som(29.95,'boing',.9);som(30.25,'trovao',.8);som(30.6,'corrente',.7);som(30.7,'canhao',.5);som(31.3,'canhao',.5);som(32.05,'papel',1);som(32.86,'carimbo',1.3)
# ---------------------------------------------------------------- 6. a estreia
def c6(c,t):
    de,po,lo=T('dez'),T('porto'),T('lotado.');k=Cam(chaves(t,[(33.8,-50),(36.4,30)]),0,chaves(t,[(33.8,1.12),(34.5,1.02),(36.4,1.07)]));porto(c,k,t,10);k.camada(c,.9);navio(c,t,chaves(t,[(33.8,420),(36.4,560)]),1060,900);agua(c,t,1085,MAR,.94);c.restore();k.camada(c,1.25);multidao(c,t,mix(1900,1330,volta(pr(t,po-.25,.4))));c.restore();confete(c,t,lo,300,1100,34,1500,s=2);confete(c,t,lo+.2,800,1100,34,1500,s=8);placa(c,t,(('10 DE AGOSTO',76),('dia da estreia',50)),540,240,720,220,de-.1,None)
def c6b(c,t):
    sa,ca=T('salva'),T('canhões',1);k=Cam(chaves(t,[(36.3,-60),(36.8,0)]),0,chaves(t,[(36.3,1.1),(36.8,1.04),(37.0,1.14),(37.7,1.16)]));x,y=tremor(t,[(ca+.05,2.4),(ca+.35,1.6)]);c.translate(x,y);porto(c,k,t,-40);k.camada(c,.98);parapeito(c,1285);c.restore();k.camada(c);rc=(balanco(t-ca,3,7)*-120) if t>ca else 0
    for q,(X,Y,w,a) in enumerate(((560,1300,520,.3),(330,1480,800,0))):
        r0=-abs(balanco(t-ca-a,2,6))*130 if t>ca+a else 0;figura(c,'canhao',X+r0,Y,w,-2,ay=1)
        if ca+a<t<ca+a+.16: clarao(c,t,X+r0+w*.47,Y-w*.44,170,-4,cad=.5)
        v=t-ca-a
        if 0<v<1.3: [nuvem(c,X+w*.55+v*(260+90*i),Y-w*.44-v*40*i+math.sin(i*2)*50,(50+150*v)*(1-v/1.5)*(.7+.1*i)) for i in range(5)]
    c.restore();etiqueta(c,t,'BUM!',740,360,170,'vermelha',ca+.02,None,'carimbo','cai',8);etiqueta(c,t,'BUM!',300,520,130,'amarela',ca+.32,None,'carimbo','cai',-8)
def c6c(c,t):
    ve,ne=T('vento.'),T('nem');k=Cam(chaves(t,[(37.6,60),(40.2,-20)]),0,chaves(t,[(37.6,1.04),(40.2,1.10)]));porto(c,k,t,0);k.camada(c);navio(c,t,chaves(t,[(37.6,420),(40.2,600)]),1100,960,chaves(t,[(38.1,0),(38.6,6),(39.4,4),(40.1,11)]));agua(c,t,1130,MAR,.94);c.restore();a=pr(t,ve-.35,.3)
    for i in range(7):                       # vento em caracol
        r=sorte(i,9);u=((t-37.8)*(.55+.3*r.random())+r.random())%1;X=mix(-500,1400,u);Y=420+i*95+r.random()*40;p=[(X+z*38,Y+math.sin(z*.55+i)*16) for z in range(12)]+[(X+11*38+math.sin(v)*(50-6*v),Y+math.sin(11*.55+i)*16-50+math.cos(v)*(50-6*v)) for v in np.linspace(.3,5.2,14)];a>0 and (linha_tinta(c,p,17,TINTA,.7*a),linha_tinta(c,p,9,CREME,a))
    etiqueta(c,t,'um vento',540,240,110,'azul',ve-.1,ne-.1,'lado','arranca',-4);etiqueta(c,t,'nem era tempestade',540,240,80,'branca',ne,None,'cai',rot=3)
def c6d(c,t):
    ic=T('inclinou,');k=Cam(0,chaves(t,[(40.1,0),(41.2,40)]),chaves(t,[(40.1,1.04),(41.2,1.18)]));x,y=tremor(t,[(ic+.1,1.5)]);c.translate(x,y);porto(c,k,t,0);k.camada(c);navio(c,t,600,1130,1000,chaves(t,[(40.1,10),(40.5,12),(40.9,27),(41.3,31)]));splash(c,t,ic+.2,640,1180,f=.8);agua(c,t,1130,MAR,.94);c.restore();etiqueta(c,t,'INCLINOU',540,260,140,'vermelha',ic-.02,None,'carimbo','cai',-7)
def c6e(c,t):
    ag,en,ja=T('água'),T('entrou'),T('janelas');n=entra(pr(t,41.35,2.1));k=Cam(0,0,chaves(t,[(41.15,1.12),(42,1.02),(43.6,1.08)]),chaves(t,[(41.1,-6),(43.6,-13)]));x,y=tremor(t,[(en,1.3),(ja,1)]);c.translate(x,y);k.camada(c);c.drawRect(skia.Rect.MakeLTRB(-500,-500,W+500,H+500),P('#4a2a22'))
    for i in range(20): Y=-300+i*128;c.drawLine(-500,Y,W+500,Y,P(TINTA,1,9))
    for i,(X,Y) in enumerate(((270,720),(810,720),(270,1180),(810,1180))):
        R=skia.Rect.MakeXYWH(X-190,Y-190,380,380);c.drawRect(R,P('#8fb3bf'));c.drawRect(R,P(TINTA,1,24));c.drawRect(R,P('#8a2f2a',1,10));figura(c,'canhao',X-40,Y+185,400,0,ay=1);v=t-41.3-(.5 if i<2 else 0)
        if v>0:                              # jorro
            g=min(1,v/.3);p=[];[p.append((X-130+260*z/8+math.sin(t*11+z)*8,Y-40)) for z in range(9)];q=poli(p+[(X+(300 if 1 else 0)*g+150,Y+mix(0,1100,g)),(X-170+60*g,Y+mix(0,1100,g))]);c.drawPath(q,P('#3f6d8c',.96));c.drawPath(q,P(TINTA,1,10));[linha_tinta(c,[(X-90+j*62+z*9*g,Y-10+z*58*g+((t*900+j*77)%90)) for z in range(10)],9,'#bfe0e0',.9) for j in range(4)]
    agua(c,t,mix(1900,760,n),'#35607c',.9,am=30);c.restore();etiqueta(c,t,'água pelas janelas',540,235,82,'azul',ag-.05,None,'cai',rot=-3)
som(33.9,'mar',1.1,0,9.);som(34.0,'corrente',.9);som(35.2,'torcida',1.3);som(35.45,'grito',1);som(36.82,'canhao',1.3);som(37.14,'canhao',1.1);som(37.75,'vento',1.3);som(38.2,'ventania',1.2);som(38.8,'pop',.7);som(40.55,'impacto',1);som(40.6,'boing',.6);som(40.75,'splash',1.2);som(41.3,'splash',1.4);som(41.8,'splash',1.4);som(42.1,'agua',1.3);som(42.8,'bolhas',1)
# ---------------------------------------------------------------- 7. afundou
def c7(c,t):
    af,ba,ti,mi,me=T('afundou'),T('bandeira'),T('tinha'),T('mil',1),T('metros.');k=Cam(0,chaves(t,[(43.5,-120),(45.2,40)]),chaves(t,[(43.5,1.05),(47.8,1.08)]));k.camada(c,.4);fundo(c,'f_fundo',folga=1.3);c.restore();cone(c,t,300,-100,70,40,1900,'#cfeee0',.16,False);k.camada(c);d=suave(pr(t,43.3,2.4));navio(c,t,560,mix(420,1330,d),940,mix(26,11,d),amp=.5);baque(c,t,45.55,560,1310,640,13,h='#b9a98a',d=1.2);c.restore();bolhas(c,t,40,s=2);etiqueta(c,t,'com bandeira e tudo',540,230,78,'branca',ba-.15,ti-.05,'cai','cai',-3)
    if t>ti+.1:
        u=volta(pr(t,ti+.1,.3));odometro(c,t,1300*suave(pr(t,mi-.1,.65)),540,mix(-200,290,u),4,180,rot=-1.5);etiqueta(c,t,'metros de viagem',540,460,76,'amarela',me-.15,None,'carimbo','cai',-3)
som(43.55,'bolhas',1.5,0,4.);som(43.6,'agua',1);som(45.55,'baque',1);som(45.6,'impacto',.5);som(46.77,'carimbo',.9)
for i in range(10): som(45.95+i*.06,'tique',.8,.3*math.sin(i))
# ---------------------------------------------------------------- 8. silêncio e inquérito
def c8(c,t):                                # cena séria: sem graça, sem estouro
    k=Cam(chaves(t,[(47.7,-20),(50.2,10)]),0,chaves(t,[(47.7,1.02),(50.2,1.07)]));k.camada(c,.4);fundo(c,'f_mar');c.restore();agua(c,t*.5,1010,'#241a3a',.96,'#6d6590',am=10)
    for i in range(30):
        r=sorte(i,61);p=(i//6)/4;X=90+(i%6)*178+(r.random()-.5)*90+math.sin(t*.8+i)*8;Y=mix(1050,1320,p)+math.sin(t*1.2+i*1.7)*7;s=mix(.5,1.1,p);a=pr(t,47.8+i*.03,.5);c.drawCircle(X,Y-34*s,62*s,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial(skia.Point(X,Y-34*s),62*s,[cor('#ffdf8e',.55*a),cor('#ffdf8e',0)])));c.drawRect(skia.Rect.MakeXYWH(X-8*s,Y-24*s,16*s,26*s),P('#f4ecd6',a));c.drawRect(skia.Rect.MakeXYWH(X-8*s,Y-24*s,16*s,26*s),P(TINTA,a,3));c.drawOval(skia.Rect.MakeXYWH(X-6*s,Y-44*s+math.sin(t*9+i)*1.5,12*s,20*s),P('#ffd257',a));c.drawOval(skia.Rect.MakeXYWH(X-30*s,Y-2*s,60*s,12*s),P('#5b4334',a))
    etiqueta(c,t,'cerca de 30 pessoas',540,330,76,'branca',T('trinta',1)-.1,None,'cai',rot=0,mov=False)
def c8b(c,t):
    iq,cp,n1,co,ja,cu,ni=T('inquérito.'),T('capitão?'),T('não.'),T('construtor?'),T('já'),T('culpado:'),T('ninguém',1);k=Cam(0,0,chaves(t,[(50.1,1.1),(50.8,1.02),(55.2,1.05),(56.1,1.05),(56.25,1.16),(56.9,1.18)]));x,y=tremor(t,[(n1+.05,.8),(ni+.1,1.5)]);c.translate(x,y);k.camada(c,1);fundo(c,'f_conselho',x=-30,y=-220,folga=1.25);poeira(c,t);c.restore();k.camada(c);tr=[(n1-.03,E('não.')+.06),(ni-.03,E('ninguém',1)+.06)];m=boca_da_fala(F.letras,t,'T',tr)
    boneco(c,'juiz',t,540,1440,1.0,{'cabeca':chaves(t,[(50.2,-4),(51.5,3),(52.2,-5),(52.9,0),(53.0,7),(53.2,-7),(53.4,0),(54.3,5),(55.3,-3),(56.1,0),(56.3,8)]),'cabeca_y':m[1]*-7,'bracos':((chaves(t,[(55.4,0),(56.1,-4),(56.3,13)]),0),(chaves(t,[(55.4,0),(56.1,4),(56.3,-13)]),0)),'ombros':chaves(t,[(56.05,0),(56.25,24),(56.7,16)])},olhar=chaves(t,[(50.3,(0,0)),(51.7,(0,0)),(52.0,(-.9,.1)),(52.9,(0,0)),(53.5,(.9,.1)),(54.9,(.9,.1)),(55.4,(0,0))]),boca=m,palpebra=.28);c.restore();k.camada(c);fundo(c,'f_conselho',x=-30,y=-220,folga=1.25,abaixo=1352);c.restore()
    placa(c,t,(('INQUÉRITO',92),),540,210,640,160,iq-.45,cp-.35);etiqueta(c,t,'capitão?',250,330,86,'branca',cp-.05,cu-.1,'lado','cai',-5);visto(c,t,n1,470,300,1.2,False) if t<cu+.05 else None;etiqueta(c,t,'construtor?',815,330,66,'branca',co-.05,cu-.1,'lado','cai',4);etiqueta(c,t,'já tinha morrido',830,425,42,'vermelha',T('morrido.')-.3,cu-.1,'salta','cai',-3)
    etiqueta(c,t,'culpado:',540,190,92,'branca',cu,None,'cai',rot=-3);etiqueta(c,t,'NINGUÉM',540,365,160,'vermelha',ni-.02,None,'carimbo','cai',-4)
som(47.8,'mar',.9,0,2.4);som(50.4,'corrente',.9);som(52.2,'pop',.8);som(52.95,'carimbo',.9);som(53.55,'pop',.8);som(54.9,'baque',.6);som(55.45,'baque',.6);som(56.19,'carimbo',1.2);som(56.25,'impacto',.6)
# ---------------------------------------------------------------- 9. 333 anos depois
def c9(c,t):
    tr,an,ti,ma,qu,it=T('trezentos',1),T('anos',1),T('tiraram'),T('mar.'),T('quase'),T('inteiro.');s=suave(pr(t,ti-.1,1.5));k=Cam(0,0,chaves(t,[(56.7,1.05),(58.6,1.02),(61.4,1.08)]));x,y=tremor(t,[(ti+.3,.6)]);c.translate(x,y)
    k.camada(c,.4);fundo(c,'f_mar',folga=1.2);c.restore();k.camada(c);Y=mix(2050,1085,s);X0=540
    for l in(-1,1): corrente(c,X0+l*300,-200,X0+l*300,Y-240,26)
    navio(c,t,X0,Y,930,0,'vasa_velho',.6)
    if s>.3:
        for i in range(16): r=sorte(i,14);u=(t*1.5+r.random())%1;X=150+r.random()*800;q=9*(1-u);c.drawCircle(X,Y-40+u*330,q+4,P(TINTA));c.drawCircle(X,Y-40+u*330,q,P('#bfe0e0'))
    agua(c,t,1170,'#2b2347',.95,'#8f86b5',am=22);c.restore();splash(c,t,ti+.55,540,1190,26,1.1)
    if t<ti-.05 or 1: o=antecipa(pr(t,ti-.1,.35),1.6)*700;u=volta(pr(t,tr-.12,.3));odometro(c,t,1628+333*suave(pr(t,tr,1.3)),540,mix(-200,300,u)-o,4,210,pontos=False,rot=-1.5);etiqueta(c,t,'333 anos',540,520,100,'amarela',an-.05,ti-.1,'carimbo','arranca',-4)
    etiqueta(c,t,'quase inteiro!',540,260,110,'verde',qu,None,'carimbo','cai',-4)
def c9b(c,t):
    fi,mu,qu,mi,vi=T('fiasco'),T('museu,'),T('quarenta'),T('milhões'),T('visitas.');k=Cam(chaves(t,[(61.3,-40),(65.3,20)]),0,chaves(t,[(61.3,1.14),(62.2,1.02),(65.4,1.08)]));x,y=tremor(t,[(mu+.1,.9),(vi,1)]);c.translate(x,y);k.camada(c,.4);fundo(c,'f_museu',folga=1.2);c.restore();k.camada(c);navio(c,t,540,1195,960,0,'vasa_velho',0)
    for a,X in((70,180),(110,900),(90,540)): cone(c,t+X,X,60,a,20,1300,a=.20,pisca=False)
    for q in(90,330,570,810,1000): c.drawRect(skia.Rect.MakeXYWH(q,1160,14,120),P(TINTA));c.drawCircle(q+7,1156,16,P('#d6a84b'));c.drawCircle(q+7,1156,16,P(TINTA,1,5))
    for a,b in((97,337),(337,577),(577,817),(817,1007)): p=[(mix(a,b,z/10),1172+math.sin(z/10*math.pi)*44) for z in range(11)];linha_tinta(c,p,22);linha_tinta(c,p,13,VERM)
    c.restore();k.camada(c,1.25);multidao(c,t*.5,mix(1900,1380,volta(pr(t,mu,.5))),pulo=.35,chap=0);c.restore()
    etiqueta(c,t,'o fiasco...',540,230,92,'branca',fi-.2,mu-.05,'cai','arranca',-3);etiqueta(c,t,'virou museu!',540,230,110,'amarela',mu,qu-.3,'carimbo','arranca',3)
    if t>qu-.25: u=volta(pr(t,qu-.25,.32));odometro(c,t,45e6*suave(pr(t,qu-.1,.95)),540,mix(-200,280,u),8,132,rot=-1);etiqueta(c,t,'visitas',540,440,92,'verde',vi-.03,None,'carimbo','cai',-4);confete(c,t,vi,540,600,46,1400,s=9)
for i in range(18): som(56.85+i*.07,'tique',.8,.3*math.sin(i))
som(57.9,'carimbo',.9);som(58.7,'corrente',1.1);som(58.9,'corrente',1);som(59.35,'splash',1.5);som(59.4,'maquina',.8,0,1.6);som(60.45,'carimbo',1);som(60.7,'ding',.9);som(61.7,'pop',.6);som(62.16,'carimbo',1);som(62.3,'torcida',1.1,0,3.);som(64.4,'carimbo',1);som(64.45,'grito',1)
for i in range(15): som(63.2+i*.06,'tique',.8,.3*math.sin(i))
# ---------------------------------------------------------------- 10. fecho
def c10(c,t):
    pr_,na,ma,si=T('problema'),T('não',1) if 0 else 65.84,T('madeira.'),T('silêncio.');k=Cam(0,0,chaves(t,[(65.3,1.1),(65.9,1.02),(66.9,1.05),(67.2,1.2),(67.9,1.24)]));x,y=tremor(t,[(si+.1,1.3)]);c.translate(x,y);conves(c,k,t,math.sin(t*1.2)*1.2);c.restore();k.camada(c);h=boneco(c,'alm',t,540,1450,1.0,{'cabeca':chaves(t,[(65.4,-5),(66.2,4),(66.9,-3),(67.2,5),(67.8,0)]),'ombros':chaves(t,[(67.0,0),(67.2,14)])},olhar=chaves(t,[(65.5,(0,0)),(66.0,(-.9,0)),(66.7,(.9,0)),(67.3,(0,0)),(67.6,(0,.3))]),boca=VIS['T'])
    bx,by=h(*[q*832/688 for q in BOCA_ALM]);etiqueta(c,t,'shhh',bx,by,74,'vermelha',si,None,'carimbo','cai',-5);c.restore();k.camada(c,1.1);parapeito(c,1385);c.restore();etiqueta(c,t,'a madeira',540,240,100,'branca',T('foi',1)if 0 else 66.02,None,'cai',rot=-3);visto(c,t,ma+.25,850,215,1.5,False);etiqueta(c,t,'O SILÊNCIO',540,440,126,'amarela',si-.02,None,'carimbo','cai',4)
BOCA_ALM=(349,363)
def c11(c,t):
    me,vo,te,av,re_=T('me'),T('você'),T('teria'),T('avisado'),T('rei',2);k=Cam(0,0,chaves(t,[(67.85,1.14),(68.4,1.02),(69.4,1.06),(70.9,1.13)]));x,y=tremor(t,[(re_+.06,1)]);c.translate(x,y);porto(c,k,t,0);k.camada(c,.9);navio(c,t,540,1070,820,chaves(t,[(68,0),(70.9,7)]));agua(c,t,1085,MAR,.94);u=volta(pr(t,re_-.15,.32));boneco(c,'rei',t,mix(1550,905,u),1440,.74,{'cabeca':chaves(t,[(69.5,-5),(70.2,5)])},olhar=(-.8,0),palpebra=.2);c.restore();k.camada(c);m=fala(t,me-.05,E('rei',2)+.06);boneco(c,'lupa',t,chaves(t,[(69.4,540),(69.75,400)]),mix(1900,1455,volta(pr(t,67.87,.35))),.96,{'cabeca':chaves(t,[(68,-5),(68.4,4),(68.9,-4),(69.3,3),(69.7,8),(70.3,0)]),'cabeca_y':m[1]*-7,'bracos':((chaves(t,[(68.1,0),(68.6,6),(69.2,-4),(69.7,5)]),0),(chaves(t,[(68.1,0),(68.6,-9),(69.1,0),(69.65,-12),(70.4,-3)]),0)),'ombros':chaves(t,[(69.5,0),(69.65,12),(70,2)])},olhar=chaves(t,[(68,(0,0)),(69.4,(0,0)),(69.65,(.9,.1)),(70.1,(.9,.1)),(70.3,(0,0))]),boca=m);c.restore();k.camada(c,1.1);agua(c,t+2,1405,'#243a50',.96,am=20);c.restore();balao(c,t,vo-.08,[[(vo,'você teria')],[(av,'AVISADO O REI?')]],540,250,860,320,(470,490))
som(65.45,'pop',.8);som(66.3,'rasgo',.5);som(67.14,'impacto',.8);som(67.2,'carimbo',1);som(67.9,'whoosh_g',.7);som(68.0,'mar',1,0,2.8);som(68.55,'pop',1);som(69.5,'whoosh',.6,.5);som(69.65,'ding',1);som(69.9,'gaivota',.8)
CENAS=[(0,4.3,c1),(4.3,10.45,c2),(10.45,13.05,c3),(13.05,16.93,c3b),(16.93,21.92,c4),(21.92,25.33,c4b),(25.33,26.62,c4c),(26.62,28.27,c4d),(28.27,30.14,c5),(30.14,33.88,c5b),(33.88,36.34,c6),(36.34,37.62,c6b),(37.62,40.12,c6c),(40.12,41.15,c6d),(41.15,43.56,c6e),(43.56,47.72,c7),(47.72,50.14,c8),(50.14,56.72,c8b),(56.72,61.3,c9),(61.3,65.32,c9b),(65.32,67.87,c10),(67.87,99,c11)]
TRANS=[(4.3,'agua',.7),(10.45,'chicote',.34),(13.05,'zoom',.26),(16.93,'papeis',.6),(21.92,'corte',0),(25.33,'zoom',.24),(26.62,'chicoteV',.3),(28.27,'chicote',.34),(30.14,'rasga',.42),(33.88,'fumaca',.6),(36.34,'zoom',.24),(37.62,'fumaca',.5),(40.12,'corte',0),(41.15,'zoom',.22),(43.56,'agua',.7),(47.72,'iris',.8,540,900),(50.14,'papeis',.6),(56.78,'agua',.5),(61.3,'zoom',.28),(65.32,'chicote',.34),(67.87,'rasga',.42)]
quadro=monta(globals())
