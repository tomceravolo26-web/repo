"""Cartoon 5: E se você vendesse espetinho? Feito com o KIT (modo econômico): só a lista de cenas."""
from kit import *
K=Kit('espeto','golpe',amar='ganhar salario minimo dez cinco cem cinquenta quarenta seiscentos dois mil quatrocentos sessenta quinhentos vinte vinte cinco fila mais pouco anote lucro',verms='perder desistir chove metade sobra sobraram preco tempo');T,E=K.T,K.E
MUSICA=(118,[[45,52,57,60],[41,48,57,60],[48,55,60,64],[43,50,55,59],[45,52,57,60],[41,48,57,60],[40,52,56,59],[45,52,57,60]],[1,.7,.6,.85,.95,.45,.7,.9,.6,.8,1])
CH=1500                                                 # chão dos personagens; a churrasqueira esconde a cintura
CARRO=1040;CY=1665
def churras(n=5,ini=0,x=540,w=CARRO,cam=1.,frio=0):
    """Carrinho com os espetinhos deitados na grelha (a grelha é inclinada no desenho)."""
    def f(c,t):
        figura(c,'churras',x,CY,w,0,ay=1);h=w*.744
        for i in range(n): u=(i+.5)/n;z=max(0,mola(t-ini-i*.07,2.8,9));figura(c,'espeto',x-w/2+w*mix(.20,.86,u),CY-h+h*mix(.215,.085,u)-abs(math.sin(t*9+i*2))*4,w*.30*z,40,tinta=('#1b1a2c',.55*frio) if frio else None)
    return El(f,cam)
def palito(c,w): linha_tinta(c,[(-90,70),(90,-70)],26);linha_tinta(c,[(-90,70),(90,-70)],14,'#e2b878');linha_tinta(c,[(-90,20),(50,-88)],26);linha_tinta(c,[(-90,20),(50,-88)],14,'#d6a762')
# 1. gancho: a promessa e o risco
sm,pe,no=T('salário'),T('perder'),T('inteira')
K.cena(0,'f_rua_n',[Fumaca(250,1060,0,1.1,.3),Fumaca(840,1000,.4,1.1,.3),Pers('beto',540,1272,.88,-.5,de='fica',humor='feliz',gestos=[.05,T('vender'),sm]),churras(5,.1),
  Etq('E SE...',540,250,190,-.15,sm-.35,'amarela','carimbo'),Etq('você vendesse espetinho?',540,420,72,T('vender')-.1,sm-.35,'branca','salta',rot=2),
  Etq('mais que o salário mínimo',540,290,84,sm-.1,pe-.2,'verde','carimbo')],None)
