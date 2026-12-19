import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
SUBS = subs(7)
scenes = [
 {"safe": SAFE, "id": "a-hook-flor", "start": [0, 0], "trans": "cut", "bg": "#EAD9BD", "layers": [KR(), L("warm_glow", CX, 700, 2, 2.0, opacity=.5),
   L("branch_flower", CX, 720, 1, 1.45, anims={"drift": [-6, 0]}), T("O PREÇO DO CAFÉ", CX, 280, 88, ESP), T("COMEÇA NUMA FLOR", CX, 390, 84, TERRA)],
  "camera": [[0, 400, 960, 1.2, 0], [S(1, 0), 680, 960, 1.1, 0]], "post": WARM, "sfx_at": [["drop", 0]], "why": "gancho: a flor e a frase no quadro 0"},
 {"safe": SAFE, "id": "b-perene", "start": [1, 0], "trans": "dissolve", "bg": "#F6E2BE", "layers": FIELD() + [L("panel_cream", CX, 380, 1e9, 1.0), T("PLANTA PERENE", CX, 330, 84, "#3F5A2B", z=1e9),
   Lb("não é replantada todo ano", CX, 440, 40, ESP, z=1e9, anims=fin(S(1, 1)))],
  "camera": [[0, 300, 960, 1.0, 0], [S(2, 0), 800, 960, 1.04, 0]], "post": {"tint": "warm", "vignette": .2, "lift": 6}, "why": "travelling pela lavoura: o pé fica anos ali"},
 {"safe": SAFE, "id": "c-seca", "start": [2, 0], "trans": "cut", "bg": "#C79D6A", "flash": [.04], "layers": [L("crack", CX, 1300, 1.3, 1.4, full=True), L("sun_icon", 820, 330, 2, .8, anims={"spin": 4}),
   L("branch_flower", CX, 700, 1, 1.2, anims={"fadeout": [2.4, 3.4]}), L("branch_cherry", CX, 700, 1, 1.2, opacity=.55, anims={"fade": [2.4, 3.4]}),
   Lb("florada", 300, 1000, 42, ESP, anims={**fin(.5), "fadeout": [2.4, 2.8]}), Lb("colheita seguinte", 700, 1000, 42, TERRA, anims=fin(3.0))],
  "camera": [[0, CX, 960, 1.1, 0], [S(3, 0), CX, 960, 1.0, 0]], "post": {"tint": "warm", "vignette": .4, "grain_amt": .08}, "sfx_at": [["hit", .04]], "why": "a seca atinge a flor; a colheita seguinte sai menor"},
 {"safe": SAFE, "id": "d-demora", "start": [3, 0], "trans": "cut", "bg": CREAM, "layers": [KR(), L("chart_axes", CX, 720, 1, .58), L("lag_bolsa", CX, 720, 1, .58, anims={"reveal": [.2, 2.4, "right"]}),
   T("DEMORA A ENTRAR", CX, 280, 80, TERRA, anims=fin(0)), T("E DEMORA A SAIR", CX, 1110, 80, "#3F5A2B", anims=fin(S(3, 0, 3.0)))],
  "camera": [[0, CX, 960, 1.0, 0], [S(4, 0), CX, 960, 1.04, 0]], "post": HOOK, "why": "a curva lenta do preço"},
 {"safe": SAFE, "id": "e-fim", "start": [4, 0], "trans": "cut", "bg": "#F6E2BE", "layers": [L("kraft", CX, CY, 6, 1.95, full=True), L("cup", CX, 860, 1, 1.25), L("steam", CX, 540, .95, 1.0, anims={"float": 10})]
   + endcard(.2, "do pé até a xícara, no canal"),
  "camera": [[0, CX, 960, 1.05, 0], [3, CX, 960, 1.0, 0]], "post": WARM, "sfx_at": [["drop", .2]], "why": "fecho com chamada para o longo"},
]
