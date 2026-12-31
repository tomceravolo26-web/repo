from kit import *
T=Tempo('aviao'); VER=(210,40,34); VD=(70,190,120)
G='C_GAUN_604_Boeing_767_233_Air_Canada__the__Gimli_Glider__Tor'; MJ='Air_Canada_767_C_GAUN_Gimli_Glider_jpg'
YUL=(-73.74,45.47);YOW=(-75.67,45.32);YEG=(-113.58,53.31);RED=(-93.8,51.05);GIM=(-97.04,50.63);YWG=(-97.24,49.91)
def cenas():
    C=[]; add=lambda *a,**k:C.append(Cena(*a,**k))
    av=Corte(4766782224,330); ceu=Foto(8116757828,(.40,.42,1.0),(.62,.46,1.22),par=20)
    def alt(c,t,v,y=300,cor_=BRANCO): texto(c,f'{int(v):,} m'.replace(',','.'),W/2,y,fonte(ANTON,190),cor_,1,'c',sombra=1)
    def o1(c,t,d):
        slam(c,'SEM COMBUSTÍVEL',W/2,330,t-(T('sem')-.1) if t>1.1 else -1,140,placa=VER) if t>1.1 else slam(c,'ESTE AVIÃO',W/2,330,t+.12,170)
        r=t-T('doze')+.1; slam(c,'A 12.000 METROS',W/2,520,r,140); av.des(c,W/2-20+16*math.sin(t*1.3),900+20*math.sin(t*1.7)+30*t,k=1.02+.03*t,rot=6+1.2*math.sin(t*1.1),base=False,sombra=.35)
    add(0,ceu,o1,cred='Montagem: 767 da mesma empresa · '+credito(4766782224)+' · céu: '+credito(8116757828).replace('Foto: ',''),veu_=(.55,.55))
    f=Foto(418602591,(.35,.45,1.0),(.60,.45,1.45),par=30,modo='quente')
    add(T('Por',0)-.1,f,lambda c,t,d:slam(c,'UMA CONTA ERRADA',W/2,430,t-(T('conta',0)-T('Por',0)),150),tr='zoom',cred=ilu(418602591),veu_=(.7,.6))
    m=Mapa(destaque=('Canada',),dcor=(52,92,84),mar=(9,26,38),terra=(34,56,60))
    def mapa(c0,c1,dur,fn):
        def b(t,d):
            a=np.zeros((H,W,4),np.uint8); a[...,3]=255; e=io5(rampa(t,-.1,dur)); cam=tuple(lerp(x,y,e) for x,y in zip(c0,c1))
            with tela(a) as c: m.des(c,cam); fn(c,cam,t,d)
            return a
        return b
    def m1(c,cam,t,d): m.rota(c,[YUL,YOW,YEG],io(rampa(t,.3,1.9)),cam,arco=.12); m.pino(c,*YUL,cam,t-.1,'MONTREAL',tam=42,al='r',dy=54); m.pino(c,*YEG,cam,t-1.9,'EDMONTON',tam=42,dy=-44)
    add(T('Canadá')-.1,mapa((-95,56,90),(-94,51.5,56),1.8,m1),lambda c,t,d:etiqueta(c,t-.1,'Canadá','JUL 1983',d=9),tr='chicote',cred='Mapa: Natural Earth',veu_=(.5,.6))
    f=Foto(2828120928,(.5,.45,1.0),(.5,.42,1.4),par=22,modo='quente'); t4=T('O',0)-.08 if 0 else 8.32
    add(t4,f,lambda c,t,d:(slam(c,'LIBRAS',W/2,350,t-(T('libras',0)-t4),180,placa=(34,44,52)),seta(c,W/2,400,W/2,500,rampa(t,T('por',1)-t4 if 0 else 1.7,.35)),slam(c,'QUILOS',W/2,680,t-(T('quilos',0)-t4),180,PRETO,placa=OURO)),tr='flash',cred='Balança em libras · '+ilu(2828120928),veu_=(.7,.6))
    f=Impresso(G,980); bg=desfoque(G,'natural',.4); t5=T('Boeing')-.25
    add(t5,bg,lambda c,t,d:(f_g(c,t,d),etiqueta(c,t-.2,'O avião da história','C-GAUN',d=9)),tr='chicote',cred='O próprio avião, um ano depois · Andrew Thomas, 1984 · CC BY-SA 2.0',veu_=(.55,.6))
    f_g=lambda c,t,d,f=f:f.des(c,W/2,800+(1-out(rampa(t,-.05,.4),4))*900,rot=-2.5+2*t/d,k=1.05+.06*t/d)
    f=Foto(3551738324,(.5,.45,1.0),(.45,.42,1.5),par=26,modo='frio'); t6=T('medidor')-.25
    add(t6,f,lambda c,t,d:slam(c,'COM DEFEITO',W/2,440,t-(T('defeito')-t6)+.15,190,placa=VER),tr='flash',cred='Mostradores antigos · '+ilu(3551738324),veu_=(.6,.6))
    # contas na mão -> tanque
    bg7=fundo((26,58,74),(8,18,26)); t7=T('Então')-.08
    def o7(c,t,d):
        t_=t+t7; e=out(rampa(t,-.02,.4),4); c.save(); c.translate(0,(1-e)*600); cartao(c,90,300,900,470,1,(244,238,220),8); [c.drawLine(110,370+i*62,970,370+i*62,skia.Paint(Color=cor((120,150,190),.45),StrokeWidth=2)) for i in range(7)]; c.drawLine(190,300,190,770,skia.Paint(Color=cor((210,80,80),.5),StrokeWidth=3)); tin=(30,40,90); r=lambda q,o=0: rampa(t_,q+o,.35)
        texto(c,'conta do combustível',220,356,fonte(MAQ,46),(120,70,40),rampa(t,.45,.3)); texto(c,'precisa:',220,430,fonte(MAQ,54),tin,r(T('Precisava'))); texto(c,'22.300 kg',520,430,fonte(MAQ,70),tin,r(T('vinte',0),-.1)); texto(c,'colocaram:',220,556,fonte(MAQ,54),tin,r(T('usaram'))); texto(c,'22.300 lb',560,556,fonte(MAQ,70),(196,36,32),r(T('número'),-.1)); 
        if r(T('libras',1),-.1)>0: c.drawOval(skia.Rect.MakeXYWH(800,486,150,96),skia.Paint(Color=cor((196,36,32),r(T('libras',1),-.1)),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=7))
        texto(c,'= 10.100 kg',500,694,fonte(MAQ,72),(196,36,32),r(T('avião',1),0)); c.restore()
        x,y,w,h=90,860,900,360; q=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x,y,w,h),60,60); c.drawRRect(q,P((6,14,20),.8)); u=1.0 if 0 else lerp(0,1,io(rampa(t_,T('Precisava'),1.4))); v=io5(rampa(t_,T('libras',1)-.05,1.0)); niv=lerp(u,.453,v); c.save(); c.clipRRect(q,True); pa=skia.Path(); yy=y+h*(1-niv); pa.moveTo(x,y+h); pa.lineTo(x,yy); [pa.lineTo(x+i*18,yy+7*math.sin(i*.35+t*5)) for i in range(51)]; pa.lineTo(x+w,y+h); c.drawPath(pa,P(tuple(lerp(a,b,v) for a,b in zip(VD,VER)))); c.restore(); c.drawRRect(q,skia.Paint(Color=cor(BRANCO,.9),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=8)); texto(c,f'{int(round(niv*100))}%',W/2,y+232,fonte(ANTON,170),BRANCO,cl(u*3),'c',sombra=1)
    add(t7,bg7,o7,tr='chicoteV',cred='Números do relatório oficial (1985), arredondados',veu_=(.1,.4))
    f=Foto(6288021740,(.5,.55,1.0),(.5,.42,1.4),par=20,modo='natural'); t8=T('decolou')-.35
    add(t8,f,lambda c,t,d:slam(c,'MENOS DA METADE',W/2,440,t-(T('menos')-t8),150,placa=VER),tr='zoom',cred='Outro avião da empresa · '+ilu(6288021740),veu_=(.7,.6))
    f=Foto(6452337403,(.5,.5,1.0),(.5,.55,1.3),par=26,modo='noite',esc=-.2); t9=26.1; ta=T('alarme')-t9-.05
    def al(t,d,g=f):
        a=g(t,d); 
        if t>ta: k=.5+.5*math.sin((t-ta)*13); r=np.full_like(a,0); r[...,0]=200; r[...,3]=255; a=cv2.addWeighted(a,1,r,.34*k,0)
        return a
    add(t9,al,lambda c,t,d:slam(c,'ALARME',W/2,440,t-ta,240,placa=VER),tr='fusao',td=.35,cred='Cabine de avião · '+ilu(6452337403),veu_=(.5,.6))
    f=Foto(2728531902,(.5,.5,1.0),(.5,.5,1.12),par=0,modo='frio'); t10=28.1
    def mot(t,d,g=f):
        a=g(t,d); R=5400*(1-math.exp(-1.4*max(0,1.0-0)))*0; w0=900*(math.exp(-1.6*t)); ang=-(900/1.6)*(1-math.exp(-1.6*t)); n=a.copy(); r=430; M=cv2.getRotationMatrix2D((540,960),ang,1.0); g2=cv2.warpAffine(a,M,(W,H),borderMode=cv2.BORDER_REFLECT); bl=int(min(24,w0/30)); 
        if bl>1:
            ac=g2.astype(np.float32); 
            for k in (1,2): ac+=cv2.warpAffine(a,cv2.getRotationMatrix2D((540,960),ang-bl*k/2,1.0),(W,H),borderMode=cv2.BORDER_REFLECT)
            g2=(ac/3).astype(np.uint8)
        ms=np.zeros((H,W),np.uint8); cv2.circle(ms,(540,960),530,255,-1); ms=cv2.GaussianBlur(ms,(0,0),6)[...,None].astype(np.float32)/255; return (g2*ms+a*(1-ms)).astype(np.uint8)
    add(t10,mot,lambda c,t,d:(slam(c,'MOTOR 1: PAROU',W/2,330,t-(T('parou',0)-t10),150,placa=VER),slam(c,'MOTOR 2: PAROU',W/2,500,t-(T('outro')-t10),150,placa=VER)),tr='flash',cred='Turbina · '+ilu(2728531902),veu_=(.6,.6))
    f=Foto(6731297115,(.5,.5,1.0),(.5,.5,1.2),par=24,modo='noite',esc=-.2); t11=T('As')-.08
    def tel(t,d,g=f): a=g(t,d); q=T('apagaram')-t11; k=1-.82*rampa(t,q,.12) if not(q+.18<t<q+.26) else .7; return cv2.convertScaleAbs(a,alpha=k)
    add(t11,tel,lambda c,t,d:slam(c,'TELAS APAGADAS',W/2,440,t-(T('apagaram')-t11)-.05,150),cred='Cabine de avião · '+ilu(6731297115),veu_=(.4,.6))
    f=Foto(3483725488,(.5,.5,1.0),(.45,.52,1.3),par=34,modo='noite',esc=-.25); t12=32.2
    add(t12,f,lambda c,t,d:(slam(c,'69 PESSOAS',W/2,440,t-(32.7-t12)+.2,200)),tr='fusao',td=.35,cred='Interior de avião · '+ilu(3483725488),veu_=(.6,.6))
    f=Foto(2589610061,(.55,.5,1.0),(.45,.5,1.25),par=14,modo='natural',esc=-.35); t13=T('dentro')-.1
    add(t13,f,lambda c,t,d:slam(c,'UM PLANADOR GIGANTE',W/2,440,t-(T('planador',0)-t13)+.1,130),cred=ilu(2589610061),veu_=(.6,.6))
    f=Foto(4554127763,(.5,.5,1.6),(.52,.52,2.5),par=0); t14=T('Por',1) if 0 else 35.5
    add(t14,f,lambda c,t,d:(slam(c,'BOB PEARSON',W/2,400,t-(T('Bob')-t14),170),slam(c,'PILOTAVA PLANADOR',W/2,570,t-(T('pilotava')-t14),130,PRETO,placa=OURO)),tr='flash',cred='Planador · '+ilu(4554127763),veu_=(.5,.6))
    def m2(c,cam,t,d): m.pino(c,*RED,cam,t+.5,'PANE',VER,tam=48,al='l'); m.pino(c,*GIM,cam,t-(T('Gimli')-39.8)+.4,'GIMLI',tam=64,al='r'); m.pino(c,*YWG,cam,t-.8,'WINNIPEG',(150,170,180),tam=38,al='r',dy=30); m.rota(c,[RED,GIM],io(rampa(t,2.0,1.8)),cam,arco=.10,trac=True)
    add(39.8,mapa((-94,52,30),(-96.0,50.8,9.5),2.2,m2),lambda c,t,d:etiqueta(c,t-.5,'Antiga base militar','GIMLI',d=9),tr='chicote',cred='Mapa: Natural Earth',veu_=(.5,.6))
    f=Foto(5357679850,(.25,.5,1.0),(.75,.5,1.1),par=24,modo='natural'); t16=T('O',4) if 0 else 44.4
    add(t16,f,lambda c,t,d:slam(c,'PISTA DE CORRIDA',W/2,430,t-(T('pista',0)-t16),150),tr='chicote',cred='Pista de Gimli, 2010 · '+credito(5357679850),veu_=(.65,.6))
    f=Foto(5357677078,(.25,.5,1.05),(.6,.5,1.25),par=24); t17=T('era',1) if 0 else 48.1
    add(t17,f,lambda c,t,d:slam(c,'EM DIA DE PROVA',W/2,430,t-(T('dia')-t17),160,placa=VER),tr='chicote',td=.2,cred='Pista de Gimli, 2010 · '+credito(5357677078),veu_=(.65,.6))
    c18=Foto(8116757828,(.62,.40,1.25),(.40,.56,1.5),par=20,modo='frio'); t18=49.5
    def o18(c,t,d):
        u=rampa(t,.1,2.9); q=skia.Path(); X=lambda s:lerp(110,970,s); Y=lambda s:lerp(560,1230,s**1.25); q.moveTo(X(0),Y(0)); [q.lineTo(X(i/40*u),Y(i/40*u)) for i in range(1,41)]; c.drawPath(q,skia.Paint(Color=cor(OURO),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=9,StrokeCap=skia.Paint.kRound_Cap)); av2.des(c,X(u),Y(u)-10,rot=14,base=False,sombra=.4); slam(c,'17 MINUTOS',W/2,400,t-(T('dezessete')-t18),210); revela(c,'sem motor',W/2,500,fonte(SERI,84),rampa(t,T('silêncio')-t18-.4,.4),CREME,'c')
    av2=Corte(4766782224,110)
    add(t18,c18,o18,tr='fusao',td=.45,cred='Ilustração sobre foto · céu: '+credito(8116757828).replace('Foto: ',''),veu_=(.5,.6))
    f=Foto(8078042891,(.35,.5,1.0),(.62,.5,1.22),par=26,modo='natural'); t19=52.7
    def b19(t,d,g=f): s=0; q=t-(T('tocou')-t19); s=int(22*math.exp(-3*q)*math.sin(q*60)) if q>0 else 0; return np.roll(g(t,d),s,0) if s else g(t,d)
    add(t19,b19,lambda c,t,d:etiqueta(c,t-.1,'O aeroporto real','GIMLI',d=9),tr='chicoteV',cred='Aeroporto de Gimli, 2012 · '+credito(8078042891),veu_=(.65,.6))
    f=Foto(5357677078,(.55,.80,1.8),(.35,.85,2.0),par=10,modo='frio'); t20=T('nariz')-.2; cor19=Corte(4766782224,330)
    def o20(c,t,d):
        x=W/2-190+70*t; cor19.des(c,x,1010,k=1.25,rot=9,base=False,sombra=.5); c.drawRect(skia.Rect.MakeXYWH(0,1190,W,200),P((40,46,50))); c.drawRect(skia.Rect.MakeXYWH(0,1186,W,6),P((200,200,190),.6)); nx=x+cor19.w*.60; rg=random.Random(int(t*30)); r=t-(T('raspou')-t20)
        if r>0:
            for i in range(70): a=rg.uniform(.02,.7); L=rg.uniform(60,560); c.drawLine(nx,1186,nx-L*math.cos(a),1186-abs(L*math.sin(a))*.8,skia.Paint(Color=cor((255,rg.randint(170,230),90),rg.uniform(.4,1)),AntiAlias=True,StrokeWidth=rg.uniform(2,6)))
        slam(c,'DE NARIZ NO CHÃO',W/2,420,t-(T('nariz')-t20),150)
    bgp=desfoque(8078042891,'frio',.35,s=16,crop=(.5,.3))
    add(t20,bgp,o20,tr='corte',cred='Reconstituição: 767 da mesma empresa · '+credito(4766782224),veu_=(.6,.55))
    f=Foto(7776106106,(.35,.6,1.0),(.6,.62,1.2),par=30); t21=T('parou',1)-.15
    add(t21,f,lambda c,t,d:slam(c,'NA FRENTE DO PÚBLICO',W/2,430,t-(T('frente')-t21),125),tr='chicote',cred='Público de corrida · '+ilu(7776106106),veu_=(.65,.6))
    f=Foto(8116757828,(.6,.45,1.0),(.45,.45,1.2),par=20); t22=T('Ninguém')-.08
    add(t22,f,lambda c,t,d:slam(c,'NINGUÉM MORREU',W/2,560,t-.05,165,PRETO,placa=OURO),tr='flash',cred='Céu · '+ilu(8116757828),veu_=(.5,.6))
    pj=Impresso(MJ,1000); bgj=desfoque(MJ,'quente',.45); t23=58.75; t24=T('voou')-.2
    add(t23,bgj,lambda c,t,d:(pj.des(c,W/2,860,rot=2-2*t/d,k=1.02+.05*t/d),slam(c,'CONSERTADO',W/2,430,t-(T('consertado')-t23),190)),tr='chicote',cred='O próprio avião, aposentado · Akradecki e Altair78 · CC BY-SA 3.0',veu_=(.55,.6))
    f=Foto(4010367818,(.35,.45,1.0),(.60,.45,1.2),par=16,esc=-.1)
    add(t24,f,lambda c,t,d:(slam(c,'+24 ANOS VOANDO',W/2,400,t-.12,150),slam(c,'ATÉ JANEIRO DE 2008',W/2,570,t-(T('vinte',1)-t24)-.1,115,PRETO,placa=OURO)),tr='fusao',td=.4,cred=ilu(4010367818),veu_=(.55,.6))
    return C
