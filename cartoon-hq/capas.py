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
