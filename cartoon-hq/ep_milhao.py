"""Cartoon 8: E se todo brasileiro recebesse 1 milhão?"""
from kit import *
K=Kit('milhao','cigana',amar='milhao milionarias dinheiro dez cem trezentos mil duzentos quatorze trilhoes dezessete quem',verms='sobe inflacao perde nao');T,E=K.T,K.E
VG=1930
# 1. gancho
ml,rc=T('milhão'),T('conta')
K.cena(0,'f_rua_n',[El(lambda c,t:chuva_notas(c,t,-3,20),TELA),Pers('voce',540,VG,1.05,-.5,de='fica',humor='feliz',olhar=[(0,(0,-.8)),(rc,(0,0))],gestos=[.1,ml]),Etq('E SE...',540,230,170,-.15,ml-.3,'amarela','carimbo'),Etq('todo mundo ganhasse',540,420,80,T('todo'),ml-.3,'branca','salta',rot=2),Num([(ml,1000000)],540,330,130,ml-.2),Etq('pra cada brasileiro',540,510,74,rc-.2,None,'verde','salta')],None)
# 2. a festa
ol,m2,gr,ab,pd=T('olha'),T('milhão',1),T('grita'),T('abraça'),T('demissão')
K.cena(ol-.35,'f_quarto',[Pers('voce',430,VG,1.0,0,de='fica',olhar=[(0,(.7,.2)),(m2,(0,0))],gestos=[m2],humor='normal'),Celular(840,760,310,[(0,'SALDO','abrindo','gira'),(m2-.1,'SALDO','1 milhão!','verde')],ol-.3,None,'dir',rot=7)],'chicote')
K.cena(gr-.1,'f_rua_n',[Raios(.4),Pers('voce_choque',540,VG,1.1,0,de='fica',gestos=[gr,ab,pd]),Festa(gr),Etq('TCHAU, CHEFE!',540,300,120,pd-.1,None,'vermelha','carimbo')],'estouro',.35)
# 3. todo mundo teve a mesma ideia
pa,mo,en=T('padeiro'),T('motorista'),T('entregador')
K.cena(T('só')-.1,'f_rua_n',[Obj('entregador',860,1940,720,en-.2,de='dir',ay=1),Obj('motorista',230,1940,720,mo-.2,de='esq',ay=1),Pers('padeiro',540,1960,1.12,pa-.3,gestos=[pa]),Etq('eu também!',540,420,92,T('também')-.1,None,'amarela','salta'),Etq('eu também!',270,620,62,T('também',1)-.1,None,'branca','salta',rot=-7),Etq('eu também!',800,640,62,en+.15,None,'branca','salta',rot=6)],'chicote')
# 4. a loja
dz,cr,dd,ps,tm=T('dez'),T('carros'),T('duzentas'),T('pessoas'),T('milionárias')
CS=['carro_g','carro_h','carro_e']
def patio(c,t):
    for i in range(10):
        a=T('comprar')-.1+i*.09
        if t>a: l,q=divmod(i,3) if i<9 else(3,1);z=max(.01,mola(t-a,2.7,8));figura(c,CS[i%3],210+q*330,560+l*200,300*z,0,ay=1)
K.cena(T('corre')-.35,'f_madeira',[El(patio,1.,[(T('comprar')-.1+i*.18,'pop',.7) for i in range(5)]),Etq('10 carros',540,250,120,dz,None,'amarela','carimbo')],'chicote')
def povo(c,t):
    N=['cli_a','cli_b','cli_c','motorista','entregador','voce','padeiro','beto'];z=0
    for l in range(7):
        for q in range(6):
            i=l*6+q;a=dd-.25+((i*7)%42)*.018
            if t>a: figura(c,N[(i*5+l)%8],90+q*180+(l%2)*50,770+l*205+(1-volta(pr(t,a,.3)))*900-abs(math.sin(t*5+i*1.9))*14,300+l*16,math.sin(t*2+i)*2,ay=1,esp=i%2==0)
