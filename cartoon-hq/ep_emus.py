"""Episódio 2 (cartoon): a Guerra dos Emus, Austrália, 1932. Todo tempo sai da narração."""
from palco import *
F=Fala('emus');T,E=F.T,F.F;DUR=73.4;TRILHA='marcha'
fala=lambda t,a,b,r='X':boca_da_fala(F.letras,t,r,[(a,b)])
SONS=[];som=lambda *a:SONS.append(a)
MUSICA=(116,[[48,52,55,60],[43,50,55,59],[48,52,55,60],[41,48,53,57],[43,50,55,59],[48,52,55,60],[50,53,57,62],[43,47,53,59]],[1,.75,.6,.8,.85,.5,.95,.9,.4,1,.75])
AMAR={'mil','emus','dez','balas','cinquenta','sete','major','vinte','dinheiro','incentivo','recompensa','ideia','quinhentas','certo','ganhou','passaro','dois','soldados','quem'}
VERMS={'guerra','metralhadora','fogo','errou','travou','emboscada','rindo','ferido','orgulho','forca','arrebentam','metralhadora.'}
CH=1290                                             # linha do chão
def campo(c,k,t,x=0,prof=.4,n='f_trigo'): k.camada(c,prof);fundo(c,n,x=x,folga=1.22);poeira(c,t,20);c.restore()
def trigal(c,t,y,w=1300,x=540,a=0.,corte=0.,n=5):
    """Faixa de trigo: moitas repetidas, cada uma balançando no próprio ritmo."""
    l=w*.36
    for f in(1,0):
        for i in range(n): r=sorte(i,f,31);X=x+(i+(.5 if f else 0)-(n-1)/2)*w/(n-.6);figura(c,'trigo',X,y+(0 if f else 26),l*(1.02+.12*r.random()),math.sin(t*1.9+i*1.3+f)*2.2,ay=1,sy=(1-corte)*(.94+.14*r.random()),esp=i%2==0)
def bando(c,t,n,y0,y1,w0,w1,vel,s=1,passo=.12,esp=False,t0=0,junto=1.0):
    """Muitos emus correndo, de trás pra frente."""
    r=sorte(s,n);L=sorted((r.random(),r.random(),r.random()) for _ in range(n))
    for i,(p,a,b) in enumerate(L):
        w=mix(w0,w1,p);x=(a*1900*junto+(t-t0)*vel*(.6+.6*p))%(W+2*w1+500)-w1-250;x=W-x if esp else x;corre(c,t,('emu_a','emu_b'),x,mix(y0,y1,p),w,passo*(1.1-.25*p),34,fase=b*3,esp=esp,poe=w>150)
# ---------------------------------------------------------------- 1. gancho
def c1(c,t):
    gu,pa,ga=T('guerra'),T('pássaro.'),T('ganhou.');k=Cam(chaves(t,[(0,-40),(1.9,0),(2.8,50),(3.8,20),(4.2,30)]),chaves(t,[(0,20),(2.4,0)]),chaves(t,[(0,1.18),(.5,1.03),(2.2,1.05),(2.9,1.10),(3.8,1.08),(4.4,1.24),(5.3,1.28)]));x,y=tremor(t,[(.2,1),(gu+.1,1.4),(pa+.1,1.2),(ga+.1,1.8)]);c.translate(x,y);campo(c,k,t)
    k.camada(c,.9);trigal(c,t,1190);c.restore();k.camada(c);pe=t>=ga-.02
    boneco(c,'major_derrota' if pe else 'major',t,350,1450+(balanco(t-ga,4,6)*-30 if pe else 0),.80,{'cabeca':chaves(t,[(0,-4),(1.0,5),(2.0,-4),(2.7,2),(3.1,9),(4.0,4)]) if not pe else math.sin(t*28)*1.6,'bracos':((chaves(t,[(0,0),(.9,10),(1.7,-4),(2.3,12),(3,0)]),0),(chaves(t,[(0,0),(.9,-10),(1.7,4),(2.3,-12),(3,0)]),0)),'tronco':-3},olhar=chaves(t,[(0,(0,0)),(1.5,(0,0)),(2.5,(0,0)),(2.95,(1,-.3)),(4,(1,-.3))]),piscar=not pe)
    estouro(c,t,ga+.05,770,760,640,.6);u=volta(pr(t,pa-.1,.36),1.5)
    if t>pa-.1: boneco(c,'emu',t,mix(1000,770,pr(t,3.75,.5)),mix(2500,1470,u),mix(.95,1.06,pr(t,3.75,.4)),{'cabeca':chaves(t,[(2.9,6),(3.3,-5),(3.8,-3),(4.1,5),(4.5,-6),(5.0,3)]),'cabeca_y':chaves(t,[(3.9,0),(4.35,-22),(4.6,0)])},olhar=chaves(t,[(2.9,(-.9,.1)),(3.7,(-.9,.1)),(4.0,(0,0)),(5,(0,0))]),palpebra=chaves(t,[(3.9,0),(4.1,.38)]))
    penas(c,t,ga,330,900,26,s=4,forca=1100);c.restore();k.camada(c,1.3);trigal(c,t+1,1660,1700);c.restore()
    placa(c,t,(('AUSTRÁLIA',86),),540,215,620,150,-.45,gu-.15);etiqueta(c,t,'GUERRA!',540,300,170,'vermelha',gu-.03,pa-.1,'carimbo','arranca',-5);etiqueta(c,t,'contra um pássaro',540,255,82,'branca',pa-.05,3.75,'salta','arranca',3);
    etiqueta(c,t,'e o pássaro',540,200,66,'branca',T('o',1)if 0 else 3.84,None,'cai',rot=-2);etiqueta(c,t,'GANHOU',540,335,160,'amarela',ga-.03,None,'carimbo','cai',-4);confete(c,t,ga+.1,720,500,44,1300,s=5)
