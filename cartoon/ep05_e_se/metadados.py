"""Gera o pacote de postagem da série "E se...?" em 08_FINAL."""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); os.makedirs(H + "/08_FINAL/shorts", exist_ok=True)
SH = [("2027-01-03T10", "E se você ganhasse R$ 1 bilhão hoje?", """Dez carrões, uma mansão, churrasco para o bairro inteiro... e o dinheiro cresce mais rápido do que você gasta.

🧮 A conta: R$ 940 milhões na poupança x 0,67% ao mês = uns R$ 6,3 milhões por mês, ou R$ 210 mil por dia. Um carro zero dos mais baratos custa uns R$ 83 mil.
Situação inventada, preços do carrão e da mansão também. Taxa da poupança de dezembro de 2026 a janeiro de 2027. Não é recomendação de investimento.

📚 Fontes: Brasil Indicadores (poupança), Forbes Brasil (rendimento de R$ 1 bilhão), Próximo Zero (preço do carro)

E você, compraria o quê primeiro?""", ["e se", "1 bilhão", "Mega da Virada", "juros", "poupança", "educação financeira", "dinheiro"]),
    ("2027-01-04T19", "E se você ganhasse 1 centavo que dobra todo dia?", """No dia 10 você tem R$ 5,12 e acha que caiu num golpe. No dia 30...

🧮 A conta: R$ 0,01 dobrado 29 vezes = R$ 5.368.709,12. No dia 20 são R$ 5.242,88; no dia 25, R$ 167.772,16; no dia 29, R$ 2.684.354,56, a metade.
Situação inventada. Nenhum investimento dobra todo dia: se alguém prometer, aí sim é golpe.

Em que dia você ia desistir?""", ["e se", "crescimento exponencial", "1 centavo", "juros compostos", "matemática", "educação financeira", "dinheiro"]),
    ("2027-01-05T10", "E se você caísse num buraco que atravessa a Terra?", """38 minutos depois, você sai no mar, perto do Japão. E aí vem a pior parte.

🧮 A conta: 38 minutos e 11 segundos é o tempo calculado pelo físico Alexander Klotz com a densidade real da Terra (42 minutos se ela fosse igual por dentro), sem contar o ar. Em 1 minuto de queda livre: meia gravidade x 60² = uns 17,6 km. A velocidade passa de 7,9 km por segundo, ou 28 mil km/h. O outro lado foi calculado a partir de São Paulo.
Situação inventada: o calor e a pressão lá embaixo não deixariam.

📚 Fonte: Klotz, "The Gravity Tunnel in a Non-Uniform Earth" (arxiv.org/abs/1308.1342)

Você pulava?""", ["e se", "centro da Terra", "gravidade", "física", "Japão", "ciência", "curiosidades de ciência"]),
    ("2027-01-07T10", "E se cada brasileiro ganhasse R$ 1 milhão hoje?", """De manhã, todo mundo rico. À noite, ninguém consegue comprar pão.

🧮 A conta: 214,2 milhões de pessoas x R$ 1 milhão = R$ 214 trilhões, quase 17 anos de tudo o que o Brasil produz (PIB de 2025: R$ 12,7 trilhões).
Situação inventada, e os preços do carro e do pãozinho também. Os três ovos por 100 bilhões são reais: Zimbábue, agosto de 2008.

📚 Fontes: IBGE (população em 2026 e PIB de 2025), IstoÉ Dinheiro ("Três ovos por 100 bilhões")

O que você comprava antes do preço subir?""", ["e se", "inflação", "hiperinflação", "Zimbábue", "economia", "1 milhão", "educação financeira"]),
    ("2027-01-08T19", "E se você ficasse 11 dias sem dormir?", """Um estudante de 17 anos ficou. E o que aconteceu no dia 3 já assusta.

Randy Gardner ficou 264 horas acordado, até 8 de janeiro de 1964, para uma feira de ciências na Califórnia. Dificuldade com trava-língua, enjoo, falha de memória e irritação são relatos do caso; o super-herói e a briga com a geladeira são brincadeira nossa. Depois ele dormiu umas 14 horas.
⚠️ Não tente. O Guinness parou de aceitar esse recorde por segurança.

📚 Fonte: NPR, "Lessons from sleeplessness" (2024)

Qual foi o máximo que você já ficou acordado?""", ["e se", "sem dormir", "sono", "Randy Gardner", "ciência", "recorde", "curiosidades de ciência"]),
    ("2027-01-10T10", "E se todo mundo sacasse o dinheiro do banco hoje?", """Você pega a senha 1. Ainda bem, porque não tem dinheiro para todo mundo.

🧮 A conta: só a poupança tem cerca de R$ 1 trilhão (novembro de 2026). Em notas e moedas, o país inteiro tem uns R$ 392 bilhões (18/12/2026).
Situação inventada. O Fundo Garantidor de Créditos (FGC) cobre até R$ 250 mil por pessoa em cada grupo financeiro, com teto de R$ 1 milhão a cada 4 anos.

📚 Fontes: Banco Central (via Jornal de Brasília e Tribuna de Jundiaí), FGC

Você ia correr para a fila ou esperar?""", ["e se", "corrida bancária", "FGC", "banco", "poupança", "economia", "educação financeira"]),
    ("2027-01-11T19", "E se você guardasse R$ 1 por dia desde 1500?", """Cinco séculos guardando todo dia. Aí aparece o seu primo, que guardou R$ 1 uma vez só.

🧮 A conta: de 22/04/1500 até hoje são uns 192 mil dias, ou R$ 192 mil sem juros. Já R$ 1 a 5% ao ano por 526 anos = R$ 1 x 1,05 elevado a 526 = quase R$ 140 bilhões.
Situação inventada: o real nem existia, e nenhum investimento garante 5% ao ano por cinco séculos. Não é recomendação.

Você começa quando?""", ["e se", "juros compostos", "juro composto", "Cabral", "1500", "investir", "educação financeira"])]
P = [dict(id=f"short{k:02d}", publishAt=d + ":00:00-03:00", title=t + " #shorts", text=f"{x}\n\nDesenho animado feito em código, com narração por IA.\n\n#shorts #ese #curiosidades #juroqueaconteceu", tags=g + ["curiosidades", "desenho animado"], categoryId=27, privacyStatus="public") for k, (d, t, x, g) in enumerate(SH, 1)]
json.dump(P, open(H + "/08_FINAL/pacote-vidiq.json", "w"), ensure_ascii=False, indent=1)
open(H + "/08_FINAL/shorts/metadados-shorts.md", "w").write("# EP05, série E se: Shorts\n\n| # | arquivo | título | roteiro | publica em (BRT) | situação |\n|---|---|---|---|---|---|\n" + "".join(f"| {k} | short{k:02d}.mp4 | {t} #shorts | roteiros/short{k:02d}.txt | {d[8:10]}/{d[5:7]} {d[11:]}h | pronto, o Tom agenda |\n" for k, (d, t, _, _) in enumerate(SH, 1)))
