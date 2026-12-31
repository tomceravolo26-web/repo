from kit import *
T=Tempo('saf'); AZ=((6,18,54),(120,176,255)); VM=((58,4,8),(255,120,104)); azul=(38,92,220); verm=(206,24,34); viol=(98,52,160)
def cenas():
    C=[]; add=lambda *a,**k:C.append(Cena(*a,**k))
    # 1 gancho: a torcida real do Cardiff; só o azul da foto vira vermelho
    fa=Foto(2500846217,(.40,.52,1.05),(.52,.46,1.32),par=26); fv=Foto(2500846217,(.40,.52,1.05),(.52,.46,1.32),par=26,pre=azul_vermelho); tc=T('cor')-.05
    def b1(t,d):
        a=fa(t,d); u=io5(rampa(t,tc,.34))
        if u>0: b=fv(t,d); x=int(W*u); a[:,:x]=b[:,:x]; a[:,max(0,x-7):x+7]=(255,255,255,255) if u<1 else a[:,max(0,x-7):x+7]
        return a
    def o1(c,t,d): slam(c,'ELE TROCOU',W/2,380,t+.12,190); slam(c,'A COR DO TIME',W/2,580,t-tc+.02,165,BRANCO,placa=azul if t<tc+.17 else verm)
    add(0,b1,o1,cred='Torcida do Cardiff, 2008 · '+credito(2500846217)+' · cor trocada: efeito ilustrativo',veu_=(.6,.5))
    # 2 revolta
    f=Foto(2501676310,(.52,.40,1.05),(.44,.52,1.5),par=26)
    add(2.0,f,None,tr='flash',cred='Torcida do Cardiff, 2008 · '+credito(2501676310),veu_=(0,.62))
    # 3 mapa
    mp=Mapa(destaque=('United Kingdom',),dcor=(58,104,82))
    def b3(t,d):
        a=np.zeros((H,W,4),np.uint8); a[...,3]=255; e=io5(rampa(t,0,1.25)); cam=(lerp(-2,-3.3,e),lerp(54.5,51.9,e),lerp(24,6.2,e))
        with tela(a) as c: mp.des(c,cam); mp.pino(c,-3.18,51.48,cam,t-.35,'CARDIFF',tam=64)
        return a
    add(T('País')-.12,b3,lambda c,t,d:etiqueta(c,t-.1,'País de Gales','2012',d=d),tr='chicote',cred='',veu_=(.5,.6))
    # 4 estádio e torcida azul
    f=Foto('Ninian_Park_Grange_End_jpg',(.35,.5,1.0),(.62,.5,1.12),par=20)
    add(5.92,f,lambda c,t,d:etiqueta(c,t,'Ninian Park','a antiga casa',d=d) if 0 else etiqueta(c,t,'Ninian Park, a antiga casa','',d=d),cred='Cardiff, 2007 · '+credito('Ninian_Park_Grange_End_jpg'),veu_=(.8,.62))
    f=Foto(2500847079,(.6,.45,1.35),(.45,.5,1.0),par=18)
    add(T('havia')-.06,f,lambda c,t,d:(slam(c,'+100 ANOS',W/2,470,t-.12,220),slam(c,'DE AZUL',W/2,690,t-.34,160,placa=azul)),cred='Torcida do Cardiff, 2008 · '+credito(2500847079),veu_=(.7,.62))
    # 5 o dono (ficha com silhueta)
    bg=desfoque('Ninian_Park_Grange_End_jpg','frio',.35)
    add(T('até',0)-.06,bg,lambda c,t,d:ficha(c,t,d,'VINCENT TAN',['empresário da Malásia','dono do Cardiff']),tr='chicote',cred='Ilustração',veu_=(.5,.55))
    # 6 vermelho, de novo na foto real
    f6=Foto(2501676310,(.50,.46,1.2),(.56,.50,1.5),par=26); g6=Foto(2501676310,(.50,.46,1.2),(.56,.50,1.5),par=26,pre=azul_vermelho); q6=T('vermelho')-T('trocar')-.05
    def b6(t,d):
        u=io5(rampa(t,q6,.25)); a=f6(t,d) if u<1 else None
        if u<=0: return a
        b=g6(t,d)
        if a is None: return b
        x=int(W*u); a[:,:x]=b[:,:x]; return a
    add(T('trocar')-.05,b6,lambda c,t,d:slam(c,'VERMELHO',W/2,480,t-q6,240,BRANCO,placa=verm),tr='flash',cred='Efeito ilustrativo sobre foto de 2008 · '+credito(2501676310),veu_=(.6,.55))
    # 7 pássaro -> dragão (animais reais, sem recriar escudo)
    pas=Impresso(8659131501,760,crop=(0,.02,.78,.40)); dra=Impresso(10054387006,800,crop=(.22,.30,.80,.66)); bg7=fundo((24,54,44),(7,16,13))
    def o7(c,t,d):
        a=T('pássaro')-T('No',0); b=T('entrou')-T('No',0); s=T('saiu')-T('No',0); e=out(rampa(t,.0,.4),4); q=io5(rampa(t,b-.12,.5)); pas.des(c,W/2-40-q*160,560-(1-e)*600-q*40,rot=-4-10*q,k=1-.22*q,a=1-.55*q); revela(c,'SAIU',W/2-330,1040,fonte(ANTON,120),rampa(t,s,.35),(130,180,255)) if q<.5 else None
        if t>b-.12: e2=out(rampa(t,b-.12,.4),4); dra.des(c,W/2+40,800+(1-e2)*900,rot=3,k=1.12); revela(c,'ENTROU',W/2-300,1190,fonte(ANTON,120),rampa(t,b+.05,.35),(255,120,110))
    add(T('No',0)-.08,bg7,o7,tr='chicoteV',cred='Imagens ilustrativas: não são os escudos oficiais · CC BY',veu_=(.2,.5))
    # 8 subiu
    f8=Foto(396952904,(.30,.55,1.0),(.55,.60,1.25),par=30)
    add(15.7,f8,lambda c,t,d:etiqueta(c,t-.1,'Subiu pra Premier League','2013',d=d),tr='corte',cred='Jogadores do Cardiff, 2007 · '+credito(396952904),veu_=(.75,.6))
    # 9 não adiantou
    f=Foto(2501676310,(.25,.62,1.75),(.33,.60,1.95),par=22,modo='frio')
    add(T('Não',0)-.06,f,lambda c,t,d:slam(c,'NÃO ADIANTOU',W/2,470,t-.02,190),tr='flash',cred='Torcida do Cardiff, 2008 · '+credito(2501676310),veu_=(.7,.62))
    f=Foto(2500846363,(.75,.62,1.25),(.55,.62,1.05),par=24)
    add(T('torcida',1)-.12,f,None,cred='Torcida do Cardiff, 2008 · '+credito(2500846363),veu_=(0,.62))
    # 10 azul volta
    fz=Foto(2500846217,(.45,.5,1.0),(.52,.48,1.14),par=16); fr=Foto(2500846217,(.45,.5,1.0),(.52,.48,1.14),par=16,pre=azul_vermelho); tz=T('azul',2)-T('até',2)+.02
    def b10(t,d):
        u=io5(rampa(t,tz,.4)); a=fr(t,d) if u<1 else None
        if u>0: b=fz(t,d); 
        if a is None: return b
        if u>0: x=int(W*u); a[:,:x]=b[:,:x]; a[:,max(0,x-6):x+6]=255
        return a
    add(T('até',2)-.06,b10,lambda c,t,d:etiqueta(c,t-tz-.25,'O azul voltou','JAN 2015',d=9),cred='Torcida do Cardiff, 2008 · '+credito(2500846217),veu_=(.7,.62))
    # 11 Salzburgo
    f=Foto(5812111070,(.30,.5,1.0),(.60,.52,1.12),par=26)
    add(23.4,f,lambda c,t,d:etiqueta(c,t,'Salzburgo, Áustria','2005',d=d),tr='chicote',cred='Red Bull Arena, 2011 · '+credito(5812111070))
    f12=desfoque(5811555879,'frio',.35)
    def o12(c,t,d):
        v=T('violeta')-T('tirou'); u=io5(rampa(t,v,.45)); 
        for i,(n,cc) in enumerate((('VIOLETA',viol),('E BRANCO',(238,236,240)))): 
            y=430+i*250; e=out(rampa(t,-.05+i*.08,.35),4); c.save(); c.clipRect(skia.Rect.MakeXYWH(90,y,900*e,220)); c.drawRect(skia.Rect.MakeXYWH(90,y,900,220),P(cc)); texto(c,n,W/2,y+168,fonte(ANTON,170),BRANCO if i==0 else viol,1,'c'); c.restore()
        if u>0: c.save(); c.clipRect(skia.Rect.MakeXYWH(90,430,900*u,220)); c.drawRect(skia.Rect.MakeXYWH(90,430,900,220),P(verm)); texto(c,'VERMELHO',W/2,598,fonte(ANTON,170),BRANCO,1,'c'); c.restore()
    add(T('tirou')-.06,f12,o12,cred='',veu_=(.3,.6))
    f=Impresso('Unk38_jpg',960,ret=-4); bgu=desfoque('Unk38_jpg','natural',.5)
    add(T('Parte')-.08,bgu,lambda c,t,d,f=f:f.des(c,W/2,700,rot=-2+1.5*t/d,k=1.05+.05*t),tr='chicote',cred='Torcida do Austria Salzburg refundado · VW33, 2007 · CC BY-SA 3.0',veu_=(.3,.62))
    g=Impresso('Seek06_jpg',980,ret=-4); bgs=desfoque('Seek06_jpg','natural',.45)
    add(T('recomeçou')+.35,bgs,lambda c,t,d:(g.des(c,W/2,860,rot=1.5-1.5*t/d,k=1.04+.04*t),slam(c,'7ª DIVISÃO',W/2,420,t-(T('sétima')-T('recomeçou')-.35),190)),cred='O novo time, em 2006 · VW33 · CC BY-SA 3.0',veu_=(.5,.62))
    # 12 Wimbledon
    wo=Impresso('Womble_Till_I_Die__Plough_Lane_gates_jpg',1000); bgw=desfoque('Womble_Till_I_Die__Plough_Lane_gates_jpg','natural',.45)
    add(T('Inglaterra')-.22,bgw,lambda c,t,d:(wo.des(c,W/2,800,rot=-2+1.6*t/d,k=1.03+.05*t),etiqueta(c,t-.1,'Portão do antigo estádio, Londres','',d=9)),tr='chicote',cred='Pichação no portão do Wimbledon, 2006 · CC BY-SA 2.0')
    m2=Mapa('countries-10m',destaque=('United Kingdom',),dcor=(58,104,82)); L=(-.186,51.431);MK=(-.733,52.009)
    def b13(t,d):
        a=np.zeros((H,W,4),np.uint8); a[...,3]=255; e=io5(rampa(t,-.1,1.6)); cam=(lerp(-.6,-.42,e),lerp(51.5,51.66,e),lerp(3.4,1.75,e))
        with tela(a) as c:
            m2.des(c,cam); m2.rota(c,[L,MK],io(rampa(t,.1,.7)),cam,arco=.12,esp=12); m2.pino(c,*L,cam,t+.3,'Wimbledon',tam=52); m2.pino(c,*MK,cam,t-.62,'Milton Keynes',tam=52)
        return a
    add(T('mudou')-.06,b13,lambda c,t,d:slam(c,'≈ 97 KM',W/2,390,t-.55,170,OURO),tr='zoom',cred='Mapa: Natural Earth',veu_=(.45,.6))
    # 13 Brasil
    f=Foto(8942404544,(.62,.55,1.0),(.45,.5,1.2),par=34)
    add(T('Brasil')-.24,f,lambda c,t,d:slam(c,'E NO BRASIL?',W/2,470,t-.05,200),tr='flash',cred='Maracanã, 2013 · '+credito(8942404544),veu_=(.7,.62))
    # 14-17 estrutura da SAF, contínua sobre estádio brasileiro real
    bgb=desfoque(3402513813,'verde',.50); t0=36.12; R=lambda q,n=0:T(q,n)-t0
    def saf(c,t,d):
        t=t+saf.off
        e=out(rampa(t,0,.35),4); ti=t-R('vira'); x=W/2
        cartao(c,190,300,700,150,e); texto(c,'CLUBE',x,404,fonte(ANTON,92),VERDE,e,'c'); 
        seta(c,x,470,x,592,rampa(ti,0,.35)); e2=out(rampa(ti,.22,.35),4)
        if e2>0: cartao(c,190,612,700,150,e2,OURO); texto(c,'EMPRESA (SAF)',x,716,fonte(ANTON,84),PRETO,e2,'c')
        tv=t-R('investidor')
        if tv>-.1:
            e3=out(rampa(tv,-.1,.4),4); bx,by,bw,bh=90,850,900,190; u=io5(rampa(t,R('noventa')-.15,.6)); c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(bx,by,bw,bh),20,20),True); c.drawRect(skia.Rect.MakeXYWH(bx,by,bw*e3,bh),P((58,78,70))); c.drawRect(skia.Rect.MakeXYWH(bx,by,bw*.9*u,bh),P((92,150,214))); cx=bx+bw*.9
            g=rampa(t,R('clube',2)-.1,.35); pul=.5+.5*math.sin(t*7) if g>0 else 0; 
            if u>.98: c.drawRect(skia.Rect.MakeXYWH(cx,by,bw*.1,bh),P(tuple(lerp((58,78,70)[i],OURO[i],g) for i in range(3))))
            c.restore()
            if u>.02: texto(c,f'{int(round(90*u))}%',bx+40,by+132,fonte(ANTON,120),BRANCO,1); texto(c,'INVESTIDOR',bx+300,by+118,fonte(BCX,62),BRANCO,cl(u*2),ls=2)
            if g>0: texto(c,'10%',cx+45,by+118,fonte(ANTON,50),PRETO,g,'c')
            texto(c,'EXEMPLO',bx,by-22,fonte(BC,38),OURO,cl(u*2),ls=4)
            if g>0: ga=rampa(t,R('ação')-.1,.4); q=out(ga,4); seta(c,cx+45,by+bh+12,cx+45,by+bh+70,g,esp=8,cab=20); cartao(c,430,1120,560,120,q,OURO); texto(c,'AÇÃO CLASSE A',710,1204,fonte(ANTON,74),PRETO,q,'c')
    fa_=Foto(3402513813,(.62,.62,1.0),(.42,.55,1.15),par=26,esc=.42); fb_=Foto(8942404544,(.35,.72,1.15),(.62,.60,1.45),par=30,esc=.55); saf.off=0; tb=T('investidor')-.12
    def saf2(c,t,d): saf(c,t+tb-t0,d)
    add(t0,fa_,saf,tr='zoom',cred='Estádio do Pacaembu, 2009 · '+credito(3402513813),veu_=(.35,.55))
    add(tb,fb_,saf2,tr='flash',cred='Maracanã, 2013 · '+credito(8942404544),veu_=(.45,.55))
    # 18 os quatro símbolos
    f18=desfoque(8942404544,'natural',.55,s=14,crop=(.7,.5)); t1=T('ela')-.32
    def o18(c,t,d):
        revela(c,'SÓ MUDA SE O CLUBE QUISER',W/2,300,fonte(BCX,66),rampa(t,.1,.4),OURO,'c')
        for i,(n,q) in enumerate((('NOME','nome'),('ESCUDO','escudo'),('CORES','cores'),('CIDADE','mudança'))):
            r=t-(T(q)-t1)+.05
            if r<0: continue
            e=out(rampa(r,0,.3),4); y=370+i*215; c.save(); c.translate((1-e)*-300,0); cartao(c,110,y,860,180,e,(16,48,36)); c.drawRect(skia.Rect.MakeXYWH(110,y,14,180),P(OURO,e)); texto(c,n,170,y+136,fonte(ANTON,128),BRANCO,e); cadeado(c,860,y+82,92,ab=1-io(rampa(r,.12,.2))); c.restore()
    add(t1,f18,o18,tr='chicoteV',cred='Lei 14.193/2021, art. 2º, § 4º',veu_=(.3,.5))
    # 19 só com o sim
    f=Foto(8942404544,(.86,.62,1.35),(.74,.58,1.6),par=34)
    add(T('só')-.06,f,lambda c,t,d:(carimbo(c,'SÓ COM O SIM DO CLUBE',W/2,430,t-.45,-4,(24,120,72),92),slam(c,'MESMO COM POUCAS AÇÕES',W/2,640,t-(T('mesmo')-T('só')),84,PRETO,f=BCX,placa=OURO)),cred='Maracanã, 2013 · '+credito(8942404544),veu_=(.6,.62))
    # 20 novidade 2026
    bg20=desfoque(5877879305,'verde',.35); t2=T('desde')-.35
    def o20(c,t,d):
        etiqueta(c,t,'Lei nova','JUN 2026',d=9); e=out(rampa(t,.3,.4),4); c.save(); c.translate(W/2,790+(1-e)*700); c.rotate(-3); cartao(c,-400,-230,800,460,1,(247,240,222)); p=skia.Paint(Color=cor((150,116,40)),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=5); c.drawRect(skia.Rect.MakeXYWH(-374,-204,748,408),p); texto(c,'AÇÃO ORDINÁRIA',0,-110,fonte(SER,62),(60,48,20),1,'c'); texto(c,'CLASSE A',0,30,fonte(SER,132),VERDE,1,'c'); texto(c,'pertence ao clube',0,120,fonte(SERI,62),(90,74,36),1,'c'); c.restore(); carimbo(c,'NÃO PODE VENDER',W/2,900,t-(T('nem')-t2)+.05,-9,tam=112)
    add(t2,bg20,o20,tr='chicote',cred='Lei 14.193/2021, art. 2º, § 3º-A (incluído pela Lei 15.427/2026)',veu_=(.6,.55))
    # 21 pergunta
    f=Foto(174414667,(.42,.70,1.0),(.55,.62,1.16),par=32)
    add(T('Agora')-.1,f,lambda c,t,d:(slam(c,'O QUE NINGUÉM',W/2,400,t-(T('que')-T('Agora')),160),slam(c,'PODERIA MUDAR?',W/2,600,t-(T('ninguém')-T('Agora')),150,PRETO,placa=OURO)),tr='flash',cred='Torcida do Brasil, Copa de 2006 · '+credito(174414667),veu_=(.75,.62))
    return C
