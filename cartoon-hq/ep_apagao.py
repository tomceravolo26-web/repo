"""Cartoon 6: E se a internet do Brasil caísse por 24 horas?"""
from kit import *
K=Kit('apagao','golpe',amar='pix metade trezentos trinta um milhoes vinte mil papel nota dinheiro carteira',verms='caisse falha problema sumiu estranho rede');T,E=K.T,K.E
VG,VP=1930,1680                                         # chão do personagem grande (sai da tela) e atrás do balcão
BAL=1362                                                # topo do balcão da padaria / mesa da sala
def alvo(x,y,w,t0): return El(lambda c,t:holofote(c,x,y,w*pr(t,t0,.3)+900*(1-pr(t,t0,.3)),.72*pr(t,t0,.3)) if t>=t0 else None,TELA,[(t0,'baque',.6)])
# 1. gancho
ca,vo=T('caísse'),T('voltasse')
K.cena(0,'f_rua_n',[Pers('voce',540,VG,1.05,-.5,de='fica',olhar=[(0,(0,-.9)),(ca+.3,(0,0)),(vo,(0,-.9))],gestos=[ca]),Celular(540,520,400,[(-1,'E SE...','a internet\ncaísse?','branca'),(ca,'SEM SINAL','fora do ar','vermelha')],-.5,vo-.15,'fica'),Relogio(540,500,250,vo-.05,vo+1.2,10,34),Etq('24 HORAS',540,800,130,vo+.05,None,'vermelha','carimbo')],None,zoom=[(0,1.12),(ca,1.0),(ca+.12,1.14),(vo+.2,1.03),(vo+1.5,1.1)])
# 2. a padaria
pa,pm,ce,px,va=T('padaria'),T('pão'),T('celular'),T('pix'),T('vai')
K.cena(T('você')-.1,'f_padaria',[Pers('padeiro',430,VP,1.0,0,de='fica',olhar=[(0,(0,0)),(ce,(.6,.3)),(va,(0,0))],gestos=[pa,va+.1],humor='feliz'),Frente('f_padaria',BAL,.45),Obj('pao',200,1430,290,pm-.1,ay=1),Celular(850,720,330,[(ce-.1,'PIX','pagando...','gira'),(va-.05,'PIX','não foi','vermelha')],ce-.15,None,'dir',rot=6),Etq('o Pix não vai',540,260,110,va,None,'vermelha','carimbo')],'chicote')
# 3. a maquininha
cr,fa,mq=T('cartão'),T('falha'),T('maquininha')
def maq(c,t):
    if t<cr-.1: return
    z=max(.01,mola(t-cr+.1,2.5,7));c.save();c.translate(540+math.sin(t*46)*(4 if t>fa else 0),760);c.rotate(-5+math.sin(t*2)*2);c.scale(z*1.15,z*1.15);r=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-190,-330,380,660),46,46);c.save();c.translate(14,18);c.drawRRect(r,P('#120818',.5));c.restore();c.drawRRect(r,P('#3a4a63'));c.drawRRect(r,P(TINTA,1,12));q=skia.Rect.MakeXYWH(-145,-285,290,190);c.drawRect(q,P('#bfe0c8' if t<fa else '#e9a3a3'));c.drawRect(q,P(TINTA,1,9));texto(c,'SEM' if t>=fa else 'PASSE O',0,-200,52,TINTA);texto(c,'SINAL' if t>=fa else 'CARTÃO',0,-135,52,TINTA)
    for i in range(12): a=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-140+(i%3)*100,-60+(i//3)*84,80,62),12,12);c.drawRRect(a,P({9:VERM,11:'#2f8f63'}.get(i,PAPEL)));c.drawRRect(a,P(TINTA,1,6))
    u=pr(t,cr+.15,.35)-.35*pr(t,fa,.15);c.save();c.translate(0,-330-170*(1-u));k=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-120,-150,240,150),14,14);c.drawRRect(k,P('#d6a84b'));c.drawRRect(k,P(TINTA,1,9));c.drawRect(skia.Rect.MakeXYWH(-120,-120,240,30),P(TINTA));c.restore();c.restore()
