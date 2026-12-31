from kit import *
import importlib
O='/mnt/user-data/outputs/6 videos teste/capas'; os.makedirs(O,exist_ok=True)
def salva(nome,base,over):
    a=np.ascontiguousarray(base(0,1) if callable(base) else base.copy())
    with tela(a) as c: over(c)
    a=acaba(a,0); cv2.imwrite(f'{O}/{nome}.jpg',cv2.cvtColor(a[...,:3],cv2.COLOR_RGB2BGR),[1,93])
S=lambda c,t,y,s,col=BRANCO,placa=None: slam(c,t,W/2,y,9,s,col,placa=placa)
AZ=((6,18,54),(120,176,255)); VM=((58,4,8),(255,120,104)); pass
def meio(t,d):
    a=Foto(2500846217,(.45,.55,1.25),par=0)(0,1); b=Foto(2500846217,(.45,.55,1.25),par=0,pre=azul_vermelho)(0,1); a[:,W//2:]=b[:,W//2:]; a[:,W//2-5:W//2+5]=255; return a
salva('1A - Ele mudou a cor do time',meio,lambda c:(veu(c,.6,.5),S(c,'ELE MUDOU',330,200),S(c,'A COR DO TIME',540,160,PRETO,OURO)))
salva('1B - Quem manda no seu time',Foto(8942404544,(.62,.55,1.1),par=0),lambda c:(veu(c,.75,.5),S(c,'QUEM MANDA',420,200),S(c,'NO SEU TIME?',630,180,PRETO,OURO)))
salva('1C - Era azul',Foto(2500846217,(.45,.5,1.1),par=0,pre=azul_vermelho),lambda c:(veu(c,.75,.5),S(c,'ERA AZUL',440,270,BRANCO,(38,92,220)),S(c,'O DONO TROCOU',680,120,PRETO,OURO)))
fo=Corte(6018203107,560,crop=(.168,0,1,1),modo='arquivo',contorno=8)
salva('2 - Fordlandia',Foto('Fordlandia_JPG',(.0,.5,1.0),par=0),lambda c:(veu(c,.6,.5),S(c,'A CIDADE',320,190),S(c,'QUE FORD NUNCA VIU',500,130,PRETO,OURO),fo.des(c,W/2,1800)))
salva('3 - Cafe como lenha',Foto(6118321010,(.42,.5,1.1),par=0,esc=-.55),lambda c:(veu(c,.65,.4),S(c,'CAFÉ',470,400,OURO),S(c,'VIROU LENHA',650,170)))
salva('4 - Torre Eiffel vendida',Foto(12518961944,(.68,.48,1.05),par=0,modo='arquivo'),lambda c:(veu(c,.6,.5),S(c,'A TORRE EIFFEL',360,170),carimbo(c,'VENDIDA',W/2,800,9,-11,tam=230)))
salva('5 - Patinhos no mar',Foto(505707989,(.72,.5,1.0),par=0,esc=-.2),lambda c:(veu(c,.65,.4),S(c,'28.800',400,300,PRETO,(255,206,56)),S(c,'PERDIDOS NO MAR',580,140)))
av=Corte(4766782224,345)
salva('6 - Aviao sem combustivel',Foto(8116757828,(.45,.44,1.05),par=0),lambda c:(veu(c,.5,.5),S(c,'SEM',360,260),S(c,'COMBUSTÍVEL',600,190,BRANCO,(210,40,34)),av.des(c,W/2,960,rot=6,base=False,sombra=.4)))
