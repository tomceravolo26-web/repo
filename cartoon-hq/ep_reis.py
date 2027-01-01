"""Episódio 1 do estilo cartoon: o golpe de Alves Reis (Portugal, 1925). Cada cena é um palquinho; todo tempo sai da narração."""
from motor import *;from boneco import *;from numeros import *;from objetos import *;from efeitos import *;from legenda import legenda
F=Fala('reis');T,E=F.T,F.F;DUR=72.2;SER='2K 41807'
fala=lambda t,a,b,r='X':boca_da_fala(F.letras,t,r,[(a,b)])
SONS=[];som=lambda *a:SONS.append(a)
MUSICA=(113,[[50,57,62,65],[50,58,62,67],[45,52,57,61],[50,57,62,65],[43,50,58,62],[50,57,62,65],[45,52,55,61],[50,57,62,65]],[1,.5,.75,.6,1,.9,.8,.45,1,.8,.55])
MESA=1196
def lampada(c,t): cone(c,t,965,250,128,34,1500)
# ---------------------------------------------------------------- 1. gancho
def c1(c,t):
    fa,ve=T('falsos.'),T('verdadeiras.');k=Cam(chaves(t,[(0,0),(3.7,-14),(5.9,10)]),chaves(t,[(0,30),(1.7,0),(5.9,-10)]),chaves(t,[(0,1.16),(.5,1.03),(3.8,1.06),(4.9,1.10),(5.2,1.18),(5.9,1.20)]));x,y=tremor(t,[(fa+.12,1.1),(ve+.12,1.6),.18]);c.translate(x,y)
    k.camada(c,.5);fundo(c,'f_escritorio');lampada(c,t);poeira(c,t);c.restore()
    k.camada(c,.9);chuva_notas(c,t+2.0,0,16,s=3,w=(120,200),v=(330,520));c.restore()
    k.camada(c);ol=chaves(t,[(0,(.2,.9)),(1.5,(-.6,-.5)),(2.6,(0,.9)),(3.9,(.0,.9)),(4.6,(0,0))]);boneco(c,'reis',t,540,1432,1.02,{'cabeca':chaves(t,[(0,-4),(1.6,5),(2.9,-3),(3.8,-6),(5,0)]),'cabeca_y':chaves(t,[(0,0),(2.84,14),(3.1,0),(4.9,10),(5.15,-16)]),'bracos':((chaves(t,[(0,0),(1.0,7),(1.8,-4),(2.7,6),(3.2,0),(4.8,-5),(5.2,9)]),0),(chaves(t,[(0,0),(1.0,-7),(1.8,4),(2.7,-6),(3.2,0),(4.8,5),(5.2,-9)]),0)),'ombros':chaves(t,[(4.9,0),(5.1,16),(5.5,6)])},olhar=ol,palpebra=chaves(t,[(3.6,0),(3.9,.34),(4.7,.34),(4.95,0)]));c.restore()
    k.camada(c);fundo(c,'f_escritorio',abaixo=MESA);c.restore()
    k.camada(c,1.1);d=volta(pr(t,.55,.4));
    if t>.55: tecido(c,nota(SER),540,1130+(1-d)*520,570,-4+(1-d)*30+math.sin(t*1.6),t*2.2,.035)
    if t>fa: 
        g=pr(t,ve-.02,.4);c.save();c.translate(g*700,-g*260+g*g*900);carimbo(c,t,fa+.1,'FALSO',540,1130,112,-12);c.restore() if True else 0
    estouro(c,t,ve+.08,540,1110,430,.5);carimbo(c,t,ve+.1,'VERDADEIRA',540,1130,76,-9,'#14633f',1.);c.restore()
    k.camada(c,1.5);[chuva_notas(c,t+1.6,0,3,s=8+i,w=(300,430),v=(800,1150),area=a) for i,a in enumerate(((-120,90),(960,1200)))];c.restore()
    z=1+balanco(t-T('cem'),3,6)*.16
    c.save();c.translate(540,330);c.scale(z,z);
    if t<T('só')+.5: etiqueta(c,t,'100 MILHÕES',0,-40,112,'amarela',-.5,T('só')-.05,'carimbo','arranca',-3,topo='ele mandou imprimir');
    c.restore();etiqueta(c,t,'mas eram',540,215,64,'branca',T('notas')-.05,None,'cai','cai',3);etiqueta(c,t,'VERDADEIRAS!',540,335,104,'verde',ve-.02,None,'carimbo','cai',-3)
som(0,'impacto',.8);som(.55,'papel',1);som(1.8,'pop',.9);som(2.9,'carimbo',1);som(3.85,'whoosh',.7,.4);som(4.25,'baque',.6);som(4.0,'sobe',.5);som(5.05,'estouro',.9);som(5.07,'ding',1)
# ---------------------------------------------------------------- 2. cadeia
def c2(c,t):
    pl=T('plano.');k=Cam(chaves(t,[(5.8,-50),(8.8,0),(13.0,20)]),chaves(t,[(5.8,-40),(8.5,0)]),chaves(t,[(5.8,1.02),(8.8,1.05),(9.3,1.12),(11.9,1.12),(13.1,1.20),(13.7,1.5)]));x,y=tremor(t,[6.35,(pl+.15,.8)]);c.translate(x,y)
    k.camada(c,.5);fundo(c,'f_cela');cone(c,t,225,330,58,26,1500,pisca=False);poeira(c,t,34)
    n=int(54*pr(t,T('cinquenta')-.3,1.3))
    for i in range(n):                       # risquinhos na parede
        g,j=divmod(i,5);X=640+(g%4)*92;Y=520+(g//4)*92
        if j<4: linha_tinta(c,[(X+j*15,Y+s*9+math.sin(s+i)*2) for s in range(7)],7,CREME,.85)
        else: linha_tinta(c,[(X-12+s*12,Y+44-s*6) for s in range(7)],7,CREME,.85)
    c.restore();k.camada(c);sb=antecipa(pr(t,pl+.05,.45),1.5)*-1500
    so=chaves(t,[(7.1,(-.7,-.2)),(7.25,(.2,-.95)),(7.9,(.2,-.95)),(8.2,(-.7,-.2)),(9.0,(0,0)),(10.1,(0,0)),(10.5,(.9,-.7)),(11.8,(.9,-.6)),(12.2,(0,0)),(12.9,(-.9,-.8)),(13.1,(0,0))])
    boneco(c,'reis_grades',t,470,1400,1.06,{'cabeca':chaves(t,[(6.3,0),(6.9,-3),(7.25,4),(8.3,2),(8.6,0),(9.0,-5),(10.4,6),(11.8,6),(12.3,-3),(13.2,0)]),'cabeca_y':chaves(t,[(12.9,0),(13.1,12),(13.25,-14)]),'bracos':((math.sin(t*9)*1.2 if 8.9<t<9.9 or 7.2<t<7.9 else 0,0),(-math.sin(t*9)*1.2 if 8.9<t<9.9 or 7.2<t<7.9 else 0,0))},olhar=so,palpebra=chaves(t,[(5.9,.45),(7.1,.45),(7.22,0),(8.0,0),(8.2,.45),(8.7,.45),(8.95,0),(12.2,0),(12.5,.35),(13.1,0)]))
    c.restore();k.camada(c,1.12);grade(c,-400,1500,[-60,132,324,615,807,1010,1190],dy=sb);c.restore()
    k.camada(c,1.12);boneco(c,'reis_punhos',t,470,1400,1.06,{},piscar=False,sombra=False) if t<pl+.05 else None;c.restore()
    c.save();c.drawRect(skia.Rect.MakeLTRB(0,1240,W,H),skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0,1230),skia.Point(0,1330)],[cor(BEREN,0),cor(BEREN,.88)])));c.restore()
    placa(c,t,(('PORTUGAL',78),),540,235,560,140,T('portugal')-.1,T('artur')-.15);etiqueta(c,t,'1924',540,372,112,'amarela',T('novecentos')-.05,T('artur')-.2,'cai','arranca',-3);etiqueta(c,t,'Alves Reis',560,235,100,'amarela',T('alves')-.05,T('passa')+.15,'lado','arranca',-4,topo='Artur')
    if T('passa')+.25<t<T('sai'): q=volta(pr(t,T('passa')+.25,.35))-entra(pr(t,T('sai')-.25,.22));odometro(c,t,54*suave(pr(t,T('cinquenta')-.2,1.25)),540,mix(-200,265,q),2,190,rotulo='dias preso',rot=-2)
    if t>T('com'): q=mola(t-T('com'),2.6,7);_ideia(c,t,770,330,q)
