"""Decupagem do EP001: um plano por frase da narração, com movimento e transição justificados.
Gera edit_spec.json (16:9) — a 'ilha de edição' da fábrica."""
import json, os
C, G = "04_VISUALS/cenas/", "04_VISUALS/graficos/"
def S(at, img, motion="zoom_in", trans="cut", sfx=None, **kw):
    d = {"at": list(at), "img": img if img.startswith(("04_", "fr:")) else (C if not img.startswith("g") and not img.startswith("cap") else G) + img + ".svg", "motion": motion, "trans": trans}
    if img.startswith("fr:"): d.update(img="04_VISUALS/frames/" + img[3:], motion="frames")
    if sfx: d["sfx"] = sfx
    d.update(kw); return d
def PX(at, fg, trans="cut", dirn=1, sfx=None, why=""):
    d = {"at": list(at), "motion": "parallax", "bg": C + "px-fundo.svg", "fg": C + fg + ".svg", "dir": dirn, "trans": trans, "why": why}
    if sfx: d["sfx"] = sfx
    return d
def CAP(n): return {"insert": 2.0, "img": G + f"capitulo-{n}.svg", "motion": "hold", "trans": "fadeblack", "sfx": "whoosh"}

shots = [
 PX((0,0), "px-hamburguer", why="abertura: objeto conhecido com profundidade"),
 S((0,1), "x02-caixa", "push:0.42,0.30", why="aproxima no visor do caixa: 'não vai para o caixa da empresa'"),
 S((1,0), "fr:cnt-139", trans="fade", sfx="riser", why="número sobe enquanto é dito"),
 S((1,1), "g1-vendas-vs-receita", "zoom_in", trans="wiperight", why="revela as barras: vendas x receita"),
 S((2,0), "fr:cnt-8-56", sfx="tick", why="contador do lucro"),
 S((2,1), "s02-pergunta", "hold", sfx="hit", why="pausa de suspense na pergunta"),
 S((3,0), "s03-relatorio", "push:0.50,0.80", trans="fade", why="vai até a linha RENTS · ROYALTIES do relatório"),
 S((3,1), "s00-hamburguer", "zoom_out", why="'batata frita': volta ao produto"),
 S((3,2), "s04-terreno", "zoom_in", why="o chão: aproxima do terreno"),
 CAP(1),
 S((4,0), "x03-vendedor", "pan_right", trans="dissolve", why="percorre maleta → batedeira"),
 S((4,1), "s05-milkshakes", "pan_left", why="percorre os 8 copos"),
 S((5,0), "s06-sistema", "zoom_out", why="abre para mostrar o sistema inteiro"),
 S((5,1), "s06-sistema", "pan_right", why="acompanha a fala item a item"),
 S((6,0), "s07-des-plaines", "detail:0.50,0.55", why="detalhe do prédio, recuando"),
 S((6,1), "g6-linha-do-tempo", "push:0.50,0.55", trans="fade", why="marca 1955 na linha do tempo"),
 S((6,2), "s07-des-plaines", "zoom_out"),
 S((6,3), "s07-des-plaines", "push:0.50,0.88", sfx="tick", why="aproxima do valor US$ 366,12"),
 S((7,0), "g6-linha-do-tempo", "push:0.68,0.55", why="caminha até 1961"),
 S((8,0), "s08-pouco-dinheiro", "zoom_in"),
 S((8,1), "s08-pouco-dinheiro", "push:0.50,0.64", why="aproxima das poucas moedas"),
 S((8,2), "s04-terreno", "detail:0.50,0.78", sfx="riser", why="suspense antes da virada"),
 CAP(2),
 S((9,0), "s09-sonneborn", "zoom_in", trans="dissolve"),
 PX((9,1), "px-predio-chave", why="prédio e chave em camadas: o imóvel é a peça central"),
 S((9,2), "s09-sonneborn", "push:0.60,0.89", sfx="hit", why="pousa em INQUILINO"),
 S((10,0), "s11-aluguel-royalty", "detail:0.22,0.55", why="a loja"),
 S((10,1), "s10-como-funciona", "pan_right", trans="fade", why="segue os 3 passos na ordem da fala"),
 S((11,0), "s11-aluguel-royalty", "zoom_in", trans="wiperight", why="setas de aluguel e royalty"),
 S((11,1), "s11-aluguel-royalty", "push:0.50,0.92", why="legenda 'porcentagem das vendas'"),
 S((11,2), "s11-aluguel-royalty", "detail:0.52,0.42", why="seta do ALUGUEL"),
 S((12,0), "x04-contrato", "push:0.58,0.75", why="selo de 20 anos"),
 S((12,1), "s12-contratos", "pan_right", trans="fade", why="20 → 56% → 80%, na ordem da fala"),
 S((13,0), "s13-shopping", "zoom_out"),
 S((13,1), "s13-shopping", "pan_left", why="passa pelas lojas pagando aluguel"),
 S((13,2), "x05-escala", "zoom_out", trans="dissolve", why="o 'shopping' do mundo: 45 mil pontos"),
 CAP(3),
 S((14,0), "s14-venda-nao-e-receita", "zoom_in", trans="dissolve"),
 S((14,1), "s14-venda-nao-e-receita", "push:0.50,0.55", sfx="hit", why="o sinal de diferente"),
 S((15,0), "g1-vendas-vs-receita", "zoom_in", why="a barra das vendas"),
 S((15,1), "g4-95-porcento-franqueados", "zoom_in", trans="wiperight", why="quadrados dos franqueados"),
 S((15,2), "x02-caixa", "zoom_out"),
 S((16,0), "g2-composicao-receita", "zoom_in", trans="wiperight", why="revela a composição da receita"),
 S((16,1), "g2-composicao-receita", "pan_right"),
 S((17,0), "s17-lojas-proprias", "detail:0.29,0.52"),
 S((17,1), "s17-lojas-proprias", "push:0.66,0.56", why="US$ 9,7 bi"),
 PX((17,2), "px-hamburguer", dirn=-1, why="aqui o hambúrguer vira receita"),
 S((17,3), "s17-lojas-proprias", "push:0.66,0.74", why="comida · salários · energia"),
 S((18,0), "fr:cnt-16-5", sfx="riser"),
 S((18,1), "s03-relatorio", "detail:0.50,0.80", sfx="hit", why="'a virada' volta ao relatório"),
 S((19,0), "s19-aluguel-vs-royalties", "push:0.36,0.55", trans="wiperight", why="barra do aluguel"),
 S((19,1), "s19-aluguel-vs-royalties", "push:0.64,0.66", why="barra dos royalties"),
 S((20,0), "s19-aluguel-vs-royalties", "zoom_out"),
 S((20,1), "s20-dois-tercos", "hold", sfx="hit", why="revelação central com pausa"),
 S((21,0), "g5-de-cada-100-dolares", "zoom_in", trans="wiperight"),
 S((22,0), "g3-margem-restaurantes", "hold", trans="wiperight"),
 S((22,1), "g3-margem-restaurantes", "zoom_in", why="margem das franquias"),
 S((22,2), "g3-margem-restaurantes", "zoom_out", why="margem das lojas próprias"),
 S((22,3), "g3-margem-restaurantes", "detail:0.52,0.74", why="≈ 9 de cada 10"),
 S((23,0), "fr:cnt-8-56", sfx="riser"),
 CAP(4),
 S((24,0), "s24-custos-franqueado", "zoom_in", trans="dissolve"),
 S((24,1), "s24-custos-franqueado", "pan_right", why="comida → funcionários → contas → reformas"),
 S((25,0), "s25-vendas-nao-lucro", "push:0.50,0.58", why="LUCRO riscado"),
 S((26,0), "s26-arcos-dorados", "zoom_in", trans="fade"),
 S((26,1), "s26-arcos-dorados", "push:0.50,0.55", why="21 territórios"),
 S((26,2), "s26-arcos-dorados", "push:0.62,0.86", sfx="tick", why="US$ 273 mi"),
 S((27,0), "s17-lojas-proprias", "zoom_out"),
 S((27,1), "s27-laboratorio", "zoom_in"),
 S((28,0), "s28-entao", "hold", trans="fadeblack"),
 PX((28,1), "px-hamburguer", dirn=-1),
 S((29,0), "s00-hamburguer", "detail:0.50,0.48"),
 S((29,1), "s29-tres-pilares", "pan_right", trans="fade", why="ponto → marca → fatia"),
 PX((30,0), "px-hamburguer-chave", why="o hambúrguer vira chave"),
 S((30,1), "s30-hamburguer-chave", "push:0.69,0.50"),
 S((30,2), "s30-hamburguer-chave", "push:0.50,0.86", sfx="hit", why="…COMO ALUGUEL"),
 S((31,0), "s31-fim", "zoom_in", trans="fade"),
 S((31,1), "s31-fim", "detail:0.50,0.37"),
 S((31,2), "x06-comentarios", "zoom_in", trans="fade"),
]
spec = {"w": 1920, "h": 1080, "timing": "03_AUDIO/timing.json", "audio": "03_AUDIO/narracao.wav", "music": "03_AUDIO/trilha.wav",
        "sfx_dir": "03_AUDIO", "music_db": -17, "tail": 2.0, "burn_subs": False, "out": "08_FINAL/EP001-como-o-mcdonalds-ganha-dinheiro",
        "spelling": {"Méc Dónalds": "McDonald's", "Méc Dónald": "McDonald", "Rêi Cróc": "Ray Kroc", "Cróc": "Kroc", "Ríchard": "Richard", "Morís": "Maurice",
                     "Dés Plêins": "Des Plaines", "Chicágo": "Chicago", "Réri Sónenbórn": "Harry Sonneborn", "róialtis": "royalties", "róialti": "royalty"},
        "shots": shots}
here = os.path.dirname(os.path.abspath(__file__))
json.dump(spec, open(os.path.join(here, "edit_spec.json"), "w"), ensure_ascii=False, indent=1)
print(len(shots), "planos")
