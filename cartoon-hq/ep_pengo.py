"""Episódio 4 (cartoon): a maior inflação da história, Hungria, 1946. Todo tempo sai da narração."""
from palco import *
F=Fala('pengo');T,E=F.T,F.F;DUR=65.2;TRILHA='cigana'
fala=lambda t,a,b,r='X':boca_da_fala(F.letras,t,r,[(a,b)])
SONS=[];som=lambda *a:SONS.append(a)
MUSICA=(124,[[45,52,57,60],[45,52,57,60],[40,52,56,59],[45,52,57,60],[38,50,53,57],[45,52,57,60],[40,52,56,62],[45,52,57,60]],[1,.55,.8,.85,.75,.95,.9,.6,.7])
AMAR={'cem','quintilhoes','maior','nota','vinte','centavos','mil','dez','milhoes','quinze','horas','dobro','trezentos','bilhoes','rico','frango','oleo','legumes','quatrocentos','octilhoes','quatro','nove','zeros','confianca','moedinha','comida','hoje'}
VERMS={'guerra','destruido','impressora','dobravam','pesava','subisse','bueiro','lixo','derretesse','numeros'}
MESA=1268
BIG=lambda:cedula('100 QUINTILHÕES','100.000.000.000.000.000.000',1000)
VZ=lambda i:cedula(['1.000','10.000','1 MILHÃO','100.000','10 MIL','500'][i%6],'',360,['#b9d69a','#d9c08a','#a9c7cf','#d8a9a0'][i%4],['#2c4f33','#6b4a1e','#24495a','#6d2530'][i%4])
def notas_caem(c,t,n,s=1,w=(120,220),v=(300,560),area=(-60,W+60)):
    r=sorte(s,n)
    for k in range(n): l=mix(*w,r.random());ve=mix(*v,r.random());y=((t*ve+r.random()*2400)%2400)-240;x=mix(*area,r.random())+math.sin(t*1.5+k)*46;tecido(c,VZ(k),x,y,l,r.random()*360+t*(r.random()-.5)*160,t*5+k,.10,1,math.cos(t*(1.5+r.random()*2)+k) or .1)
def mercado(c,k,t,x=0): k.camada(c,1);fundo(c,'f_mercado',x=x,y=-270,folga=1.3);cone(c,t,965,250,128,34,1500);poeira(c,t);c.restore()
def balcao(c,k,x=0): k.camada(c);fundo(c,'f_mercado',x=x,y=-270,folga=1.3,abaixo=MESA);c.restore()
def rua(c,k,t,x=0): k.camada(c,.4);fundo(c,'f_budapeste',x=x,folga=1.2);poeira(c,t);c.restore()
# ---------------------------------------------------------------- 1. gancho
def c1(c,t):
    ma,ce,qu,va,vi,do=T('maior'),T('cem'),T('quintilhões.'),T('valia'),T('vinte'),T('dólar.');k=Cam(0,chaves(t,[(0,30),(1.5,0)]),chaves(t,[(0,1.18),(.5,1.03),(2.4,1.06),(3.6,1.02),(4.3,1.10),(5.8,1.16)]));x,y=tremor(t,[(.45,1.2),(ce+.1,1.3),(vi+.12,1.6)]);c.translate(x,y);mercado(c,k,t,-20);k.camada(c,.9);notas_caem(c,t+3,10,3,(110,190));c.restore();k.camada(c);boneco(c,'ilona',t,540,1440,1.02,{'cabeca':chaves(t,[(0,-4),(.9,5),(2.0,-3),(2.6,0),(3.5,6),(4.3,-7),(5.2,4)]),'cabeca_y':chaves(t,[(2.4,0),(2.55,-14),(3.0,0),(4.2,0),(4.4,16)]),'bracos':((chaves(t,[(0,0),(1,7),(2.5,-5),(3.5,4),(4.35,12)]),0),(chaves(t,[(0,0),(1,-7),(2.5,5),(3.5,-4),(4.35,-12)]),0))},olhar=chaves(t,[(0,(0,.9)),(1.4,(0,0)),(2.4,(0,-.9)),(3.5,(0,-.9)),(3.9,(0,0))]),palpebra=chaves(t,[(4.1,0),(4.4,.42)]));c.restore();balcao(c,k,-20);k.camada(c,1.08);d=quique(pr(t,.15,.4));tecido(c,BIG(),540,mix(-300,1085,d),860,-3+math.sin(t*1.5),t*2.2,.03);baque(c,t,.42,540,1260,460,11);c.restore()
    zeros(c,t,ce-.1,'100',18,540,215,92,11,.045) if t<va+.15 else None;etiqueta(c,t,'VALIA',300,165,74,'branca',va+.12,None,'cai',rot=-3);etiqueta(c,t,'US$ 0,20',540,330,165,'vermelha',vi,None,'carimbo','cai',-4)
    if t>do-.3: z=mola(t-do+.3,3,8);moeda(c,870,520,70*max(.01,z),t*3)