som(0,'impacto',.8);som(.05,'corrente',.7);som(.9,'pop',.7);som(2.13,'estouro',.8);som(2.8,'whoosh',.7,.5);som(2.95,'ave',1.3);som(3.84,'pop',.7);som(4.44,'estouro',1);som(4.5,'grito',.9);som(4.9,'ave',1)
# ---------------------------------------------------------------- 2. a invasão
def c2(c,t):
    vi,em,co,ar,ce=T('vinte'),T('emus'),T('comem'),T('arrebentam'),T('cercas.');k=Cam(chaves(t,[(5,-60),(7.3,0),(10.6,20),(12,-30)]),0,chaves(t,[(5,1.12),(5.8,1.02),(9.8,1.07),(10.7,1.02),(11.3,1.12),(12.2,1.15)]));x,y=tremor(t,[(5.3,.7),(ar+.1,1),(ce-.02,2)]);tr=.0 if t<7.3 else 3.2*pr(t,7.3,.6);c.translate(x+math.sin(t*57)*tr,y+math.cos(t*49)*tr);campo(c,k,t)
    k.camada(c,.8)
    c.save();c.clipRect(skia.Rect.MakeLTRB(-400,-400,W+400,1200));
    for i,(X,a,z) in enumerate(((250,5.75,.52),(820,6.15,.62),(520,6.55,.44),(985,6.85,.40),(90,7.0,.42))):
        if t>a and t<8.4: boneco(c,'emu',t+i,X,1105+z*560*(1-volta(pr(t,a,.28)))+entra(pr(t,7.5+i*.06,.4))*700+z*190,z,{'cabeca':math.sin(t*4+i)*5},olhar=((.9 if X<540 else -.9)*math.cos(t*2.2+i),0),sombra=False)
    c.restore();c.restore();k.camada(c,.7)
    if t>7.1: bando(c,t,9,1130,1185,120,190,430,s=2,t0=7.1+2.0,junto=.9)
    c.restore();cm=suave(pr(t,co,1.1));k.camada(c,.85);trigal(c,t,1215,1300,corte=.62*cm)
    for i in range(18):                     # bicadas: espigas que voam
        q=t-co-i*.05
        if 0<q<1: z=sorte(i,8);X=z.random()*1080;c.save();c.translate(X+(z.random()-.5)*300*q,930-500*q+900*q*q);c.rotate(q*500+i*40);linha_tinta(c,[(-34,0),(0,-5),(40,0)],20);linha_tinta(c,[(-34,0),(0,-5),(40,0)],12,AMBAR);c.restore()
    c.restore();k.camada(c)
    if t>7.35: bando(c,t,7,1290,1400,330,470,760,s=5,t0=7.35+2.55,passo=.11,junto=1)
    q=t-ce+.05                              # a cerca estoura
    if t>ar-.5:
        if q<0: figura(c,'cerca',540,mix(1900,1420,volta(pr(t,ar-.5,.35))),860,math.sin(t*50)*(2 if t>ar else 0),ay=1)
        else: figura(c,'cerca',540+q*900,1250-900*q+1700*q*q,860,q*260,ay=.5)
    c.restore();baque(c,t,ce-.05,540,1400,520,12);estouro(c,t,ce-.05,540,1230,520,.4)
    if t>ce-.25: corre(c,t,('emu_a','emu_b'),mix(-500,1500,pr(t,ce-.25,.75)),1480,980,.09,50)
    if t<vi+.05: z=mola(t-5.25,2.4,6);s=antecipa(pr(t,vi-.2,.3),1.5);folhinha(c,t,[(0,'1932')],540,420-s*900,1.9*max(.01,z))
    if vi-.1<t<ar+.3: u=volta(pr(t,vi-.1,.35));o=antecipa(pr(t,ar-.1,.35),1.6)*700;odometro(c,t,20000*suave(pr(t,vi,.8)),540,mix(-200,290,u)-o,5,160,rot=-1.5);etiqueta(c,t,'emus',540,450,92,'amarela',em-.03,ar-.1,'salta','arranca',-4)
som(5.3,'baque',.7);som(5.8,'pop',.9);som(6.2,'pop',.9);som(6.25,'ave',.9);som(6.6,'pop',.9);som(6.9,'pop',.8);som(5.35,'papel',.8);som(7.3,'correria',1.2);som(7.3,'correria',1.0,0,1.6);som(8.6,'correria',1.1);som(7.9,'ave',1);som(9.95,'papel',1);som(10.15,'papel',1);som(10.4,'papel',.9);som(10.8,'whoosh',.7);som(11.28,'impacto',1);som(11.3,'rasgo',1.1);som(11.45,'ave',1)
for i in range(13): som(7.35+i*.06,'tique',.8,.3*math.sin(i))
# ---------------------------------------------------------------- 3. o pedido
def c3(c,t):
    ex,pe,me=T('ex-soldados.'),T('pediram'),T('metralhadora.');k=Cam(chaves(t,[(12,-60),(13.3,0),(16,20)]),chaves(t,[(12,-30),(13.3,0)]),chaves(t,[(12,1.12),(12.9,1.03),(16.4,1.08),(16.8,1.24),(17.8,1.27)]));x,y=tremor(t,[(ex+.1,1),(me+.1,1.6),(me+.45,.9)]);c.translate(x,y);campo(c,k,t,40)
    k.camada(c,.75);bando(c,t,4,1150,1190,150,210,330,s=3,t0=9);trigal(c,t,1225,1300,corte=.5);c.restore();k.camada(c);m=fala(t,me-.05,E('metralhadora.')+.06);g=t>me-.1
    boneco(c,'faz',t,540,1455,1.0,{'cabeca':chaves(t,[(12,-5),(12.7,4),(13.3,-4),(14.3,0),(15.0,6),(16.1,-5),(16.55,0),(16.8,7),(17.1,-5),(17.5,4)]),'cabeca_y':m[1]*-9,'bracos':((chaves(t,[(12.9,0),(13.3,12),(14.1,0),(14.9,9),(15.8,-3),(16.55,0),(16.75,18),(17.6,12)]),0),(chaves(t,[(12.9,0),(13.3,-12),(14.1,0),(14.9,-4),(15.8,-11),(16.55,0),(16.75,-18),(17.6,-12)]),0)),'ombros':chaves(t,[(16.6,0),(16.75,20),(17.4,8)])},olhar=chaves(t,[(12.1,(0,0)),(13.0,(0,0)),(14.3,(.7,-.7)),(16.3,(.7,-.7)),(16.55,(0,0))]),boca=m);c.restore();k.camada(c,1.3);trigal(c,t+1,1650,1700);c.restore()
    etiqueta(c,t,'fazendeiros',540,210,78,'branca',T('fazendeiros')-.05,ex-.1,'cai','arranca',-3);selo(c,t,(('EX-',62),('SOLDADO',50)),800,360,190,ex,h='#9aa86a') if t<pe-.02 else None
    if pe<t<me: placa(c,t,(('PEDIDO',52),('AO GOVERNO',84)),540,235,660,210,pe-.05,me-.4)
    balao(c,t,me-.06,[[(me,'METRA-')],[(me+.3,'LHADORA!')]],540,275,800,330,(560,520),treme=8)
