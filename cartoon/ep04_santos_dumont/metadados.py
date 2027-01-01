"""Gera metadados, capítulos e pacote de postagem do EP04 em 08_FINAL."""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); T = json.load(open(H + "/filme/longo/audio/timing.json"))["sentences"]
at = lambda f: next(q["start"] for q in T if f in q["text"])
CAP = [("Pendurado no pátio do hotel", None), ("A brincadeira do homem voa", "E essa teimosia"), ("Motor com fogo embaixo do balão", "Ele cresceu"), ("O prêmio da Torre Eiffel", "Aí um milionário"), ("19 de outubro de 1901", "Dezenove de outubro"), ("Ganhou ou não ganhou?", "Só que teve gente"), ("O que ele fez com o dinheiro", "E o que ele fez"), ("Mesa de dois metros e dirigível na porta", "A fama deixou"), ("A carta do amigo", "E a brincadeira?")]
f = lambda t: "%02d:%02d" % (t // 60, t % 60); caps = "\n".join(f"{f(at(q) if q else 0)} {n}" for n, q in CAP)
IA = "Desenho animado feito em código, com narração por IA."
TIT = "Ele deu a volta na Torre Eiffel e doou o prêmio inteiro"
LON = f"""Em 1901, Alberto Santos-Dumont caiu numa árvore, caiu num hotel e, na terceira tentativa, deu a volta na Torre Eiffel de dirigível em menos de trinta minutos. Ganhou uma fortuna e deu tudo. E a história começa com uma brincadeira de criança em que todo mundo ria dele.

⏱️ Capítulos
{caps}

📚 Fontes
- Santos-Dumont, My Airships (autobiografia, 1904), Project Gutenberg 42344: a brincadeira, as quedas, o prêmio, o dinheiro e a carta
- New York Herald, 1903, via Futility Closet (a mesa alta)
- Smithsonian, National Air and Space Museum (o 14-bis e o Demoiselle)

Os personagens são desenhos genéricos, não retratos.
{IA}

#história #brasil #santosdumont #aviação #juroqueaconteceu"""
TAGS = ["Santos Dumont", "Torre Eiffel", "dirigível", "14-bis", "Demoiselle", "história da aviação", "história do Brasil", "Paris", "prêmio Deutsch", "curiosidades", "animação", "desenho animado"]
SH = [
    ("2027-01-13T19", "Ele ganhou uma fortuna e deu tudo", "Santos-Dumont deu a volta na Torre Eiffel, brigou pelos 40 segundos e não ficou com nada do prêmio.", ["Santos Dumont", "Torre Eiffel", "prêmio Deutsch"]),
    ("2027-01-14T10", "Ele estacionou um dirigível na porta de casa", "Paris, junho de 1903: ele desceu na esquina de casa, subiu e tomou um café.", ["Santos Dumont", "dirigível", "Paris"]),
    ("2027-01-15T19", "Ele caiu num hotel e encomendou outro dirigível", "Agosto de 1901: o balão murcha, a hélice corta os cabos e a cesta fica pendurada no pátio.", ["Santos Dumont", "dirigível", "Torre Eiffel"]),
    ("2027-01-16T10", "Ela pilotou antes dos irmãos Wright", "Aída de Acosta teve três aulas e voou sozinha num dirigível em junho de 1903. A família pediu segredo.", ["Aída de Acosta", "irmãos Wright", "mulheres na aviação"]),
    ("2027-01-17T19", "Ele caiu numa árvore e a princesa mandou o almoço", "Santos-Dumont ficou preso no alto de uma castanheira em Paris. A vizinha era a princesa Isabel.", ["Santos Dumont", "princesa Isabel", "Paris"]),
    ("2027-01-18T10", "Para jantar na casa dele, só com escada", "Mesa de mais de dois metros em Paris e, em Petrópolis, uma escada em que só se sobe com o pé direito.", ["Santos Dumont", "Petrópolis", "casa de Santos Dumont"]),
    ("2027-01-19T19", "Riram dele numa brincadeira de criança", "Só ele levantava o dedo quando gritavam \"homem voa\". Anos depois, chegou uma carta.", ["Santos Dumont", "brincadeira", "aviação"])]
P = [dict(id="longo", publishAt="2027-01-13T18:00:00-03:00", title=TIT, text=LON, tags=TAGS, categoryId=27, privacyStatus="public")]
P += [dict(id=f"short{k:02d}", publishAt=d + ":00:00-03:00", title=t + " #shorts", text=f"{x}\n\nA história completa está no canal, no vídeo \"{TIT}\".\n{IA}\n\n#shorts #história #curiosidades #juroqueaconteceu", tags=g + ["curiosidades", "desenho animado"], categoryId=27, privacyStatus="public") for k, (d, t, x, g) in enumerate(SH, 1)]
json.dump(P, open(H + "/08_FINAL/pacote-vidiq.json", "w"), ensure_ascii=False, indent=1)
open(H + "/08_FINAL/metadados-youtube.md", "w").write(f"# EP04: metadados para o YouTube\n\n## Título\n**{TIT}**\n\n## Thumbnail\ncapa-longo.jpg: \"DEU TUDO\"\n\n## Descrição\n{LON}\n\n## Tags\n{', '.join(TAGS)}\n\n## Configurações de envio\n- Idioma: português (Brasil). Categoria: Educação (27). Não é conteúdo para crianças.\n- Legenda: longo.srt. Duração: 2 min 40 s.\n")
open(H + "/08_FINAL/shorts/metadados-shorts.md", "w").write("# EP04: Shorts\n\n| # | arquivo | título | roteiro | publica em (BRT) | situação |\n|---|---|---|---|---|---|\n" + "".join(f"| {k} | short{k:02d}.mp4 | {t} #shorts | roteiros/short{k:02d}.txt | {d[8:10]}/{d[5:7]} {d[11:]}h | pronto, o Tom agenda |\n" for k, (d, t, _, _) in enumerate(SH, 1)))
print(caps); print([len(p["title"]) for p in P])