def _ideia(c,t,x,y,q):
    for a,b,r in((640,560,16),(672,505,26)): nuvem(c,a,b,r*min(1,q*1.1),'#fbf6e9')
    c.save();c.translate(x,y);c.scale(max(.01,q),max(.01,q));from efeitos import _tufo;_tufo(c,[(math.cos(i/9*6.283)*170,math.sin(i/9*6.283)*100,84+6*math.sin(t*3+i)) for i in range(9)]+[(0,0,150)],'#fbf6e9',8);c.drawOval(skia.Rect.MakeXYWH(-190,-120,380,240),P('#fbf6e9'));tecido(c,nota(''),0,0,300,-7+math.sin(t*3)*3,t*4,.05,som=False);c.restore()
som(5.95,'ferro',1);som(6.0,'corrente',.8);som(6.35,'baque',.7);som(7.25,'baque',.9);som(7.3,'ferro',.5);som(8.7,'whoosh',.5);som(9.1,'baque',.9)
for i in range(18): som(10.1+i*.07,'tique',.8,.3*math.sin(i))
som(11.45,'baque',.6);som(12.85,'pop',1);som(13.15,'ferro',.9);som(13.2,'whoosh_g',.8)
# ---------------------------------------------------------------- 3. mesa do falsificador
def _contrato(c):
    texto(c,'CONTRATO',310,112,76,TINTA);c.drawLine(70,140,550,140,P(TINTA,1,6))
    for i in range(7): c.drawLine(70,196+i*42,550-(i%3)*60,196+i*42,P('#6d6570',.75,7))
def c3(c,t):
    di,pa,ca,si,iv=T('difícil.'),T('papel,'),T('carimbo,'),T('assinatura:'),T('inventado.');co=T('contrato,');k=Cam(chaves(t,[(13.6,-30),(15.6,0),(17.7,0),(18.2,70),(18.8,-40),(19.7,0)]),chaves(t,[(13.6,0),(17.7,0),(18.2,120),(18.8,200),(19.7,0)]),chaves(t,[(13.6,1.15),(14.4,1.02),(15.4,1.08),(15.7,1.02),(17.6,1.05),(18.2,1.25),(19.6,1.25),(19.85,1.0)]),chaves(t,[(13.6,-3),(14.5,0),(17.8,0),(18.2,-3),(18.8,3),(19.7,0)]));x,y=tremor(t,[(ca+.1,1.5),(iv+.13,1.3),(di+.1,.7)]);c.translate(x,y)
    k.camada(c);fundo(c,'f_madeira',folga=1.35);cone(c,t,1150,-150,130,50,2100,a=.13,pisca=False)
    if t<co+.3:                              # a nota: difícil
        d=volta(pr(t,13.95,.4));u=antecipa(pr(t,T('falsificar',1)-.02,.45));tecido(c,nota(SER),540-u*1300,690+(1-d)*-1000,860,-5+(1-d)*40-u*50,t*1.5,.02)
        if t>di-.35 and u==0: q=pr(t,di-.35,.3);mao(c,'mao_lupa',650+(1-sai(q))*600,1290+(1-sai(q))*700,520,-6+math.sin(t*3)*2)
        for s in(0,1):
            g=pr(t,di+.02+s*.11,.13)
            if g and u==0: a=(270,470) if s==0 else (810,470);b=(810,900) if s==0 else (270,900);linha_tinta(c,[(mix(a[0],mix(a[0],b[0],g),z),mix(a[1],mix(a[1],b[1],g),z)+math.sin(z*9)*7) for z in np.linspace(0,1,16)],66);linha_tinta(c,[(mix(a[0],mix(a[0],b[0],g),z),mix(a[1],mix(a[1],b[1],g),z)+math.sin(z*9)*7) for z in np.linspace(0,1,16)],46,VERM)
    if t>co-.1:                              # o contrato: fácil
        ab=sai(pr(t,co-.08,.55));folha(c,540,690,620,860,-2,max(.04,ab),f=_contrato)
        c.save();c.translate(540,690);c.rotate(-2);c.translate(-310,-430)
        if t>ca+.08: carimbo(c,t,ca+.09,'BANCO',430,600,62,-14,'#3c4f9a',sub='DE PORTUGAL')
        R=rabisco(300,110);g=pr(t,si,.72);n=int(len(R)*g)
        c.drawLine(60,760,390,760,P('#6d6570',.9,5))
        if n>3: c.drawPath(poli([(70+a,722+b) for a,b in R[:n]],False),P('#22306e',1,9))
        c.restore()
        if ca-.35<t<si+.05: u=pr(t,ca-.35,.44);h_=-900*(1-entra(u)) if t<ca+.09 else -antecipa(pr(t,ca+.2,.3),1.2)*1100;figura(c,'mao_carimbo',664,912+h_,430,-10,ay=1)
        if si-.25<t<iv-.02:
            p=R[min(len(R)-1,max(0,n-1))];e=1-sai(pr(t,si-.25,.24))+entra(pr(t,iv-.2,.18));mao(c,'mao_pena',300+p[0]+e*700,1010+p[1]+e*500,620,math.sin(t*20)*1.5,ax=.01,ay=.52)
    c.restore();etiqueta(c,t,'difícil',540,330,96,'vermelha',di-.02,T('falsificar',1)-.02,'carimbo','arranca',-4);etiqueta(c,t,'nem tanto',540,200,92,'verde',T('tanto.')-.08,pa-.1,'salta','arranca',3)
    etiqueta(c,t,'papel',190,430,66,'branca',pa,iv-.06,'lado','encolhe',-7);etiqueta(c,t,'carimbo',880,360,66,'branca',ca+.05,iv-.06,'lado','encolhe',5);etiqueta(c,t,'assinatura',300,1130,66,'branca',si+.05,iv-.06,'lado','encolhe',-4)
    estouro(c,t,iv+.1,540,690,560,.5);etiqueta(c,t,'TUDO FALSO',540,690,132,'vermelha',iv,None,'carimbo','cai',-7)
