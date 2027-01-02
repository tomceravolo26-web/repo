"""Cartoon 7: elétrico, híbrido ou gasolina?"""
from kit import *
K=Kit('carros','marcha',amar='trinta quinze cinco mil sessenta centavos onze vinte dois quarenta quanto roda eletrico hibrido',verms='gasolina calma caro caiu cai pegadinha');T,E=K.T,K.E
CG,CH_,CE=('carro_g','gasolina','vermelha'),('carro_h','híbrido','amarela'),('carro_e','elétrico','azul')
CHAO=[790,1040,1290]
def estrada(c,t,v=1500):
    """Cena própria: asfalto correndo, com três faixas."""
    c.drawRect(skia.Rect.MakeLTRB(-90,560,W+90,H+90),P('#3a3344'));c.drawRect(skia.Rect.MakeLTRB(-90,548,W+90,572),P(TINTA))
    for y in(815,1065):
        for i in range(8): x=(i*240-t*v)%1920-300;c.drawRect(skia.Rect.MakeXYWH(x,y,130,14),P(PAPEL,.75))
    for i in range(30): r=sorte(i,3);x=(r.random()*1500-t*v*1.1)%1500-200;y=600+r.random()*1200;c.drawLine(x,y,x+70,y,P(TINTA,.35,6))
ES=El(lambda c,t:estrada(c,t),1.)
# 1. gancho
el,hi,ga,df,tr=T('elétrico'),T('híbrido'),T('gasolina'),T('diferença'),T('trinta')
K.cena(0,'f_estrada',[ES,Carro(CE[0],400,CHAO[0],560,-.3),Carro(CH_[0],400,CHAO[1],580,-.1),Carro(CG[0],400,CHAO[2],560,.1),Etq('QUAL VOCÊ COMPRA?',540,260,96,-.1,df-.15,'amarela','carimbo'),Etq('elétrico',880,CHAO[0]-110,58,el,None,'azul','salta',rot=4),Etq('híbrido',880,CHAO[1]-110,58,hi,None,'amarela','salta'),Etq('gasolina',880,CHAO[2]-130,58,ga,None,'vermelha','salta',rot=4),Num([(tr,30000)],540,300,150,tr-.25),Etq('de diferença',540,470,74,tr+.5,None,'branca','salta')],None)
# 2. a viagem
qz,an,ci,a2=T('quinze'),T('ano'),T('cinco'),T('anos')
K.cena(T('vamos')-.1,'f_estrada',[El(lambda c,t:estrada(c,t,2300),1.),Carro(CH_[0],500,1180,820,0,de='fica'),Num([(qz,15000)],540,330,160,qz-.2,pre='',moedas=False),Etq('km por ano',540,500,84,an-.1,ci-.15,'branca','salta'),Etq('durante 5 anos',540,500,96,ci-.05,None,'amarela','carimbo')],'chicote')
# 3. centavos por km
g2,ss,h2,t30,e2,q15=T('gasolina',1),T('sessenta'),T('híbrido',1),T('trinta',1),T('elétrico',1),T('quinze',1)
def gasto(c,t):
    for (y,a,n) in((CHAO[0]-70,g2,4),(CHAO[1]-70,h2,2),(CHAO[2]-70,e2,1)):
        if t>a:
            for i in range(n*2): u=((t-a)*.9+i/(n*2))%1;moeda(c,210-u*330,y+70*u*u+(i%3)*14,24,t*300+i*50)
