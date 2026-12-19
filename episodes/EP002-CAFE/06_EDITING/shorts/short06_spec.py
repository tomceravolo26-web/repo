import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
SUBS = subs(6)
scenes = [
 {"safe": SAFE, "id": "a-hook-73", "start": [0, 0], "trans": "cut", "bg": "#E3E9EA", "layers": [L("sky_morning", CX, 450, 8, 2.0, full=True), L("sea", CX, 1350, 1.6, 1.4, full=True),
   L("waves", CX, 1150, 1.6, 1.0, full=True, anims={"drift": [-30, 0]}), L("ship", 420, 1000, 1, .75, anims={"drift": [40, 0]}),
   L("panel_cream", CX, 400, 1e9, 1.0), C(num(1, "", "%"), 73.2, 0, 2.2, CX, 350, 150, TERRA, z=1e9), Lb("do café exportado em 2024 era arábica", CX, 470, 32, ESP, z=1e9)],
  "camera": [[0, 400, 960, 1.0, 0], [S(1, 0), 640, 960, 1.0, 0]], "post": {"vignette": .14, "grain_amt": .04}, "sfx_at": [["whoosh", 0], ["bell", 2.2]], "why": "gancho: o número e o navio no quadro 0"},
 {"safe": SAFE, "id": "b-recorde", "start": [1, 0], "trans": "cut", "bg": CREAM, "layers": [KR(), C(num(1, "", " mi"), 36.9, .2, 2.6, CX, 340, 150, TERRA), Lb("sacas de arábica · 2024", CX, 460, 38, ESP, anims=fin(.5))] +
   [L("sack_small", 260 + (i % 4) * 190, 720 + (i // 4) * 210, 1, .8, anims=popin(.3 + i * .1)) for i in range(8)] + [*chip("RECORDE", CX, 1110, S(1, 1), "pill_terra", CREAM, .8, 56)],
  "camera": [[0, CX, 960, 1.04, 0], [S(2, 0), CX, 960, 1.0, 0]], "post": HOOK, "sfx_at": [["hit", S(1, 1)]], "why": "o recorde em sacas empilhadas"},
 {"safe": SAFE, "id": "c-dolar", "start": [2, 0], "trans": "cut", "bg": CREAM, "layers": [KR(), L("coin_usd", CX, 620, 1, 1.2, anims={**popin(0), "grow": [.3, 1.5, .75]}),
   T("DÓLAR ALTO", CX, 300, 100, "#3F5A2B", anims=fin(.1)), *chip("vender lá fora paga mais", CX, 1000, 1.2, "pill", CREAM, 1.1)],
  "camera": [[0, CX, 960, 1.05, 0], [S(3, 0), CX, 960, 1.0, 0]], "post": HOOK, "sfx_at": [["bell", .2]], "why": "o câmbio como motivo"},
 {"safe": SAFE, "id": "d-sai", "start": [3, 0], "trans": "cut", "bg": "#E3E9EA", "layers": [L("sky_morning", CX, 450, 8, 2.0, full=True), L("sea", CX, 1350, 1.6, 1.4, full=True),
   L("waves", CX, 1150, 1.6, 1.0, full=True, anims={"drift": [-30, 0]}), L("ship", 300, 1000, 1, .75, anims={"drift": [120, 0]}),
   *chip("mais café saindo", CX, 380, .2, "pill_terra", CREAM, .85), *chip("menos aqui dentro", CX, 510, 1.8, "pill", CREAM, .85)],
  "camera": [[0, 300, 960, 1.0, 0], [S(4, 0), 900, 960, 1.0, 0]], "post": {"vignette": .14, "grain_amt": .04}, "why": "o navio vai embora com o café"},
 {"safe": SAFE, "id": "e-xicara", "start": [4, 0], "trans": "cut", "bg": "#F6E2BE", "layers": [L("kraft", CX, CY, 6, 1.95, full=True), L("cup", CX, 860, 1, 1.25, anims=popin(0)),
   L("steam", CX, 540, .95, 1.0, anims={"float": 10}), T("E O PREÇO SUBIU", CX, 300, 88, TERRA, anims={**fin(.1), "fadeout": [S(4, 1), S(4, 1, .3)]})]
   + [dict(x, anims={**x.get("anims", {}), "show": [S(4, 1), 99]}) for x in endcard(S(4, 1), "o resto da história no canal")],
  "camera": [[0, CX, 960, 1.06, 0], [S(4, 1), CX, 960, 1.0, 0]], "post": WARM, "sfx_at": [["drop", .2]], "why": "fecho na xícara"},
]