K.cena(pe-.2,'f_rua_n',[Pers('beto_triste',540,1272,.88,0,de='fica',humor='triste'),churras(5,0,frio=1),Chuva(pe-.25,raio=(pe+.05,)),Etq('ou perder a noite',540,290,120,pe,None,'vermelha','carimbo')],'zoom')
# 2. a conta de um espetinho
fa,de,cu=T('faz'),T('dez'),T('custa');I=[(T(w)-.05,im,nm) for w,im,nm in(('carne','carne','carne'),('carvão','carvao','carvão'),('palito',palito,'palito'),('molho','molho','molho e farofa'))]
K.cena(fa-.15,'f_madeira',[Obj('espeto',540,800,900,fa,cu-.1,rot=-14),Etq('vende por',540,250,76,T('cada')-.05,cu-.1,'branca','cai'),Etq('R$ 10',540,480,190,de-.05,cu-.1,'amarela','carimbo'),Conta(I,(cu-.05,'custa uns R$ 5',''),y=620)],'papeis',.5)
# 3. a primeira noite
pr_,ve,ce,sb,ds=T('primeira'),T('dez',1),T('cem'),T('sobram'),T('desistir')
K.cena(pr_-.15,'f_rua_n',[Pers('beto',540,1272,.88,0,de='fica',olhar=[(pr_,(0,0)),(ce,(.3,-.8)),(sb+.5,(0,0)),(ds-.3,(-.9,.2)),(ds+.5,(.9,.2))],gestos=[ve]),churras(3,pr_),Placa((('1ª NOITE',110),),540,210,620,160,pr_-.1,ve-.15),Grade('espeto',10,540,290,290,10,ve-.1,.04,t1=ce-.1,dx=96,rot=-68),Num([(ce,100)],540,240,170,ce-.05,sb-.1),Num([(sb,50)],540,280,170,sb-.05,None),Etq('sobram',540,125,60,sb,None,'branca','salta'),Etq('só isso?',850,560,70,ds-.1,None,'vermelha','salta',rot=7)],'chicote')
# 4. o cheiro e a fila
ch,fi=T('cheiro'),T('fila')
K.cena(T('mas')-.12,'f_rua_n',[Fumaca(640,1000,ch-.2,1.5,.17),Fumaca(880,960,ch,1.2,.2),Fila(['cli_a','cli_b','cli_c','cli_a','cli_b','cli_c'],850,160,1200,.44,fi-.35,.13,.7),Pers('beto',340,1230,.80,0,de='fica',humor='feliz',olhar=(.8,-.1),gestos=[fi]),churras(5,0)]+[Etq('FILA!',540,270,190,fi,None,'amarela','carimbo')],'fumaca',.6,zoom=[(T('mas')-.2,1.9),(fi-.55,2.15),(fi-.25,1.0),(T('agora'),1.08)])
# 5. o fim de semana bom
ag,qu,sx,sa,dm,si,lu,dm2,qq,me=T('agora'),T('quarenta'),T('sexta',1),T('sábado'),T('domingo'),T('seiscentos'),T('lucro'),T('dois'),T('quatrocentos'),T('mês')
K.cena(ag-.12,'f_madeira',[Grade('espeto',40,540,800,330,10,qu-.1,.012,dx=98,dy=210,t1=sx-.15,rot=-68),Etq('40 por noite',540,250,120,qu,sx-.15,'amarela','carimbo'),Semana([(sx-.05,'SEX','+ R$ 200'),(sa-.05,'SÁB','+ R$ 200'),(dm-.05,'DOM','+ R$ 200')],540,430,0,w=300,t1=dm2-.15),Num([(si,600)],540,850,210,si-.1,dm2-.15),Etq('de lucro por semana',540,1060,78,lu-.05,dm2-.15,'verde','salta')],'chicoteV')
K.cena(dm2-.12,'f_rua_n',[Festa(me-.1,y=620),Pers('beto',540,1272,.88,0,de='fica',humor='feliz',gestos=[dm2,qq,me]),churras(5,0),Num([(dm2,2400)],540,270,170,dm2-.1),Etq('por mês',800,420,80,me-.05,None,'verde','carimbo'),Etq('salário mínimo: R$ 1.743',540,130,52,qq,None,'branca','cai',rot=-1)],'estouro',.4)
# 6. a empolgação e a chuva
em,ce2,cv=T('empolga'),T('cem',1),T('chove')
K.cena(T('aí')-.1,'f_rua_n',[Raios(.5),Pers('beto',540,2010,1.25,0,de='fica',humor='feliz',gestos=[T('aí'),em])],'zoom',x=-60)
K.cena(ce2-.5,'f_madeira',[Grade('espeto',100,540,760,290,20,ce2-.4,.006,dx=51,dy=215,rot=-70),Etq('100!',540,170,170,ce2,None,'amarela','carimbo')],'chicote',.3)
K.cena(cv-.12,'f_rua_n',[Pers('beto_triste',540,1272,.88,0,de='fica',humor='susto'),churras(5,0,frio=.6),Chuva(cv-.15,raio=(cv+.02,))],'zoom',.2)
# 7. a conta da noite ruim
v6,q4,ga,et,sr,c3_=T('sessenta'),T('quarenta',1),T('gastou'),T('entraram'),T('sobraram'),T('cem',2)
K.cena(T('você',3)-.1,'f_rua_n',[Grade('espeto',100,540,760,230,20,0,.0,dx=51,dy=190,saem=60,ts=v6-.1,cad_s=.008,rot=-72,frios=q4-.05),Chuva(cv-1,raio=()),Etq('vendeu 60',540,230,110,v6,q4-.1,'amarela','salta'),Etq('sobraram 40',540,230,110,q4,None,'vermelha','carimbo')],None)
def caderno(c,t):
    def g(c):
        texto(c,'NOITE DE CHUVA',400,120,72,VERM);c.drawLine(50,150,750,150,P(TINTA,1,6))
        for a,n,v,y,h in((ga,'gastou','− R$ 500',300,VERM),(et,'entrou','+ R$ 600',460,'#14633f'),(sr,'sobrou','R$ 100',680,TINTA)):
            if t>=a-.05: z=1+balanco(t-a,4,9)*.18;c.save();c.translate(400,y);c.scale(z,z);s=72 if a<sr else 96;texto(c,n,-340,0,s*.86,TINTA,'e');texto(c,v,345,0,s,h,'d');c.restore()
        if t>=sr-.1: c.drawLine(50,550,750,550,P(TINTA,1,8))
    folha(c,540,mix(-900,720,volta(pr(t,ga-.2,.38))),800,800,-2,1,f=g)
