from palco import *
e=lambda c,tx,x,y,s,est,r=-3:etiqueta(c,9,tx,x,y,s,est,0,None,'salta',rot=r,mov=False)
def emus(c):
    from ep_emus import trigal
    fundo(c,'f_trigo',folga=1.2);raios(c,1,560,820,.25,40,360,1700,AMBAR,7,60);trigal(c,2,1230);boneco(c,'major_derrota',2,290,1560,.90,{'cabeca':-4},piscar=False);boneco(c,'emu',2,760,1600,1.10,{'cabeca':4},olhar=(-.8,.15),piscar=False,palpebra=.3);trigal(c,3,1800,1700)
    e(c,'GUERRA DOS EMUS',540,225,92,'vermelha');e(c,'o exército perdeu',540,352,72,'amarela',2);acabamento(c,0)
def vasa(c):
    import ep_vasa as E
    fundo(c,'f_porto',folga=1.2);raios(c,1,540,800,.22,40,420,1700,AMBAR,7,60);figura(c,'vasa',560,1230,1080,17,ay=.86);agua(c,2,1160,'#2f4a63',.95,am=26);boneco(c,'alm_choque',2,300,1780,.92,{'cabeca':-4},piscar=False);agua(c,3,1610,'#243a50',.97,am=24);e(c,'2 ANOS DE OBRA',540,225,96,'amarela');e(c,'20 minutos no mar',540,352,76,'vermelha',2);acabamento(c,0)
def pengo(c):
    fundo(c,'f_mercado',folga=1.14);raios(c,1,540,800,.22,40,420,1700,AMBAR,7,60);boneco(c,'ilona_choque',2,540,1480,1.12,{},piscar=False);fundo(c,'f_mercado',abaixo=1250);tecido(c,cedula('100 QUINTILHÕES','100.000.000.000.000.000.000',1000),540,1330,900,-4,2.2,.035);e(c,'100 QUINTILHÕES',540,225,92,'amarela');e(c,'= 20 centavos',540,355,84,'vermelha',2);acabamento(c,0)
def espeto(c):
    from ep_espeto import churras
    fundo(c,'f_rua_n',folga=1.2);raios(c,1,540,800,.25,40,420,1700,AMBAR,7,60);boneco(c,'beto',2,540,1290,1.0,{'cabeca':-4,'bracos':((14,0),(-14,0))},piscar=False);churras(5,-9).f(c,2);e(c,'E SE VOCÊ VENDESSE',540,170,76,'branca');e(c,'ESPETINHO?',540,315,118,'amarela',2);e(c,'R$ 2.400 por mês?',540,1395,84,'verde',-3);acabamento(c,0)

def apagao(c):
    fundo(c,'f_padaria',folga=1.2);raios(c,1,540,800,.25,40,420,1700,AMBAR,7,60);import kit;boneco(c,'voce_choque',2,540,1930,1.15,{'cabeca':-3,'bracos':((10,0),(-10,0))});e(c,'E SE A INTERNET',540,160,84,'branca');e(c,'ACABASSE?',540,360,150,'vermelha',2);e(c,'24 horas sem Pix',540,1500,92,'amarela',-3);acabamento(c,0)
def carros(c):
    fundo(c,'f_estrada',folga=1.2);c.drawRect(skia.Rect.MakeLTRB(0,560,1080,1920),P('#3a3344'))
    for i,n in enumerate(('carro_e','carro_h','carro_g')): figura(c,n,540,900+i*330,820,-3,ay=1)
    e(c,'QUAL VOCÊ',540,150,120,'branca');e(c,'COMPRAVA?',540,365,150,'amarela',2);e(c,'R$ 33 mil de diferença',540,1700,74,'vermelha',-3);acabamento(c,0)
def milhao(c):
    fundo(c,'f_rua_n',folga=1.2);raios(c,1,540,800,.3,40,420,1700,AMBAR,7,60);chuva_notas(c,6,0,26);boneco(c,'voce_choque',2,540,1930,1.15,{'cabeca':4,'bracos':((12,0),(-12,0))});e(c,'E SE TODO MUNDO',540,140,86,'branca');e(c,'GANHASSE',540,285,120,'branca',2);e(c,'1 MILHÃO?',540,500,160,'verde',-3);acabamento(c,0)