K.cena(cr-.15,'f_madeira',[El(maq,1.,[(cr,'pop',.8),(fa,'baque',1)],[(fa,1.2)]),Etq('precisa de internet',540,1210,84,mq,None,'branca','salta',rot=3),Etq('CARTÃO TAMBÉM',540,210,92,fa,None,'vermelha','cai')],'chicoteV')
# 4. o tamanho
ol,me,di,tr,mi=T('olha'),T('metade'),T('dia'),T('trezentos'),T('milhões')
def rosca(c,t):
    u=suave(pr(t,me-.25,.7));R=skia.Rect.MakeXYWH(540-270,720-270,540,540);c.drawCircle(550,736,300,P('#120818',.45))
    for a0,a1,h in((0,360,'#8c7f93'),(-90,360*.552*u,'#2f8f63')): q=skia.Path();q.moveTo(540,720);q.arcTo(R,a0 if a1<360 else -90,min(a1,359.9),False);q.close();c.drawPath(q,P(h));c.drawPath(q,P(TINTA,1,10))
    c.drawCircle(540,720,135,P(PAPEL));c.drawCircle(540,720,135,P(TINTA,1,10));texto(c,f'{int(55*u)}%',540,752,96,TINTA)
K.cena(ol-.12,'f_madeira',[El(rosca,1.,[(me-.2+i*.08,'tique',.8) for i in range(8)]),Etq('dos pagamentos é PIX',540,300,86,me-.1,None,'verde','cai'),Etq('1º semestre de 2026',540,1085,54,me+.3,None,'branca','salta',rot=2)],'estouro',.4)
K.cena(di-.55,'f_rua_n',[Raios(.35),Num([(tr,331300000)],540,560,104,tr-.15,pre='',casas=9),Etq('num dia só',540,330,100,di-.3,None,'amarela','cai'),Etq('transações de Pix',540,760,78,mi,None,'branca','salta'),Som((tr+.7,'torcida',.6))],'zoom')
# 5. dona Cida
fi,ci,ab,nt,vi,si=T('fila'),T('cida'),T('abre'),T('nota'),T('vinte'),T('silêncio')
K.cena(fi-.6,'f_padaria',[Pers('padeiro',250,VP,.88,0,de='fica',olhar=[(0,(.8,0)),(vi,(.8,-.5))],gestos=[vi],humor='normal'),Frente('f_padaria',BAL,.45),Obj('cli_c',740,1960,960,ci-.15,de='dir',ay=1,som='whoosh'),Etq('dona Cida',740,270,84,ci,vi-.1,'branca','salta',rot=4),alvo(560,1000,560,vi-.05),Cedula(20,470,1180,520,vi-.08,None,'mola'),Etq('silêncio...',540,300,96,si,None,'branca','salta')],'chicote')
# 6. vale mais
v2,vm,ml,ap=T('vinte',1),T('valem'),T('mil'),T('aplicativo')
K.cena(T('naquele')-.1,'f_madeira',[Cedula(20,290,720,440,v2-.1),Etq('na mão',290,930,72,v2+.1,None,'verde','salta'),Celular(800,700,330,[(ml-.2,'SALDO','R$ 1.000','branca'),(ap+.25,'SALDO','travado','vermelha')],vm-.5,None,'dir',rot=6),Etq('vale mais!',290,470,88,vm,None,'amarela','carimbo')],'papeis',.45)
# 7. caixa eletrônico
co,cx,rd=T('corre'),T('caixa'),T('rede')
K.cena(T('todo')-.1,'f_rua_n',[Fila(['cli_b','cli_a','voce','cli_c','cli_b'],640,40,1960,.80,co-.3,.1,1.),Obj('caixa24',860,1900,520,0,de='fica',ay=1,balanca=0),Etq('FORA DO AR',740,470,84,rd-.05,None,'vermelha','carimbo',rot=-7),Etq('todo mundo teve a mesma ideia',540,250,62,cx,rd-.1,'branca','cai')],'chicote')
# 8. sem nada
a1,a2,a3,pg,ps,vd=T('corrida'),T('entrega'),T('mapa'),T('pergunta'),T('pessoa'),T('verdade')
def some(tx,y,a): return [Etq(tx,540,y,130,a-.15,None,'branca','salta',rot=-2),El(lambda c,t,a=a,y=y:riscado(c,t,a+.12,230,y+30,850,y-30,30) if t>a+.1 else None,TELA,[(a+.12,'whoosh',.8)])]
K.cena(T('sem')-.1,'f_rua_n',some('corrida',420,a1)+some('entrega',680,a2)+some('mapa',940,a3),'rasga',.4)
K.cena(pg-.45,'f_rua_n',[Pers('voce',290,1950,.98,0,de='esq',olhar=(.9,0),gestos=[pg]),Obj('cli_b',810,1960,800,pg-.3,de='dir',ay=1),Balao([[(pg,'Onde'),(pg+.15,'fica'),(pg+.3,'a')],[(pg+.45,'rua'),(pg+.6,'do'),(pg+.75,'lado?')]],420,540,640,270,(330,900),pg-.05,vd-.15),Etq('uma pessoa DE VERDADE',540,400,80,vd-.1,None,'amarela','carimbo')],'chicote')
# 9. jantar
no,fm,es=T('noite'),T('família'),T('estranho')
K.cena(no-.12,'f_sala',[Obj('cli_c',210,1400,560,0,de='fica',ay=1),Obj('cli_b',870,1400,600,0,de='fica',ay=1),Pers('voce',540,1420,.72,0,de='fica',olhar=[(0,(0,0)),(fm,(-.9,0)),(fm+.7,(.9,0)),(es,(0,0))]),El(lambda c,t:parapeito(c,1190),1.),Etq('sem série e sem vídeo',540,260,76,T('vídeo')-.1,es-.1,'branca','cai'),Etq('ESTRANHO, NÉ?',540,260,112,es,None,'amarela','carimbo')],'iris',.5)
# 10. volta tudo
vt,gr,qt=T('volta'),T('grupo'),T('quatrocentas')
def zap(c,t):
    for i in range(16):
        u=t-qt-i*.05
        if u>0: r=sorte(i,4);x=540+(r.random()-.5)*900;y=1320-i*66+r.random()*30;z=max(.01,mola(u,2.8,9));c.save();c.translate(x,y);c.rotate((r.random()-.5)*16);c.scale(z,z);b=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-130,-42,260,84),36,36);c.drawRRect(b,P(['#b9d69a',PAPEL][i%2]));c.drawRRect(b,P(TINTA,1,8));texto(c,['bom dia!','kkkkk','oi?','voltou!','alguém aí?'][i%5],0,15,44,TINTA);c.restore()