som(14.05,'papel',1);som(14.7,'whoosh',.5);som(15.03,'rasgo',.5);som(15.14,'rasgo',.5);som(15.05,'impacto',.5);som(15.65,'whoosh',.8,-.4);som(16.2,'papel',1.3);som(17.1,'boing',.7);som(17.84,'papel',.8);som(18.38,'carimbo',1.3);som(18.85,'papel',.9);som(19.1,'papel',.8);som(19.35,'papel',.7);som(19.9,'estouro',.8)
def c3b(c,t):
    b=T('banco',0);k=Cam(chaves(t,[(20.5,40),(23.2,-20)]),0,chaves(t,[(20.5,1.25),(20.9,1.06),(22.0,1.10),(22.3,1.20),(23.2,1.24)]));x,y=tremor(t,[(22.15,.9)]);c.translate(x,y)
    k.camada(c,.5);fundo(c,'f_escritorio');lampada(c,t);poeira(c,t);c.restore();k.camada(c)
    m=fala(t,T('ele')-.05,E('portugal',1)+.05);boneco(c,'reis',t,560,1410-(1-volta(pr(t,20.5,.4)))*-900,.97,{'cabeca':chaves(t,[(20.6,-7),(21.1,4),(21.7,-4),(22.1,0),(22.5,6),(23.1,2)]),'cabeca_y':m[1]*-7,'bracos':((chaves(t,[(20.9,0),(21.3,10),(21.8,-4),(22.1,12),(22.9,4)]),0),(chaves(t,[(20.9,0),(21.3,-4),(21.8,-11),(22.1,-12),(22.9,-3)]),0)),'ombros':chaves(t,[(22,0),(22.15,14),(22.6,4)])},olhar=chaves(t,[(20.9,(-.7,0)),(21.3,(0,0)),(21.9,(0,-.1)),(22.9,(.5,0))]),boca=m);c.restore()
    k.camada(c);fundo(c,'f_escritorio',abaixo=MESA);folha(c,205,1192,200,118,-8,f=lambda q:(q.scale(.33,.33),_contrato(q)));c.restore()
    balao(c,t,T('em',0)-.12,[[(T('em',0),'em'),(T('nome'),'nome'),(T('do',0),'do')],[(b,'BANCO'),(b+.28,'DE')],[(T('portugal',1),'PORTUGAL')]],540,262,760,310,(590,500))
som(20.55,'whoosh',.8);som(21.6,'pop',1);som(22.13,'impacto',.7)
# ---------------------------------------------------------------- 4. a encomenda
def c4(c,t):
    ig=T('inglesa');k=Cam(chaves(t,[(23.1,0),(24.2,120)]),0,1.05);k.camada(c,.4);fundo(c,'f_mar');c.restore()
    k.camada(c,.8);figura(c,'navio',mix(1350,760,pr(t,23.1,1.6)),905+math.sin(t*2)*8,430,math.sin(t*1.7)*2,ay=1);fumaca_sobe(c,t,mix(1350,760,pr(t,23.1,1.6))+10,690,s=4,taxa=.28,vida=1.5,esc=.7,vx=70);c.restore()
    ondas(c,t,900,8);u=suave(pr(t,23.15,1.25));X,Y=mix(-160,1240,u),760-math.sin(u*math.pi)*330
    for i in range(26):
        v=i/26*u
        if v<u-.05 and i%2==0: linha_tinta(c,[(mix(-160,1240,v+z*.022),760-math.sin((v+z*.022)*math.pi)*330) for z in(0,.33,.66,1)],9,CREME)
    c.save();c.translate(X,Y);c.rotate(mix(-26,26,u)+math.sin(t*9)*4);_envelope(c,330);c.restore();etiqueta(c,t,'Lisboa',230,1130,62,'amarela',23.2,None,'salta',rot=-5);etiqueta(c,t,'Londres',850,1130,62,'azul',24.0,None,'salta',rot=4)
def _envelope(c,w,selo_=True):
    h=w*.62;r=skia.Rect.MakeXYWH(-w/2,-h/2,w,h);c.save();c.translate(10,12);c.drawRect(r,P('#120818',.45));c.restore();c.drawRect(r,P(PAPEL));c.drawPath(poli([(-w/2,-h/2),(0,h*.12),(w/2,-h/2)]),P('#ddd3bd'));c.drawPath(poli([(-w/2,-h/2),(0,h*.12),(w/2,-h/2)]),P(TINTA,1,7));c.drawRect(r,P(TINTA,1,8));c.drawCircle(0,h*.10,w*.085,P(VERM));c.drawCircle(0,h*.10,w*.085,P(TINTA,1,6))
def c4b(c,t):
    ig,di,co,se,ab=T('inglesa'),T('dinheiro'),T('condição:'),T('segredo'),T('absoluto!');esc=pr(t,se-.1,.15)*(1-pr(t,29.0,.1));k=Cam(chaves(t,[(24.4,-20),(26.6,0),(27.4,70),(29.1,90)]),chaves(t,[(24.4,0),(29.1,0)]),chaves(t,[(24.4,1.18),(24.9,1.04),(26.8,1.08),(27.6,1.2),(28.05,1.26),(29.1,1.30)]));x,y=tremor(t,[(ab,.9),(ig+.25,.6)]);c.translate(x,y)
    k.camada(c,.5);fundo(c,'f_grafica');cone(c,t,190,210,52,32,1600);poeira(c,t);c.restore()
    k.camada(c,.85);b=math.sin(t*26)*2.5;prensa(c,t,850,1240+b,720,260)
    for i in range(9):
        q=(t-di+.1)*1.9-i*.42
        if 0<q<1.6: tecido(c,nota(''),980-q*560,820-math.sin(q*2)*330+q*q*180,230,q*130+i*20,t*6+i,.10,math.cos(q*4+i))
    c.restore();k.camada(c)
    ol=chaves(t,[(24.6,(0,0)),(25.4,(.8,-.2)),(26.3,(.3,0)),(27.3,(.9,-.1)),(29,(1,0))]);d=volta(pr(t,ig-.05,.38));boneco(c,'graf',t,mix(-400,345,d),1420,.98,{'cabeca':chaves(t,[(25.0,-3),(25.6,5),(26.9,0),(27.5,7),(28.3,4),(28.7,9),(28.9,3)]),'bracos':((0,0),(0,0)),'cabeca_y':chaves(t,[(28.5,0),(28.65,14),(28.8,0),(28.95,12),(29.1,0)])},olhar=ol);c.restore()
    if esc>0: c.drawRect(skia.Rect.MakeLTRB(-100,-100,W+100,H+100),P('#0d0612',.50*esc))
    k.camada(c,1.15);d2=volta(pr(t,co-.05,.35));m=fala(t,se-.02,E('absoluto!')+.1)
    boneco(c,'reis',t,mix(1700,790,d2),1580,1.16,{'tronco':-7,'cabeca':chaves(t,[(27.2,-4),(27.7,-10),(28.1,2),(28.6,-6)]),'cabeca_y':m[1]*-8,'bracos':((chaves(t,[(27.5,0),(28.05,13),(28.6,8)]),0),(0,0))},olhar=chaves(t,[(27.2,(-.9,0)),(27.9,(-.9,0)),(28.5,(-.2,0)),(28.8,(-.9,0))]),boca=m,palpebra=chaves(t,[(28.3,0),(28.5,.4)]));c.restore()
    k.camada(c,1.0);fundo(c,'f_escritorio',abaixo=MESA);c.restore()
    placa(c,t,(('LONDRES',92),('a gráfica oficial',44)),540,250,560,220,ig,co-.25,bg='#33568c',fg='#fff6e6')
    balao(c,t,se-.05,[[(se,'SEGREDO')],[(ab,'ABSOLUTO!')]],410,290,600,280,(735,640),treme=7)