som(12.3,'whoosh',.5);som(13.25,'carimbo',1);som(14.35,'corrente',.8);som(15.6,'ave',.6);som(16.68,'impacto',1);som(16.72,'pop',1);som(17.1,'tiro',.7)
# ---------------------------------------------------------------- 4. aprovado
def _pedido(c):
    texto(c,'PEDIDO',310,120,84,TINTA);c.drawLine(70,150,550,150,P(TINTA,1,6));texto(c,'2 metralhadoras',310,240,52,VERM);texto(c,'motivo: pássaros',310,318,48,TINTA)
    for i in range(4): c.drawLine(70,390+i*46,550-(i%3)*60,390+i*46,P('#6d6570',.75,7))
def c4(c,t):
    to=T('topou!');k=Cam(0,chaves(t,[(17.7,-40),(18.3,40),(19.2,60)]),chaves(t,[(17.7,1.12),(18.2,1.02),(18.5,1.2),(19.3,1.24)]),chaves(t,[(17.7,-4),(18.4,1)]));x,y=tremor(t,[(to+.1,2)]);c.translate(x,y);k.camada(c);fundo(c,'f_madeira',folga=1.35);cone(c,t,1150,-150,130,50,2100,a=.13,pisca=False);d=volta(pr(t,17.75,.32));folha(c,540,mix(-700,690,d),640,800,-3+(1-d)*14,1,f=_pedido);c.save();c.translate(540,690);c.rotate(-3);c.translate(-320,-400);carimbo(c,t,to+.06,'APROVADO',320,620,76,-9,'#14633f',1.);c.restore();u=pr(t,to-.3,.36);h_=-1100*(1-entra(u)) if t<to+.06 else -antecipa(pr(t,to+.16,.3),1.2)*1400
    if t<to+.5: figura(c,'mao_carimbo',590,960+h_,520,-8,ay=1)
    c.restore();etiqueta(c,t,'o ministro topou!',540,200,84,'branca',to-.02,None,'salta',rot=3)
som(17.8,'papel',1);som(18.05,'whoosh',.6);som(18.38,'carimbo',1.4);som(18.7,'papel',.8)
def c4b(c,t):
    ma,so,de,ba=T('major,'),T('dois',1),T('dez'),T('balas.');k=Cam(chaves(t,[(19.1,80),(19.6,0),(20.3,0),(20.9,-20)]),0,chaves(t,[(19.1,1.12),(19.7,1.05),(20.3,1.02),(21.0,1.06),(22.1,1.10)]));x,y=tremor(t,[(ma+.1,1),(so+.15,1.1),(ba,1.2)]);c.translate(x,y);campo(c,k,t,-40);k.camada(c,.85);trigal(c,t,1160,1300,corte=.3);c.restore();k.camada(c);d=volta(pr(t,ma-.2,.35));boneco(c,'major',t,mix(-450,chaves(t,[(20.0,540),(20.4,285)]),d),1400,chaves(t,[(20.0,1.0),(20.4,.80)]),{'cabeca':chaves(t,[(19.4,-8),(19.8,3),(20.4,6),(21.2,-3),(21.7,4)]),'ombros':chaves(t,[(19.5,0),(19.7,18),(20.1,0)]),'bracos':((chaves(t,[(19.5,0),(19.75,9),(20.4,-4),(21.4,6)]),0),(chaves(t,[(19.5,0),(19.75,-9),(20.4,-12),(21.4,-4)]),0))},olhar=chaves(t,[(19.5,(0,0)),(20.1,(0,0)),(20.35,(.9,.4)),(21,(.9,.4)),(21.3,(0,0))]));d2=volta(pr(t,so-.15,.32));figura(c,'metra',mix(1700,715,d2),1390,700,0,ay=1,esp=False);c.restore();k.camada(c,1.2);chuva_balas(c,t,de-.1,34,s=3,area=(-40,1120),chao=1560,l=(80,130));c.restore()
    k.camada(c,1.3);trigal(c,t+1,1690,1700);c.restore();
    etiqueta(c,t,'1 major',300,250,88,'branca',ma-.05,de-.1,'cai','arranca',-4);etiqueta(c,t,'2 soldados',740,390,88,'branca',so,de-.1,'lado','arranca',4)
    if t>de-.15: u=volta(pr(t,de-.15,.3));odometro(c,t,10000*suave(pr(t,de-.05,.42)),540,mix(-200,290,u),5,160,rot=-1.5);etiqueta(c,t,'balas',540,450,96,'vermelha',ba-.03,None,'carimbo','cai',-4)
