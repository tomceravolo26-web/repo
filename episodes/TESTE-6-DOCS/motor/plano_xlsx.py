import json
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment,Border,Side
P=json.load(open('plano.json')); from fecha_nomes import N
AB={'saf':'SAF','ford':'Ford','cafe':'Café','torre':'Torre','patos':'Patinhos','aviao':'Avião'}
B={'Foto':'Foto real com movimento de câmera 2.5D','ndarray':'Fundo desfocado com ficha, papel ou placa por cima','function':'Cena composta: mapa, gráfico ou montagem animada'}
TR={'corte':'Corte seco','flash':'Flash','chicote':'Movimento rápido de câmera','zoom':'Zoom de passagem','chicoteV':'Movimento rápido na vertical','cortina':'Cortina','fusao':'Fusão','fade':'Fusão'}
wb=Workbook(); wb.remove(wb.active); L=Side(style='thin',color='D9D9D9')
for e,r in P.items():
    w=wb.create_sheet(AB[e]); w['A1']=N[e][4:]; w['A1'].font=Font(name='Arial',size=14,bold=True)
    for j,(h,k) in enumerate([('Cena',7),('Início (s)',10),('Fim (s)',10),('Narração',48),('Imagem e crédito',52),('Animação',38),('Entrada',24)],1):
        c=w.cell(3,j,h); c.font=Font(name='Arial',bold=True,color='FFFFFF'); c.fill=PatternFill('solid',fgColor='123F35'); c.alignment=Alignment(vertical='center'); w.column_dimensions['ABCDEFG'[j-1]].width=k
    for i,(a,b,base,tr,tx,cr) in enumerate(r,1):
        for j,v in enumerate([i,a,b,tx,cr or 'Arte própria do canal',B.get(base,base),TR.get(tr,tr) if i>1 else 'Abre o vídeo'],1):
            c=w.cell(3+i,j,v); c.font=Font(name='Arial',size=10); c.alignment=Alignment(wrap_text=True,vertical='top'); c.border=Border(bottom=L)
            if j in(2,3): c.number_format='0.0'
    w.freeze_panes='A4'; w.page_setup.orientation='landscape'; w.page_setup.fitToWidth=1; w.page_setup.fitToHeight=0; w.sheet_properties.pageSetUpPr.fitToPage=True
wb.save('/mnt/user-data/outputs/6 videos teste/Plano de cenas dos 6 videos.xlsx')
print({(x[2],x[3]) for r in P.values() for x in r}, sum(map(len,P.values())))