K.cena(ga-.15,'f_madeira',[El(caderno,1.,[(ga-.1,'papel',1.2),(ga+.05,'moedas',.8),(et+.05,'moedas',1),(sr+.05,'carimbo',1)],[(sr+.05,1.2)])],'papeis',.45)
# 8. a pegadinha, com o Lupa
ol,mi,mt,so=T('olha'),T('mais',1),T('metade'),T('sobra')
K.cena(ol-.12,'f_escritorio',[Pers('lupa',540,1445,1.0,ol-.1,fala=(ol-.05,T('vendeu')-.1),gestos=[ol,T('pegadinha')]),Frente('f_escritorio',1196,.45),Etq('A PEGADINHA',540,270,130,T('pegadinha')-.05,None,'amarela','carimbo')],'iris',.5)
K.cena(T('vendeu')-.3,'f_madeira',[Pilhas([(T('vendeu')-.2,'vendeu 40',200,'R$ 200','verde'),(mi-.05,'vendeu 60',100,'R$ 100','vermelha')],base=1180,alt=560),Etq('vendeu mais...',540,230,84,mi,mt-.1,'branca','cai'),Etq('ganhou a METADE',540,230,104,mt-.02,None,'vermelha','carimbo')],'chicote')
K.cena(T('come')-.5,'f_rua_n',[Obj('espeto',540,760,980,T('come')-.45,rot=-16,treme=2),Chuva(0,forca=.5),Etq('O QUE COME O LUCRO',540,270,92,T('come')-.05,None,'branca','cai'),Etq('É O QUE SOBRA',540,1120,120,so-.15,None,'vermelha','carimbo',rot=4)],'zoom')
# 9. três regras
co,an,au=T('comece'),T('anote'),T('aumente')
K.cena(T('isso',1)-.35,'f_madeira',[Lista('COMO NÃO QUEBRAR',[(co,'comece\ncom pouco'),(an,'anote quanto\nsobrou'),(au,'aumente só\nse faltar')],T('isso',1)-.3)],'rasga',.45)
# 10. o preço do tempo
tp,cm,oi,vi,hr=T('tempo'),T('comprar'),T('oito'),T('vinte'),T('hora')
K.cena(T('preço')-.5,'f_rua_n',[Pers('beto',540,1930,1.10,T('preço')-.5,olhar=[(0,(0,0)),(tp-.4,(0,-.9))],gestos=[tp]),Relogio(540,370,225,tp-.3,vi-.3,6,14,None)]+[Etq(w,x,y,66,T(k,n)-.05,oi-.1,'branca','salta',rot=r) for w,k,n,x,y,r in(('comprar','comprar',0,210,250,-8),('cortar','cortar',0,870,250,7),('vender','vender',1,210,620,6),('limpar','limpar',0,870,620,-7))]+[Etq('8 horas',540,705,104,oi,vi-.1,'amarela','carimbo'),Etq('R$ 25 por hora',540,705,100,vi,None,'verde','carimbo')],'chicote')
# 11. a pergunta
tr,fs,q2=T('trocaria'),T('fins'),T('quatrocentos',1)
K.cena(tr-.8,'f_rua_n',[Fila(['cli_c','cli_a','cli_b'],830,200,1130,.40,tr-.9,.1,.7),Pers('beto',540,1272,.88,0,de='fica',gestos=[tr,fs,q2]),churras(5,0),Semana([(fs-.1,'SEX',''),(fs+.05,'SÁB',''),(fs+.2,'DOM','')],540,270,0,w=250,t1=q2-.45),Num([(q2-.3,2400)],540,240,165,q2-.4),Etq('VOCÊ TROCARIA?',540,410,100,E('reais',5)-.1,None,'amarela','carimbo'),Etq('simulação: 4 semanas, R$ 10 cada',540,1640,40,tr,None,'branca','salta',rot=0)],'iris',.5)
K.fim(globals())