som(23.15,'whoosh_g',.8);som(23.2,'mar',.9,0,1.4);som(23.9,'apito',.5);som(24.42,'whoosh',.8);som(24.45,'corrente',.7);som(24.75,'baque',.7);som(25.5,'maquina',.9,0,1.3);som(26.95,'whoosh',.7,.5);som(27.62,'pop',1);som(28.05,'impacto',.8)
# ---------------------------------------------------------------- 5. a prensa dispara
def c5(c,t):
    ac,du,no,qu,sa,ma=T('acreditou.'),T('duzentas'),T('notas',1),T('quinhentos,'),T('saindo'),T('mala.');fe=ma+.16;k=Cam(chaves(t,[(29.1,-60),(30.6,0),(32.7,20),(34.2,0)]),chaves(t,[(29.1,-60),(30.6,0),(32.6,60),(34.2,80)]),chaves(t,[(29.1,1.25),(29.8,1.04),(32.6,1.06),(33.0,1.14),(33.9,1.14),(34.25,2.1)],entra if t>34 else suave));x,y=tremor(t,[(ac,.7),(sa+.28,1),(fe+.08,1.5)]);w=pr(t,29.2,.4);c.translate(x+math.sin(t*61)*2.4*w,y+math.cos(t*53)*2.4*w)
    k.camada(c,.5);fundo(c,'f_grafica');cone(c,t,190,210,52,32,1600);poeira(c,t);c.restore()
    k.camada(c,.95);z_=suave(pr(t,sa-.25,.3));prensa(c,t,540,mix(1265,1010,z_),mix(1120,900,z_),520,math.sin(t*41)*.35*w);c.restore()
    k.camada(c);fundo(c,'f_escritorio',abaixo=MESA)
    for i in range(int((t-29.4)/.085)+1 if t>29.4 else 0):          # as notas saem da prensa em arco
        q=t-29.4-i*.085
        if q>1.35 or t-q>fe-.35: continue
        r=sorte(i,5);al=suave(pr(t-q,sa-.5,.3));x0,y0=mix(965,860,suave(pr(t-q,sa-.25,.3))),mix(770,600,suave(pr(t-q,sa-.25,.3)));x1,y1=mix(mix(-250,1330,r.random()),540+(r.random()-.5)*160,al),mix(mix(200,1250,r.random()),1120,al);u=q/1.35;X=mix(x0,x1,u);Yy=mix(y0,y1,u)-math.sin(u*math.pi)*(300+220*r.random());ww=mix(150,mix(300,190,al),u);tecido(c,nota('',320),X,Yy,ww,r.random()*360*(1-u*.6)+q*160,q*9+i,.12,math.cos(q*7+i))
    if t>sa-.05:
        d=quique(pr(t,sa-.05,.42));Y=mix(-500,1290,d)
        if t<fe: figura(c,'mala',540,Y+30,660,0,ay=1);baque(c,t,sa+.2,540,1280,380)
        else: z=balanco(t-fe,4,8)*.16;u=pr(t,34.05,.25);figura(c,'mala_fechada',540,1290+u*200,720*(1+u*.8),math.sin(t*40)*1.5*(t<fe+.3),ay=1,sx=1+z,sy=1-z);baque(c,t,fe,540,1285,430,11)
    c.restore();etiqueta(c,t,'acreditou!',540,250,96,'branca',ac-.05,du-.1,'salta','arranca',-4,topo='e a gráfica')
    if t>du-.1:
        u=volta(pr(t,du-.1,.35));sa_=antecipa(pr(t,sa+.5,.3),1.5) if t>sa+.5 else 0;odometro(c,t,200000*suave(pr(t,du,.95)),540,mix(-200,270,u)-sa_*600,6,148,rot=-1.5+balanco(t-du-.95,5,8)*3);etiqueta(c,t,'notas de 500 escudos',540,420,62,'amarela',no,sa+.5,'cai','arranca',2)
som(29.15,'maquina',1.25,0,3.9);som(29.9,'pop',.9);som(30.72,'whoosh',.5)
for i in range(16): som(30.8+i*.06,'tique',.9,.3*math.sin(i))
som(31.55,'baque',.7);som(31.8,'moedas',.8);som(33.1,'baque',1);som(33.4,'papel',1);som(33.95,'baque',1.2);som(33.98,'ferro',.8);som(34.05,'whoosh_g',1)
# ---------------------------------------------------------------- 6. o banco próprio
def c6(c,t):
    an,ex,ab,ba,vi=T('ano,'),T('ex-preso'),T('abriu'),T('banco.',1),T('vinte',1);k=Cam(chaves(t,[(34.3,40),(36.4,0),(38.8,-20)]),chaves(t,[(34.3,-60),(36.2,0)]),chaves(t,[(34.3,1.14),(35.5,1.03),(36.3,1.03),(36.5,1.08),(38.8,1.14)]));x,y=tremor(t,[(ab+.12,1.8),(vi+.14,.9)]);c.translate(x,y)
    k.camada(c,.4);fundo(c,'f_rua');c.restore()
    k.camada(c,.9);d=entra(pr(t,ab-.18,.28));q=balanco(t-ab-.1,4,8)*.10
    if t>ab-.18:
        Y=mix(-300,1215,d);hh=figura(c,'banco_novo',560,Y,800,0,ay=1,sx=1+q,sy=1-q);texto(c,'BANCO',560-800*.02,Y-hh*.675*(1-q),70,'#5a2136')
    c.restore();k.camada(c);baque(c,t,ab+.08,560,1215,560,13,d=.75)
    u=volta(pr(t,ex-.05,.35));pulo=abs(math.sin((t-ab-.1)*5))*26 if ab+.1<t<ab+1.3 else 0
    boneco(c,'reis',t,mix(-500,290,u),1440-pulo,.90,{'cabeca':chaves(t,[(35.8,-5),(36.1,8),(36.5,-4),(37.7,3),(38.4,-5)]),'bracos':((chaves(t,[(36,0),(36.3,-9),(36.7,12),(37.3,2),(37.8,10),(38.5,4)]),0),(chaves(t,[(36,0),(36.3,9),(36.7,-13),(37.3,-4),(37.8,-12),(38.5,-5)]),0)),'estica':1+balanco(t-ab-.1,3,6)*.05},olhar=chaves(t,[(35.7,(0,0)),(36.0,(.9,-.9)),(36.6,(.9,-.2)),(37.5,(0,0))]));c.restore()
    k.camada(c,1.0);mureta(c);c.restore()
    if t<ab+.3: z=mola(t-34.35,2.4,6);s=antecipa(pr(t,ab-.1,.3),1.5);folhinha(c,t,[(0,'1924'),(T('um',2)if 0 else 34.95,'1925')],540,430-s*900,1.75*max(.01,z))
    etiqueta(c,t,'ex-preso',300,500,70,'branca',ex,ab+.35,'lado','arranca',-6)
    placa(c,t,(('BANCO ANGOLA',62),('E METRÓPOLE',62)),590,372,600,210,ba-.35,bg='#5a2136',fg='#ffe2a0')
    selo(c,t,(('28',124),('anos',52)),850,760,168,vi);confete(c,t,ab+.1,560,900,56,1500,s=6);confete(c,t,vi+.1,830,700,20,800,s=9)