som(.45,'impacto',.9);som(.5,'papel',1);som(1.0,'pop',.7)
for i in range(21): som(2.4+i*.045,'tique',1,.4*math.sin(i*.4))
som(2.75,'ding',.9);som(3.8,'whoosh',.7);som(4.3,'carimbo',1.3);som(4.85,'moedas',.8)
# ---------------------------------------------------------------- 2. o país quebrado
def c2(c,t):
    hu,gu,de=T('hungria,'),T('guerra'),T('destruído');k=Cam(chaves(t,[(5.7,-60),(8.4,0),(10,20)]),0,chaves(t,[(5.7,1.1),(6.4,1.02),(8.5,1.05),(10.1,1.10)]));x,y=tremor(t,[(gu,1.2),(de+.1,1.6),(de+.45,1)]);c.translate(x,y);rua(c,k,t);k.camada(c,.8);[fumaca_sobe(c,t,X,Y,s=q,taxa=.34,vida=2.4,esc=1.5) for X,Y,q in((150,980,3),(930,930,7))]
    for i,(a,b,q) in enumerate(((240,760,gu),(850,700,de),(480,820,de+.35))): estouro(c,t,q,a,b,260,.4,s=i+2);confete(c,t,q,a,b,16,900,('#7d6a78','#4a1f45','#a79bab'),(18,50),s=i+3)
    c.restore();k.camada(c);boneco(c,'ilona',t,540,1470,.92,{'cabeca':chaves(t,[(5.8,-3),(7.0,4),(8.4,-4),(9.1,5),(9.9,-3)]),'cabeca_y':chaves(t,[(8.45,0),(8.6,18),(9.0,8),(9.1,20),(9.6,8)]),'ombros':chaves(t,[(8.4,0),(8.6,24),(9.9,14)])},olhar=chaves(t,[(5.9,(0,0)),(8.4,(0,0)),(8.6,(-.9,-.2)),(9.1,(.9,-.2)),(9.6,(0,0))]),boca=VIS['T']);c.restore();k.camada(c,1.1);mureta(c,1370);c.restore();placa(c,t,(('HUNGRIA',104),('1946',92)),540,275,580,300,hu-.12,None,bg='#2f8f63',fg='#fff6e6')
def c2b(c,t):
    go,na,di=T('governo'),T('não'),T('dinheiro.');k=Cam(0,0,chaves(t,[(10.1,1.12),(10.7,1.02),(11.0,1.06),(11.7,1.14)]));x,y=tremor(t,[(di+.05,1)]);c.translate(x,y);k.camada(c,.5);fundo(c,'f_escritorio');cone(c,t,965,250,128,34,1500);c.restore();k.camada(c);fundo(c,'f_escritorio',abaixo=1196);cofre(c,t,540,1260,720,sai(pr(t,10.45,.4)));c.restore();etiqueta(c,t,'cofre do governo',540,230,80,'branca',go-.05,di-.1,'cai','arranca',-3);etiqueta(c,t,'VAZIO!',540,270,170,'vermelha',di,None,'carimbo','cai',-5)
def c2c(c,t):
    li,im=T('ligou'),T('impressora.');w_=pr(t,li,.2);k=Cam(0,0,chaves(t,[(11.6,1.04),(12.2,1.02),(13.4,1.16)]));c.translate(math.sin(t*61)*4*w_,math.cos(t*53)*4*w_);k.camada(c,.5);fundo(c,'f_grafica');cone(c,t,190,210,52,32,1600);c.restore();k.camada(c);prensa(c,t,540,1290,1000,620*w_,math.sin(t*41)*.5*w_)
    for i in range(int(max(0,t-li)/.045)):
        q=t-li-i*.045;r=sorte(i,5);u=q/1.1
        if u<1: X=mix(900,mix(-300,1380,r.random()),u);Yy=mix(880,mix(300,1700,r.random()),u)-math.sin(u*math.pi)*(260+300*r.random());tecido(c,VZ(i),X,Yy,mix(140,330,u),r.random()*360+q*200,q*9+i,.12,1,math.cos(q*7+i) or .1)
    c.restore();etiqueta(c,t,'LIGA A IMPRESSORA!',540,240,84,'vermelha',im-.05,None,'carimbo','cai',-4)
som(5.75,'corrente',1);som(6.1,'baque',.6);som(8.53,'trovao',1);som(8.55,'impacto',.9);som(9.05,'impacto',1);som(9.4,'impacto',.7);som(10.45,'ferro',1);som(11.0,'boing',.6);som(11.05,'carimbo',1.1);som(11.97,'maquina',1.5,0,1.5);som(12.3,'carimbo',1);som(12.5,'papel',1);som(12.8,'papel',1)
# ---------------------------------------------------------------- 3. as notas crescem
def c3(c,t):
    q4,mil,fi,dez,mi,se=T('quatro,'),T('mil',1),T('fim'),T('dez'),T('milhões.'),T('seguinte,');k=Cam(0,chaves(t,[(13.4,-40),(16.0,0),(18.2,40)]),chaves(t,[(13.4,1.1),(14,1.02),(18.3,1.06)]));x,y=tremor(t,[(mil,1),(dez+.1,1.5)]);c.translate(x,y);k.camada(c);fundo(c,'f_madeira',folga=1.35);cone(c,t,1150,-150,130,50,2100,a=.13,pisca=False);a=volta(pr(t,13.95,.35));b=volta(pr(t,dez-.12,.35));tecido(c,cedula('1.000','MIL',700),540,mix(-400,520,a),620,-4,t*1.4,.02)
    if t>dez-.15: tecido(c,cedula('10.000.000','DEZ MILHÕES',900,'#d9c08a','#6b4a1e'),540,mix(2200,985,b),960,3,t*1.3+2,.02)
    c.restore();etiqueta(c,t,'1944',250,250,110,'branca',q4-.5,None,'cai',rot=-5);etiqueta(c,t,'1945',820,745,110,'amarela',T('cinco,')-.3,None,'cai',rot=5)
