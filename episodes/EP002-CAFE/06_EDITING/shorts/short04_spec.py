import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
SUBS = subs(4)
scenes = [
 {"safe": SAFE, "id": "a-hook-mistura", "start": [0, 0], "trans": "cut", "bg": CREAM, "layers": [KR(), L("warm_glow", CX, 760, 2, 2.0, opacity=.5),
   T("SEU CAFÉ É", CX, 270, 100), T("UMA MISTURA", CX, 400, 120, TERRA), L("package", CX, 820, 1, 1.15, anims={"grow": [0, 2.5, .85]})],
  "camera": [[0, CX, 960, 1.08, 0], [S(1, 0), CX, 960, 1.0, 0]], "post": HOOK, "sfx_at": [["hit", 0]], "why": "gancho: o pacote do espectador já na tela"},
 {"safe": SAFE, "id": "b-dois-graos", "start": [1, 0], "trans": "cut", "bg": CREAM, "layers": [KR(),
   L("bean", 300, 640, 1, 2.6, anims=popin(.2)), T("ARÁBICA", 300, 880, 72, ROAST, anims=fin(.4)), Lb("mais suave", 300, 960, 40, ESP, anims=fin(S(1, 0, 1.6))),
   L("bean", 780, 640, 1, 2.6, rot=25, anims=popin(S(1, 0, 2.2))), T("CONILON", 780, 880, 72, ESP, anims=fin(S(1, 0, 2.3))), Lb("mais forte · mais barato", 780, 960, 36, ESP, anims=fin(S(1, 0, 3.3))),
   T("2 TIPOS", CX, 300, 110, ESP, anims=fin(0))],
  "camera": [[0, CX, 960, 1.04, 0], [S(2, 0), CX, 960, 1.0, 0]], "post": HOOK, "sfx_at": [["tick", .2], ["tick", S(1, 0, 2.2)]], "why": "apresenta os dois grãos"},
 {"safe": SAFE, "id": "c-balanca", "start": [2, 0], "trans": "cut", "bg": CREAM, "layers": [KR(), L("scale", CX, 700, 1, 1.05), T("A INDÚSTRIA MISTURA", CX, 280, 76, ESP, anims=fin(0)),
   *chip("conforme o preço de cada um", CX, 1080, 1.6, "pill_terra", CREAM, 1.25, 40)],
  "camera": [[0, CX, 960, 1.1, -3], [1.6, CX, 960, 1.05, 3], [S(3, 0), CX, 960, 1.0, -2]], "post": HOOK, "why": "a balança oscila: a proporção depende do preço"},
 {"safe": SAFE, "id": "d-dispara", "start": [3, 0], "trans": "cut", "bg": CREAM, "flash": [.1], "layers": [KR(), L("arrow_curve", 420, 520, 1, .9, rot=-35, anims={"reveal": [.1, .8, "right"]}),
   T("ARÁBICA DISPARA", CX, 280, 84, TERRA, anims=fin(0)), L("package", 760, 820, 1, .9)] +
   [L("bean", 560 + i * 60, 600 + (i % 2) * 40, 1, .9, rot=20 * i, anims={"slide": [1.0 + i * .15, 1.6 + i * .15, -200, -300], "fade": [1.0 + i * .15, 1.2 + i * .15]}) for i in range(4)] +
   [*chip("+ conilon na receita", CX, 1080, 1.4, "pill", CREAM, 1.0)],
  "camera": [[0, CX, 960, 1.0, 0], [S(4, 0), CX, 960, 1.05, 0]], "post": HOOK, "sfx_at": [["riser", 0], ["drop", 1.0], ["drop", 1.3], ["drop", 1.6]], "why": "os grãos de conilon caem no pacote"},
 {"safe": SAFE, "id": "e-fim", "start": [4, 0], "trans": "cut", "bg": CREAM, "layers": [KR(), L("package", CX, 760, 1, 1.0), T("A RECEITA MUDA", CX, 300, 96, ESP, anims={**fin(0), "fadeout": [S(4, 1), S(4, 1, .3)]})]
   + [dict(x, anims={**x.get("anims", {}), "show": [S(4, 1), 99]}) for x in endcard(S(4, 1), "o caminho do grão no canal")],
  "camera": [[0, CX, 960, 1.04, 0], [S(4, 1), CX, 960, 1.0, 0]], "post": WARM, "why": "fecho com chamada para o longo"},
]