K.cena(T('no',1)-.1 if 0 else vt-.75,'f_rua_n',[Celular(540,640,440,[(vt-.7,'REDE','procurando','gira'),(vt,'REDE','voltou!','verde')],vt-.8,gr+.1,'fica'),Pers('voce_choque',540,VG,1.05,gr+.1),El(zap,TELA,[(qt+i*.1,'pop',.7) for i in range(8)]),Num([(qt,400)],540,260,150,gr+.2,pre='',moedas=False),Etq('mensagens no grupo',540,440,70,qt+.3,None,'verde','salta')],'zoom')
# 11. a lição
sm,pt,nt2,rs=T('sumiu'),T('porta'),T('nota',1),T('resolve')
K.cena(T('seu')-.25,'f_madeira',[El(lambda c,t:cofre(c,t,540,1130,620,0),1.),Etq('o dinheiro está aqui',540,330,84,sm-.3,pt-.1,'verde','cai'),Etq('a porta é que travou',540,330,84,pt-.05,None,'vermelha','cai')],'grade',.5)
K.cena(nt2-.35,'f_padaria',[Pers('padeiro',540,VP,1.0,0,de='fica',humor='feliz',gestos=[rs]),Frente('f_padaria',BAL,.45),Cedula(20,260,1180,420,nt2-.1),Obj('pao',780,1440,330,rs-.1,ay=1),Etq('o pão tá garantido',540,280,90,rs-.1,None,'verde','carimbo')],'chicote')
# 12. pergunta
qa,pp,ct=T('quanto'),T('papel'),T('carteira')
K.cena(T('agora',1)-.1,'f_rua_n',[Pers('voce',540,VG,1.05,0,de='fica',gestos=[qa,ct]),Cedula('?',540,560,560,pp-.3),Etq('QUANTO VOCÊ TEM?',540,270,104,ct-.1,None,'amarela','carimbo'),Etq('comenta aqui',540,800,60,ct+.5,None,'branca','salta',rot=3)],'iris',.5)
K.fim(globals())