def c3b(c,t):
    ano,ac,no,nu=T('ano'),T('acabaram'),T('nomes'),T('números.');k=Cam(0,0,chaves(t,[(18.3,1.08),(19,1.02),(20.2,1.05),(21.1,1.12)]));x,y=tremor(t,[(ac,1),(nu+.1,1.6)]);c.translate(x,y);k.camada(c);fundo(c,'f_madeira',folga=1.35);raios(c,t,540,800,.3);d=sai(pr(t,18.45,.5));L=3600;X=mix(1100+L/2,540+L*.30-(t-18.5)*480,d);tecido(c,cedula('1'+'0'*24,'',3200,'#d8a9a0','#6d2530',.14),X,560,L,-2,t*3,.05);c.restore()
    for i,(tx,X,Y) in enumerate((('milhão',260,250),('bilhão',700,250),('trilhão',400,395),('quatrilhão',560,870),('quintilhão',520,1010))): etiqueta(c,t,tx,X,Y,78,'branca' if i%2 else 'amarela',18.55+i*.13,nu-.25+i*.05,'salta','cai',(-4,3,2,-3,4)[i])
    etiqueta(c,t,'E AGORA?',540,1010,150,'vermelha',nu+.12,None,'carimbo','cai',-5);etiqueta(c,t,'1946',260,300,130,'branca',nu+.2,None,'cai',rot=-5)
som(13.45,'whoosh',.6);som(13.9,'pop',.9);som(14.0,'papel',1);som(15.5,'carimbo',.8);som(16.9,'pop',.9);som(17.4,'papel',1.3);som(17.52,'impacto',.8);som(18.5,'papel',1.5);som(18.6,'whoosh_g',.8)
for i in range(5): som(18.55+i*.13,'pop',.8,.4*(-1)**i)
som(20.1,'whoosh',.7);som(20.45,'carimbo',1.2);som(20.5,'boing',.8)
# ---------------------------------------------------------------- 4. o preço dobra
def etiq_preco(c,t,tx,x,y,s,t0,rot=0):
    etiqueta(c,t,tx,x,y,s,'vermelha',t0,None,'carimbo','cai',rot)
def c4(c,t):
    pr_,do,qz=T('preços'),T('dobravam'),T('quinze');k=Cam(0,0,chaves(t,[(21.1,1.1),(21.7,1.02),(23.5,1.08)]));P_=[do+.02,do+.45,do+.9,do+1.35];x,y=tremor(t,[(p+.1,.9+.25*i) for i,p in enumerate(P_)]);c.translate(x,y);mercado(c,k,t);k.camada(c);relogio(c,t,300,560,190,9+15*max(0,(t-do))*1.15);n=sum(t>=p for p in P_);e=1+.10*n+(balanco(t-P_[n-1],4,7)*.14 if n else 0);c.restore();balcao(c,k);k.camada(c);figura(c,'pao',600,1330,640,0,ay=1,sy=e,sx=2-e if e<1.2 else 1);c.restore()
    for i,p in enumerate(P_):
        if p<=t<(P_[i+1] if i<3 else 99): etiqueta(c,t,f'x{2**(i+1)}',745,600-i*22,150+i*26,'vermelha',p,None,'carimbo','cai',(5,-5,6,-6)[i],topo='preço')
    etiqueta(c,t,'a cada 15 horas',540,215,92,'amarela',qz-.05,None,'cai',rot=-3)
def c4b(c,t):
    do,ma,pa,qu=T('dormir,'),T('manhã'),T('pão'),T('dobro.');n=1-suave(pr(t,ma-.12,.25));k=Cam(0,0,chaves(t,[(23.5,1.04),(24.6,1.10),(24.9,1.02),(26.0,1.05),(26.3,1.18),(26.95,1.22)]));x,y=tremor(t,[(qu+.1,1.6)]);c.translate(x,y);mercado(c,k,t,30);k.camada(c);ch=t>=qu-.1
    if ch: boneco(c,'ilona_choque',t,400,1440+balanco(t-qu+.1,4,6)*-28,.98,{'estica':1+balanco(t-qu+.1,4,6)*.09,'cabeca':math.sin(t*28)*1.3},piscar=False)
    else: boneco(c,'ilona',t,400,1440,.98,{'cabeca':chaves(t,[(23.5,0),(23.95,13),(24.6,14),(24.9,-5),(25.4,6),(25.9,7)]),'cabeca_y':chaves(t,[(23.6,0),(24.0,20),(24.6,22),(24.85,-10),(25.1,0)])},olhar=chaves(t,[(24.9,(0,0)),(25.1,(.9,.5)),(26,(.9,.3))]),palpebra=chaves(t,[(23.6,0),(23.9,1),(24.7,1),(24.85,0)]))
    c.restore();balcao(c,k,30);k.camada(c);figura(c,'pao',815,1330,430,0,ay=1);c.restore()
    if n>.01:
        c.drawRect(skia.Rect.MakeLTRB(-50,-50,W+50,H+50),P('#120a33',.66*n))
        for i in range(3): u=((t-23.7)*.8+i*.33)%1;texto(c,'z',560+u*210+i*20,760-u*360,60+80*u,CREME,borda=14,a=n*(1-u)*(t>23.9))
    etiqueta(c,t,'QUASE O DOBRO!',560,260,104,'vermelha',qu-.1,None,'carimbo','cai',-4);etiqueta(c,t,'bom dia!',540,230,90,'amarela',ma-.05,pa+.1,'salta','arranca',3)
