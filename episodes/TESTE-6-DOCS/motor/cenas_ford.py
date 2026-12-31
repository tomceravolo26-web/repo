from kit import *
T=Tempo('ford'); MATO=(28,92,58)
def cenas():
    C=[]; add=lambda *a,**k:C.append(Cena(*a,**k)); FL='Fordlandia_JPG'; fl=(-55.497,-3.831)
    ford=Corte(6018203107,560,crop=(.168,0,1,1),modo='arquivo',contorno=8)
    f=Foto(FL,(.0,.5,1.0),(.10,.5,1.06),par=22)
    def o1(c,t,d): slam(c,'UMA CIDADE',W/2,330,t+.12,150); slam(c,'NA AMAZÔNIA',W/2,500,t-(T('meio')-.1),150,PRETO,placa=OURO); e=out(rampa(t,-.1,.42),4); ford.des(c,W/2+(1-e)*-1100+20*t,1880)
    add(0,f,o1,cred='Fordlândia, 2010: Amit Evron · CC BY-SA 3.0  |  Ford T: '+credito(6018203107).replace('Foto: ',''),veu_=(.6,.5))
    f2=Foto(FL,(.62,.55,1.25),(.70,.55,1.4),modo='verde',par=22)
    def o2(c,t,d):
        a=1-io(rampa(t,T('nunca')-3.55,.5)); ford.des(c,W/2+70+1300*(1-a),1880) if a>0 else None; slam(c,'NUNCA',W/2,420,t-(T('nunca')-3.55),280); slam(c,'PISOU NELA',W/2,600,t-(T('pisou')-3.55),130)
    add(3.55,f2,o2,cred='Fordlândia, 2010 · Amit Evron · CC BY-SA 3.0',veu_=(.75,.6))
    f=Foto(6018203107,(.72,.62,1.35),(.24,.70,2.1),par=26,modo='quente')
    add(T('Ele',0)-.1,f,lambda c,t,d:etiqueta(c,t-.5,'Ford modelo T','PNEUS',d=9),tr='chicote',cred=credito(6018203107))
    m=Mapa(destaque=('Malaysia','Sri Lanka'),dcor=(196,120,50))
    def b4(t,d):
        a=np.zeros((H,W,4),np.uint8); a[...,3]=255; e=io5(rampa(t,0,2.2)); cam=(lerp(40,98,e),lerp(25,8,e),lerp(120,62,e))
        with tela(a) as c:
            m.des(c,cam); m.pino(c,80.7,7.5,cam,t-1.5,'CEILÃO',al='r',tam=46); m.pino(c,102,4.2,cam,t-1.8,'MALÁSIA',tam=46,dy=-50)
        return a
    add(T('E',1)-.06 if 0 else 7.42,b4,lambda c,t,d:etiqueta(c,t-.2,'Borracha: colônias','INGLESAS',d=9),tr='chicote',cred='Mapa: Natural Earth',veu_=(.5,.6))
    f=Foto(5564995346,(.35,.5,1.0),(.52,.52,1.2),par=34)
    add(T('Então,')-.08,f,lambda c,t,d:etiqueta(c,t-.35,'Ford decide plantar','1928',d=9),tr='flash',cred=ilu(5564995346))
    m5=Mapa(destaque=('Brazil',),dcor=(44,104,72)); 
    def b6(t,d):
        a=np.zeros((H,W,4),np.uint8); a[...,3]=255; e=io5(rampa(t,0,1.5)); cam=(lerp(-54,fl[0],e),lerp(-12,fl[1],e),lerp(60,13,e))
        with tela(a) as c: m5.des(c,cam); m5.pino(c,*fl,cam,t-.7,'FORDLÂNDIA',tam=62)
        return a
    add(T('plantar')-.06,b6,lambda c,t,d:etiqueta(c,t-.9,'Rio Tapajós','PARÁ',d=9),tr='zoom',cred='Mapa: Natural Earth',veu_=(.5,.6))
    f=Foto(10251909765,(.35,.45,1.0),(.62,.5,1.16),par=20,modo='verde')
    add(T('Mandou')-.08,f,None,tr='chicoteV',cred=ilu(10251909765))
    P4=[Impresso('FordlandiaHospitalDestroyed_jpg',820),Impresso('FordlandiaMainWarehouse_jpg',820),Impresso(FL,820,crop=(0,.05,.62,.85)),Impresso('Fordlandia___Escritorio_local_et_allée_de_manguiers_JPG',820)]; bg=desfoque(6516870983,'verde',.45); t0=T('hospital')-.12
    ins=[T(q)-t0-.1 for q in('hospital','serraria','caixadágua')]+[T('casas')-t0-.1]; N=['HOSPITAL','SERRARIA',"CAIXA-D'ÁGUA",'CASAS']; ro=[-4,3,-2,4]; dx=[-20,30,-30,15]
    def o7(c,t,d):
        for i,a in enumerate(ins):
            if t<a: break
            e=out(rampa(t,a,.38),4); vel=sum(1 for q in ins[i+1:] if t>q); P4[i].des(c,W/2+dx[i],840+(1-e)*1100,rot=ro[i]+(1-e)*8,k=1.04+.02*(t-a))
        i=max(0,sum(t>=a for a in ins)-1); revela(c,N[i],W/2,320,fonte(ANTON,150),rampa(t,ins[i]+.08,.3),BRANCO,'c')
    add(t0,bg,o7,tr='chicote',cred='Ruínas de Fordlândia: R. Cruzatti, A. Evron e Méduse · Wikimedia Commons',veu_=(.45,.6))
    f=Foto('Fordlandia_2_JPG',(.30,.5,1.0),(.62,.5,1.12),par=22,modo='frio')
    add(T('E',2) if 0 else 21.95,f,lambda c,t,d:slam(c,'E AS REGRAS',W/2,450,t-.4,190),cred='Fordlândia, 2005 · Méduse · CC BY-SA 3.0',veu_=(.75,.6))
    fr=Foto(9426303658,(.5,.35,1.15),(.5,.42,1.75),par=26,modo='quente'); t1=T('sirene')-.1
    def o9(c,t,d):
        for i,(n,q) in enumerate((('SIRENE','sirene'),('RELÓGIO DE PONTO','relógio'),('BEBIDA PROIBIDA','bebida'))):
            r=t-(T(q)-t1)+.03
            if r>0: e=out(rampa(r,0,.28),4); y=250+i*140; c.save(); c.translate((1-e)*-400,0); w=larg(n,fonte(ANTON,96))+110; c.drawRect(skia.Rect.MakeXYWH(70,y,w,122),P(OURO if i<2 else (200,44,38),e)); texto(c,n,125,y+98,fonte(ANTON,96),PRETO if i<2 else BRANCO,e); c.restore()
    add(t1,fr,o9,tr='flash',cred='Relógio de ponto antigo · '+ilu(9426303658),veu_=(.3,.6))
    f=Foto(2142968835,(.5,.5,1.0),(.5,.52,1.3),par=30,modo='quente')
    add(T('No',0)-.0 if 0 else 26.95,f,lambda c,t,d:(slam(c,'AVEIA',W/2,420,t-(T('aveia')-26.95),220),slam(c,'E PÊSSEGO EM LATA',W/2,600,t-(T('pêssego')-26.95),110,PRETO,placa=OURO)),tr='chicote',cred=ilu(2142968835),veu_=(.7,.6))
    f=Foto('FordlandiaMainWarehouse_jpg',(.5,.55,1.0),(.5,.55,1.25),par=16,modo='frio')
    add(T('Em',0)-.1 if 0 else 29.7,f,lambda c,t,d:(etiqueta(c,t-.1,'Revolta Quebra-Panelas','DEZ 1930',d=9),slam(c,'A PACIÊNCIA ACABOU',W/2,640,t-(T('paciência')-29.7),130)),tr='fusao',td=.4,cred='Fordlândia, 2016 · R. Cruzatti · CC BY 4.0',veu_=(.7,.65))
    f=Foto('FordlandiaHospitalDestroyed_jpg',(.30,.7,1.1),(.55,.7,1.35),par=26)
    def b13(t,d):
        q=max(0,1-t/.5); s=int(26*q*math.sin(t*70)); a=f13(t,d); return np.roll(a,(s,int(s*.6)),(1,0)) if s else a
    f13=f; add(T('Os',0)-.08 if 0 else 34.02,b13,lambda c,t,d:slam(c,'QUEBRARAM TUDO',W/2,450,t-(T('quebraram')-34.02),170,BRANCO,placa=(196,36,32)),tr='flash',cred='Ruínas de Fordlândia, 2016 · R. Cruzatti · CC BY 4.0',veu_=(.75,.6))
    f=Foto(6516870983,(.5,.65,1.0),(.5,.40,1.3),par=14,modo='noite')
    add(T('gerentes')-.2,f,lambda c,t,d:slam(c,'FUGIRAM DE BARCO',W/2,450,t-(T('fugiram')-T('gerentes')+.1),150),tr='chicoteV',cred=ilu(6516870983),veu_=(.6,.6))
    fp=Impresso(4559761998,860,modo='arquivo'); bgf=desfoque(FL,'arquivo',.55)
    add(T('Mas')-.08,bgf,lambda c,t,d:(fp.des(c,W/2,760+max(0,(t-1.5))**2*160,rot=-2+ (max(0,t-(T('não',0)-T('Mas')))*5),k=1.04),slam(c,'QUEM DERRUBOU?',W/2,360,t-.4,150)),tr='chicote',cred='Ford modelo T, 1923 · '+credito(4559761998),veu_=(.5,.6))
    f=Foto(3966757650,(.5,.5,1.0),(.45,.45,1.5),par=26)
    add(T('Foi')-.05 if 0 else 40.95,f,lambda c,t,d:slam(c,'UM FUNGO',W/2,470,t-.1,230),tr='flash',cred='Folha manchada, não é o fungo real · '+ilu(3966757650),veu_=(.7,.6))
    # gráfico: espalhadas x coladas
    rg=random.Random(5); fg=fundo((22,64,42),(6,20,14)); t2=41.92; pos=[(rg.uniform(80,1000),rg.uniform(330,1290)) for _ in range(150)]; ser=[(210,470),(820,610),(420,900),(900,1130),(180,1210)]
    def arv(c,x,y,r,col,a=1.): c.drawCircle(x,y+r*.25,r*1.05,skia.Paint(Color=cor((0,0,0),.35*a),AntiAlias=True,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,8))); [c.drawCircle(x+r*.42*math.cos(k*1.257),y+r*.42*math.sin(k*1.257),r*.62,P(tuple(min(255,int(v*(.86+.07*k))) for v in col),a)) for k in range(5)]
    def o15(c,t,d):
        revela(c,'NA MATA',W/2,240,fonte(ANTON,120),rampa(t,.1,.35),BRANCO,'c')
        for i,(x,y) in enumerate(pos): arv(c,x,y,34*out(rampa(t,i*.004,.3)),(34,84,56))
        for i,(x,y) in enumerate(ser):
            e=mola(rampa(t,.55+i*.12,.6)); arv(c,x,y,58*e,(236,184,64)); 
            if e>.5: c.drawCircle(x,y,96,skia.Paint(Color=cor(OURO,.6),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=4))
        r=rampa(t,1.3,.4); c.drawCircle(400,300,16,P(OURO,r)); texto(c,'= seringueira',432,316,fonte(BC,48),BRANCO,r)
    add(t2,fg,o15,tr='chicote',cred='Ilustração',veu_=(.3,.5))
    t3=T('Ele',1)-.08; G=[(135+ (i%7)*135,330+(i//7)*135) for i in range(56)]; org=G[24]; inf=T('praga')-t3
    def o16(c,t,d):
        revela(c,'NA PLANTAÇÃO',W/2,240,fonte(ANTON,120),rampa(t,.1,.35),BRANCO,'c')
        for i,(x,y) in enumerate(G):
            e=out(rampa(t,.05+(i//7)*.05+(i%7)*.02,.3)); D_=math.hypot(x-org[0],y-org[1]); u=io(rampa(t,inf+D_/330,.45)); col=tuple(lerp(a,b,u) for a,b in zip((236,184,64),(122,30,30))); arv(c,x,y,56*e*(1-.14*u),col)
            if 0<u<1: c.drawCircle(x,y,60+50*u,skia.Paint(Color=cor((230,60,50),1-u),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=5))
    add(t3,fg,o16,tr='cortina',cred='Ilustração',veu_=(.3,.5))
    f=Foto('Fordlandia___Escritorio_local_et_allée_de_manguiers_JPG',(.72,.5,1.0),(.40,.5,1.1),par=22,modo='quente')
    add(T('Em',2)-.1 if 0 else 48.3,f,lambda c,t,d:etiqueta(c,t-.3,'De volta ao Brasil','1945',d=9),tr='chicote',cred='Fordlândia, 2005 · Méduse · CC BY-SA 3.0',veu_=(.7,.6))
    f=Foto('FordlandiaHospitalDestroyed_jpg',(.7,.6,1.0),(.42,.6,1.2),par=26,modo='arquivo')
    def o18(c,t,d): u=out(rampa(t,T('vinte',1)-T('Prejuízo')-.1,.9)); revela(c,'PREJUÍZO',W/2,330,fonte(BCX,80),rampa(t,.05,.3),OURO,'c',ls=6); texto(c,f'US$ {int(round(20*u))} MI',W/2,560,fonte(ANTON,230),BRANCO,cl(u*3),'c',sombra=1); slam(c,'EM DINHEIRO DA ÉPOCA',W/2,690,t-(T('dinheiro')-T('Prejuízo')-.1),78,PRETO,placa=OURO)
    add(T('Prejuízo')-.08,f,o18,tr='flash',cred='Hospital de Fordlândia, 2016 · R. Cruzatti · CC BY 4.0',veu_=(.8,.6))
    f=Foto(5564995346,(.62,.55,1.6),(.52,.52,1.3),par=34,modo='quente')
    add(T('nenhuma')-.22,f,lambda c,t,d:slam(c,'NENHUMA GOTA',W/2,470,t-.25,190),cred=ilu(5564995346),veu_=(.7,.6))
    f=Foto(4559761998,(.5,.5,1.0),(.5,.55,1.25),par=30,modo='arquivo')
    add(T('parar')-.15,f,None,cred='Ford modelo T · '+credito(4559761998))
    f=Foto(FL,(.10,.5,1.10),(.0,.5,1.0),par=24,modo='quente')
    add(T('A',5)-.1 if 0 else 59.7,f,lambda c,t,d:slam(c,'FORDLÂNDIA',W/2,440,t-(T('Fordlândia')-59.7)+.05,210),tr='fusao',td=.45,cred='Fordlândia, 2010 · Amit Evron · CC BY-SA 3.0',veu_=(.7,.6))
    return C
