from kit import *
T=Tempo('cafe'); FOGO=(232,96,28)
def cenas():
    C=[]; add=lambda *a,**k:C.append(Cena(*a,**k))
    f=Foto(6118321010,(.40,.5,1.0),(.47,.52,1.32),par=34,modo='natural',esc=-.55)
    def fag(c,t,n=46,s=1): 
        rg=random.Random(2)
        for i in range(n):
            x0,v,ph,r=rg.uniform(0,W),rg.uniform(160,520),rg.uniform(0,9),rg.uniform(2,6); y=H-((t*v+ph*230)%(H+100)); x=x0+40*math.sin(t*1.7+ph); c.drawCircle(x,y,r*s,P((255,rg.randint(120,210),60),.75*rg.uniform(.4,1)))
    add(0,f,lambda c,t,d:(fag(c,t),slam(c,'CAFÉ',W/2,390,t-(T('café',0)-.12),330,OURO) if t>1.0 else slam(c,'O BRASIL JÁ USOU',W/2,330,t+.12,130),slam(c,'COMO LENHA DE TREM',W/2,540,t-(T('lenha',0)-.08),120)),cred='Locomotiva a vapor · '+ilu(6118321010),veu_=(.65,.5))
    f=Foto(5648985717,(.5,.35,1.0),(.52,.62,1.45),par=30,modo='quente')
    add(2.5,f,None,tr='zoom',cred=ilu(5648985717))
    f=Foto(5225608003,(.5,.55,1.35),(.45,.5,1.0),par=36,modo='quente')
    add(T('Era',1)-.08,f,lambda c,t,d:slam(c,'CAFÉ DEMAIS',W/2,450,t-(T('demais')-T('Era',1))+.2,220),tr='flash',cred='Sacas de juta · '+ilu(5225608003),veu_=(.75,.6))
    f=Foto(3288804183,(.62,.45,1.0),(.70,.40,1.25),par=24,modo='arquivo')
    def o4(c,t,d):
        etiqueta(c,t-.2,'Nova York','1929',d=20); q=T('quebrou')-5.3; u=rampa(t,q-1.3,2.4); pts=[(60,760),(170,700),(270,735),(380,640),(500,665),(610,560),(690,610),(760,900),(830,860),(900,1130),(960,1090),(1030,1290)]; pa=skia.Path(); pa.moveTo(*pts[0]); [pa.lineTo(*p) for p in pts[1:]]; m=skia.PathMeasure(pa,False); d2=skia.Path(); m.getSegment(0,m.getLength()*io(u),d2,True)
        c.drawPath(d2,skia.Paint(Color=cor((0,0,0),.5),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=26,StrokeJoin=skia.Paint.kRound_Join)); c.drawPath(d2,skia.Paint(Color=cor((232,60,48)),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=14,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join))
    add(5.3,f,o4,tr='chicote',cred='Bolsa de Nova York · '+ilu(3288804183),veu_=(.7,.6))
    f=Foto(4261438665,(.35,.5,1.0),(.6,.5,1.2),par=20,modo='arquivo')
    add(T('mundo')-.2,f,lambda c,t,d:slam(c,'NINGUÉM COMPRA',W/2,450,t-(T('parou')-T('mundo')),165),cred='Imagem de arquivo ilustrativa · '+credito(4261438665),veu_=(.7,.6))
    f=Foto(6233263274,(.45,.55,1.0),(.5,.5,1.3),par=38,modo='quente'); t5=T('Só')-.08
    def o5(c,t,d):
        r=t-(T('mais')-t5); 
        if r<-.1: return
        u=out(rampa(r,0,1.0)); texto(c,f'+{int(round(70*u))}%',W/2,540,fonte(ANTON,330),OURO,cl(rampa(r,-.1,.2)),'c',sombra=1); revela(c,'DAS EXPORTAÇÕES',W/2,660,fonte(BCX,92),rampa(t,T('exportações')-t5-.1,.35),BRANCO,'c',ls=3)
    add(t5,f,o5,tr='chicote',cred='Cafezal · '+ilu(6233263274),veu_=(.75,.6))
    bg=desfoque(9348485657,'arquivo',.35)
    add(T('Com')-.08,bg,lambda c,t,d:ficha(c,t,d,'GETÚLIO VARGAS',['chefe do governo','desde 1930']),tr='chicoteV',cred='Ilustração',veu_=(.4,.55))
    bg7=fundo((62,38,20),(18,11,7)); t7=T('Se')-.08
    def saca(c,x,y,k=1.,a=1.): c.save(); c.translate(x,y); c.scale(k,k); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-62,-46,124,92),30,26),P((188,150,98),a)); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-62,20,124,26),20,14),P((140,106,64),a*.7)); texto(c,'CAFÉ',0,16,fonte(BCX,40),(84,54,26),a,'c'); c.restore()
    def o7(c,t,d):
        n=0
        for lin in range(9):
            for col in range(3):
                e=out(rampa(t,.05+n*.045,.25),3); 
                if e>0: saca(c,200+col*138+(lin%2)*22,1270-lin*92-(1-e)*400,1,cl(e*3))
                n+=1
        r=t-(T('cai')-t7)+.35; texto(c,'ESTOQUE',335,330,fonte(BCX,64),BRANCO,cl(t*3),'c',ls=2); texto(c,'PREÇO',830,330,fonte(BCX,64),BRANCO,cl(t*3),'c',ls=2); u=io5(rampa(r,0,.9)); h=lerp(820,150,u); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(740,1316-h,180,h),14,14),P(tuple(lerp(a,b,u) for a,b in zip((74,170,110),(214,52,44))))); seta(c,830,400,830,1316-h-40,rampa(r,.1,.8),(214,52,44),12,36) if u>.1 else None
    add(t7,bg7,o7,tr='corte',cred='Ilustração',veu_=(.1,.4))
    f=Foto(5755250756,(.5,.5,1.0),(.45,.5,1.25),par=36,modo='quente'); t8=T('Então')-.08
    def b8(t,d):
        a=f8(t,d); u=io(rampa(t,T('sumir')-t8+.1,1.1)); return cv2.convertScaleAbs(a,alpha=1-.9*u) if u else a
    f8=f; add(t8,b8,lambda c,t,d:slam(c,'SUMIR COM O CAFÉ',W/2,450,t-(T('sumir')-t8),160),tr='flash',cred=ilu(5755250756),veu_=(.6,.6))
    f=Foto(3802839445,(.5,.62,1.0),(.5,.66,1.35),par=20)
    add(T('Em',1)-.08 if 0 else 23.7,f,lambda c,t,d:(fag(c,t+3,60),etiqueta(c,t-.2,'Porto de Santos','JUN 1931',d=9)),tr='flash',cred='Fogueira · '+ilu(3802839445),veu_=(.5,.55))
    f=Foto(9505999483,(.18,.80,1.7),(.30,.72,1.95),par=30,modo='frio'); t10=T('Jogaram')-.08
    def o10(c,t,d):
        rg=random.Random(4)
        for i in range(90):
            x,y0,v,r=rg.uniform(60,1020),rg.uniform(-900,0),rg.uniform(900,1500),rg.uniform(0,360); y=y0+v*t
            if -40<y<1500: c.save(); c.translate(x,y); c.rotate(r+t*220); c.drawOval(skia.Rect.MakeXYWH(-17,-12,34,24),P((92,56,30))); c.drawLine(-14,0,14,2,skia.Paint(Color=cor((44,24,12)),AntiAlias=True,StrokeWidth=3)); c.restore()
        slam(c,'ATÉ NO MAR',W/2,450,t-(T('até')-T('Jogaram')),220)
    add(t10,f,o10,tr='chicote',cred=ilu(9505999483),veu_=(.6,.6))
    f=Foto(9681028923,(.45,.5,1.0),(.52,.5,1.25),par=36,modo='quente')
    add(T('Mas')-.08,f,lambda c,t,d:slam(c,'RECOLHIA',W/2,450,t-(T('recolhia')-T('Mas')),190),cred=ilu(9681028923),veu_=(.7,.6))
    f=Foto(9439655983,(.42,.55,1.0),(.5,.5,1.2),par=36,modo='quente'); t11=T('secava')-.12
    add(t11,f,lambda c,t,d:(slam(c,'SECAVA',W/2,400,t-.05,170),slam(c,'E VENDIA DE NOVO',W/2,580,t-(T('vendia')-t11),140,PRETO,placa=OURO)),cred=ilu(9439655983),veu_=(.75,.6))
    f=Foto(9693008953,(.5,.62,1.0),(.5,.70,1.9),par=20,modo='arquivo'); t12=T('no',2)-.3 if 0 else 34.5
    add(t12,f,lambda c,t,d:(etiqueta(c,t-.2,'O teste do trem','1932',d=9),slam(c,'600 TONELADAS',W/2,640,t-(T('seiscentas')-t12),150)),tr='chicote',cred=ilu(9693008953),veu_=(.7,.6))
    f=Foto(5971782480,(.5,.62,1.0),(.5,.72,1.5),par=24,modo='quente'); t13=T('rodou')-.1
    add(t13,f,lambda c,t,d:(fag(c,t+1,70,1.2),slam(c,'2 HORAS',W/2,400,t-(T('duas')-t13),230),slam(c,'QUEIMANDO CAFÉ',W/2,570,t-(T('queimando')-t13),130,PRETO,placa=OURO)),tr='zoom',cred=ilu(5971782480),veu_=(.6,.6))
    f=Foto(3015495468,(.35,.5,1.0),(.6,.5,1.2),par=20); t14=T('A',1) if 0 else 40.1
    add(t14,f,lambda c,t,d:(fag(c,t,50),texto(c,str(1931+int(13*io(rampa(t,.15,1.3)))),W/2,560,fonte(ANTON,360),BRANCO,cl(t*6),'c',sombra=1)),tr='flash',cred='Fogueira · '+ilu(3015495468),veu_=(.45,.6))
    f=Foto(5225608003,(.3,.5,1.0),(.7,.5,1.1),par=36,modo='arquivo'); t15=T('No',3) if 0 else 41.85
    def o15(c,t,d): u=out(rampa(t,T('setenta',1)-t15-.15,1.2)); texto(c,f'{78.2*u:.1f}'.replace('.',','),W/2,560,fonte(ANTON,330),OURO,cl(u*8),'c',sombra=1); revela(c,'MILHÕES DE SACAS',W/2,690,fonte(BCX,10),0,BRANCO,'c'); slam(c,'MILHÕES DE SACAS',W/2,720,t-(T('milhões')-t15-.1),110,PRETO,placa=OURO)
    add(t15,f,o15,tr='chicote',cred='Sacas de juta · '+ilu(5225608003),veu_=(.75,.6))
    xic=Corte(3094218126,330,modo='quente'); bg16=fundo((86,52,28),(24,14,8)); t16=T('Isso')-.08
    def o16(c,t,d):
        n=50; r0=.22
        for i in range(n):
            e=mola(rampa(t,r0+i*.022,.4)); 
            if t>r0+i*.022: xic.des(c,150+(i%5)*195,640+(i//5)*78,k=.52*e,sombra=.25)
        slam(c,'50 XÍCARAS',W/2,340,t-r0,210); revela(c,'pra cada pessoa do planeta hoje',W/2,440,fonte(SERI,72),rampa(t,T('cada')-t16-.1,.4),CREME,'c')
    add(t16,bg16,o16,tr='corte',cred='Conta: 78,2 mi × 60 kg, 8 g por xícara, 8,2 bi de pessoas · xícara: '+credito(3094218126),veu_=(.3,.6))
    f=Foto(2674175831,(.5,.55,1.0),(.55,.55,1.4),par=16)
    add(T('Treze',1)-.08,f,lambda c,t,d:(fag(c,t+5,60),slam(c,'DESTRUINDO O',W/2,400,t-(T('destruindo')-T('Treze',1)),140),slam(c,'PRÓPRIO PRODUTO',W/2,560,t-(T('próprio')-T('Treze',1)),150)),tr='flash',cred='Fogueira · '+ilu(2674175831),veu_=(.7,.6))
    f=Foto(8070167836,(.5,.5,1.15),(.5,.5,1.0),par=36,modo='quente')
    add(T('só',0)-.08 if 0 else 50.65,f,lambda c,t,d:slam(c,'PRA ELE VALER ALGO',W/2,450,t-(T('continuar')-50.65),150),cred=ilu(8070167836),veu_=(.7,.6))
    f=Foto(3094218126,(.45,.4,1.0),(.42,.40,1.3),par=30,modo='quente',esc=-.25); t19=T('Agora')-.08
    add(t19,f,lambda c,t,d:slam(c,'VOCÊ QUEIMARIA?',W/2,430,t-(T('Você')-t19),170,PRETO,placa=OURO),tr='fusao',td=.4,cred=ilu(3094218126),veu_=(.6,.6))
    return C