for i,z in enumerate((21.74,22.17,22.62,23.07)): som(z,'carimbo',.9+.1*i);som(z+.02,'moedas',.5)
som(21.3,'tictac',1);som(21.8,'tictac',1);som(22.3,'tictac',1);som(22.8,'tictac',1);som(23.95,'fumaca',.6);som(24.7,'ding',1);som(25.1,'pop',.7);som(26.05,'impacto',1);som(26.1,'boing',.8)
# ---------------------------------------------------------------- 5. pesar dinheiro
def c5(c,t):
    lo,co,pe=T('loja'),T('contava'),T('pesava!');k=Cam(0,0,chaves(t,[(26.9,1.1),(27.5,1.02),(29.0,1.06),(29.25,1.14),(29.9,1.16)]));x,y=tremor(t,[(pe+.12,1.9)]);c.translate(x,y);mercado(c,k,t,0);k.camada(c);m=fala(t,pe-.05,E('pesava!')+.08);boneco(c,'vend',t,540,1290,.92,{'cabeca':chaves(t,[(27,-4),(27.6,5),(28.4,-5),(29.0,0),(29.25,7),(29.8,-3)]),'cabeca_y':m[1]*-8,'ombros':chaves(t,[(29.05,0),(29.25,18),(29.7,6)])},olhar=chaves(t,[(27,(0,.6)),(28.2,(-.7,.8)),(28.9,(0,0))]),boca=m);c.restore();balcao(c,k);k.camada(c);g=chaves(t,[(27,0),(28.9,0)]) if t<pe else -7*volta(pr(t,pe,.4));figura(c,'balanca',540,1390,760,g*.35,ay=1);B=pr(t,lo-.1,.9)
    for i in range(int(13*B)): r=sorte(i,6);q=quique(pr(t,lo-.1+i*.07,.3));figura(c,VZ(i),295+(r.random()-.5)*70,mix(-200,1126-i*15-g*4,q),220,(r.random()-.5)*26)
    c.restore();etiqueta(c,t,'contar dinheiro',540,215,92,'branca',co-.3,pe-.1,'cai','arranca',-3);riscado(c,t,T('mais',0)-.1,180,225,900,205) if t<pe-.02 else None;balao(c,t,pe-.05,[[(pe,'PESA!')]],540,250,600,250,(545,430),treme=8);etiqueta(c,t,'no quilo!',190,760,70,'amarela',pe+.3,None,'salta',rot=-6)
def c5b(c,t):
    pr_,sa,co=T('preferia'),T('salário'),T('comida.');k=Cam(0,0,chaves(t,[(29.9,1.1),(30.5,1.02),(31.6,1.07),(32.3,1.12)]));x,y=tremor(t,[(co+.1,1)]);c.translate(x,y);mercado(c,k,t,-40);k.camada(c);boneco(c,'ilona',t,540,1440,1.0,{'cabeca':chaves(t,[(30,-5),(30.6,5),(31.2,-3),(31.6,0),(31.9,-7),(32.3,4)]),'bracos':((chaves(t,[(30.2,0),(30.8,10),(31.6,-6),(31.9,8)]),0),(chaves(t,[(30.2,0),(30.8,-10),(31.6,6),(31.9,-8)]),0))},olhar=chaves(t,[(30,(0,0)),(30.9,(0,.9)),(31.6,(0,-.6)),(32,(0,.5))]));c.restore();balcao(c,k,-40);k.camada(c,1.05)
    for i,(n,X,w,r) in enumerate((('pao',260,330,-4),('legumes',560,400,0),('frango',860,330,3))):
        q=quique(pr(t,co-.25+i*.12,.35));t>co-.25+i*.12 and (figura(c,n,X,mix(-400,1340,q),w,r*(1-q)*6,ay=1),baque(c,t,co-.1+i*.12,X,1335,150,6,s=i))
    c.restore();etiqueta(c,t,'salário de hoje:',540,200,84,'branca',sa-.05,None,'cai',rot=-3);etiqueta(c,t,'COMIDA',540,350,150,'verde',co-.02,None,'carimbo','cai',-4)
for i in range(10): som(27.15+i*.07,'papel',.6,.3*math.sin(i))
som(28.3,'rasgo',.5);som(29.15,'impacto',1);som(29.18,'ferro',1);som(29.5,'pop',.8);som(30.0,'whoosh',.5);som(31.25,'pop',.8);som(31.62,'baque',1);som(31.75,'baque',.9);som(31.87,'baque',.9);som(31.95,'coco',1.1)
# ---------------------------------------------------------------- 6. o poeta
def _livro(c,x,y,w,rot,ab=0.):
    h=w*1.25;c.save();c.translate(x,y);c.rotate(rot);r=skia.Rect.MakeXYWH(-w/2,-h/2,w,h);c.save();c.translate(12,14);c.drawRect(r,P('#120818',.45));c.restore();c.drawRect(skia.Rect.MakeXYWH(-w/2+10,-h/2+12,w,h),P('#efe9dc'));c.drawRect(skia.Rect.MakeXYWH(-w/2+10,-h/2+12,w,h),P(TINTA,1,7));c.drawRect(r,P('#8a2f4a'));q=skia.Path();q.addRect(r);hachura(c,q,-32,14,TINTA,.18);c.drawRect(r,P(TINTA,1,10));c.drawRect(skia.Rect.MakeXYWH(-w*.38,-h*.38,w*.76,h*.76),P('#e0b548',1,6));texto(c,'POEMAS',0,-h*.06,w*.19,'#ffe2a0');linha_tinta(c,[(-w*.2,h*.10),(0,h*.14),(w*.2,h*.10)],8,'#ffe2a0');c.restore()
