"""Gera metadados, capítulos e pacote de postagem do EP03 em 08_FINAL."""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); T = json.load(open(H + "/filme/longo/audio/timing.json"))["sentences"]
at = lambda f: next(q["start"] for q in T if f in q["text"])
CAP = [("A cidade que cheirava a café queimado", None), ("1906: comprar a sobra", "Para entender"), ("O plano que piorou tudo", "Funcionou."), ("1929: o preço despenca", "Até que chega"), ("As duas saídas ruins", "O governo tinha"), ("Mar, trem e plástico de café", "Só que queimar"), ("E deu certo?", "E deu certo"), ("As pirâmides de Celso Furtado", "Mas tem um outro"), ("O café solúvel e a última fogueira", "E sabe quem")]
f = lambda t: "%02d:%02d" % (t // 60, t % 60); caps = "\n".join(f"{f(at(q) if q else 0)} {n}" for n, q in CAP)
IA = "Desenho animado feito em código, com narração por IA."
TIT = "Por que o Brasil queimou 78 milhões de sacas de café"
LON = f"""Entre 1931 e 1944, o Brasil queimou, jogou no mar e até botou em fornalha de trem 78 milhões de sacas de café. Quem mandou foi o próprio governo. Esta é a história real de como um país tentou salvar o preço destruindo o próprio produto, e do que os economistas discutem até hoje.

⏱️ Capítulos
{caps}

📚 Fontes
- Memória Santista e Novo Milênio (a queima em Santos; o trem de 1932, pela Folha da Manhã)
- Congresso em Foco; Daily Coffee News (os 78 milhões de sacas)
- Decreto 22.121, de 1932 (proibição de plantar)
- Revista Brasileira de Economia, FGV (o debate sobre Celso Furtado)
- Museu Nacional Suíço (a origem do café solúvel)

Alguns totais variam entre as fontes: há quem fale em 70 ou 71 milhões de sacas. Os personagens são desenhos genéricos, não retratos.
{IA}

#história #brasil #economia #café #juroqueaconteceu"""
TAGS = ["queima do café", "café", "crise de 1929", "Santos", "história do Brasil", "economia", "Celso Furtado", "Convênio de Taubaté", "curiosidades", "oferta e demanda", "animação", "desenho animado"]
SH = [
    ("2027-01-13T19", "O Brasil queimou 78 milhões de sacas de café", "Sobrou café, faltou comprador, e o governo acendeu o fósforo. Foram treze anos de fogueira.", ["queima do café", "crise de 1929", "Santos"]),
    ("2027-01-14T10", "Esse trem era movido a café", "Janeiro de 1932: com tanto café sobrando, alguém teve a ideia de botar o grão na fornalha da locomotiva.", ["trem", "locomotiva", "café"]),
    ("2027-01-15T19", "O Brasil foi para a Olimpíada vendendo café", "Los Angeles, 1932: sem dinheiro para a viagem, a equipe embarcou num navio cheio de café.", ["Olimpíada de 1932", "Maria Lenk", "café"]),
    ("2027-01-16T10", "Ele foi de carona para correr na Olimpíada", "Adalberto Cardoso ficou a bordo do navio, pegou carona até a pista e chegou minutos antes da prova.", ["Adalberto Cardoso", "Olimpíada de 1932", "atletismo"]),
    ("2027-01-17T19", "O chefe mandou parar. Ele inventou o café solúvel", "A empresa desistiu em 1935. O químico continuou na cozinha de casa, com café do próprio bolso.", ["café solúvel", "invenções", "química"]),
    ("2027-01-18T10", "O Brasil já pagou o pão com café", "Agosto de 1931: um milhão de sacas de café para lá, umas setecentas mil toneladas de trigo para cá.", ["trigo", "Estados Unidos", "comércio"]),
    ("2027-01-19T19", "Por que queimar o café em vez de dar de graça?", "A resposta cabe numa figurinha rara. Oferta e preço, explicados com fogo.", ["economia", "oferta e demanda", "crise de 1929"])]
P = [dict(id="longo", publishAt="2027-01-13T18:00:00-03:00", title=TIT, text=LON, tags=TAGS, categoryId=27, privacyStatus="public")]
P += [dict(id=f"short{k:02d}", publishAt=d + ":00:00-03:00", title=t + " #shorts", text=f"{x}\n\nA história completa está no canal, no vídeo \"{TIT}\".\n{IA}\n\n#shorts #história #curiosidades #juroqueaconteceu", tags=g + ["curiosidades", "desenho animado"], categoryId=27, privacyStatus="public") for k, (d, t, x, g) in enumerate(SH, 1)]
json.dump(P, open(H + "/08_FINAL/pacote-vidiq.json", "w"), ensure_ascii=False, indent=1)
open(H + "/08_FINAL/metadados-youtube.md", "w").write(f"# EP03: metadados para o YouTube\n\n## Título\n**{TIT}**\n\n## Thumbnail\ncapa-longo.jpg: \"DE PROPÓSITO\"\n\n## Descrição\n{LON}\n\n## Tags\n{', '.join(TAGS)}\n\n## Configurações de envio\n- Idioma: português (Brasil). Categoria: Educação (27). Não é conteúdo para crianças.\n- Legenda: longo.srt. Duração: 2 min 50 s.\n")
open(H + "/08_FINAL/shorts/metadados-shorts.md", "w").write("# EP03: Shorts\n\n| # | arquivo | título | roteiro | publica em (BRT) | situação |\n|---|---|---|---|---|---|\n" + "".join(f"| {k} | short{k:02d}.mp4 | {t} #shorts | roteiros/short{k:02d}.txt | {d[8:10]}/{d[5:7]} {d[11:]}h | pronto, o Tom agenda |\n" for k, (d, t, _, _) in enumerate(SH, 1)))
print(caps); print([len(p["title"]) for p in P])
