"""Gera metadados, capítulos e pacote de postagem do EP02 em 08_FINAL."""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); T = json.load(open(H + "/filme/longo/audio/timing.json"))["sentences"]
at = lambda f: next(q["start"] for q in T if f in q["text"])
CAP = [("Um navio de guerra em frente ao Nordeste", None), ("O pedido dos franceses no Recife", "Em 1961"), ("Os barcos voltam e um é preso", "O problema é que"), ("Peixe ou chão do mar? A lei", "Funciona assim"), ("A resposta do canguru", "E aí aparece"), ("O Tartu e o Carnaval", "Em fevereiro de 1963"), ("A Esquadra que não estava pronta", "Só que tinha um"), ("Mas ninguém atira", "Mas ninguém"), ("O samba e a frase famosa", "Em terra"), ("O acordo de paz", "A paz veio"), ("Afinal, a lagosta anda ou nada?", "Mas quem tinha")]
f = lambda t: "%02d:%02d" % (t // 60, t % 60); caps = "\n".join(f"{f(at(q) if q else 0)} {n}" for n, q in CAP)
IA = "Desenho animado feito em código, com narração por IA."
TIT = "Por que o Brasil quase entrou em guerra por uma lagosta"
LON = f"""Em 1963, um navio de guerra francês parou em frente ao Nordeste e a Marinha brasileira saiu às pressas em pleno Carnaval. O motivo era uma pergunta: a lagosta anda ou nada? Esta é a história real da Guerra da Lagosta, com canguru, samba e munição para menos de meia hora.

⏱️ Capítulos
{caps}

📚 Fontes
- Revista Marítima Brasileira (2013 e 2020) e Revista do Clube Naval
- Universidade de Brasília (Lessa); Poder Naval; Tok de História; Gazeta do Povo
- The National Archives (acordo de 1964); Decreto-Lei 1.098, de 1970 (200 milhas)
- Bill e Herrnkind, 1976 (filas de lagostas); Observatório da Imprensa (a frase)

As falas são resumos: o texto exato varia entre as fontes. Os personagens humanos são desenhos genéricos, não retratos.
{IA}

#história #brasil #curiosidades #marinha #juroqueaconteceu"""
TAGS = ["Guerra da Lagosta", "lagosta", "Brasil e França", "1963", "Marinha do Brasil", "De Gaulle", "história do Brasil", "curiosidades", "Nordeste", "Recife", "animação", "desenho animado"]
SH = [
    ("2027-01-06T10", "O Brasil quase entrou em guerra por uma lagosta", "Em 1963, navios de guerra do Brasil e da França se encararam por causa de uma lagosta. Ninguém atirou.", ["Guerra da Lagosta", "França", "1963"]),
    ("2027-01-06T19", "\"Então o canguru é uma ave\"", "A França dizia que lagosta é peixe porque dá saltos. A resposta de um oceanógrafo da Marinha virou lenda.", ["canguru", "Guerra da Lagosta", "Paulo Moreira da Silva"]),
    ("2027-01-07T10", "Eles disseram que era só uma pesquisa", "Recife, 1961: a licença era para pesquisar lagosta. Os fiscais olharam o convés e estranharam.", ["Recife", "lagosta", "Guerra da Lagosta"]),
    ("2027-01-07T19", "O Brasil foi encarar a França com munição para 30 minutos", "Navio em reforma, submarino parado e navio-tanque alugado às pressas. E, mesmo assim, a Esquadra foi.", ["Marinha do Brasil", "Esquadra", "Guerra da Lagosta"]),
    ("2027-01-08T10", "A lagosta anda ou nada?", "Dois países quase entraram em guerra por essa pergunta. A biologia dá razão aos dois, um pouco.", ["lagosta", "biologia marinha", "animais"]),
    ("2027-01-08T19", "\"O Brasil não é um país sério\": quem disse?", "Dizem que foi De Gaulle. Não foi. Quem assumiu a frase, em 1979, foi um brasileiro.", ["De Gaulle", "frases famosas", "história do Brasil"]),
    ("2027-01-09T10", "A guerra que virou samba", "Um Moreira da Silva defendia a lagosta com ciência. O outro, com samba. E não eram a mesma pessoa.", ["Moreira da Silva", "samba", "Guerra da Lagosta"])]
P = [dict(id="longo", publishAt="2027-01-06T18:00:00-03:00", title=TIT, text=LON, tags=TAGS, categoryId=27, privacyStatus="public")]
P += [dict(id=f"short{k:02d}", publishAt=d + ":00:00-03:00", title=t + " #shorts", text=f"{x}\n\nA história completa está no canal, no vídeo \"{TIT}\".\n{IA}\n\n#shorts #história #curiosidades #juroqueaconteceu", tags=g + ["curiosidades", "desenho animado"], categoryId=27, privacyStatus="public") for k, (d, t, x, g) in enumerate(SH, 1)]
json.dump(P, open(H + "/08_FINAL/pacote-vidiq.json", "w"), ensure_ascii=False, indent=1)
open(H + "/08_FINAL/metadados-youtube.md", "w").write(f"# EP02: metadados para o YouTube\n\n## Título\n**{TIT}**\n\n## Thumbnail\ncapa-longo.jpg: \"GUERRA?\"\n\n## Descrição\n{LON}\n\n## Tags\n{', '.join(TAGS)}\n\n## Configurações de envio\n- Idioma: português (Brasil). Categoria: Educação (27). Não é conteúdo para crianças.\n- Legenda: longo.srt. Duração: 3 min 41 s.\n")
open(H + "/08_FINAL/shorts/metadados-shorts.md", "w").write("# EP02: Shorts\n\n| # | arquivo | título | roteiro | publica em (BRT) | situação |\n|---|---|---|---|---|---|\n" + "".join(f"| {k} | short{k:02d}.mp4 | {t} #shorts | roteiros/short{k:02d}.txt | {d[8:10]}/{d[5:7]} {d[11:]}h | pronto, o Tom agenda |\n" for k, (d, t, _, _) in enumerate(SH, 1)))
print(caps); print([len(p["title"]) for p in P])