def c6(c,t):
    po,li,tr,bi,ri=T('poeta'),T('livro'),T('trezentos'),T('bilhões.'),T('rico?');k=Cam(chaves(t,[(32.3,40),(33.2,0)]),0,chaves(t,[(32.3,1.1),(33,1.02),(35.5,1.05),(35.95,1.18),(36.8,1.22)]));x,y=tremor(t,[(tr,1),(ri+.1,1.2)]);c.translate(x,y);rua(c,k,t,30);notas_caem(c,t,int(20*pr(t,tr,.6)),7) if t>tr else None;k.camada(c);boneco(c,'poeta',t,540,1450,.98,{'cabeca':chaves(t,[(32.4,-5),(33.1,5),(33.8,-4),(34.5,5),(35.3,-6),(35.9,8),(36.5,4)]),'cabeca_y':chaves(t,[(34.3,0),(34.45,-16),(34.8,0)]),'bracos':((chaves(t,[(32.5,0),(33.2,8),(34.3,-6),(34.5,16),(35.4,8),(36,14)]),0),(chaves(t,[(32.5,0),(33.2,-8),(34.3,6),(34.5,-16),(35.4,-8),(36,-14)]),0))},olhar=chaves(t,[(32.4,(0,0)),(33.2,(-.6,.6)),(34.3,(0,-.9)),(35.4,(0,-.9)),(35.8,(0,0)),(36.2,(.8,-.3))]),pupila=1.25 if 34.4<t<35.6 else 1,palpebra=chaves(t,[(35.7,0),(36,.38)]));u=volta(pr(t,li-.2,.35));o=antecipa(pr(t,tr-.15,.35),1.5)
    if t<tr+.3: _livro(c,540,mix(1900,1130,u)-o*200,250*(1-.0*o),-5+o*200+math.sin(t*3)*2) if o<1 else None
    c.restore();k.camada(c,1.1);mureta(c,1370);c.restore();etiqueta(c,t,'o poeta',540,210,90,'branca',po-.05,tr-.15,'cai','arranca',-3)
    if t>tr-.1: q=volta(pr(t,tr-.1,.32));odometro(c,t,300e9*suave(pr(t,tr,.9)),540,mix(-200,250,q),12,86,rot=-1);etiqueta(c,t,'300 bilhões',540,365,88,'amarela',bi,None,'carimbo','cai',-3)
    etiqueta(c,t,'rico?',830,560,120,'verde',ri-.03,None,'salta',rot=9)
def c6b(c,t):
    me,su,pr_=T('mercado'),T('subisse.'),T('preço');k=Cam(0,0,chaves(t,[(36.8,1.02),(39.5,1.10)]));c.translate(math.sin(t*40)*3,0);c.save();k.camada(c,.4);fundo(c,'f_budapeste',x=240-(t-36.8)*190,folga=1.7);c.restore();c.restore();velocidade(c,t,.7,0,26);X=chaves(t,[(36.8,-500),(37.3,290),(39.0,350),(39.5,520)]);k.camada(c);[tecido(c,VZ(i),X+430-((t*700+i*260)%1100),880+i*50-math.sin(((t*700+i*260)%1100)/1100*3.1)*170,150,t*200+i*50,t*6+i,.1,1,math.cos(t*6+i) or .1) for i in range(4)];boneco(c,'poeta',t,X,1470-abs(math.sin(t*11))*70,.90,{'tronco':13,'cabeca':-6+math.sin(t*11)*4,'bracos':((math.sin(t*11)*20,0),(math.sin(t*11)*20,0)),'estica':1+.05*math.sin(t*22)},olhar=(.9,-.2),sombra=False)
    for i in range(5): v=(t*2.4+i/5)%1;r=(20+46*v)*(1-v)**.4;c.drawCircle(X-180-v*420,1470-v*50,r+5,P(TINTA));c.drawCircle(X-180-v*420,1470-v*50,r,P('#cfc4cf'))
    corre(c,t,('carrinho',),X+440,1420,600,.12,26,3,esp=True,poe=False)
    c.restore();c.save();c.translate(-((t*1500)%300),0);mureta(c,1370);c.restore();etiqueta(c,t,'CORRE!',300,250,130,'amarela',T('correu'),pr_-.1,'lado','arranca',-5)
    if t>pr_-.1:                              # o preço sobe na frente dele
        q=volta(pr(t,pr_-.1,.3));V=10**(3+4*pr(t,pr_,.95));etiqueta(c,t,'preço',300,200,90,'branca',pr_-.1,None,'cai',rot=-3);odometro(c,t,V,540,mix(-300,360,q),8,120,rot=-1.5+math.sin(t*18)*1.2);p=poli([(-54,60),(-54,-20),(-110,-20),(0,-130),(110,-20),(54,-20),(54,60)]);c.save();c.translate(900,620-((t*300)%90));c.drawPath(p,P(VERM));c.drawPath(p,P(TINTA,1,11));c.restore()
