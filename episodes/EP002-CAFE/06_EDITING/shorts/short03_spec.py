import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
SUBS = subs(3)
scenes = [
 {"safe": SAFE, "id": "a-hook-bh", "start": [0, 0], "trans": "cut", "bg": CREAM, "layers": [KR(), L("brazil", CX, 900, 1, 1.0), L("warm_glow", 779, 1030, 1, .3, opacity=.9, anims={"pulse": [0, .8]}),
   L("panel_cream", CX, 330, 1e9, .95), T("BELO HORIZONTE", CX, 250, 74, ESP, z=1e9), C(num(1, "−", "%"), 23.5, 0, 2.2, CX, 370, 130, LEAF, z=1e9)],
  "camera": [[0, 779, 1030, 1.7, 0], [S(1, 0), 640, 980, 1.25, 0]], "post": HOOK, "sfx_at": [["drop", 0], ["bell", 2.2]], "why": "gancho local: o número e o mapa de BH no 1º quadro"},
 {"safe": SAFE, "id": "b-pacote", "start": [1, 0], "trans": "cut", "bg": CREAM, "layers": [KR(), L("green_glow", CX, 720, 2, 1.8, opacity=.45), L("package", 300, 760, 1, 1.0),
   L("price_tag", 735, 700, 1, .56), C(num(1, "−", "%"), 23.5, .5, 3, 755, 697, 84, LEAF), Lb("em BH", 735, 830, 38, ROAST, anims=fin(.6)),
   L("price_tag", 735, 1020, 1, .56, anims={"show": [S(1, 1), 99], **fin(S(1, 1))}), C(num(1, "−", "%"), 17.2, S(1, 1, .3), S(1, 1, 2.3), 755, 1017, 84, LEAF, anims={"show": [S(1, 1), 99]}),
   Lb("no Brasil", 735, 1150 - 15, 38, ROAST, anims={"show": [S(1, 1), 99], **fin(S(1, 1, .3))}), *chip("maior queda desde o Plano Real", CX, 250, S(1, 1, 2), "pill_leaf", CREAM, 1.3, 40), Lb("Fonte: IPCA/IBGE · 12 meses até jul/2026", CX, 360, 28, ROAST, z=1e9, anims=fin(.5))],
  "camera": [[0, CX, 960, 1.0, 0], [S(2, 0), CX, 960, 1.03, 0]], "post": WARM, "why": "a etiqueta de BH e a do Brasil lado a lado"},
 {"safe": SAFE, "id": "c-chuva", "start": [2, 0], "trans": "dissolve", "bg": "#E3E9EA", "layers": FIELD() + [L("cloud_rain", 260, 300, 3, .7, anims={"drift": [10, 0]}), L("cloud_rain", 830, 260, 3.5, .6, anims={"drift": [-8, 0]}),
   C(num(1, "", " mi"), 66.2, S(2, 1, 1.5), S(2, 1, 4), CX, 520, 150, "#3F5A2B", z=1e9), Lb("sacas · safra 2026 · estimativa Conab", CX, 640, 34, ESP, z=1e9, anims=fin(S(2, 1, 1.6)))],
  "camera": [[0, 800, 960, 1.04, 0], [S(3, 0), 300, 960, 1.0, 0]], "post": {"vignette": .16, "grain_amt": .04, "lift": 4}, "sfx_at": [["drop", .3], ["drop", .8]], "why": "a chuva volta à lavoura"},
 {"safe": SAFE, "id": "d-elevador", "start": [3, 0], "trans": "cut", "bg": CREAM, "layers": [KR(), L("chart_axes", CX, 720, 1, .58), L("chart_up", CX, 720, 1, .58, anims={"reveal": [.3, 1.4, "right"]}),
   L("chart_down", CX, 720, 1, .58, anims={"reveal": [1.6, 3.8, "right", "lin"]}), T("SOBE DE ELEVADOR", CX, 260, 72, TERRA, anims=fin(.3)), T("DESCE DE ESCADA", CX, 1140, 72, LEAF, anims=fin(1.8)),
   *[L(ic, 200 + i * 170, 1020, 1e9, .4, anims={"show": [S(3, 1), 99], **popin(S(3, 1, .2 + i * .2))}) for i, ic in enumerate(["ic_storage", "ic_contract", "ic_storage", "ic_contract", "ic_storage"])]],
  "camera": [[0, CX, 960, 1.04, 0], [S(4, 0), CX, 960, 1.0, 0]], "post": HOOK, "why": "o gráfico-assinatura do canal no vertical"},
 {"safe": SAFE, "id": "e-fim", "start": [4, 0], "trans": "cut", "bg": "#F6E2BE", "layers": [L("kraft", CX, CY, 6, 1.95, full=True), L("warm_glow", CX, 860, 2, 2.0, opacity=.5), L("cup", CX, 880, 1, 1.25), L("steam", CX, 560, .95, 1.0, anims={"float": 10})] + endcard(0, "o caminho todo no canal"),
  "camera": [[0, CX, 960, 1.05, 0], [3, CX, 960, 1.0, 0]], "post": WARM, "sfx_at": [["drop", .2]], "why": "fim com o logo e chamada para o longo"},
]