K.cena(dd-.3,'f_rua_n',[El(povo,1.,[(dd-.2+i*.07,'pop',.6) for i in range(8)]+[(dd+.5,'torcida',.9)]),Etq('200 pessoas',540,250,120,dd,tm-.1,'branca','carimbo'),Etq('todas MILIONÁRIAS',540,250,104,tm-.05,None,'verde','carimbo')],'zoom')
# 5. o preço sobe
sb,c1,t3,u1=T('sobe'),T('cem'),T('trezentos'),T('milhão',2)
K.cena(T('o',2) if 0 else sb-1.25,'f_loja',[Pers('lojista',540,VG,1.05,0,de='fica',gestos=[sb,c1,t3,u1],humor='feliz'),Etq('o dono sobe o preço',540,250,84,sb,None,'branca','cai'),Etq('R$ 100 mil',540,520,110,c1,t3-.12,'amarela','carimbo'),Etq('R$ 300 mil',540,520,130,t3,u1-.12,'amarela','carimbo',rot=3),Etq('R$ 1 MILHÃO',540,520,140,u1,None,'vermelha','carimbo'),Obj('carro_g',540,1870,620,0,de='fica',ay=1)],'chicote')
# 6. a conta
fz,dq,d2,tl,dz7,an=T('faz',1),T('duzentos'),T('duzentos',1),T('trilhões'),T('dezessete'),T('ano')
K.cena(fz-.25,'f_madeira',[Num([(dq,214)],540,420,210,dq-.2,d2-.2,pre='',moedas=False),Etq('milhões de pessoas',540,640,88,T('milhões')-.1,d2-.2,'branca','salta'),Etq('× R$ 1 milhão',540,850,100,T('pessoas',1)+.1,d2-.2,'amarela','carimbo'),Etq('R$ 214 TRILHÕES',540,560,112,tl-.25,None,'vermelha','carimbo'),El(lambda c,t:chuva_notas(c,t,tl-.2,30) if t>tl-.2 else None,TELA)],'papeis',.45)
K.cena(T('quase')-.15,'f_madeira',[Pilhas([(T('quase'),'produção de 1 ano',12.7,'R$ 12,7 tri','branca'),(dz7-.2,'o presente',214.2,'R$ 214 tri','vermelha')],base=1230,alt=800,w=270,gap=180,s=64),Etq('17 VEZES',340,470,86,dz7+.3,None,'amarela','carimbo')],'chicoteV')
# 7. o pão não
dn,mt,po,na=T('dinheiro'),T('multiplicou'),T('pão'),T('não')
K.cena(dn-.3,'f_padaria',[Pers('padeiro',540,1680,1.0,0,de='fica',gestos=[mt,po],olhar=[(0,(0,-.8)),(po,(0,.8))]),Frente('f_padaria',1362,.45),El(lambda c,t:chuva_notas(c,t,mt-.3,22,po+.2),TELA,[(mt,'papel',1),(mt+.4,'papel',1)]),Obj('pao',540,1440,320,po-.1,ay=1),Etq('muito dinheiro',540,250,96,mt-.1,po-.1,'verde','cai'),Etq('o mesmo pão',540,250,120,po,None,'vermelha','carimbo')],'chicote')
# 8. quem perde e quem ganha
pr2,gd,gh,dv,tr=T('perde'),T('guardou'),T('ganha'),T('devia'),T('troco')
K.cena(T('sabe')-.3,'f_madeira',[Obj('porquinho',540,800,620,pr2-.2,treme=3),Etq('QUEM PERDE',540,250,120,pr2-.1,None,'vermelha','carimbo'),Etq('guardou R$ 10 mil',540,1150,84,T('dez',1)-.3,None,'branca','salta',rot=3)],'rasga',.4)
def divida(c,t):
    z=mix(1,.16,suave(pr(t,tr-.5,.5)))
    def g(c): texto(c,'DÍVIDA',310,130,100,VERM);c.drawLine(40,170,580,170,P(TINTA,1,7));texto(c,'R$ 50 mil',310,330,104,TINTA);rb=[c.drawLine(70,430+k*60,560-k*70,430+k*60,P('#6d6570',.4,9)) for k in range(4)]
    folha(c,540,760,620*z,760*z,-3+20*(1-z),1,f=None if z<.9 else g)
    if z<.9: texto(c,'dívida',540,770,24,VERM)
K.cena(T('e',0) if 0 else gh-.5,'f_madeira',[El(divida,1.,[(gh,'papel',1),(tr-.4,'whoosh',1)]),Etq('QUEM GANHA',540,250,120,gh-.1,None,'verde','carimbo'),Etq('virou troco',540,1080,110,tr-.05,None,'amarela','carimbo')],'chicote')
# 9. o nome disso
iss,inf,rq,cp=T('isso'),T('inflação'),T('riqueza'),T('comprar',1)
K.cena(iss-.15,'f_escritorio',[Pers('lupa',540,1445,1.0,0,de='fica',fala=(iss-.1,T('agora',1)-.25),gestos=[inf,rq,cp]),Frente('f_escritorio',1196,.45),Etq('INFLAÇÃO',540,280,170,inf-.02,rq-.15,'vermelha','carimbo'),Etq('não é ter dinheiro',540,250,84,T('ter')-.05,None,'branca','cai'),Etq('é o que ele compra',540,400,88,cp-.1,None,'verde','carimbo',rot=3)],'iris',.5)
# 10. só você
so,cn,pm,fa=T('só',1),T('conta',2),T('primeira'),T('fazia')
K.cena(T('agora',1)-.1,'f_rua_n',[Pers('voce',540,VG,1.05,0,de='fica',humor='feliz',gestos=[so,pm]),Num([(so-.2,1000000)],540,290,130,so-.4),Etq('SÓ VOCÊ',540,490,120,so+.1,pm-.1,'verde','carimbo'),Etq('O QUE VOCÊ FAZIA?',540,490,98,pm,None,'amarela','carimbo')],'iris',.5)
K.fim(globals())
