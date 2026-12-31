import json,urllib.parse as u,re
M=json.load(open('img/meta.json')); W=json.load(open('wit/lic.json')); S=json.load(open('sfx/usados.json')); P=json.load(open('plano.json'))
O='/mnt/user-data/outputs/6 videos teste/'
from fecha_nomes import N
I={
'saf':(['Ele trocou a cor do time. E a torcida se revoltou','O dono pode mudar a cor do seu time?','O que nem o dono do seu time pode mudar'],
 'O Cardiff jogava de azul havia mais de cem anos, até o dono trocar pra vermelho. No Brasil, a Lei da SAF deixa isso nas mãos do clube.',
 ['Lei 14.193/2021 atualizada, art. 2º: https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2021/lei/l14193.htm','Cardiff: https://www.sbs.com.au/news/article/cardiff-return-to-traditional-blue/f86co8q6s','Salzburg: https://www.wsc.co.uk/the-archive/a-load-of-old-bull/'],'#futebol #SAF #historia'),
'ford':(['Ford construiu uma cidade na Amazônia. E nunca pisou nela','A cidade americana que Ford perdeu na Amazônia','Um fungo derrubou Henry Ford na Amazônia'],
 'Em 1928, Henry Ford mandou erguer uma cidade no Pará pra ter a própria borracha. Deu tudo errado.',
 ['https://www.thehenryford.org/collections-and-research/digital-resources/popular-topics/brazilian-rubber-plantations','https://www.damninteresting.com/the-ruins-of-fordlandia/','https://atlasobscura.com/places/fordlandia'],'#historia #amazonia #ford'),
'cafe':(['O Brasil já usou café como lenha de trem','Por que o Brasil queimou 78 milhões de sacas de café','O país que queimava café pra ele valer mais'],
 'Entre 1931 e 1944, o Brasil destruiu 78 milhões de sacas de café pra segurar o preço.',
 ['https://www.congressoemfoco.com.br/noticia/109406/ha-94-anos-governo-incinerava-estoques-de-cafe-diante-da-crise-de-29','https://dailycoffeenews.com/2021/09/22/90-years-ago-seeking-salvation-brazil-burned-billions-of-pounds-of-coffee','Conta das 50 xícaras: do canal (78,2 mi × 60 kg, 8 g por xícara, 8,2 bi de pessoas)'],'#historia #cafe #economia'),
'torre':(['O homem que vendeu a Torre Eiffel','Ele vendeu a Torre Eiffel pra um ferro-velho','O golpe da propina que vendeu a Torre Eiffel'],
 'Paris, 1925: Victor Lustig vendeu a Torre Eiffel como sucata. Ou é isso que contaram.',
 ['https://www.toureiffel.paris/en/news/history-and-culture/who-sold-eiffel-tower','https://www.smithsonianmag.com/history/the-smoothest-con-man-that-ever-lived-29861908/','https://www.mentalfloss.com/article/12809/smooth-operator-how-victor-lustig-sold-eiffel-tower'],'#historia #golpe #paris'),
'patos':(['28.800 patinhos caíram no mar. A ciência agradeceu','O acidente que ajudou a mapear o oceano','O patinho que viajou mais do que você'],
 'Em 1992, um navio perdeu 28.800 brinquedos no Pacífico. Eles viraram um experimento sobre as correntes.',
 ['https://collection.sciencemuseum.org.uk/objects/co8063309/the-first-years-friendly-floatee-plastic-duck-1990-1992-toy','https://en.wikipedia.org/wiki/Friendly_Floatees_spill','https://www.iflscience.com/28000-rubber-ducks-accidentally-embarked-on-an-epic-ocean-current-study-in-1992-58342'],'#ciencia #oceano #historia'),
'aviao':(['Este avião ficou sem combustível no ar','O avião que virou planador com 69 pessoas','A conta errada que parou um Boeing no céu'],
 'Voo 143 da Air Canada, 1983: libras no lugar de quilos, e um Boeing 767 planando por 17 minutos.',
 ['https://www.cbc.ca/archives/when-a-metric-mix-up-led-to-the-gimli-glider-emergency-1.4754039','https://en.wikipedia.org/wiki/Gimli_Glider','https://www.aopa.org/news-and-media/all-news/2000/july/pilot/the-gimli-glider'],'#aviacao #historia #curiosidades')}
def q(s): return u.unquote_plus(s or '').strip()
tot={}
for e,(t,d,f,h) in I.items():
    ids=json.load(open(f'ep/{e}/usadas.json')); L=[]
    for i in ids:
        if i in W: a=W[i]; L.append(f'- "{a[3]}", {a[0]}, {a[1]}, https://commons.wikimedia.org/wiki/File:{u.quote(a[3].replace(" ","_"))}')
        else: m=M[i]; L.append(f'- "{q(m["title"])}", {q(m["unickname"])}, CC BY 2.0, {q(m["pageurl"])}')
    tot[e]=len(ids)
    open(f'{O}{N[e]} - postagem.txt','w').write('TÍTULO ESCOLHIDO\n'+t[0]+'\n\nOUTROS DOIS\n'+t[1]+'\n'+t[2]+'\n\nDESCRIÇÃO (copiar daqui)\n'+d+'\n\nNarração: voz do criador clonada por IA. Imagens marcadas como ilustrativas não são registros do fato.\n\nFontes:\n'+'\n'.join('- '+x for x in f)+'\n\nFotos (cortadas e com cor alterada):\n'+'\n'.join(L)+'\nLicença CC BY 2.0: https://creativecommons.org/licenses/by/2.0/\nMapas: Natural Earth (domínio público). Sons: Freesound, CC0.\n\n'+h+'\n')
json.dump(I,open('titulos.json','w'),ensure_ascii=False); print(tot)
R=lambda e:[(f"{a:.0f}–{b:.0f} s",tx,(c or 'Arte própria').split(' · CC')[0].split(' · cor')[0]) for a,b,_,_,tx,c in P[e]]
for e in P: print('\n@@',e); [print('|',' | '.join(r),'|') for r in R(e)]