som(34.3,'fumaca',.8);som(34.45,'pop',.8);som(34.95,'rasgo',.8);som(35.6,'whoosh',.7,-.4);som(36.28,'impacto',1);som(36.3,'baque',1);som(36.35,'torcida',.8);som(36.6,'corrente',.8);som(37.88,'carimbo',1)
# ---------------------------------------------------------------- 7. comprar o Banco de Portugal
def c7(c,t):
    lo,cm,po,do,de,me=T('louca:'),T('comprar'),T('portugal',2),T('dono'),T('denunciar'),T('mesmo.');k=Cam(chaves(t,[(38.7,-20),(40.3,0),(42.1,20),(42.4,-10),(44.5,0)]),chaves(t,[(38.7,-60),(40.4,-10)]),chaves(t,[(38.7,1.0),(39.9,1.10),(40.1,1.02),(42.2,1.08),(42.6,1.16),(44.4,1.20)]));x,y=tremor(t,[(lo+.05,1),(cm+.2,1.2),(me+.1,.9)]);c.translate(x,y)
    k.camada(c,.4);fundo(c,'f_rua',x=-30);c.restore();k.camada(c,.8);fumaca_sobe(c,t,930,760,s=3,taxa=.6,vida=3,esc=.8);figura(c,'banco_grande',560,1230,1040,0,ay=1,sy=1+balanco(t-lo,5,7)*.05);c.restore()
    k.camada(c);u=volta(pr(t,39.05,.5))
    ol=chaves(t,[(39.3,(.9,-.6)),(40.0,(.9,-.6)),(40.3,(0,0)),(40.7,(.8,-.5)),(41.8,(.3,-.2)),(42.3,(0,0)),(43.2,(.8,-.3)),(44,(0,0))]);boneco(c,'reis',t,mix(-500,chaves(t,[(42.1,255),(42.6,500)]),u),1440,chaves(t,[(42.1,.88),(42.6,1.08)]),{'cabeca':chaves(t,[(39.4,-4),(40.0,9),(40.4,-4),(41.5,6),(42.3,0),(43.1,8),(43.9,-6),(44.3,0)]),'bracos':((chaves(t,[(40.4,0),(40.7,-8),(41.1,8),(42.5,10),(43.6,2)]),0),(chaves(t,[(40.4,0),(40.7,-16),(41.3,-12),(42.5,-10),(43.5,-16),(44.0,0)]),0))},olhar=ol,palpebra=chaves(t,[(43.9,0),(44.1,.45)]));c.restore()
    k.camada(c,1.0);mureta(c);c.restore()
    etiqueta(c,t,'mais louca',540,250,104,'vermelha',T('parte')-.05,cm-.2,'salta','arranca',-4,topo='a parte')
    placa(c,t,(('BANCO DE',66),('PORTUGAL',86)),560,265,600,240,T('banco',2)-.2,do-.1);etiqueta(c,t,'À VENDA?',740,640,84,'amarela',cm+.05,41.9,'carimbo','cai',-9)
    etiqueta(c,t,'DONO',520,1120,104,'amarela',do-.02,None,'carimbo','cai',-5)
    if t>de-.15:
        u=volta(pr(t,de-.15,.3));r=pr(t,me-.02,.6)
        for l in(-1,1):
            if r<1: c.save();c.translate(mix(1500,880,u)+l*r*300,470+r*r*1300);c.rotate(7+l*r*50);c.scale(.86,.86);z=sorte(6);c.clipPath(poli([((z.random()-.5)*40,yy) for yy in np.linspace(-260,260,9)]+[(l*400,260),(l*400,-260)]),True);folha(c,0,0,420,380,0,f=_denuncia);c.restore()
def _denuncia(c):
    texto(c,'DENÚNCIA',210,90,62,VERM)
    for i in range(5): c.drawLine(44,140+i*42,376-(i%2)*70,140+i*42,P('#6d6570',.75,7))
def c7b(c,t):
    pe,qu,ac,ja,dz=T('precisava'),T('quarenta'),T('ações.'),T('já',1),T('dez');B=1190;HM=760;k=Cam(0,chaves(t,[(44.5,40),(45.5,0)]),chaves(t,[(44.5,1.1),(45.2,1.02),(47.0,1.02),(47.4,1.07),(48,1.09)]));x,y=tremor(t,[(ac+.1,.9),(dz+.15,.8)]);c.translate(x,y)
    k.camada(c,.5);fundo(c,'f_escritorio',x=-60);lampada(c,t);poeira(c,t);c.restore();k.camada(c);o=chaves(t,[(45,(-.9,.2)),(46.0,(-.9,-.9)),(46.6,(-.9,-.9)),(46.9,(.9,.6)),(47.8,(.6,.3))])
    boneco(c,'reis',t,520,1330,.84,{'cabeca':chaves(t,[(45,-5),(46,-9),(46.7,-7),(47.1,8),(47.7,5)]),'cabeca_y':chaves(t,[(46.9,0),(47.3,16)])},olhar=o,palpebra=chaves(t,[(47.2,0),(47.5,.35)]));c.restore()
    k.camada(c);fundo(c,'f_escritorio',abaixo=MESA,x=-60);a=suave(pr(t,pe+.1,ac-pe));b=volta(pr(t,ja,.5),1.2);pilha(c,235,B+45,270,HM*a,t,PAPEL,2);pilha(c,845,B+45,270,HM*10/45*b,t,'#cfe3b4',5)
    yl=B+45-HM;g=pr(t,ac,.35)
    for i in range(int(26*g)):
        if i%2==0: [c.drawLine(90+i*35,yl-4,124+i*35,yl-4+(i%3-1)*3,P(h_,1,e_)) for e_,h_ in((18,TINTA),(9,'#ffd257'))]
    if t>T('dez')+.1: q=pr(t,T('dez')+.1,.4);yy=mix(B+45-HM*10/45-20,yl+30,sai(q));linha_tinta(c,[(960,mix(B+45-HM*10/45-20,yy,z)) for z in np.linspace(0,1,9)],9,VERM);etiqueta(c,t,'faltam 35 mil',832,640,40,'vermelha',T('dez')+.35,None,'salta',rot=-4)
    c.restore()
    if t>pe: etiqueta(c,t,f"{int(round(45*a))}"+'.000' if a>.02 else '0',240,yl-70 if a>=1 else B+45-HM*a-70,88,'amarela',pe,None,'salta',rot=-3,topo='ações: precisa de')
    etiqueta(c,t,'10.000',845,B+45-HM*10/45-78,76,'verde',ja+.1,None,'cai',rot=3,topo='já tinha')