K.cena(T('pra')-.1,'f_estrada',[ES,Etq('1 km custa...',540,250,100,T('um')-.3,None,'branca','cai'),Carro(CG[0],480,CHAO[0],540,0,de='fica'),Carro(CH_[0],480,CHAO[1],560,h2-.2),Carro(CE[0],480,CHAO[2],540,e2-.2),El(gasto,1.),Etq('R$ 0,60',890,CHAO[0]-110,74,ss,None,'vermelha','carimbo',rot=4),Etq('R$ 0,30',890,CHAO[1]-110,74,t30,None,'amarela','carimbo'),Etq('R$ 0,15',890,CHAO[2]-110,74,q15,None,'verde','carimbo',rot=4)],'chicoteV')
# 4. o total em 5 anos
f5,q45,v22,o11=T('fim'),T('quarenta'),T('vinte'),T('onze')
K.cena(f5-.2,'f_madeira',[Pilhas([(q45-.25,'gasolina',45000,'R$ 45 mil','vermelha'),(v22-.25,'híbrido',22500,'R$ 22 mil','amarela'),(o11-.65,'elétrico',11250,'R$ 11 mil','verde')],base=1210,alt=640,w=230,gap=110,s=62),Etq('só pra andar, em 5 anos',540,240,76,f5,None,'branca','cai')],'papeis',.45)
# 5. calma
gh,cl_=T('ganhou'),T('calma')
K.cena(T('então')-.1,'f_escritorio',[Pers('lupa',540,1445,1.0,0,de='fica',fala=(T('então')-.05,T('ele')-.15),gestos=[cl_]),Frente('f_escritorio',1196,.45),Etq('elétrico ganhou?',540,270,96,gh-.1,cl_-.1,'verde','cai'),Etq('CALMA',540,280,190,cl_,None,'vermelha','carimbo')],'chicote',.3)
# 6. o preço na loja
cm,lj,q40,pg=T('caro'),T('loja'),T('quarenta',1),T('paga')
K.cena(T('ele')-.1,'f_loja' if os.path.exists('recortes/f_loja.webp') else 'f_garagem',[Carro(CE[0],540,1360,900,0,de='fica',anda=False),Etq('mais caro na loja',540,290,92,cm-.1,q40-.2,'branca','cai'),Etq('+ R$ 40 mil',540,700,140,q40,pg-.15,'vermelha','carimbo'),Etq('economia: R$ 33.750',540,330,80,T('economia')-.05,None,'verde','cai'),Etq('não cobre',540,720,140,pg,None,'vermelha','carimbo')],'chicote',y=0 if os.path.exists('recortes/f_loja.webp') else -230)
# 7. tomada
sm,rz,ca=T('tomada'),T('rua'),T('caro',1)
K.cena(T('sem')-.35,'f_garagem',[Carro(CE[0],430,1380,760,0,de='fica',anda=False),Etq('sem tomada?',540,290,110,sm-.1,rz-.2,'branca','cai'),Obj('carregador',900,1380,290,rz-.3,de='dir',ay=1,som='whoosh'),Etq('na rua é mais caro',540,290,92,rz+.1,None,'vermelha','cai')],'chicote',y=-230)
# 8. muda uma coisa
md,c5,nq,ec,cai,t33,o2=T('muda'),T('cinco',1),T('quinze',2),T('economia',1),T('cai'),T('trinta',2),T('onze',1)
K.cena(T('agora')-.1,'f_garagem',[Pers('voce',540,1930,1.0,0,de='fica',olhar=[(0,(0,0)),(c5,(0,-.9))],gestos=[c5,cai]),Etq('e se você roda pouco?',540,230,82,md,ec-.1,'branca','cai'),Num([(c5-.9,15000),(c5,5000)],540,420,150,md+.2,ec-.1,pre='',moedas=False),Etq('km por ano',540,590,76,md+.4,ec-.1,'branca','salta'),Etq('a economia cai',540,230,96,cai-.1,None,'vermelha','cai'),Num([(t33-.3,33750),(o2,11250)],540,440,150,ec,de=33750)],'zoom')
# 9. a pegadinha
vi,pe,nq,mq,qr=T('viu'),T('pegadinha'),T('pergunta'),T('melhor'),T('quanto')
K.cena(vi-.1,'f_escritorio',[Pers('lupa',540,1445,1.0,0,de='fica',fala=(vi-.05,T('roda',2)-.3),gestos=[pe,qr]),Frente('f_escritorio',1196,.45),Etq('qual é melhor?',540,280,104,nq+.2,qr-.15,'branca','cai'),Etq('QUANTO VOCÊ RODA',540,280,100,qr-.05,None,'amarela','carimbo')],'iris',.5)
# 10. guia de escolha
r1,o1,r2,o2_,r3,o3=T('roda',2),T('olha'),T('roda',3),T('olha',1),T('roda',4),T('olha',2)
def linha(i,a,b,car,l1,l2,h):
    y=420+i*330
    return [El(lambda c,t:(c.save(),c.translate(540-(1-volta(pr(t,a-.15,.35)))*1200*(1 if i%2 else -1),y),c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-500,-140,1000,280),30,30),P(PAPEL)),c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-500,-140,1000,280),30,30),P(TINTA,1,11)),texto(c,l1,-460,-24 if l2 else 24,74,TINTA,'e'),l2 and texto(c,l2,-460,66,74,TINTA,'e'),c.restore()) and None if t>a-.15 else None,TELA,[(a-.1,'papel',1)]),Obj(car,820,y+95,340,b-.1,ay=1,cam=TELA)]
def preco(c,t):
    if t>o3-.1: z=max(.01,mola(t-o3+.1,2.6,7));c.save();c.scale(1,1);c.restore();etiqueta(c,t,'preço da loja',810,1080,56,'vermelha',o3-.1,None,'salta',rot=-4)
K.cena(r1-.3,'f_madeira',linha(0,r1,o1,CE[0],'roda muito','tem tomada','')+linha(1,r2,o2_,CH_[0],'roda muito','viaja longe','')+linha(2,r3,o3,'vazio','roda pouco','','')[:1]+[El(preco,TELA,[(o3,'ding',.9)])],'rasga',.45)
# 11. pergunta
qq,gg=T('qual',1),T('garagem',1)
K.cena(qq-.75,'f_estrada',[ES,Carro(CE[0],400,CHAO[0],560,0,de='fica'),Carro(CH_[0],400,CHAO[1],580,0,de='fica'),Carro(CG[0],400,CHAO[2],560,0,de='fica'),Etq('elétrico',860,CHAO[0]-110,58,0,None,'azul','salta',rot=4),Etq('híbrido',860,CHAO[1]-110,58,0,None,'amarela','salta'),Etq('gasolina',860,CHAO[2]-130,58,0,None,'vermelha','salta',rot=4),Etq('QUAL IA PRA SUA?',540,270,104,qq,None,'amarela','carimbo'),Etq('contas de exemplo: o valor muda com a cidade',540,1640,38,qq,None,'branca','salta',rot=0)],'iris',.5)
K.fim(globals())