som(19.15,'whoosh',.8);som(19.55,'baque',1);som(20.1,'whoosh',.7,.5);som(20.3,'baque',1);som(20.4,'ferro',.5);som(20.95,'moedas',1.2);som(21.15,'moedas',1.1);som(21.36,'carimbo',1)
# ---------------------------------------------------------------- 5. primeiro dia
def c5(c,t):
    di,ci,vi=T('primeiro'),T('cinquenta'),T('vista.');k=Cam(chaves(t,[(22,-90),(24,30)]),0,chaves(t,[(22,1.02),(23.1,1.05),(23.6,1.16),(24.7,1.2)]));campo(c,k,t,60);k.camada(c,.7)
    trigal(c,t,1150,1300,corte=.45)
    for i in range(25):
        r=sorte(i,21);q=pr(t,ci-.15+i*.02,.2)
        if q>0: figura(c,'emu_b',60+(i%13)*80+r.random()*30,1165+(i//13)*62+r.random()*16-abs(math.sin(t*6+i))*8,118*q,ay=1,esp=i%2==0)
    c.restore();k.camada(c);boneco(c,'major',t,300,1480,.92,{'cabeca':chaves(t,[(22,-3),(22.7,5),(23.3,8),(24.2,5)]),'tronco':4,'bracos':((0,0),(chaves(t,[(22.8,0),(23.2,-16),(24.4,-13)]),0))},olhar=chaves(t,[(22.3,(0,0)),(22.9,(.9,-.1)),(24.6,(.9,-.1))]),palpebra=chaves(t,[(23.2,0),(23.5,.35)]));c.restore();k.camada(c,1.3);trigal(c,t+1,1680,1700);c.restore()
    placa(c,t,(('1º DIA',108),('2 de novembro',46)),540,250,520,230,di-.2,ci-.15);etiqueta(c,t,'50 emus',640,290,120,'amarela',ci,None,'cai',rot=-4);etiqueta(c,t,'à vista!',700,440,74,'branca',vi-.2,None,'salta',rot=4)
som(22.05,'corrente',.9);som(23.2,'pop',.9);som(23.6,'ave',.9);som(24.0,'pop',.8);som(24.2,'sobe',.5)
def c5b(c,t):
    fo=T('fogo!');k=Cam(0,chaves(t,[(24.6,0),(25.4,-10)]),chaves(t,[(24.6,1.1),(24.85,1.3),(25.4,1.34)]));x,y=tremor(t,[(fo+.08,2.2),(fo+.3,1)]);c.translate(x,y);campo(c,k,t);raios(c,t,540,800,.5,r0=460);k.camada(c);m=fala(t,fo-.05,E('fogo!')+.15);boneco(c,'major',t,540,1470,1.05,{'cabeca':chaves(t,[(24.6,4),(24.8,-7),(25.2,-3)]),'cabeca_y':m[1]*-12,'bracos':((chaves(t,[(24.6,0),(24.8,16)]),0),(chaves(t,[(24.6,0),(24.8,-16)]),0)),'ombros':chaves(t,[(24.6,0),(24.78,22),(25.2,8)])},olhar=(.25,-.1),boca=VIS['O'] if t>24.95 else m,piscar=False);c.restore();k.camada(c,1.3);trigal(c,t+1,1700,1700);c.restore();balao(c,t,fo-.06,[[(fo,'FOGO!')]],540,270,640,280,(545,500),treme=12)
som(24.68,'impacto',1);som(24.72,'pop',1)
def c5c(c,t):
    er,es,ca=T('errou.'),T('espalharam,'),T('cada');k=Cam(chaves(t,[(25.3,-40),(26.3,20),(26.9,0)]),0,chaves(t,[(25.3,1.1),(25.7,1.02),(26.7,1.05),(27.2,1.0),(29.4,1.06)]));tt=t<er+.15;x,y=tremor(t,[(er+.1,1.5),(ca,1)]);sh=4 if tt else 0;c.translate(x+math.sin(t*70)*sh,y+math.cos(t*61)*sh);campo(c,k,t,0);k.camada(c,.85);trigal(c,t,1150,1300,corte=.5);c.restore();k.camada(c);r=sorte(31);es_=t-(es-.35);N=14
    for i in range(N):                      # o grupo foge em todas as direções
        X0=640+(i%5)*95+r.random()*40;Y0=1130+(i//5)*85+r.random()*20;a=(i/N*2*math.pi)+r.random()*.3;v=330+430*r.random();vx,vy=math.cos(a)*v,math.sin(a)*v*.34;u=max(0,es_)
        if u==0: figura(c,'emu_b',X0,Y0-abs(math.sin(t*13+i))*18*(t>25.4),200,ay=1,esp=i%3>0)
        else: z=max(.35,1+vy*u/(260 if vy>0 else 420));corre(c,t,('emu_a','emu_b'),X0+vx*u,max(1095,Y0+vy*u+max(0,vy)*u*.9),200*z,.085,40,esp=vx<0,fase=i*.13)
    figura(c,'metra',265+(math.sin(t*80)*5 if tt else 0),1420,620,-2 if tt else 0,ay=1)
    if tt: clarao(c,t,570,1100,110,-26);balas(c,t,620,1075,1250,470,abre=230)
    c.restore();etiqueta(c,t,'ERROU',540,300,170,'vermelha',er-.02,es-.1,'carimbo','arranca',-5)
    if t>ca-.1:
        for i,(X,Y,g) in enumerate(((240,300,200),(540,230,270),(840,300,-20),(250,520,160),(840,520,20))):
            q=mola(t-ca-i*.09,3,8)
            if t>ca+i*.09: c.save();c.translate(X,Y);c.rotate(g);c.scale(max(.01,q),max(.01,q));p=poli([(-70,-20),(20,-20),(20,-56),(92,0),(20,56),(20,20),(-70,20)]);c.save();c.translate(6,10);c.drawPath(p,P('#120818',.5));c.restore();c.drawPath(p,P('#e0b548'));c.drawPath(p,P(TINTA,1,10));c.restore()
som(25.36,'tiro',1);som(25.8,'tiro',1);som(26.15,'carimbo',1);som(26.9,'correria',1.4);som(27.3,'ave',1);som(27.9,'ave',.9);som(28.0,'pop',.8);som(28.2,'pop',.8);som(28.4,'pop',.8);som(28.7,'whoosh',.6)
# ---------------------------------------------------------------- 6. emboscada
def c6(c,t):
    em,ma,mi,ar,tv=T('emboscada.'),T('mais'),T('mil',2),T('arma'),T('travou.');k=Cam(chaves(t,[(29.3,60),(31,0),(33,-20)]),0,chaves(t,[(29.3,1.02),(30.4,1.08),(31.4,1.02),(33.1,1.10),(33.35,1.0)]));campo(c,k,t,0,.4,'f_lagoa');k.camada(c,.7)
    if t>ma-.3:
        u=pr(t,ma-.3,2.2)
        for i in range(16): r=sorte(i,41);w=mix(70,290,u)*(.8+.4*r.random());figura(c,'emu_b' if int(t/.16+i)%2 else 'emu_a',540+(i-7.5)*mix(46,120,u)+r.random()*30,mix(1000,1215,u)+(i%3)*34*u-abs(math.sin(t*9+i*2))*14,w,ay=1,esp=i%2==0)
    c.restore();k.camada(c);d=volta(pr(t,29.5,.4));figura(c,'metra',300,mix(1900,1480,d),560,-2,ay=1);c.restore();k.camada(c,1.2);[figura(c,'trigo',X,mix(2200,1690+q,d),620,math.sin(t*2+X)*1.6,ay=1,tinta=('#2a1230',.5),esp=X>500) for X,q in((-40,0),(330,150),(720,160),(1130,0))];c.restore()
    if t<31.3: folhinha(c,t,[(0,'2 nov'),(T('dias',0)if 0 else 29.75,'3 nov'),(30.0,'4 nov')],250,330,1.25) 
    etiqueta(c,t,'EMBOSCADA',560,520,120,'vermelha',em-.03,ma-.05,'lado','arranca',-4)
    if t>ma-.1: q=volta(pr(t,ma-.1,.35));odometro(c,t,1000*suave(pr(t,ma+.05,.55)),540,mix(-200,300,q),4,180,rot=-1.5);etiqueta(c,t,'mais de',300,160,58,'branca',ma,None,'salta',rot=-6);etiqueta(c,t,'aves',800,440,88,'amarela',T('aves'),None,'cai',rot=4)
def c6b(c,t):
    tv=T('travou.');k=Cam(chaves(t,[(33.15,-60),(33.5,0)]),chaves(t,[(33.1,40),(34.5,60)]),chaves(t,[(33.15,1.1),(33.55,1.2),(34.5,1.26)]));x,y=tremor(t,[(tv+.08,1.4)]);c.translate(x,y);campo(c,k,t,0,.5,'f_lagoa');k.camada(c);figura(c,'metra',500+(math.sin(t*90)*7 if t<tv else 0),1330,1020,0,ay=1);c.restore();fumaca_sobe(c,t,930,900,s=3,taxa=.2,vida=1.3,esc=1.3) if t>tv else None;balao(c,t,tv-.03,[[(tv,'CLIC.')]],760,330,420,220,(880,560));etiqueta(c,t,'TRAVOU!',540,565,112,'vermelha',tv+.22,None,'carimbo','cai',-8)
som(29.75,'papel',.8);som(30.0,'papel',.8);som(30.43,'impacto',.6);som(31.5,'correria',1.2);som(31.6,'ave',1);som(32.4,'ave',1);som(33.0,'sobe',.5);som(33.58,'ferro',1.2);som(33.62,'tique',1.5);som(33.8,'carimbo',1);som(33.85,'boing',.9)
for i in range(9): som(31.5+i*.06,'tique',.8,.3*math.sin(i))
# ---------------------------------------------------------------- 7. o caminhão
def c7(c,t):
    te,bo,me=T('teve'),T('botar'),T('metralhadora',1);k=Cam(0,0,chaves(t,[(34.4,1.12),(34.9,1.02),(35.4,1.1),(37.3,1.16)]));x,y=tremor(t,[(T('ideia:')+.05,.9)]);c.translate(x,y);campo(c,k,t,-30);k.camada(c);boneco(c,'major',t,540,1470,1.02,{'cabeca':chaves(t,[(34.4,9),(35.1,7),(35.35,-8),(36.1,4),(36.8,-4)]),'cabeca_y':chaves(t,[(35.2,10),(35.4,-16),(35.8,0)]),'bracos':((chaves(t,[(35.2,0),(35.45,15),(36.2,3),(36.8,9)]),0),(chaves(t,[(35.2,0),(35.45,-15),(36.2,-3),(36.8,-12)]),0))},olhar=chaves(t,[(34.5,(-.6,.8)),(35.15,(-.6,.8)),(35.35,(0,-.9)),(36.2,(.2,-.9))]),palpebra=chaves(t,[(34.5,.4),(35.2,.4),(35.35,0)]));c.restore();k.camada(c,1.3);trigal(c,t+1,1690,1700);c.restore();i=T('ideia:')
    if t>i-.05:
        q=mola(t-i,2.6,7)
        for a,b,r in((620,640,18),(650,585,28)): nuvem(c,a,b,r*min(1,q),'#fbf6e9')
        c.save();c.translate(560,330);c.scale(max(.01,q),max(.01,q));from efeitos import _tufo;_tufo(c,[(math.cos(z/10*6.283)*260,math.sin(z/10*6.283)*110,110+7*math.sin(t*3+z)) for z in range(10)]+[(0,0,170),(-140,0,130),(140,0,130)],'#fbf6e9',8);c.drawOval(skia.Rect.MakeXYWH(-290,-140,580,280),P('#fbf6e9'));u=volta(pr(t,bo,.35));figura(c,'caminhao',0,140+math.sin(t*22)*2,470*max(.01,u),0,ay=1) if t>bo else texto(c,'!',0,70,200,VERM,borda=18);c.restore()
def c7b(c,t):
    em,co=T('emu'),T('corria');u=t-37.2;k=Cam(0,0,chaves(t,[(37.2,1.08),(38.9,1.02),(39.5,1.06),(41.5,1.10)]));tr=3.5;c.translate(math.sin(t*50)*tr,math.cos(t*43)*tr);c.save();c.translate(-((t*260)%1),0);k.camada(c,.4);fundo(c,'f_trigo',x=150-(t-37.2)*70,folga=1.6);c.restore();c.restore();velocidade(c,t,.55,0,18)
    for i in range(3): X=1500-((t*1500+i*1000)%3000);trigal(c,t,1160,1050,X,corte=.45)
    k.camada(c);x1=chaves(t,[(37.2,-500),(37.7,470),(39.2,520),(41.4,330)]);corre(c,t,('caminhao',),x1,1300,800,.13,16,1.5);x2=chaves(t,[(38.9,-500),(39.6,250),(40.4,800),(41.4,1000)])
    if t>38.9: corre(c,t,('emu_a','emu_b'),x2,1440,600,.085,44)
    c.restore();etiqueta(c,t,'35 km/h?' if 0 else 'caminhão',x1 if t<40 else 330,620,70,'branca',T('caminhão.')-.05,40.3,'salta','cai',-3)
    etiqueta(c,t,'EMU',mix(300,790,pr(t,39.5,1)),760,110,'amarela',em,None,'salta',rot=-4);etiqueta(c,t,'mais rápido!',640,300,112,'verde',T('mais',1),None,'carimbo','cai',-5)
def c7c(c,t):
    ba,mi=T('balançava'),T('mirar.');k=Cam(0,0,chaves(t,[(41.4,1.0),(43.4,1.06),(44.3,1.1)]),math.sin(t*9)*3.5);x,y=tremor(t,[(mi+.05,1)]);c.translate(x,y+math.sin(t*19)*13);k.camada(c,.4);fundo(c,'f_trigo',x=-(t-41.4)*60,folga=1.6);c.restore();velocidade(c,t,.4,0,14);k.camada(c);corre(c,t,('emu_a','emu_b'),850+math.sin(t*2)*60,1160,400,.1,24,poe=False);g=math.sin(t*11)*9;c.save();c.translate(430,1390-abs(math.sin(t*9.5))*90);c.rotate(g);figura(c,'caminhao',0,0,900,0,ay=1);z=int(t/.3);clarao(c,t,-105,-492,90,-75+sorte(z).random()*60);balas(c,t,-130,-530,[-500,1000,300][z%3],-1400,abre=300,s=3);c.restore();baque(c,(t*2.1)%1,0,430,1400,360,9,d=.9);c.restore()
    q=sai(pr(t,41.6,.4));X,Y=800+math.sin(t*5.3)*170+math.sin(t*9.1)*80,900+math.cos(t*6.7)*170;c.save();c.translate(X,Y);c.scale(2.2-1.2*q,2.2-1.2*q)
    for a,h_ in((24,TINTA),(12,VERM)): c.drawCircle(0,0,150,P(h_,1,a));[c.drawLine(dx*70,dy*70,dx*215,dy*215,P(h_,1,a)) for dx,dy in((1,0),(-1,0),(0,1),(0,-1))]
    c.restore();etiqueta(c,t,'ninguém acerta',540,255,98,'vermelha',mi-.3,None,'carimbo','cai',-4)
som(34.5,'boing',.6);som(35.4,'ding',1);som(35.42,'pop',1);som(36.15,'pop',.9);som(36.7,'ferro',.6);som(37.2,'motor',1.3);som(37.3,'motor',1.2,0,3.8);som(39.3,'ave',1.1);som(39.6,'correria',1.3);som(40.15,'whoosh',.8);som(40.2,'carimbo',.8);som(41.5,'motor',1.2,0,2.7)
for z in(41.6,42.3,43.0): som(z,'tiro',.9);som(z+.2,'baque',.7)
som(41.9,'boing',.7);som(42.7,'boing',.7);som(43.3,'carimbo',1)
# ---------------------------------------------------------------- 8. o saldo
def c8(c,t):
    se,du,ba,jo,ri=T('semana,'),T('duas'),T('balas.',1),T('jornal'),T('rindo.');k=Cam(0,0,chaves(t,[(44.2,1.1),(44.9,1.02),(46.9,1.07)]));x,y=tremor(t,[(ba,1)]);c.translate(x,y);campo(c,k,t,30,.4,'f_lagoa');k.camada(c);boneco(c,'major_derrota',t,540,1480,.86,{'cabeca':math.sin(t*9)*2.4,'cabeca_y':chaves(t,[(44.3,0),(45.2,0),(45.6,26)])},piscar=False);c.restore();k.camada(c,1.15);[figura(c,'trigo',X_,1800+q_,760,math.sin(t*2+X_)*1.6,ay=1,tinta=('#2a1230',.5),esp=X_>500) for X_,q_ in((-20,0),(330,50),(720,60),(1110,0))];chuva_balas(c,t,du-.15,70,s=12,area=(-20,1100),chao=1480,l=(90,150));c.restore();etiqueta(c,t,'1 semana',540,230,110,'branca',se-.25,du-.1,'cai','arranca',-3)
    if t>du-.15: u=volta(pr(t,du-.15,.3));odometro(c,t,2500*suave(pr(t,du,.8)),540,mix(-200,300,u),4,190,rot=-1.5);etiqueta(c,t,'balas gastas',540,470,84,'vermelha',ba-.05,None,'carimbo','cai',-3)
def c8b(c,t):
    jo,ri=T('jornal'),T('rindo.');k=Cam(0,0,chaves(t,[(46.9,1.02),(48.2,1.08)]));c.save();k.camada(c,.5);fundo(c,'f_madeira',folga=1.3);c.restore();c.restore();raios(c,t,540,800,.4);jornal(c,t,47.0,('EMUS 1 x 0','EXÉRCITO'),'e o placar só aumenta',540,760,880,980,-5)
    for i,(X,Y,g) in enumerate(((265,270,-12),(840,235,10),(860,1180,-8))):
        q=mola(t-ri-i*.1,3,8);t>ri+i*.1 and (c.save(),c.translate(X,Y),c.rotate(g+math.sin(t*12+i)*6),c.scale(max(.01,q),max(.01,q)),texto(c,'HA HA!',0,0,92,'#ffd257',borda=24,sombra=8),c.restore())
def c8c(c,t):
    emb,de,po=T('embora.'),T('dez',1),T('por',0);k=Cam(chaves(t,[(48.1,-20),(49.8,20)]),0,chaves(t,[(48.1,1.05),(49.8,1.02),(53,1.08)]));x,y=tremor(t,[(de,1)]);c.translate(x,y);campo(c,k,t,-60);k.camada(c,.8);X=chaves(t,[(48.2,560),(49.9,-700)],entra);corre(c,t,('caminhao',),X,1180,640,.13,14,1.5,esp=True) if t<50 else None;trigal(c,t,1210,1300,corte=.4);c.restore();k.camada(c);u=volta(pr(t,48.5,.4));boneco(c,'emu',t,mix(1500,640,u),1480,.98,{'cabeca':chaves(t,[(48.6,-8),(49.3,-5),(49.9,3),(50.6,6),(51.3,-4),(52.2,5)]),'cabeca_y':balanco(t-52.1,3,5)*-26},olhar=chaves(t,[(48.6,(-.9,0)),(49.8,(-.9,0)),(50.1,(0,0)),(51.3,(0,0)),(51.6,(-.4,-.9)),(52.4,(0,0))]),palpebra=chaves(t,[(48.9,.35),(50.9,.35),(51.1,0)]));c.restore();k.camada(c,1.3);trigal(c,t+1,1670,1700);c.restore()
    etiqueta(c,t,'fui!',230,760,84,'branca',emb-.1,49.7,'salta','encolhe',-8);etiqueta(c,t,'2ª tentativa',540,210,88,'branca',T('tentou')-.1,de-.1,'cai','arranca',-3)
    if t>de-.1:
        for i in range(10):
            q=volta(pr(t,de-.1+i*.05,.22))
            if q>0: bala(c,130+i*91,330,118*q,-90+math.sin(t*3+i)*5)
        etiqueta(c,t,'por 1 emu',540,500,104,'amarela',T('por')-.05,None,'carimbo','cai',-4);etiqueta(c,t,'10 balas',540,175,92,'vermelha',de,None,'salta',rot=-2)
som(44.5,'baque',.7);som(45.2,'moedas',1.3);som(45.6,'moedas',1.2);som(46.13,'carimbo',1);som(47.0,'whoosh_g',.8);som(47.35,'papel',1.2);som(47.45,'grito',1);som(47.5,'pop',.8);som(47.6,'pop',.8);som(48.3,'motor',1.1,0,1.6);som(48.8,'ave',1);som(50.4,'whoosh',.5)
for i in range(10): som(51.4+i*.05,'pop',.5,.5-.1*i)
som(51.98,'carimbo',1);som(52.2,'ave',1)
# ---------------------------------------------------------------- 9. o relatório
def _rel(c):
    texto(c,'RELATÓRIO',330,130,88,TINTA);c.drawLine(60,160,600,160,P(TINTA,1,6));texto(c,'soldados',60,300,58,TINTA,'e');texto(c,'feridos:',60,366,58,TINTA,'e');texto(c,'orgulho',60,560,58,TINTA,'e');texto(c,'ferido:',60,626,58,TINTA,'e');c.drawLine(330,640,590,640,P(TINTA,1,6))
def c9(c,t):
    re_,ne,fe,og,ni,an=T('relatório'),T('nenhum'),T('ferido.'),T('orgulho,'),T('ninguém',1),T('anotou.');k=Cam(0,chaves(t,[(53,-30),(54.2,0),(56.0,0),(56.5,130)]),chaves(t,[(53,1.12),(53.7,1.02),(55.9,1.05),(56.5,1.22),(58.3,1.26)]),chaves(t,[(53,-4),(54,0),(56.5,2)]));x,y=tremor(t,[(ne+.1,1.2)]);c.translate(x,y);k.camada(c);fundo(c,'f_madeira',folga=1.35);cone(c,t,1150,-150,130,50,2100,a=.13,pisca=False);d=volta(pr(t,53.05,.4));X,Y=520,mix(-700,690,d);folha(c,X,Y,660,820,-2,1,f=_rel);c.save();c.translate(X,Y);c.rotate(-2);c.translate(-330,-410)
    if t>ne: z=mix(2.4,1,entra(pr(t,ne,.13)));c.save();c.translate(455,345);c.scale(z,z);texto(c,'0',0,50,190,'#14633f',borda=10,hb='#efe9dc');c.restore();visto(c,t,fe,560,310,.9)
    if t>an-.1: c.save();c.translate(460,600);texto(c,'?',0,20,150*max(.01,mola(t-an+.1,3,8)),VERM,borda=8,hb='#efe9dc');c.restore()
    c.restore()
    if og-.1<t: p=chaves(t,[(56.0,0),(56.5,1),(57.0,.2),(57.4,1),(58.2,.9)]);mao(c,'mao_pena',760+(1-p)*260,1040+(1-p)*240,620,math.sin(t*5)*3,ax=.01,ay=.52)
    c.restore();etiqueta(c,t,'nenhum ferido',540,190,88,'verde',ne+.1,og-.15,'cai','arranca',-3);etiqueta(c,t,'orgulho: destruído',540,150,84,'vermelha',an+.25,None,'carimbo','cai',-4)
som(53.1,'papel',1);som(54.5,'carimbo',1);som(55.35,'ding',.9);som(56.2,'whoosh',.5);som(57.05,'papel',.6);som(57.45,'boing',.9);som(57.72,'carimbo',1)
# ---------------------------------------------------------------- 10. dinheiro
def c10(c,t):
    sa,fu_,di=T('sabe'),T('funcionou?'),T('dinheiro.');k=Cam(0,0,chaves(t,[(58.2,1.12),(58.8,1.02),(59.6,1.06),(59.8,1.16),(60.6,1.2)]));x,y=tremor(t,[(di+.1,1.6)]);c.translate(x,y);k.camada(c,.5);fundo(c,'f_escritorio',x=30);cone(c,t,965,250,128,34,1500);poeira(c,t);c.restore();
    for i in range(34):
        u=t-di-.05-i*.03
        if 0<u<2: r=sorte(i,3);moeda(c,540+(r.random()-.5)*1700*u,1000-(700+900*r.random())*u+1500*u*u,34+22*r.random(),u*9+i)
    k.camada(c);m=fala(t,sa-.05,E('dinheiro.')+.06);boneco(c,'lupa',t,540,mix(1900,1445,volta(pr(t,58.22,.35))),1.0,{'cabeca':chaves(t,[(58.3,-6),(58.7,4),(59.2,-4),(59.55,0),(59.75,-8),(60.3,4)]),'cabeca_y':m[1]*-8,'bracos':((chaves(t,[(58.3,0),(58.7,7),(59.5,-4),(59.75,10)]),0),(chaves(t,[(58.3,0),(58.7,-5),(59.5,0),(59.75,-12)]),0)),'ombros':chaves(t,[(59.5,0),(59.7,16),(60.2,4)])},olhar=chaves(t,[(58.4,(0,0)),(59.3,(0,0)),(59.8,(0,-.7)),(60.2,(0,0))]),boca=m);c.restore();k.camada(c);fundo(c,'f_escritorio',x=30,abaixo=1196);c.restore()
    etiqueta(c,t,'o que funcionou?',540,240,88,'branca',sa,di-.1,'cai','arranca',-3);etiqueta(c,t,'DINHEIRO',540,285,150,'amarela',di-.02,None,'carimbo','cai',-4)
def c10b(c,t):
    re_,av,se,ci,mi=T('recompensa'),T('ave.'),T('seis'),T('cinquenta',1),T('mil',5);k=Cam(chaves(t,[(60.5,40),(62,0)]),0,chaves(t,[(60.5,1.1),(61.2,1.02),(63.5,1.05),(64.6,1.12),(65.2,1.14)]));x,y=tremor(t,[(re_+.1,.8),(mi+.05,1.5)]);c.translate(x,y);k.camada(c,.5);fundo(c,'f_guiche',y=-130);poeira(c,t);c.restore();k.camada(c);boneco(c,'faz',t,350,1330,.90,{'cabeca':chaves(t,[(60.6,-5),(61.3,5),(62.2,-3),(63.6,6),(64.5,-5)]),'bracos':((chaves(t,[(61,0),(61.5,10),(62.6,0),(63.9,13),(64.6,5)]),0),(chaves(t,[(61,0),(61.5,-10),(62.6,0),(63.9,-13),(64.6,-5)]),0))},olhar=chaves(t,[(60.7,(.8,-.4)),(62.4,(.8,-.4)),(62.8,(0,0)),(63.8,(.4,-.9))]));d=volta(pr(t,61.9,.35));boneco(c,'emu',t,mix(1700,830,d),1390,.78,{'cabeca':chaves(t,[(62,-5),(62.8,6),(63.9,-4),(64.5,5)])},olhar=chaves(t,[(62,(-.9,-.3)),(63.5,(-.9,-.3)),(63.9,(0,-.9)),(64.5,(0,0))]),pupila=.8);c.restore();k.camada(c);fundo(c,'f_guiche',y=-130,abaixo=1117);c.restore()
    h=64.35;placa(c,t,(('RECOMPENSA',88),('por ave',60)),540,250,720,240,re_-.25,se-.1,bg='#e0b548')
    if t>se-.1: u=volta(pr(t,se-.1,.32));odometro(c,t,57000*suave(pr(t,ci-.1,.85)),540,mix(-200,330,u),5,168,rot=-1.5);etiqueta(c,t,'em 6 meses',540,160,72,'branca',se,None,'cai',rot=-3);etiqueta(c,t,'recompensas pagas',540,505,68,'verde',mi-.05,None,'carimbo','cai',-3)
    for i in range(18):
        u=t-mi-i*.04
        if 0<u<1.5: r=sorte(i,13);moeda(c,540+(r.random()-.5)*1500*u,700-(500+700*r.random())*u+1600*u*u,30+18*r.random(),u*9+i)
som(58.25,'whoosh_g',.7);som(58.4,'pop',.9);som(59.62,'impacto',.9);som(59.65,'moedas',1.5);som(60.2,'moedas',1);som(61.4,'corrente',1);som(62.0,'whoosh',.6);som(62.3,'ave',.8);som(64.5,'moedas',1.4);som(64.55,'ding',1)
for i in range(14): som(63.75+i*.055,'tique',.85,.3*math.sin(i))
# ---------------------------------------------------------------- 11. fecho
def c11(c,t):
    fo,pr_,ic=T('força.'),T('precisa',1),T('incentivo');k=Cam(0,0,chaves(t,[(65.1,1.1),(65.7,1.02),(67.3,1.05),(67.9,1.12),(69.1,1.15)]));x,y=tremor(t,[(fo+.1,1.1),(ic+.1,1.5)]);c.translate(x,y);campo(c,k,t,0);k.camada(c,.85);trigal(c,t,1200,1300);c.restore();k.camada(c);q=suave(pr(t,pr_,.5))                     # gangorra: força x incentivo
    g=mix(-13,13,volta(pr(t,pr_+.1,.5)));c.save();c.translate(540,1120);c.drawPath(poli([(-110,190),(0,-10),(110,190)]),P('#6d2f26'));c.drawPath(poli([(-110,190),(0,-10),(110,190)]),P(TINTA,1,12));c.rotate(g);r=skia.Rect.MakeXYWH(-470,-26,940,40);c.drawRect(r,P('#b4593a'));c.drawRect(r,P(TINTA,1,11));figura(c,'metra',-250,-24,470,0,ay=1)
    if t>pr_: y_=mix(-900,-24,quique(pr(t,pr_,.5)));figura(c,'saco' if 0 else 'mala_fechada',300,y_,260,0,ay=1);[moeda(c,210+i*58,y_-190-(i%2)*34,38,t*2+i) for i in range(4)]
    c.restore();c.restore();etiqueta(c,t,'o problema',540,260,104,'branca',65.59,66.35,'cai','arranca',-3);etiqueta(c,t,'mais força',300,300,92,'branca',T('mais',2)-.05,None,'cai',rot=-4);visto(c,t,fo+.05,600,290,1.5,False);etiqueta(c,t,'INCENTIVO',620,520,130,'verde',ic-.02,None,'carimbo','cai',-4);etiqueta(c,t,'certo',800,670,80,'amarela',T('certo.'),None,'salta',rot=5)
def c12(c,t):
    me,qu,co,ma,em=T('me'),T('quem'),T('contratava,'),T('major',2),T('emu',2);k=Cam(0,0,chaves(t,[(69,1.14),(69.5,1.02),(71.1,1.06),(72.2,1.09),(73.4,1.13)]));x,y=tremor(t,[(em+.08,1)]);c.translate(x,y);campo(c,k,t,0);k.camada(c,.9);u1,u2=volta(pr(t,ma-.1,.32)),volta(pr(t,em-.1,.32));boneco(c,'major',t,mix(-400,175,u1),1400,.66,{'cabeca':-4,'tronco':4},olhar=(.7,0));boneco(c,'emu',t,mix(1500,915,u2),1400,.70,{'cabeca':4},olhar=(-.7,0),palpebra=.3);c.restore();k.camada(c);m=fala(t,me-.05,E('emu',2)+.06);boneco(c,'lupa',t,540,mix(1900,1470,volta(pr(t,69.0,.35))),chaves(t,[(71.0,.98),(71.4,.90)]),{'cabeca':chaves(t,[(69.1,-5),(69.6,4),(70.2,-4),(70.9,3),(71.3,-7),(71.9,0),(72.15,8),(72.9,0)]),'cabeca_y':m[1]*-7,'bracos':((chaves(t,[(69.3,0),(69.8,6),(70.6,-4),(71.3,6),(72.9,0)]),0),(chaves(t,[(69.3,0),(69.8,-9),(70.6,0),(72.1,-12),(72.9,-3)]),0)),'ombros':chaves(t,[(70,0),(70.2,10),(70.6,2)])},olhar=chaves(t,[(69.1,(0,0)),(71.1,(0,0)),(71.3,(-.9,.1)),(71.8,(-.9,.1)),(72.1,(.9,.1)),(72.6,(.9,.1)),(72.8,(0,0))]),boca=m);c.restore();k.camada(c,1.3);trigal(c,t+1,1700,1700);c.restore()
    balao(c,t,qu-.08,[[(qu,'quem você')],[(co,'CONTRATAVA?')]],540,255,800,320,(570,500));etiqueta(c,t,'o major',200,640,72,'branca',ma,None,'salta',rot=-5);etiqueta(c,t,'o emu',880,640,80,'amarela',em,None,'salta',rot=5)
som(65.3,'baque',.6);som(66.3,'pop',.8);som(66.8,'ferro',.8);som(67.35,'whoosh',.7);som(67.75,'baque',1.1);som(67.85,'carimbo',1.2);som(67.9,'moedas',1);som(69.0,'whoosh_g',.7);som(69.75,'pop',1);som(71.2,'whoosh',.6,-.5);som(71.95,'whoosh',.6,.5);som(72.1,'ave',1.1);som(72.15,'ding',1)
CENAS=[(0,5.05,c1),(5.05,12.0,c2),(12.0,17.68,c3),(17.68,19.1,c4),(19.1,22.0,c4b),(22.0,24.62,c5),(24.62,25.3,c5b),(25.3,29.35,c5c),(29.35,33.14,c6),(33.14,34.4,c6b),(34.4,37.2,c7),(37.2,41.38,c7b),(41.38,44.22,c7c),(44.22,46.92,c8),(46.92,48.1,c8b),(48.1,53.0,c8c),(53.0,58.2,c9),(58.2,60.5,c10),(60.5,65.08,c10b),(65.08,69.0,c11),(69.0,99,c12)]
TRANS=[(5.05,'cruza',.55,'emu_a'),(12.0,'rasga',.45),(17.68,'chicoteV',.34),(19.1,'chicote',.3),(22.0,'papeis',.6),(24.62,'zoom',.24),(25.3,'corte',0),(29.35,'iris',.6,540,900),(33.14,'zoom',.24),(34.4,'fumaca',.6),(37.2,'chicote',.34),(41.38,'corte',0),(44.22,'estouro',.5),(46.92,'chicoteV',.3),(48.1,'chicote',.34),(53.0,'rasga',.45),(58.2,'zoom',.28),(60.5,'chicote',.34),(65.08,'papeis',.6),(69.0,'cruza',.5,'emu_a')]
quadro=monta(globals())
