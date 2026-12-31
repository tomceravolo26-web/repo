from kit import *
T=Tempo('patos'); AM=(255,206,56); DER=(178.1,44.7); SIT=(-135.33,57.05); WAS=(-124.6,47.6); HK=(114.2,22.3); TAC=(-122.4,47.3)
def cenas():
    C=[]; add=lambda *a,**k:C.append(Cena(*a,**k))
    pc=[Corte(9064672796,420,flip=q) for q in(False,True)]; mar=Foto(147420059,(.30,.80,1.9),(.45,.84,2.2),par=0,modo='natural',esc=-.1)
    def bando(n,seed,v=0):
        rg=random.Random(seed); L=sorted([(rg.random()**1.4,rg.uniform(-60,W+60),rg.random(),rg.uniform(0,6)) for _ in range(n)])
        def o(c,t,d):
            for z,x,q,ph in L:
                y=640+z*1120; k=.09+.50*z; b=math.sin(t*2.2+ph); x2=x+(20+60*z)*t*(1 if v else .4); c.save(); c.clipRect(skia.Rect.MakeLTRB(0,0,W,y+10*k+6*b)); pc[q>.5].des(c,x2,y+34*k+10*b*k*2,k=k,rot=6*b,sombra=0); c.restore(); c.drawOval(skia.Rect.MakeXYWH(x2-190*k,y-6*k,380*k,30*k),P((210,232,244),.22))
        return o
    f=Foto(505707989,(.72,.5,1.0),(.80,.52,1.14),par=46,esc=-.2)
    add(0,f,lambda c,t,d:(slam(c,'MILHARES DE',W/2,320,t-(T('milhares')-.1) if t>.9 else -1,140),slam(c,'PATINHOS NO MAR' ,W/2,480,t-(T('patinhos')-.1),140,PRETO,placa=AM)) if t>.95 else slam(c,'UM NAVIO PERDEU',W/2,320,t+.12,140),cred=ilu(505707989),veu_=(.65,.55))
    add(T('meio')-.1,mar,bando(46,3),tr='corte',cred='Montagem · mar: '+credito(147420059).replace('Foto: ','')+' · pato: '+credito(9064672796).replace('Foto: ',''),veu_=(.2,.5))
    te=Foto(6539562233,(.40,.30,1.05),(.44,.34,1.45),par=0,esc=-.35)
    add(T('E',0)-.05,te,lambda c,t,d:(slam(c,'A CIÊNCIA',W/2,380,t-(T('ciência')-T('E',0)),190),slam(c,'AGRADECEU',W/2,570,t-(T('agradeceu')-T('E',0)),160,PRETO,placa=AM)),tr='zoom',cred='A Terra vista por satélite · NASA Goddard · CC BY',veu_=(.5,.5))
    f=Foto(493136807,(.35,.5,1.0),(.60,.5,1.25),par=26,modo='frio')
    add(T('Janeiro')-.1,f,lambda c,t,d:etiqueta(c,t-.1,'Navio de Hong Kong aos EUA','JAN 1992',d=9),tr='fusao',td=.4,cred='Outro navio da mesma empresa · '+ilu(493136807),veu_=(.7,.6))
    m=Mapa(centro=180,destaque=(),mar=(10,34,58),terra=(44,78,82)); 
    def mapa(cam0,cam1,dur,fn):
        def b(t,d):
            a=np.zeros((H,W,4),np.uint8); a[...,3]=255; e=io5(rampa(t,-.1,dur)); cam=tuple(lerp(x,y,e) for x,y in zip(cam0,cam1))
            with tela(a) as c: m.des(c,cam); fn(c,cam,t,d)
            return a
        return b
    def m1(c,cam,t,d): m.pino(c,*HK,cam,t,'HONG KONG',tam=46,al='l',dy=52); q=m.rota(c,[HK,DER],rampa(t,.1,1.1),cam,arco=-.10); m.pino(c,*DER,cam,t-1.05,'AQUI',AM,tam=56)
    add(T('No',0)-.08 if 0 else 8.12,mapa((165,38,150),(172,38,120),1.6,m1),lambda c,t,d:etiqueta(c,t-.1,'Meio do','PACÍFICO',d=9),tr='chicote',cred='Mapa: Natural Earth',veu_=(.45,.6))
    f=Foto(9505999483,(.15,.80,1.7),(.35,.70,2.0),par=34,modo='noite'); t4=T('tempestade')-.3
    def b4(t,d):
        a=f4(t,d); L=max(0,1-abs(t-.45)/.10)+.7*max(0,1-abs(t-.68)/.07)+max(0,1-abs(t-2.0)/.12); 
        if L>0: a=cv2.convertScaleAbs(a,alpha=1+1.6*L,beta=40*L)
        s=int(7*math.sin(t*5)); return np.roll(a,s,0)
    f4=f
    def chuva(c,t):
        rg=random.Random(1); p=skia.Paint(Color=cor((210,225,235),.35),AntiAlias=True,StrokeWidth=3)
        for i in range(120): x=rg.uniform(-200,W); y=(rg.uniform(0,H)+t*rg.uniform(2200,3000))%(H+200)-100; c.drawLine(x+(y*.18),y,x+(y*.18)-14,y-70,p)
    def cont(c,x,y,rot,k,col):
        c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k); c.drawRect(skia.Rect.MakeXYWH(-150,-62,300,124),P(col)); [c.drawLine(-140+i*20,-54,-140+i*20,54,skia.Paint(Color=cor((0,0,0),.25),StrokeWidth=5)) for i in range(15)]; c.drawRect(skia.Rect.MakeXYWH(-150,-62,300,124),skia.Paint(Color=cor((0,0,0),.4),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=5)); c.restore()
    CC=[(40,96,72),(170,60,44),(38,84,140),(190,130,50)]
    def o4(c,t,d):
        chuva(c,t); r=t-(T('arranca')-t4)
        for i in range(12):
            q=r-i*.13
            if q>0: x=120+(i*317)%860; y=-150+1500*q*q*.55+260*q; cont(c,x,y,-20+i*17+q*60,.8,CC[i%4]) if y<1450 else None
        slam(c,'12 CONTÊINERES',W/2,440,t-(T('doze')-t4),170)
    add(t4,b4,o4,tr='flash',cred=ilu(9505999483),veu_=(.5,.55))
    f=Foto(4789062386,(.5,.45,1.0),(.5,.5,1.35),par=24,modo='frio'); t5=T('Um',2)-.08 if 0 else 12.72
    add(t5,f,lambda c,t,d:slam(c,'UM SE ABRE',W/2,430,t-(T('abre')-t5),190),tr='chicoteV',cred=ilu(4789062386),veu_=(.6,.6))
    f=mar; b6=bando(150,8,1); t6=T('quase',0)-.1
    def o6(c,t,d):
        b6(c,t,d); u=out(rampa(t,.0,1.1)); slam(c,f'{int(round(28800*u,-2)):,}'.replace(',','.'),W/2,470,t+.2,270,PRETO,placa=AM); slam(c,'BRINQUEDOS DE BANHEIRA',W/2,620,t-(T('brinquedos',0)-t6-.1),84,BRANCO,placa=(10,34,58))
    add(t6,f,o6,tr='flash',cred='Montagem · mar: '+credito(147420059).replace('Foto: ',''),veu_=(.6,.6))
    bg7=fundo((24,88,128),(8,30,52)); t7=T('patos',0)-.2; B=[('PATOS','patos',(255,206,56)),('TARTARUGAS','tartarugas',(70,140,226)),('SAPOS','sapos',(84,180,92)),('CASTORES','castores',(214,72,56))]
    def bicho(c,k,x,y,s,col):
        esc=tuple(int(v*.72) for v in col); c.save(); c.translate(x,y); c.scale(s,s); c.drawOval(skia.Rect.MakeXYWH(-80,34,160,26),P((0,0,0),.25))
        if k==0: c.drawOval(skia.Rect.MakeXYWH(-78,-28,150,80),P(col)); q=skia.Path(); q.moveTo(50,-10); q.lineTo(92,-38); q.lineTo(70,20); c.drawPath(q,P(col)); c.drawCircle(-34,-52,40,P(col)); q=skia.Path(); q.moveTo(-68,-58); q.lineTo(-108,-46); q.lineTo(-68,-36); c.drawPath(q,P((240,120,40))); c.drawCircle(-46,-62,6,P(PRETO)); c.drawOval(skia.Rect.MakeXYWH(-14,-16,66,36),P(esc))
        if k==1: [c.drawOval(skia.Rect.MakeXYWH(a,b,40,24),P(esc)) for a,b in((-74,30),(34,30))]; c.drawCircle(-84,-2,27,P(esc)); c.drawCircle(-92,-8,5,P(PRETO)); c.drawOval(skia.Rect.MakeXYWH(-70,-58,146,104),P(col)); [c.drawCircle(a,b,13,P(esc)) for a,b in((-26,-20),(14,-32),(44,-6),(4,8))]
        if k==2: [c.drawOval(skia.Rect.MakeXYWH(a,14,58,38),P(esc)) for a in(-88,30)]; c.drawOval(skia.Rect.MakeXYWH(-66,-40,132,90),P(col)); [(c.drawCircle(a,-46,25,P(col)),c.drawCircle(a,-48,13,P(BRANCO)),c.drawCircle(a,-48,7,P(PRETO))) for a in(-32,32)]; c.drawArc(skia.Rect.MakeXYWH(-34,-22,68,36),20,140,False,skia.Paint(Color=cor(PRETO),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=5))
        if k==3: c.drawOval(skia.Rect.MakeXYWH(48,0,62,38),P(esc)); c.drawOval(skia.Rect.MakeXYWH(-56,-34,118,88),P(col)); c.drawCircle(-46,-42,37,P(col)); [c.drawCircle(a,-74,11,P(esc)) for a in(-66,-24)]; c.drawCircle(-58,-48,5,P(PRETO)); c.drawCircle(-78,-36,8,P(PRETO)); c.drawRect(skia.Rect.MakeXYWH(-76,-24,14,16),P(BRANCO))
        c.restore()
    def o7(c,t,d):
        for i,(n,q,cc) in enumerate(B):
            r=t-(T(q,0)-t7)+.05
            if r<0: continue
            e=mola(rampa(r,0,.7)); y=360+i*255; ond=8*math.sin(t*2.4+i); bicho(c,i,250,y+ond,1.25*e,cc); revela(c,n,440,y+48,fonte(ANTON,118),rampa(r,.08,.35),BRANCO)
    add(t7,bg7,o7,tr='corte',cred='Ilustração',veu_=(.1,.45))
    f=Foto(9064672796,(.60,.45,1.35),(.62,.47,1.9),par=26,esc=-.1); t8=T('Só')-.08
    add(t8,f,lambda c,t,d:slam(c,'SEM NENHUM FURO',W/2,430,t-(T('nenhum')-t8),160),tr='chicote',cred=ilu(9064672796),veu_=(.65,.6))
    f=Foto(505707989,(.80,.5,1.35),(.72,.5,1.0),par=46,esc=-.15); t9=T('Não',1)-.1
    def b9(t,d): return np.roll(f9(t,d),int(12*math.sin(t*2.6)),0)
    f9=f; add(t9,b9,lambda c,t,d:(slam(c,'NÃO ENCHE',W/2,380,t-.1,170),slam(c,'NÃO AFUNDA',W/2,560,t-(T('afundavam')-t9)+.2,170,PRETO,placa=AM)),cred=ilu(505707989),veu_=(.65,.6))
    def m2(c,cam,t,d): m.pino(c,*DER,cam,t+1,'',AM); m.rota(c,[DER,SIT],io(rampa(t,.3,2.2)),cam,AM,arco=-.12,trac=True); m.pino(c,*SIT,cam,t-2.4,'SITKA, ALASCA',AM,al='r',tam=48,dy=-46); revela(c,'3.200 km',W/2,1190,fonte(ANTON,150),rampa(t,T('três')-25.1,.4),BRANCO,'c')
    add(T('Dez')-.1 if 0 else 25.1,mapa((195,46,92),(203,50,74),3,m2),lambda c,t,d:etiqueta(c,t-.05,'Primeiros achados','10 MESES',d=9),tr='chicoteV',cred='Mapa: Natural Earth · dados: Ebbesmeyer e Ingraham',veu_=(.5,.6))
    f=Foto(5791864032,(.12,.5,1.0),(.30,.52,1.15),par=30,modo='frio')
    add(T('três',0)-.35 if 0 else 30.3,f,None,cred='Praia · '+ilu(5791864032))
    bgb=desfoque(2758403033,'frio',.3); t11=T('oceanógrafo')-.25
    add(t11,bgb,lambda c,t,d:ficha(c,t,d,'CURTIS EBBESMEYER',['oceanógrafo','estuda o que boia no mar']),tr='chicote',cred='Ilustração',veu_=(.5,.55))
    bg12=fundo((18,70,104),(6,24,42)); t12=T('Pra')-.08; pts=[(100+(i%40)*22.5,430+(i//40)*30) for i in range(1000)]; vol=set(random.Random(9).sample(range(1000),20))
    def o12(c,t,d):
        a=T('mil',1)-t12 if 0 else 39.1-t12; r=t-a+.4; v=t-(T('vinte',1)-t12); texto(c,'1.000 GARRAFAS' if v<0 else 'SÓ 20 VOLTAVAM',W/2,350,fonte(ANTON,130),BRANCO if v<0 else AM,rampa(t,.2,.3),'c',sombra=1)
        n=int(1000*io(rampa(t,.4,a+.6))); p=P((150,206,230)); q=P((150,206,230),lerp(1,.16,io(rampa(v,0,.5)))); g=P(AM)
        for i in range(n):
            x,y=pts[i]; y+=3*math.sin(t*2+x*.02)
            if i in vol and v>0: k=mola(rampa(v,(i%20)*.02,.5)); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x-6-5*k,y-11-9*k,12+10*k,22+18*k),5,5),g)
            else: c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x-5,y-10,10,20),4,4),q)
    add(t12,bg12,o12,tr='chicote',cred='Cada risco é uma garrafa · ilustração',veu_=(.1,.4))
    t13=T('Agora')-.08; rg=random.Random(3); D2=[(rg.uniform(0,W),rg.uniform(250,1330),rg.uniform(.5,1)) for _ in range(1500)]; D2.sort(key=lambda z:z[1])
    def o13(c,t,d):
        u=io(rampa(t,.15,1.6)); n=int(1500*u); 
        for i in range(n): x,y,k=D2[(i*611)%1500]; y+=5*math.sin(t*2+x*.01); c.drawCircle(x,y,9*k,P(AM,.9)); c.drawCircle(x-5*k,y-8*k,5.5*k,P(AM)); 
        slam(c,'28.800',W/2,560,t-(T('quase',1)-t13)+.1,300,PRETO,placa=(255,255,255)); a=t-(T('data')-t13)+.1; slam(c,'COM DATA E LOCAL',W/2,740,a,120,PRETO,placa=AM)
    add(t13,bg12,o13,tr='corte',cred='Ilustração',veu_=(.1,.4))
    AC=[(-135.3,57,0),(-136.5,58.2,.4),(-139.7,59.6,.7),(-145.6,60.3,1.0),(-151.5,59.2,1.3),(-154,57.5,1.55),(-160.5,55.1,1.8),(-166.5,53.8,2.0),(-133.1,55.4,2.2)]
    def m3(c,cam,t,d):
        for lo,la,a in AC: m.pino(c,lo,la,cam,t-a*.8,'',AM)
        q=t-(T('noventa',1)-47.1) if 0 else t-(51.0-47.1)
        if q>0: m.rota(c,[SIT,(-150,50),WAS],io(rampa(q,0,1.4)),cam,BRANCO,arco=-.2,esp=7,trac=True); m.pino(c,*WAS,cam,q-1.2,'WASHINGTON',(255,96,70),al='r',tam=52)
    add(47.1,mapa((206,55,62),(222,52,48),7,m3),lambda c,t,d:(etiqueta(c,t-.1,'Cada achado','NO MAPA',d=3.4),etiqueta(c,t-3.75,'O modelo acertou','1996',d=9)),tr='zoom',cred='Mapa: Natural Earth · pontos ilustrativos no Golfo do Alasca',veu_=(.5,.6))
    f=Foto(135183065,(.45,.55,1.0),(.60,.60,1.35),par=20,modo='natural'); tw=T('chegaram')-.1
    add(tw,f,lambda c,t,d:(slam(c,'E CHEGARAM',W/2,400,t-.05,170),slam(c,'EM WASHINGTON',W/2,580,t-(T('Washington')-tw)+.1,150,PRETO,placa=AM)),tr='chicote',cred=ilu(135183065),veu_=(.6,.6))
    f=Foto(9064672796,(.60,.46,1.5),(.62,.47,2.0),par=26); t15=T('sol')-.25
    fz=Foto(9064672796,(.60,.46,1.5),(.62,.47,2.0),par=26,modo=((60,56,50),(255,252,244)))
    def b15(t,d): u=io(rampa(t,T('deixando')-t15-.1,1.1)); a=f15(t,d); return cv2.addWeighted(a,1-.85*u,fz(t,d),.85*u,0) if u else a
    f15=f; add(t15,b15,lambda c,t,d:slam(c,'FICARAM BRANCOS',W/2,430,t-(T('brancos')-t15)+.1,160),tr='flash',cred='Efeito ilustrativo · '+credito(9064672796),veu_=(.6,.6))
    mf=Foto(147420059,(.45,.84,2.1),(.35,.80,1.8),par=0,modo='frio'); add(T('Mas')-.08,mf,bando(40,12,1),cred='Montagem · mar: '+credito(147420059).replace('Foto: ',''),veu_=(.2,.5))
    f=Foto(2758403033,(.4,.6,1.0),(.55,.6,1.3),par=24,modo='frio'); t17=T('Então')-.08
    add(t17,f,lambda c,t,d:slam(c,'SE VOCÊ ACHAR UM',W/2,430,t-(T('achar')-t17),150),tr='fusao',td=.4,cred='Praia · '+ilu(2758403033),veu_=(.6,.6))
    f=Foto(505707989,(.72,.5,1.0),(.76,.49,1.32),par=46,esc=-.2); t18=T('olha')-.1
    add(t18,f,lambda c,t,d:(slam(c,'ELE VIAJOU MAIS',W/2,380,t-(T('viajado')-t18),150),slam(c,'DO QUE VOCÊ?',W/2,550,t-(T('que',1) if 0 else 66.1)+t18,150,PRETO,placa=AM)),tr='flash',cred=ilu(505707989),veu_=(.65,.55))
    return C