som(39.0,'whoosh',.6,-.4);som(39.4,'pop',.8);som(40.0,'boing',1);som(40.45,'rasgo',.9);som(40.6,'carimbo',1);som(40.9,'corrente',.8);som(42.6,'carimbo',1);som(43.05,'papel',1);som(43.95,'rasgo',1.3);som(44.45,'fumaca',.9)
for i in range(18): som(44.75+i*.075,'papel',.45,-.4)
som(46.1,'baque',1);som(46.85,'papel',1);som(47.15,'baque',.8);som(47.5,'pop',.8)
# ---------------------------------------------------------------- 8. o caixa do Porto
def c8(c,t):
    cx,po,de=T('caixa,'),T('porto,'),T('desconfiou.');k=Cam(chaves(t,[(47.8,40),(49.4,0),(50.7,-10)]),chaves(t,[(47.8,0),(49.4,0),(49.7,-40)]),chaves(t,[(47.8,1.02),(49.3,1.06),(49.6,1.16),(50.7,1.20)]));x,y=tremor(t,[(de+.05,.8)]);c.translate(x,y)
    k.camada(c,.5);fundo(c,'f_guiche',y=-130);poeira(c,t);c.restore();k.camada(c);boneco(c,'caixa',t,540,1450,1.04,{'cabeca':chaves(t,[(48.2,-4),(48.9,3),(49.4,-2),(49.7,9),(50.3,6)]),'cabeca_x':chaves(t,[(49.3,0),(49.6,16)]),'bracos':((0,0),(chaves(t,[(48.3,0),(48.9,-5),(49.3,3),(49.6,-7),(50.4,-4)]),0))},olhar=chaves(t,[(48.1,(0,0)),(48.6,(.8,-.1)),(49.4,(.8,-.1)),(49.55,(0,0)),(50.0,(0,0)),(50.2,(.9,-.1))]),palpebra=chaves(t,[(49.3,0),(49.55,.42)]));c.restore()
    k.camada(c);fundo(c,'f_guiche',y=-130,abaixo=1117);c.restore();placa(c,t,(('PORTO',104),('dezembro de 1925',46)),330,250,480,220,po-.15,None)
    for i,(X,Y,s,r) in enumerate(((820,360,230,14),(950,560,150,24),(700,230,130,-12))):
        q=mola(t-de-.05-i*.13,2.8,7)
        if t>de+.05+i*.13: c.save();c.translate(X,Y+math.sin(t*3+i)*8);c.rotate(r+math.sin(t*4+i)*5);c.scale(q,q);texto(c,'?',0,s*.36,s,'#ffd257',borda=26,sombra=9);c.restore()
def c8b(c,t):
    nu,se,d1,d2,ig=T('números'),T('série.'),T('duas'),T('notas',2),T('número.');k=Cam(0,chaves(t,[(50.6,-20),(52.8,0)]),chaves(t,[(50.6,1.18),(51.2,1.03),(52.7,1.06),(53.9,1.06),(54.5,1.15),(54.9,1.2)]),chaves(t,[(50.6,4),(51.3,0),(53.8,0),(54.5,-2)]));x,y=tremor(t,[(d1+.1,1),(d2+.1,1.2),(ig+.12,1.8)]);c.translate(x,y)
    k.camada(c);fundo(c,'f_madeira',folga=1.35);cone(c,t,1150,-150,130,50,2100,a=.13,pisca=False);r=sorte(8)
    for i in range(13):                       # o maço conferido nota a nota
        q=volta(pr(t,50.65+i*.05,.35),1.1);o=antecipa(pr(t,d1-.22+i*.012,.34),1.4);a,b,g=r.random()*900+90,r.random()*880+200,(r.random()-.5)*70
        if o<1: tecido(c,nota(f'{int(r.random()*9)+1}{"ABDFHJL"[i%7]} {int(10000+r.random()*80000)}'),a,mix(-500,b,q)-o*1700,430,g+(1-q)*60,t*1.5+i,.03)
    for n,(tt,Y,g) in enumerate(((d1,420,-3),(d2,905,3))):
        q=pr(t,tt-.03,.15)
        if q>0: z=mix(1.9,1,entra(q));tecido(c,nota(SER),540,Y,880*z,g+(1-q)*20,t*1.3+n*2,.012,a=q)
        for s in(-1,1):
            e=pr(t,T('mesmo',1)-.02+.07*n+(s>0)*.12,.16)
            if e and q>=1: X,YY=(-261*s*-1),(64);c.save();c.translate(540,Y);c.rotate(g);c.translate(s*261,58);p=[(math.cos(v)*150*(1+.05*math.sin(v*3)),math.sin(v)*48) for v in np.linspace(-2.4,-2.4+6.7*e,40)];linha_tinta(c,p,15,VERM);c.restore()
    if t<d1+.15: L=suave(pr(t,51.3,1.3));u=sai(pr(t,51.0,.35))*(1-entra(pr(t,d1-.1,.25)));mao(c,'mao_lupa',mix(300,800,L)+math.sin(t*3)*12,1400+(1-u)*1300+math.cos(t*2.6)*30,620,mix(-10,10,L))
    c.restore();etiqueta(c,t,'número de série',540,1160,70,'branca',nu-.05,d1-.15,'salta','encolhe',-3)
    estouro(c,t,ig+.1,540,660,520,.5);etiqueta(c,t,'IGUAIS!',540,662,170,'vermelha',ig-.02,None,'carimbo','cai',-7);confete(c,t,ig+.1,540,660,24,1000,(PAPEL,NOTA),s=12)
som(47.85,'whoosh',.6);som(48.9,'corrente',.7);som(49.5,'boing',.8);som(49.55,'pop',.8);som(49.7,'pop',.7);som(49.83,'pop',.6)
for i in range(10): som(50.68+i*.05,'papel',.8,.4*math.sin(i*2))
som(51.05,'whoosh',.5);som(52.75,'whoosh',.6);som(52.95,'baque',1.1);som(53.22,'baque',1.2);som(53.95,'papel',1);som(54.1,'papel',1);som(53.2,'sobe',.8);som(54.48,'estouro',1)
# ---------------------------------------------------------------- 9. desaba e prisão
_CA=castelo(3,200,540,1215)
def c9(c,t):
    ds=T('desabou.');k=Cam(0,0,chaves(t,[(54.8,1.02),(55.5,1.10),(55.65,1.16),(56.4,1.06)]));x,y=tremor(t,[(ds,2.4),(ds+.25,1.4)]);c.translate(x,y);k.camada(c,.5);fundo(c,'f_escritorio');lampada(c,t);poeira(c,t);c.restore();k.camada(c);estouro(c,t,ds,540,760,820,.5)
    if t<ds: boneco(c,'reis',t,540,1330,1.0,{'cabeca':chaves(t,[(54.8,0),(55.2,5),(55.45,-6)])},olhar=chaves(t,[(54.9,(0,.6)),(55.2,(-.5,.2)),(55.45,(.6,.8))]),boca=VIS['U'] if t>55.3 else None)
    else: boneco(c,'reis_choque',t,540,1330+balanco(t-ds,4,6)*-26,1.0,{'estica':1+balanco(t-ds,4,6)*.09,'cabeca':math.sin(t*30)*1.2},piscar=False)
    c.restore();k.camada(c);fundo(c,'f_escritorio',abaixo=MESA);c.restore();k.camada(c,1.1);u=max(0,t-ds);i_=nota('',320);r=sorte(4)
    for X,Y,g,n in _CA:
        vx,vy,w=(r.random()-.5)*3000+(X-540)*3.2,-500-r.random()*1100,(r.random()-.5)*900;tr=math.sin(t*33+n)*(2.5 if ds-.35<t<ds else 0);XX=X+vx*u+tr;YY=Y+vy*u+2300*u*u
        if YY<H+300:
            if u==0: figura(c,i_,XX,YY,205,g+90+tr if abs(g)<80 else 0)
            else: tecido(c,i_,XX,YY,205+u*260*((n%3)/2),g+90+w*u,t*9+n,.11*min(1,u*5),math.cos(u*(4+n%5)))
    c.restore();baque(c,t,ds+.1,540,1210,620,13,d=.8)
