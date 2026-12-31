from kit import *
T=Tempo('torre'); VER=(200,40,36)
def cenas():
    C=[]; add=lambda *a,**k:C.append(Cena(*a,**k))
    f=Foto(12518961944,(.70,.5,1.0),(.62,.42,1.16),par=34,modo='arquivo')
    add(0,f,lambda c,t,d:(slam(c,'A TORRE EIFFEL',W/2,360,t+.12,170),carimbo(c,'VENDIDA',W/2,760,t-(T('vendeu')-.02),-11,tam=200)),cred=credito(12518961944),veu_=(.6,.55))
    f=Foto(8174673292,(.5,.55,1.0),(.5,.62,1.35),par=30,modo='quente')
    add(T('Pra',0)-.08,f,lambda c,t,d:slam(c,'PRA UM FERRO-VELHO',W/2,450,t-.15,140),tr='chicote',cred=ilu(8174673292),veu_=(.7,.6))
    f=Foto(744667904,(.5,.62,1.35),(.5,.74,1.6),par=30,modo='arquivo')
    add(T('Paris')-.1,f,lambda c,t,d:etiqueta(c,t-.1,'Paris','1925',d=9),tr='fusao',td=.4,cred='Vista da torre · '+ilu(744667904),veu_=(.7,.6))
    f=Foto(4556230359,(.5,.6,1.0),(.5,.4,1.2),par=34,modo='arquivo',esc=-.45); t3=T('A',1)-.08 if 0 else 6.45
    def o3(c,t,d):
        r=t-(T('vinte',1)-t3)+.1; slam(c,'20 ANOS',W/2,470,r,250); u=io(rampa(t,.5,1.6)); x0,x1,y=130,950,640; c.drawLine(x0,y,x1,y,skia.Paint(Color=cor(CREME,.4),StrokeWidth=8,AntiAlias=True)); c.drawLine(x0,y,lerp(x0,x1,u),y,skia.Paint(Color=cor(OURO),StrokeWidth=12,AntiAlias=True,StrokeCap=skia.Paint.kRound_Cap)); texto(c,'1889',x0,y+76,fonte(ANTON,64),BRANCO,cl(t*3),'c',sombra=1); texto(c,'1909',x1,y+76,fonte(ANTON,64),BRANCO,rampa(u,.9,.1),'c',sombra=1)
    add(t3,f,o3,tr='corte',cred=credito(4556230359),veu_=(.8,.6))
    f=Foto(8180333942,(.4,.6,1.0),(.6,.4,1.35),par=30,modo='arquivo')
    add(T('Estava',0)-.08,f,lambda c,t,d:(slam(c,'VELHA',W/2,400,t-(T('velha')-T('Estava',0)),190),slam(c,'CARA DE MANTER',W/2,580,t-(T('cara')-T('Estava',0)),150,PRETO,placa=OURO)),cred=credito(8180333942),veu_=(.8,.6))
    f=Foto(7776377512,(.35,.5,1.0),(.6,.5,1.3),par=30,modo='quente')
    add(T('jornais')-.25,f,lambda c,t,d:slam(c,'DESMONTAR?',W/2,470,t-(T('desmontar')-T('jornais')+.15),210,placa=VER),tr='chicoteV',cred=credito(7776377512),veu_=(.6,.6))
    # ficha do golpista: não há foto livre, então diz isso
    bg=desfoque(9348485657,'quente',.35); t6=T('golpista')-.28
    def o6(c,t,d):
        e=out(rampa(t,-.02,.4),4); c.save(); c.translate(W/2,820+(1-e)*900); c.rotate(-2.5+1.2*t/d); cartao(c,-370,-480,740,960,1,(238,228,204),6); c.drawRect(skia.Rect.MakeXYWH(-150,-430,300,330),P((58,54,48))); texto(c,'?',0,-180,fonte(ANTON,260),(150,140,118),1,'c'); texto(c,'sem foto de uso livre',0,-60,fonte(MAQ,30),(90,80,64),1,'c')
        L=[('NOME:','Victor Lustig','Victor'),('NOMES FALSOS:','47, segundo ele','golpista'),('PROFISSÃO:','golpista','golpista')]
        for i,(a,b,q) in enumerate(L):
            r=rampa(t,.55+i*.45,.3); texto(c,a,-320,60+i*130,fonte(MAQ,36),(120,70,40),r); texto(c,b,-320,112+i*130,fonte(MAQ,54),(38,34,28),r)
        c.restore(); carimbo(c,'PROCURADO',W/2+120,1190,t-2.35,-12,tam=92)
    add(t6,bg,o6,tr='chicote',cred='Ilustração · fonte: Smithsonian Magazine',veu_=(.3,.5))
    # papel timbrado
    f=Foto(10548438786,(.5,.42,1.0),(.5,.38,1.35),par=34,modo='quente'); t7=T('Ele',0)-.08
    def o7(c,t,d):
        e=out(rampa(t,T('papel')-t7-.2,.45),4)
        if e<=0: return
        c.save(); c.translate(W/2,780+(1-e)*1100); c.rotate(-4+2*t/d); cartao(c,-390,-440,780,880,1,(246,240,224),4); texto(c,'RÉPUBLIQUE FRANÇAISE',0,-330,fonte(SER,52),(34,44,84),1,'c'); c.drawLine(-120,-296,120,-296,skia.Paint(Color=cor((34,44,84)),StrokeWidth=3)); texto(c,'Ministère des Postes',0,-226,fonte(SERI,62),(34,44,84),1,'c'); texto(c,'et des Télégraphes',0,-160,fonte(SERI,62),(34,44,84),1,'c')
        for i in range(7): w=[620,600,630,590,615,560,300][i]; u=rampa(t,T('timbrado')-t7+i*.09,.3); c.drawRect(skia.Rect.MakeXYWH(-320,-60+i*52,w*u,9),P((120,112,96),.55))
        c.restore(); carimbo(c,'RECONSTITUIÇÃO',W/2+150,1160,t-(T('governo',0)-t7)+.1,-8,(34,44,110),58)
    add(t7,f,o7,tr='flash',cred=ilu(10548438786),veu_=(.4,.55))
    f=Foto('DSC_7353_Hotel_Crillon_Pari_jpg',(.30,.5,1.0),(.60,.5,1.12),par=26,modo='quente')
    add(T('hospedou')-.25,f,lambda c,t,d:etiqueta(c,t-.15,'Hotel de luxo','CRILLON',d=9),tr='chicote',cred='Hôtel de Crillon, 2008 · Pline · CC BY-SA 3.0',veu_=(.75,.6))
    bg9=desfoque(8174673292,'frio',.5); t9=T('chamou')-.25
    def env(c,x,y,rot,e,nome,des=0):
        c.save(); c.translate(x,y+(1-e)*900); c.rotate(rot); cartao(c,-210,-130,420,260,1,(236,224,196) if not des else (250,214,120),6); q=skia.Path(); q.moveTo(-210,-130); q.lineTo(0,20); q.lineTo(210,-130); c.drawPath(q,skia.Paint(Color=cor((150,130,96)),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=5)); c.drawCircle(0,16,34,P((168,32,30))); texto(c,nome,0,100,fonte(MAQ,34),(60,50,38),1,'c'); c.restore()
    EN=[(300,520,-6,'Sucata nº 1'),(770,560,5,'Sucata nº 2'),(310,850,4,'Sucata nº 3'),(780,890,-5,'Sucata nº 4'),(540,1160,2,'A. Poisson')]
    def o9(c,t,d):
        for i,(x,y,r,n) in enumerate(EN): env(c,x,y,r,out(rampa(t,.15+i*.28,.4),4),n)
        slam(c,'OS CONVITES',W/2,330,t-.1,130)
    add(t9,bg9,o9,tr='corte',cred='Ilustração',veu_=(.3,.5))
    f=Foto(2402817046,(.5,.75,1.25),(.5,.8,1.6),par=0,modo='noite'); t10=T('Disse')-.08
    add(t10,f,lambda c,t,d:carimbo(c,'SEGREDO DE ESTADO',W/2,520,t-(T('segredo')-t10),-7,tam=118),tr='chicoteV',cred=credito(2402817046),veu_=(.5,.6))
    f=Foto(7776377512,(.6,.5,1.35),(.45,.5,1.0),par=30,modo='arquivo'); t11=T('sete')-.1
    def o11(c,t,d): u=out(rampa(t,0,.9)); texto(c,f'{int(round(7000*u,-1)):,}'.replace(',','.'),W/2,520,fonte(ANTON,330),OURO,cl(t*6),'c',sombra=1); revela(c,'TONELADAS DE FERRO',W/2,640,fonte(BCX,92),rampa(t,.4,.35),BRANCO,'c',ls=2); slam(c,'QUEM DÁ MAIS?',W/2,800,t-(T('pra',3) if 0 else 28.4-t11),130,placa=VER)
    add(t11,f,o11,tr='flash',cred=credito(7776377512),veu_=(.8,.6))
    t12=T('deles')-.35
    def o12(c,t,d):
        for i,(x,y,r,n) in enumerate(EN[:4]): c.saveLayerAlpha(None,int(255*(1-.8*io(rampa(t,.1,.5))))); env(c,x,y,r,1,n); c.restore()
        e=io5(rampa(t,.1,.7)); c.save(); c.translate(lerp(540,540,e),lerp(1160,760,e)); c.scale(1+.75*e,1+.75*e); env(c,0,0,2-4*e,1,'A. Poisson',1); c.restore(); slam(c,'DESCONFIADO',W/2,360,t-(T('desconfiado')-t12),180)
    add(t12,bg9,o12,tr='corte',cred='Ilustração',veu_=(.35,.5))
    f=Foto(4556230359,(.35,.75,1.5),(.6,.6,1.8),par=30,modo='noite',esc=-.3); t13=T('aí')-.25
    add(t13,f,lambda c,t,d:(slam(c,'GOLPE DE',W/2,400,t-(T('golpe')-t13),170),slam(c,'MESTRE',W/2,590,t-(T('mestre')-t13),190,OURO)),tr='flash',cred=credito(4556230359),veu_=(.7,.6))
    t14=T('Lustig',1)-.1
    def o14(c,t,d):
        q=T('propina',0)-t14; e=out(rampa(t,-.05,.35),4); c.save(); c.translate(W/2,960+(1-e)*600); c.scale(1.7,1.7)
        for i in range(5):
            u=out(rampa(t,q-.25+i*.06,.4)); c.save(); c.translate(-70+i*35,-20-150*u); c.rotate(-16+i*8); cartao(c,-95,-60,190,120,1,(188,204,168),5); c.drawRect(skia.Rect.MakeXYWH(-85,-50,170,100),skia.Paint(Color=cor((70,100,70)),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=3)); texto(c,'1000',0,16,fonte(SER,46),(54,84,56),1,'c'); c.restore()
        env(c,0,0,-2,1,'Monsieur Lustig',1); c.restore(); slam(c,'PROPINA',W/2,440,t-q+.05,260,placa=VER)
    add(t14,bg9,o14,tr='zoom',cred='Ilustração',veu_=(.4,.5))
    bg15=Foto(8174673292,(.35,.45,1.2),(.65,.55,1.5),par=30,modo='quente',esc=.55); t15=T('Poisson',1)-.08
    def o15(c,t,d):
        slam(c,'POISSON RELAXOU',W/2,340,t-(T('relaxou')-t15)+.05,140); a=t-(T('pedindo')-t15)+.1; e=out(rampa(a,0,.35),4)
        if e>0: cartao(c,120,460,840,200,e,CREME); texto(c,'PEDE PROPINA',W/2,606,fonte(ANTON,130),PRETO,e,'c')
        seta(c,W/2,690,W/2,830,rampa(a,.6,.4)); b=t-(T('só')-t15)+.05; e=out(rampa(b,0,.35),4)
        if e>0: cartao(c,120,860,840,200,e,OURO); texto(c,'É DO GOVERNO',W/2,1006,fonte(ANTON,130),PRETO,e,'c')
    add(t15,bg15,o15,tr='corte',cred='',veu_=(.1,.4))
    f=Foto(9655259083,(.40,.30,1.45),(.44,.34,1.7),par=30,modo='arquivo'); t16=T('Ele',1)-.08 if 0 else 41.42
    add(t16,f,lambda c,t,d:(slam(c,'ELE PAGOU',W/2,400,t-.02,190),slam(c,'E FICOU COM VERGONHA',W/2,560,t-(T('vergonha')-t16)+.2,115,PRETO,placa=OURO)),tr='chicote',cred='Place de la Concorde · '+ilu(9655259083),veu_=(.75,.6))
    f1=Foto(12518961944,(.62,.42,1.16),(.70,.5,1.0),par=34,modo='quente'); t17=T('Então')-.08
    add(t17,f1,lambda c,t,d:(slam(c,'DE NOVO',W/2,400,t-(T('tentou')-t17),240),carimbo(c,'À VENDA',W/2,1010,t-(T('novo')-t17)+.1,9,tam=170)),tr='flash',cred=credito(12518961944),veu_=(.65,.6))
    f=Foto(13483376175,(.40,.55,1.0),(.36,.50,1.35),par=30,modo='natural'); t18=T('própria')-.25
    add(t18,f,lambda c,t,d:etiqueta(c,t-.2,'Fonte: site oficial da','TORRE EIFFEL',d=9),tr='chicote',cred=credito(13483376175),veu_=(.7,.6))
    f=Foto(9348485657,(.4,.5,1.0),(.6,.5,1.35),par=30,modo='quente'); t19=T('Mas')-.08
    add(t19,f,lambda c,t,d:(slam(c,'MAS QUEM CONTOU?',W/2,400,t-.15,155),0),tr='chicoteV',cred=ilu(9348485657)+' · fonte: Smithsonian',veu_=(.65,.6))
    f=Foto(10548438786,(.45,.55,1.5),(.55,.62,1.9),par=30,modo='arquivo'); tq=T('ouviam')-.35
    add(tq,f,lambda c,t,d:slam(c,'OS COMPARSAS DELE',W/2,440,t-(T('comparsas')-tq)+.05,150,placa=VER),tr='flash',cred=ilu(10548438786)+' · fonte: Smithsonian',veu_=(.55,.6))
    f=Foto(2402817046,(.5,.85,1.5),(.5,.7,1.05),par=0,modo='arquivo'); t20=T('Ou')-.08
    add(t20,f,lambda c,t,d:(slam(c,'O ÚLTIMO ENGANADO',W/2,420,t-(T('última')-t20),150),slam(c,'É VOCÊ?',W/2,700,t-(T('você')-t20)+.05,240,PRETO,placa=OURO)),tr='fusao',td=.45,cred=credito(2402817046),veu_=(.6,.6))
    return C
