"""Gera o pacote de postagem da série "E se...?" em 08_FINAL."""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); os.makedirs(H + "/08_FINAL/shorts", exist_ok=True)
SH = [("2027-01-03T10", "E se você ganhasse R$ 1 bilhão hoje?", """Dez carrões, uma mansão, churrasco para o bairro inteiro... e o dinheiro cresce mais rápido do que você gasta.

🧮 A conta: R$ 940 milhões na poupança x 0,67% ao mês = uns R$ 6,3 milhões por mês, ou R$ 210 mil por dia. Um carro zero dos mais baratos custa uns R$ 83 mil.
Situação inventada, preços do carrão e da mansão também. Taxa da poupança de dezembro de 2026 a janeiro de 2027. Não é recomendação de investimento.

📚 Fontes: Brasil Indicadores (poupança), Forbes Brasil (rendimento de R$ 1 bilhão), Próximo Zero (preço do carro)

E você, compraria o quê primeiro?""", ["e se", "1 bilhão", "Mega da Virada", "juros", "poupança", "educação financeira", "dinheiro"])]
P = [dict(id=f"short{k:02d}", publishAt=d + ":00:00-03:00", title=t + " #shorts", text=f"{x}\n\nDesenho animado feito em código, com narração por IA.\n\n#shorts #ese #dinheiro #curiosidades #juroqueaconteceu", tags=g + ["curiosidades", "desenho animado"], categoryId=27, privacyStatus="public") for k, (d, t, x, g) in enumerate(SH, 1)]
json.dump(P, open(H + "/08_FINAL/pacote-vidiq.json", "w"), ensure_ascii=False, indent=1)
open(H + "/08_FINAL/shorts/metadados-shorts.md", "w").write("# EP05, série E se: Shorts\n\n| # | arquivo | título | roteiro | publica em (BRT) | situação |\n|---|---|---|---|---|---|\n" + "".join(f"| {k} | short{k:02d}.mp4 | {t} #shorts | roteiros/short{k:02d}.txt | {d[8:10]}/{d[5:7]} {d[11:]}h | pronto, o Tom agenda |\n" for k, (d, t, _, _) in enumerate(SH, 1)))