def c6c(c,t):
    de,fr,do,ol,le=T('deu'),T('frango,'),T('dois'),T('óleo'),T('legumes.');k=Cam(0,0,chaves(t,[(39.5,1.1),(40.1,1.02),(41.9,1.05),(42.7,1.12)]));x,y=tremor(t,[(fr+.1,1),(ol,1),(le+.1,1)]);c.translate(x,y);mercado(c,k,t,10);k.camada(c);boneco(c,'poeta',t,540,1340,.90,{'cabeca':chaves(t,[(39.6,-4),(40.0,-9),(40.7,0),(41.2,2),(41.9,9),(42.5,-4)]),'cabeca_y':chaves(t,[(41.9,0),(42.3,24)]),'ombros':chaves(t,[(41.9,0),(42.2,-14)])},olhar=chaves(t,[(39.6,(0,0)),(40.05,(-.9,.7)),(40.9,(0,.9)),(41.9,(.9,.7)),(42.4,(0,0))]),boca=VIS['T'] if t>fr+.3 else None,palpebra=chaves(t,[(42.0,0),(42.3,.4)]));c.restore();balcao(c,k,10);k.camada(c,1.05)
    for i,(n,X,w,tt,tx) in enumerate((('frango',230,360,fr,'1 frango'),('garrafas',540,220,do+.2,'2 litros de óleo'),('legumes',845,370,le,'legumes'))):
        q=quique(pr(t,tt-.15,.35))
        if t>tt-.15: figura(c,n,X,mix(-400,1345,q),w,0,ay=1);baque(c,t,tt+.02,X,1340,170,7,s=i);
    c.restore();etiqueta(c,t,'300 bilhões =',540,190,96,'amarela',de-.05,None,'cai',rot=-3);etiqueta(c,t,'só isso',540,340,130,'vermelha',le+.3,None,'carimbo','cai',-4)
som(32.5,'pop',.8);som(33.2,'papel',.9);som(34.3,'whoosh',.7)
for i in range(16): som(34.4+i*.055,'tique',.85,.3*math.sin(i))
som(34.5,'torcida',1);som(35.04,'carimbo',1);som(35.95,'ding',.9);som(36.3,'boing',.6);som(36.85,'correria',1.5,0,2.5);som(37.0,'whoosh',.9);som(38.35,'pop',.9)
for i in range(16): som(38.45+i*.06,'tique',.9)
som(38.5,'sobe',.8);som(40.15,'baque',1);som(40.2,'coco',1.2);som(40.9,'baque',.9);som(40.95,'ferro',.3);som(42.05,'baque',.9);som(42.22,'carimbo',1);som(42.4,'boing',.7)
# ---------------------------------------------------------------- 7. a moeda nova
def florim(c,x,y,r,g=0):
    """Moeda fictícia com FLORIM escrito em volta."""
    k=max(.06,abs(math.cos(g)));c.save();c.translate(x,y);c.scale(k,1);c.drawCircle(r*.05,r*.05,r*1.02,P('#120818',.45));c.drawCircle(0,0,r,P('#e0b548'));q=skia.Path();q.addCircle(0,0,r);hachura(c,q,-32,r*.07,'#7a5310',.22);c.drawCircle(0,0,r,P(TINTA,1,r*.07));c.drawCircle(0,0,r*.84,P('#7a5310',1,r*.035));texto(c,'1',0,r*.22,r*.95,'#7a5310',borda=r*.06,hb='#f6dc93');texto(c,'FLORIM',0,r*.58,r*.26,'#7a5310');c.drawArc(skia.Rect.MakeXYWH(-r*.92,-r*.92,r*1.84,r*1.84),190,70,False,P('#fff3c4',1,r*.05));c.restore()
def c7(c,t):
    ag,tr,mo,um,no,va=T('agosto,'),T('trocaram'),T('moeda.'),T('uma'),T('nova'),T('valia',1);k=Cam(0,0,chaves(t,[(42.7,1.1),(43.3,1.02),(45.3,1.05),(46.4,1.12)]));x,y=tremor(t,[(mo,1),(no,1.3)]);c.translate(x,y);rua(c,k,t,-20);raios(c,t,540,850,.35) if t>mo-.1 else None;k.camada(c);o=antecipa(pr(t,mo-.05,.4),1.6);
    if t<mo+.3:
        for i in range(9): r=sorte(i,23);tecido(c,VZ(i),540+(r.random()-.5)*360-o*1300*(1 if i%2 else -1),1180-i*46-o*300,470,(r.random()-.5)*30+o*90,t*2+i,.04)
    if t>mo: z=max(.01,mola(t-mo-.02,2.6,6));florim(c,540,850,300*z,(1-pr(t,mo,.7))*9);
    c.restore();
    if t<mo+.1: folhinha(c,t,[(0,'31 jul'),(ag-.1,'1º ago')],540,380,1.9)
    etiqueta(c,t,'dinheiro novo',540,270,110,'verde',mo+.1,None,'cai',rot=-3)