def c9b(c,t):
    pr_,na,vi,an=T('preso'),T('navio,'),T('vinte',2),T('anos.',2)if 0 else 59.23;k=Cam(chaves(t,[(56.4,-60),(58.2,0)]),0,chaves(t,[(56.4,1.02),(58.3,1.06),(58.9,1.16),(60,1.2)]),math.sin(t*1.3)*.8);x,y=tremor(t,[(pr_+.05,1),(vi+.15,1.7),(vi+.42,1.2)]);c.translate(x,y)
    k.camada(c,.35);fundo(c,'f_mar');c.restore();X=chaves(t,[(56.3,1150),(56.95,560),(57.35,-700)]);z=chaves(t,[(56.3,1),(56.95,1.12),(57.35,1.7)]);k.camada(c,.7);figura(c,'navio',X,905+math.sin(t*1.8)*12,820*z,math.sin(t*1.5)*2.2,ay=1);fumaca_sobe(c,t,X-148*z,905-352*z,s=4,taxa=.3,vida=2,esc=1.1,vx=90) if t<57.4 else None;c.restore();ondas(c,t,870,8);k.camada(c)
    d=volta(pr(t,pr_-.12,.35));boneco(c,'reis_algema',t,540,mix(2930,1430,d),1.02,{'cabeca':chaves(t,[(57,0),(57.6,-7),(58.4,5),(58.9,0),(59.1,8)]),'cabeca_y':chaves(t,[(58.8,0),(59.0,22)]),'estica':1-balanco(t-pr_-.1,3,6)*.06},olhar=chaves(t,[(57.0,(0,.8)),(57.6,(-.8,0)),(58.2,(.8,0)),(58.7,(0,.9))]),boca=VIS['T'],palpebra=chaves(t,[(56.9,.35),(58.8,.35),(59.0,.5)]));c.restore()
    k.camada(c,1.);amurada(c,t,(1-d)*1500);c.restore();etiqueta(c,t,'preso no navio',540,250,82,'branca',T('ainda')-.1,vi-.15,'cai','arranca',-3)
    for i,x_ in enumerate((130,335,540,745,950)): q=quique(pr(t,vi+.05+i*.06,.3));q and grade(c,-1500,1330,[x_],40,dy=mix(-1600,0,q))
    etiqueta(c,t,'20 ANOS',540,330,168,'vermelha',vi+.02,None,'carimbo','cai',-5,topo='pena')
som(54.95,'sobe',.7);som(55.56,'estouro',1.2);som(55.6,'papel',1.5);som(55.75,'papel',1.3);som(56.35,'mar',1.1,0,3.6);som(56.5,'apito',.7);som(56.85,'ferro',1);som(57.1,'baque',.6)
for i in range(5): som(59.1+i*.06,'ferro',.7,.5-.25*i)
som(59.0,'carimbo',1.2)
# ---------------------------------------------------------------- 10. a conta da gráfica
def c10(c,t):
    gr,pg,se,li,ba=T('gráfica',2),T('pagar'),T('seiscentas'),T('libras'),T('banco',3);k=Cam(chaves(t,[(60,-40),(61.3,0)]),0,chaves(t,[(60,1.12),(60.8,1.02),(61.9,1.06),(62.1,1.16),(64.1,1.2)]));x,y=tremor(t,[(se+.1,1.8)]);c.translate(x,y);k.camada(c,.5);fundo(c,'f_grafica');cone(c,t,190,210,52,32,1600);poeira(c,t);c.restore();k.camada(c);ch=t>=se;estouro(c,t,se,400,640,760,.5)
    boneco(c,'graf_choque' if ch else 'graf',t,340,1420,1.02,{'cabeca':chaves(t,[(60.3,0),(60.9,5),(61.5,10),(61.9,6)]) if not ch else math.sin(t*26)*1.4,'estica':1+balanco(t-se,4,6)*.09,'cabeca_y':chaves(t,[(61.2,0),(61.8,16)]) if not ch else 0},olhar=chaves(t,[(60.3,(0,0)),(61.1,(.9,-.6)),(61.9,(.9,.7))]),piscar=not ch)
    a=sai(pr(t,pg-.25,1.0));folha(c,830,430,350,1020,2+math.sin(t*2),max(.05,a),f=_conta) if t>pg-.25 else None;c.restore()
    k.camada(c,1.0);fundo(c,'f_escritorio',abaixo=MESA);c.restore()
    for i in range(26):
        u=t-se-.1-i*.055
        if 0<u<1.5: r=sorte(i,3);moeda(c,340+(r.random()-.15)*900*u,1130-(900+500*r.random())*u+1500*u*u,30+18*r.random(),u*9+i)
    etiqueta(c,t,'600 MIL',540,1060,160,'vermelha',se,ba+.15 if 0 else None,'carimbo','cai',-5,pre='£',topo='mais de')
    etiqueta(c,t,'de volta ao Banco',560,870,62,'branca',ba-.3,None,'lado',rot=3)
def _conta(c):
    texto(c,'CONTA',175,92,64,TINTA);c.drawLine(36,118,314,118,P(TINTA,1,6))
    for i in range(14): c.drawLine(36,172+i*44,190+(i*37)%60,172+i*44,P('#6d6570',.75,7));c.drawLine(262,172+i*44,314,172+i*44,P('#6d6570',.75,7))
    c.drawLine(36,800,314,800,P(TINTA,1,6));texto(c,'£ 610.392',175,880,54,VERM)
som(60.0,'whoosh',.7);som(61.05,'maquina',.8,0,1.0);som(61.1,'papel',1);som(61.4,'papel',1);som(62.1,'estouro',1);som(62.3,'moedas',1.3);som(63.1,'whoosh',.5)
# ---------------------------------------------------------------- 11. fecho
def c11(c,t):
    fa,au=T('falsa'),T('autorização.');k=Cam(chaves(t,[(64.1,0),(66.5,0),(66.9,20)]),chaves(t,[(64.1,0),(66.5,0),(67,40)]),chaves(t,[(64.1,1.2),(64.9,1.02),(66.6,1.06),(67.1,1.14),(68.2,1.18)]),chaves(t,[(64.1,-4),(65,0)]));x,y=tremor(t,[(au+.15,1.8),(au+.62,1.3)]);c.translate(x,y);k.camada(c);fundo(c,'f_madeira',folga=1.35);cone(c,t,1150,-150,130,50,2100,a=.14,pisca=False);u=volta(pr(t,64.2,.4));tecido(c,nota(SER),540,mix(-500,440,u),900,-3+(1-u)*30,t*1.4,.015)
    for i,(tx,tt) in enumerate((('gráfica',T('única')),('desenho',T('coisa')),('numeração',fa))):
        Y=760+i*118;q=volta(pr(t,tt-.05,.28))
        if t>tt-.05: etiqueta(c,t,tx,mix(-500,430,q),Y,70,'branca',tt-.05,None,'salta',rot=-2+i);z=mola(t-tt-.12,3,8);c.save();c.translate(790,Y-4);c.scale(max(.01,z),max(.01,z));linha_tinta(c,[(-44,-4),(-28,16),(-10,36),(14,0),(40,-36),(62,-58)],40);linha_tinta(c,[(-44,-4),(-28,16),(-10,36),(14,0),(40,-36),(62,-58)],24,'#5fc58d');c.restore()
    c.restore();etiqueta(c,t,'AUTORIZAÇÃO',540,1112,100,'amarela',au-.02,None,'cai',rot=-3);etiqueta(c,t,'FALSA!',690,1235,112,'vermelha',au+.5,None,'carimbo','cai',-11);baque(c,t,au+.2,540,1190,480)
