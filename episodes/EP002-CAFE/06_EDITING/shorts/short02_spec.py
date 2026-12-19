import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
SUBS = subs(2)
scenes = [
 {"safe": SAFE, "id": "a-hook-seca-bolsa", "start": [0, 0], "trans": "cut", "bg": CREAM, "layers": [KR(), L("crack", CX, 470, 1, .62), L("pill_terra", CX, 300, z=1e9, scale=1.0), Lb("SECA NO BRASIL", CX, 298, 54, CREAM, z=1e9),
   L("arrow_curve", CX, 650, 1, .3, rot=90, anims={"reveal": [.2, 1.0, "right"]}), L("board", CX, 990, 1, .5, anims={"slide": [0, .6, 0, 120]})],
  "camera": [[0, CX, 960, 1.04, 0], [S(1, 0), CX, 960, 1.0, 0]], "post": HOOK, "sfx_at": [["hit", 0], ["riser", .2]], "why": "gancho: causa e efeito na mesma tela, desde o 1º quadro"},
 {"safe": SAFE, "id": "b-pregao", "start": [1, 0], "trans": "cut", "bg": "#DCD6CC", "layers": [L("kraft", CX, CY, 6, 1.95, full=True), L("ny_line", CX, 520, 4, 1.2, full=True), L("board", CX, 760, 1, .74, anims={"show": [0, S(1, 1)]}),
   *chip("negociado em dólar", CX, 260, .4, "pill", CREAM, 1.0)] +
   [L("contract", 270 + i * 270, 800, 1, .44, rot=r, anims={"show": [S(1, 1), 99], "slide": [S(1, 1, i * .25), S(1, 1, .6 + i * .25), 0, -900], "fade": [S(1, 1, i * .25), S(1, 1, .2 + i * .25)]}) for i, r in enumerate((-6, 3, 8))] +
   [Lb("contratos de entrega futura", CX, 1110, 40, ESP, anims={"show": [S(1, 1), 99], **fin(S(1, 1, .8))})],
  "camera": [[0, CX, 960, 1.0, 0], [S(1, 1), CX, 960, 1.0, 0, "cut"], [S(2, 0), CX, 960, 1.04, 0]], "post": COLD, "sfx_at": [["paper", S(1, 1)], ["paper", S(1, 1, .25)], ["paper", S(1, 1, .5)]], "why": "como o pregão funciona"},
 {"safe": SAFE, "id": "c-noticia", "start": [2, 0], "trans": "cut", "bg": "#DCD6CC", "layers": [L("kraft", CX, CY, 6, 1.95, full=True), L("board", CX, 780, 1, .72), L("news", CX, 360, 1e9, .95, anims={"slide": [0, .5, -1200, 0]}),
   L("arrow_curve", 760, 700, 1, .45, rot=-40, anims={"reveal": [S(2, 1), S(2, 1, 1), "right"]}), *chip("sobe antes da colheita", CX, 1110, S(2, 1, .4), "pill_terra", CREAM, 1.0)],
  "camera": [[0, CX, 940, 1.0, 0], [S(3, 0), CX, 940, 1.04, 0]], "post": COLD, "sfx_at": [["whoosh", 0], ["bell", S(2, 1, 1)]], "why": "a expectativa sobe o preço antes de faltar café"},
 {"safe": SAFE, "id": "d-moedas", "start": [3, 0], "trans": "smoothup", "bg": CREAM, "layers": [KR(), L("coin_brl", CX, 520, 1, 1.0, anims=popin(0)), Lb("o produtor recebe em reais", CX, 720, 40, ROAST, anims=fin(.3)),
   L("coin_usd", CX, 960, 1, .9, anims={**popin(S(3, 1)), "grow": [S(3, 1, .3), S(3, 1, 1.4), .7]}), Lb("dólar alto", CX, 1140, 44, LEAF, anims=fin(S(3, 1, .3)))],
  "camera": [[0, CX, 960, 1.04, 0], [S(3, 2), CX, 960, 1.0, 0]], "post": HOOK, "why": "câmbio: as duas moedas empilhadas"},
 {"safe": SAFE, "id": "e-navio", "start": [3, 2], "trans": "cut", "bg": "#E3E9EA", "layers": [L("sky_morning", CX, 450, 8, 2.0, full=True), L("sea", CX, 1350, 1.6, 1.4, full=True), L("waves", CX, 1150, 1.6, 1.0, full=True, anims={"drift": [-30, 0]}),
   L("ship", 300, 1000, 1, .75, anims={"drift": [45, 0]}), C(num(1, "", " mi"), 36.9, .5, 3.5, CX, 300, 150, TERRA, z=1e9), Lb("sacas de arábica exportadas · 2024", CX, 420, 38, ESP, z=1e9, anims=fin(.8)),
   *chip("mais café lá fora", CX, 560, S(4, 0), "pill_terra", CREAM, .85), *chip("menos aqui dentro", CX, 680, S(4, 0, 1.3), "pill", CREAM, .85)],
  "camera": [[0, 300, 960, 1.0, 0], [S(4, 1), 700, 960, 1.0, 0]], "post": {"vignette": .16, "grain_amt": .04}, "why": "o navio leva o café embora"},
 {"safe": SAFE, "id": "f-xicara", "start": [4, 1], "trans": "cut", "bg": "#F6E2BE", "layers": [L("kraft", CX, CY, 6, 1.95, full=True), L("warm_glow", CX, 860, 2, 2.0, opacity=.5), L("cup", CX, 880, 1, 1.25, anims=popin(0)),
   L("steam", CX, 560, .95, 1.0, anims={"float": 10}), T("QUEM PAGA", CX, 280, 100, ESP, anims=fin(.1)), T("É A SUA XÍCARA", CX, 400, 84, TERRA, anims=fin(.3))]
   + [dict(x, anims={**x.get("anims", {}), "show": [S(5, 0), 99]}) for x in endcard(S(5, 0), "o caminho completo no canal")],
  "camera": [[0, CX, 960, 1.06, 0], [S(5, 0), CX, 960, 1.0, 0]], "post": WARM, "sfx_at": [["drop", .2]], "why": "fecha na xícara do espectador"},
]