def c7b(c,t):
    qt,oc,an=T('quatrocentos'),T('octilhões'),T('antigas.');k=Cam(0,0,chaves(t,[(46.4,1.06),(47.0,1.02),(48.3,1.06)]));x,y=tremor(t,[(qt+.1,1.6),(oc,1)]);c.translate(x,y);rua(c,k,t,10);k.camada(c);g=10*volta(pr(t,qt-.05,.5))*math.cos(0);c.save();c.translate(540,1290);p=poli([(-120,90),(0,-30),(120,90)]);c.drawPath(p,P('#6d2f26'));c.drawPath(p,P(TINTA,1,12));c.rotate(-g);r=skia.Rect.MakeXYWH(-500,-50,1000,42);c.drawRect(r,P('#b4593a'));c.drawRect(r,P(TINTA,1,11));florim(c,-385,-165,115)
    for l in range(7):
        for j in range(7-l): r=sorte(l,j);figura(c,VZ(l*3+j),300+(j-(6-l)/2)*58,-82-l*62,230,(r.random()-.5)*36)
    c.restore();c.restore();etiqueta(c,t,'1 florim novo',540,215,92,'amarela',46.45,None,'salta',rot=-3);etiqueta(c,t,'400 octilhões',540,370,112,'vermelha',qt,None,'carimbo','cai',-4);etiqueta(c,t,'de pengôs velhos',540,505,64,'branca',an-.4,None,'cai',rot=2)
def c7c(c,t):
    qu,vi,ze=T('quatro,',1),T('vinte',1),T('zeros.');k=Cam(0,0,chaves(t,[(48.3,1.14),(48.8,1.02),(50.7,1.08)]));x,y=tremor(t,[(qu,1.4),(ze+.1,1.2)]);c.translate(x,y+math.sin(t*50)*(2 if vi<t<ze else 0));k.camada(c);fundo(c,'f_madeira',folga=1.35);c.restore();raios(c,t,540,760,.4,r0=620);zeros(c,t,qu-.05,'4',29,540,400,176,6,.052,CREME);etiqueta(c,t,'29 zeros',540,210,110,'amarela',ze-.25,None,'carimbo','cai',-4)
som(42.8,'whoosh',.5);som(43.2,'papel',1);som(44.45,'whoosh_g',.8);som(44.55,'ding',1);som(45.0,'moedas',.8);som(46.5,'impacto',1);som(46.55,'ferro',.6);som(47.05,'carimbo',.9);som(48.55,'impacto',.9)
for i in range(29): som(48.6+i*.052,'tique',1.1,.5*math.sin(i*.5))
som(49.6,'carimbo',1);som(50.1,'ding',.8)
# ---------------------------------------------------------------- 8. pro bueiro
def c8(c,t):
    ve,ru,va,bu=T('velhas?'),T('rua.'),T('varriam'),T('bueiro.');k=Cam(chaves(t,[(50.7,40),(53,0),(55.4,-20)]),0,chaves(t,[(50.7,1.1),(51.4,1.02),(53.6,1.05),(55.4,1.14)]));x,y=tremor(t,[(bu+.05,.9)]);c.translate(x,y);k.camada(c,1);fundo(c,'f_sarjeta',folga=1.2);cone(c,t,120,-60,62,34,1800,a=.13);ci=[(t-53.3)%.85/.85];passo=int((t-53.3)/.85) if t>53.3 else 0
    for i in range(34):
        r=sorte(i,51);X0=mix(60,1020,r.random());Y0=mix(1120,1370,r.random());tt=53.5+(1-r.random())*1.5;u=pr(t,tt,.55);q=pr(t,51.0+r.random()*1.2,.6)
        if u<1 and q>0: tecido(c,VZ(i),mix(X0,540,entra(u)),mix(mix(-200,Y0,quique(q)),1100,entra(u)),210*(1-.75*entra(u)),r.random()*360+u*200,t*3+i,.05,1,.62)
    u=sai(pr(t,va-.3,.6));figura(c,'gari',mix(1700,830,u)+math.sin((t-53.3)*7.4)*46*(t>va),1400,600,math.sin((t-53.3)*7.4)*4*(t>va),ay=1);c.restore();etiqueta(c,t,'e as notas velhas?',540,225,84,'branca',T('notas')-.05,va-.1,'cai','arranca',-3);etiqueta(c,t,'PRO BUEIRO',540,250,140,'vermelha',bu-.05,None,'carimbo','cai',-4);baque(c,t%.85,0,560,1330,160,6,s=passo) if t>va else None
