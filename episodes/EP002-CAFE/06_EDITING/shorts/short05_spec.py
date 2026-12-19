import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
SUBS = subs(5)
scenes = [
 {"safe": SAFE, "id": "a-hook-safra", "start": [0, 0], "trans": "cut", "bg": "#E3E9EA", "layers": FIELD() + [L("green_glow", CX, 900, 1.5, 2.0, opacity=.35, full=True),
   L("panel_cream", CX, 380, 1e9, 1.0), T("MAIOR SAFRA", CX, 300, 96, ESP, z=1e9), T("DA HISTÓRIA", CX, 420, 96, "#3F5A2B", z=1e9)],
  "camera": [[0, 400, 960, 1.04, 0], [S(1, 0), 700, 960, 1.0, 0]], "post": {"vignette": .14, "grain_amt": .04, "lift": 4}, "sfx_at": [["hit", 0]], "why": "gancho: a lavoura e o título já no quadro 0"},
 {"safe": SAFE, "id": "b-sacas", "start": [1, 0], "trans": "cut", "bg": CREAM, "layers": [KR(),
   C(num(1, "", " mi"), 66.2, .2, 3.0, CX, 300, 150, "#3F5A2B"), Lb("sacas · 2026 · estimativa Conab", CX, 420, 38, ESP, anims=fin(.5))] +
   [L("sack_small", 260 + (i % 4) * 190, 700 + (i // 4) * 210, 1, .8, anims=popin(.3 + i * .12)) for i in range(8)] +
   [*chip("+17,1% sobre 2025", CX, 1110, S(1, 1), "pill_leaf", CREAM, 1.0)],
  "camera": [[0, CX, 960, 1.04, 0], [S(2, 0), CX, 960, 1.0, 0]], "post": HOOK, "sfx_at": [["paper", .3 + i * .12] for i in range(0, 8, 2)] + [["bell", 3.0]], "why": "as sacas se empilham enquanto o número sobe"},
 {"safe": SAFE, "id": "c-recorde", "start": [2, 0], "trans": "cut", "bg": CREAM, "layers": [KR(), T("O RECORDE ANTERIOR", CX, 280, 76, ESP, anims=fin(0)),
   L("panel_cream", 300, 700, 1, .55, anims=popin(.3)), T("2020", 300, 640, 64, ROAST, anims=fin(.4)), T("63,1 mi", 300, 740, 72, ROAST, anims=fin(.5)),
   L("panel_cream", 780, 700, 1, .55, anims=popin(1.4)), T("2026", 780, 640, 64, "#3F5A2B", anims=fin(1.5)), T("66,2 mi", 780, 740, 72, "#3F5A2B", anims=fin(1.6))],
  "camera": [[0, CX, 960, 1.0, 0], [S(3, 0), CX, 960, 1.05, 0]], "post": HOOK, "sfx_at": [["tick", .3], ["bell", 1.4]], "why": "comparação lado a lado"},
 {"safe": SAFE, "id": "d-tipos", "start": [3, 0], "trans": "cut", "bg": CREAM, "layers": [KR(),
   L("sack", 300, 660, 1, .9, anims=popin(.2)), T("44 mi", 300, 960, 84, ROAST, anims=fin(.4)), Lb("arábica", 300, 1050, 40, ESP, anims=fin(.5)),
   L("sack", 780, 700, 1, .65, anims=popin(1.8)), T("22 mi", 780, 960, 84, ESP, anims=fin(2.0)), Lb("conilon", 780, 1050, 40, ESP, anims=fin(2.1)), T("CERCA DE", CX, 300, 76, ESP, anims=fin(0))],
  "camera": [[0, CX, 960, 1.0, 0], [S(4, 0), CX, 960, 1.04, 0]], "post": HOOK, "why": "a divisão em dois sacos de tamanhos diferentes"},
 {"safe": SAFE, "id": "e-devagar", "start": [4, 0], "trans": "cut", "bg": CREAM, "layers": [KR(), L("chart_axes", CX, 720, 1, .58), L("chart_up", CX, 720, 1, .58, anims={"reveal": [0, .5, "right"]}),
   L("chart_down", CX, 720, 1, .58, anims={"reveal": [.5, 3.0, "right", "lin"]}), T("O PREÇO CAI", CX, 280, 88, "#3F5A2B", anims={**fin(0), "fadeout": [S(4, 2), S(4, 2, .3)]}),
   T("MAS DEVAGAR", CX, 1110, 80, ESP, anims={**fin(S(4, 1)), "fadeout": [S(4, 2), S(4, 2, .3)]})]
   + [dict(x, anims={**x.get("anims", {}), "show": [S(4, 2), 99]}) for x in endcard(S(4, 2))],
  "camera": [[0, CX, 960, 1.0, 0], [S(4, 2), CX, 960, 1.0, 0]], "post": HOOK, "why": "escada de queda e chamada para o longo"},
]