def c12(c,t):
    en,q1,va=T('então'),T('o',99) if 0 else 69.16,T('valer?');k=Cam(chaves(t,[(68.1,-30),(69,0)]),0,chaves(t,[(68.1,1.15),(68.6,1.02),(70.0,1.08),(70.6,1.10),(72.2,1.14)]));x,y=tremor(t,[(va+.05,.7)]);c.translate(x,y);k.camada(c,.5);fundo(c,'f_escritorio',x=50);lampada(c,t);poeira(c,t);c.restore();k.camada(c,.9);chuva_notas(c,t-69,0,12,s=3,w=(120,200),v=(330,520));c.restore();k.camada(c);m=fala(t,en-.05,E('valer?')+.06)
    boneco(c,'lupa',t,540,mix(1900,1440,volta(pr(t,68.12,.4))),.99,{'cabeca':chaves(t,[(68.3,-5),(68.7,3),(69.2,-4),(69.7,4),(70.1,-6),(70.8,0)]),'cabeca_y':m[1]*-7,'bracos':((chaves(t,[(68.5,0),(68.9,6),(69.6,-4),(70.2,5),(71,0)]),0),(chaves(t,[(68.5,0),(68.75,-10),(69.2,0),(70.05,-12),(70.8,-3)]),0)),'ombros':chaves(t,[(70,0),(70.15,12),(70.6,3)])},olhar=chaves(t,[(68.3,(0,0)),(69.1,(0,0)),(69.4,(-.5,-.6)),(70.0,(0,0))]),boca=m);c.restore()
    k.camada(c);fundo(c,'f_escritorio',abaixo=MESA,x=50);d=volta(pr(t,69.3,.35));tecido(c,nota(SER),540,1205+(1-d)*600,350,-3,t*2,.03) if t>69.3 else None;c.restore()
    balao(c,t,q1-.1,[[(q1,'o que faz')],[(T('uma',3)if 0 else 69.62,'uma nota')],[(va,'VALER?')]],540,250,800,340,(575,520))
som(64.1,'papel',1);som(64.9,'pop',.9);som(65.2,'pop',.9);som(65.55,'pop',1);som(66.1,'sobe',.6);som(67.15,'baque',1.2);som(67.52,'carimbo',1.4);som(68.1,'whoosh_g',.8);som(69.05,'pop',1);som(69.5,'papel',.7);som(70.05,'impacto',.6);som(70.1,'ding',1)
CENAS=[(0,5.88,c1),(5.88,13.62,c2),(13.62,20.52,c3),(20.52,23.12,c3b),(23.12,24.38,c4),(24.38,29.12,c4b),(29.12,34.3,c5),(34.3,38.78,c6),(38.78,44.48,c7),(44.48,47.86,c7b),(47.86,50.66,c8),(50.66,54.86,c8b),(54.86,56.36,c9),(56.36,60.02,c9b),(60.02,64.12,c10),(64.12,68.12,c11),(68.12,99,c12)]
# (instante do corte, tipo, duração)
TRANS=[(5.88,'grade',.5),(13.62,'fumaca',.7),(20.52,'chicote',.34),(23.12,'papeis',.7),(24.38,'chicote',.34),(29.12,'chicoteV',.34),(34.3,'mala',.5),(38.78,'zoom',.3),(44.48,'fumaca',.7),(47.86,'chicote',.34),(50.66,'zoom',.3),(54.86,'corte',0),(56.36,'papeis',.6),(60.02,'chicote',.34),(64.12,'nota',.55),(68.12,'zoom',.3)]
AMAR={'cem','milhoes','cinquenta','quatro','dias','banco','portugal','vinte','oito','duzentas','mil','quinhentos','quarenta','cinco','dez','numero','verdadeiras','plano','serie','valer','dono'}
VERMS={'falsos','dificil','inventado','absoluto','segredo','desabou','preso','seiscentas','libras','autorizacao','falsa','louca','desconfiou','cadeia'}
def _cena(c,t,tt):
    a,b,f=next(x for x in CENAS if x[0]<=t<x[1]);c.save();f(c,tt);c.restore()
def quadro(c,t):
    c.clear(cor('#120818'));tr=next(((a,k,d) for a,k,d in TRANS if d and abs(t-a)<d/2),None)
    if tr is None: _cena(c,t,t)
    else:
        a,k,d=tr;u=(t-a)/d+.5;s=1 if u<.5 else -1;v=1-abs(u*2-1)
        if k in('chicote','chicoteV'):
            e=(entra(u*2)*-1.0) if u<.5 else (1-sai(u*2-1));c.save();c.translate(*((e*W*1.05,0) if k=='chicote' else (0,e*H*1.05)));_cena(c,t,t);c.restore();velocidade(c,t,v*1.1,0 if k=='chicote' else 90)
        elif k=='zoom': z=1+entra(u*2)*.9 if u<.5 else 1.5-.5*sai(u*2-1);c.save();c.translate(W/2,H*.42);c.scale(z,z);c.translate(-W/2,-H*.42);_cena(c,t,t);c.restore();raios(c,t,W/2,H*.42,v,r0=300)
        else:
            _cena(c,t,t)
            if k=='grade':
                for i in range(7): X=77+i*154;q=quique(cl(u*2-i*.03)) if u<.5 else 1;y=mix(-2100,0,q)+(entra(cl(u*2-1))*2200 if u>=.5 else 0);grade(c,-50,2000,[X],156,dy=y)
            elif k=='mala':               # a mala fechada engole a câmera e se abre na cena seguinte
                if u<.5: z=mix(900,6200,entra(u*2));figura(c,'mala_fechada',W/2,mix(1000,H*.56,sai(u*2)),z)
                else:
                    q=entra(u*2-1)
                    for l in(-1,1): c.save();c.translate(0,l*q*1300);c.clipRect(skia.Rect.MakeLTRB(-50,-50,W+50,H/2) if l<0 else skia.Rect.MakeLTRB(-50,H/2,W+50,H+50));figura(c,'mala_fechada',W/2,H*.56,6200);c.drawLine(-50,H/2,W+50,H/2,P(TINTA,1,34));c.restore()
            elif k=='nota': q=u*2 if u<.5 else u*2-1;z=mix(.3,3.6,entra(q)) if u<.5 else mix(3.6,4.4,q);tecido(c,nota(SER,1280),mix(-300,540,sai(q)) if u<.5 else mix(540,2900,entra(q)),H*.46,1000*z,mix(-50,-88,q) if u<.5 else -88,t*8,.03)
            else: TR[k](c,u)
    acabamento(c,t);legenda(c,t,F,AMAR,VERMS)
for a,k,d in TRANS:
    if k=='fumaca': som(a-.35,'fumaca',1)
    elif k=='papeis': som(a-.3,'papel',1.4);som(a-.25,'whoosh_g',.7)
    elif k in('chicote','chicoteV','zoom'): som(a-.18,'whoosh',.9)
    elif k=='grade': som(a-.05,'ferro',1)
    elif k=='nota': som(a-.3,'whoosh_g',.9)