for i in range(5): som(53.5+i*.42,'varre',1.2)
som(51.1,'pop',.8);som(51.6,'papel',.9);som(52.1,'papel',.9);som(54.68,'carimbo',1.1);som(54.75,'bolhas',.6,0,.7)
# ---------------------------------------------------------------- 9. fecho
def c9(c,t):
    na,pa,ac,co=T('não',2) if 0 else 55.96,T('papel.'),T('acabou',1),T('confiança.');k=Cam(0,0,chaves(t,[(55.4,1.1),(56.0,1.02),(57.6,1.05),(58.5,1.10),(58.8,1.20),(59.7,1.23)]));x,y=tremor(t,[(pa+.3,.9),(co+.1,1.8)]);c.translate(x,y);k.camada(c);fundo(c,'f_madeira',folga=1.35);cone(c,t,1150,-150,130,50,2100,a=.13,pisca=False);u=volta(pr(t,55.45,.4));o=pr(t,co+.05,.9)
    if o==0: tecido(c,BIG(),540,mix(-500,820,u),900,-3+(1-u)*30,t*1.4,.02)
    else:
        for l in(-1,1): c.save();c.translate(540+l*o*330,820+o*o*900);c.rotate(-3+l*o*36);z=sorte(6);c.clipPath(poli([((z.random()-.5)*50,yy) for yy in np.linspace(-300,300,11)]+[(l*600,300),(l*600,-300)]),True);figura(c,BIG(),0,0,900);c.restore()
    c.restore();estouro(c,t,co+.02,540,820,460,.45);etiqueta(c,t,'falta de papel',540,300,96,'branca',T('papel.')-.5,ac-.05,'cai','arranca',-3);visto(c,t,pa+.1,860,270,1.5,False) if t<ac+.05 else None;etiqueta(c,t,'falta de',540,200,80,'branca',T('falta',1),None,'cai',rot=-3);etiqueta(c,t,'CONFIANÇA',540,335,142,'vermelha',co-.02,None,'carimbo','cai',-4)
def c10(c,t):
    ag,se,sa,de,am,qu,co,ho=T('agora'),T('se'),T('salário',1),T('derretesse'),T('amanhã,'),T('que',-1),T('comprava'),T('hoje?');k=Cam(0,0,chaves(t,[(59.7,1.14),(60.3,1.02),(62.9,1.06),(63.5,1.12),(65.2,1.17)]));x,y=tremor(t,[(ho+.06,1)]);c.translate(x,y);mercado(c,k,t,0);k.camada(c,.9);notas_caem(c,t,9,3,(110,190));c.restore();k.camada(c);m=fala(t,ag-.05,E('hoje?')+.06);boneco(c,'lupa',t,540,mix(1900,1440,volta(pr(t,59.72,.35))),.99,{'cabeca':chaves(t,[(59.9,-5),(60.3,4),(61.0,-4),(61.7,5),(62.4,-5),(63.0,0),(63.4,-6),(63.85,5),(64.5,0)]),'cabeca_y':m[1]*-7,'bracos':((chaves(t,[(60,0),(60.5,6),(61.4,-4),(62.2,5),(63.3,-3),(63.8,7)]),0),(chaves(t,[(60,0),(60.4,-9),(61.1,0),(61.8,-11),(62.6,0),(63.7,-12),(64.6,-3)]),0)),'ombros':chaves(t,[(63.6,0),(63.8,12),(64.3,3)])},olhar=chaves(t,[(59.9,(0,0)),(61.3,(0,0)),(61.7,(-.4,.9)),(62.3,(-.4,.9)),(62.9,(0,0))]),boca=m);c.restore();balcao(c,k);k.camada(c);d=volta(pr(t,sa-.1,.35));u=pr(t,de,.9)
    if t>sa-.1:
        tecido(c,cedula('SALÁRIO','',700),540,mix(1700,1215,d)+u*20,420,-3,t*2,.03+.10*u,1,1-.55*u)
        for i in range(6): v=(t*1.3+i/6)%1;X=370+i*68;u>.15 and (c.drawOval(skia.Rect.MakeXYWH(X-11,1270+v*150,22,34*(1-v*.4)+4),P(TINTA)),c.drawOval(skia.Rect.MakeXYWH(X-7,1274+v*150,14,26*(1-v*.4)),P('#b9d69a')))
    c.restore();
    if qu<t or co-.4<t: balao(c,t,63.0,[[(63.02,'o que você')],[(co,'COMPRAVA')],[(ho,'HOJE?')]],540,270,800,390,(575,520))
    etiqueta(c,t,'se o salário derretesse',540,225,70,'branca',se,62.45,'cai','arranca',-3)
som(55.5,'papel',1);som(56.55,'pop',.7);som(57.25,'rasgo',.5);som(58.65,'rasgo',1.5);som(58.67,'impacto',1);som(59.75,'whoosh_g',.7);som(60.9,'pop',.9);som(61.2,'papel',.8);som(61.7,'bolhas',.9,0,1.);som(63.0,'pop',1);som(63.4,'pop',.7);som(63.8,'ding',1)
CENAS=[(0,5.66,c1),(5.66,10.06,c2),(10.06,11.64,c2b),(11.64,13.34,c2c),(13.34,18.3,c3),(18.3,21.1,c3b),(21.1,23.46,c4),(23.46,26.88,c4b),(26.88,29.86,c5),(29.86,32.26,c5b),(32.26,36.76,c6),(36.76,39.54,c6b),(39.54,42.68,c6c),(42.68,46.4,c7),(46.4,48.34,c7b),(48.34,50.76,c7c),(50.76,55.42,c8),(55.42,59.72,c9),(59.72,99,c10)]
TRANS=[(5.66,'fumaca',.65),(10.06,'chicote',.34),(11.64,'zoom',.26),(13.34,'papeis',.6),(18.3,'chicoteV',.34),(21.1,'rasga',.42),(23.46,'iris',.55,400,800),(26.88,'chicote',.34),(29.86,'zoom',.26),(32.26,'papeis',.6),(36.76,'chicote',.34),(39.54,'zoom',.26),(42.68,'fumaca',.6),(46.4,'chicoteV',.3),(48.34,'zoom',.26),(50.76,'rasga',.42),(55.42,'chicote',.34),(59.72,'iris',.55,540,820)]
quadro=monta(globals())
