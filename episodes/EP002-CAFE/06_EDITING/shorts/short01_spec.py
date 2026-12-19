import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
SUBS = subs(1)
scenes = [
 {"safe": SAFE, "id": "a-hook-dobrou", "start": [0, 0], "trans": "cut", "bg": CREAM, "layers": [KR(), L("warm_glow", CX, 760, 2, 2.0, opacity=.55),
   T("O CAFÉ QUASE", CX, 250, 104), T("DOBROU", CX, 380, 150, TERRA), L("package", 290, 820, 1, 1.25, anims={"grow": [0, 2.4, .8]}),
   L("price_tag", 760, 800, 1, .6), C(num(1, "+", "%"), 99.46, 0, 2.4, 782, 797, 90, TERRA), Lb("em 18 meses", 760, 950, 40, ROAST)],
  "camera": [[0, CX, 960, 1.08, 0], [S(0, 1), CX, 960, 1.0, 0]], "post": HOOK, "sfx_at": [["riser", 0], ["bell", 2.4]], "why": "gancho no quadro 1: o número já está subindo"},
 {"safe": SAFE, "id": "b-nao-e-o-mercado", "start": [0, 1], "trans": "cut", "bg": CREAM, "layers": [KR(), L("ic_shelf", CX, 720, 1, 2.4, anims=popin(0)),
   *chip("não é o mercado da esquina", CX, 1080, .2, "pill", CREAM, 1.25, 44)], "camera": [[0, CX, 960, 1.0, 0], [S(1, 0), CX, 960, 1.06, 0]], "post": HOOK, "sfx_at": [["hit", 0]], "why": "nega o culpado óbvio"},
 {"safe": SAFE, "id": "c-termometro", "start": [1, 0], "trans": "cut", "bg": CREAM, "layers": [KR(), L("thermo", 300, 740, 1, 1.05), L("thermo_fill", 300, 740, 1, 1.05, anims={"reveal": [.3, 6.5, "up", "out"]}),
   C(num(1, "+", "%"), 99.46, .3, 6.5, 720, 640, 130, TERRA), Lb("café moído", 720, 770, 44, ESP, anims=fin(.6)), Lb("jan/2024 → jun/2025", 720, 830, 38, ROAST, anims=fin(.8)), Lb("Fonte: IPCA/IBGE", CX, 230, 30, ROAST, z=1e9, anims=fin(1))],
  "camera": [[0, CX, 960, 1.1, 0], [S(2, 0), CX, 960, 1.0, 0]], "post": WARM, "why": "o termômetro mostra a alta em escala"},
 {"safe": SAFE, "id": "d-campo", "start": [2, 0], "trans": "cut", "bg": "#F6E2BE", "layers": FIELD() + [T("TUDO COMEÇOU", CX, 280, 92, ESP, z=1e9, anims=fin(0)), T("NO CAMPO", CX, 400, 120, LEAF, z=1e9, anims=fin(.15))],
  "camera": [[0, 300, 960, 1.0, 0], [S(2, 1), 800, 960, 1.04, 0]], "post": {"tint": "warm", "vignette": .2, "lift": 6}, "why": "travelling na lavoura"},
 {"safe": SAFE, "id": "e-seca", "start": [2, 1], "trans": "cut", "bg": "#C79D6A", "flash": [.04], "layers": [L("crack", CX, 1300, 1.3, 1.4, full=True), L("sun_glow", CX, 560, 3, 1.4), L("sun_icon", CX, 560, 2, 1.3, anims={"spin": 4}),
   *chip("Brasil", 330, 980, 2.4, "pill", CREAM, .6), *chip("Vietnã", 750, 980, 3.2, "pill_terra", CREAM, .6), Lb("os 2 maiores produtores", CX, 1100, 42, ESP, anims=fin(3.6))],
  "camera": [[0, CX, 1000, 1.12, 0], [S(3, 0), CX, 960, 1.0, 0]], "post": {"tint": "warm", "vignette": .4, "grain_amt": .08}, "sfx_at": [["hit", .04]], "why": "a seca derruba a colheita nos dois países"},
 {"safe": SAFE, "id": "f-bolsa", "start": [3, 0], "trans": "cut", "bg": "#DCD6CC", "layers": [L("kraft", CX, CY, 6, 1.95, full=True), L("ny_line", CX, 520, 4, 1.2, full=True), L("board", CX, 760, 1, .7, anims={"slide": [0, .8, 0, 400]}),
   L("pill", CX, 260, 1e9, 1.0, anims={**fin(.3), "fadeout": [S(3, 1), S(3, 1, .2)]}), Lb("bolsa de Nova York", CX, 258, 44, CREAM, z=1e9, anims={**fin(.33), "fadeout": [S(3, 1), S(3, 1, .2)]}), L("coin_usd", 720, 300, 1e9, .7, anims={"show": [S(3, 1), 99], **popin(S(3, 1)), "grow": [S(3, 1, .3), S(3, 1, 1.5), .7]}),
   T("DÓLAR ALTO", 330, 300, 72, LEAF, z=1e9, anims={"show": [S(3, 1), 99], **fin(S(3, 1, .2))})],
  "camera": [[0, CX, 960, 1.0, 0], [S(4, 0), CX, 960, 1.03, 0]], "post": COLD, "sfx_at": [["bell", .8], ["hit", S(3, 1)]], "why": "o preço dispara no pregão; o dólar empurra"},
 {"safe": SAFE, "id": "g-recorde", "start": [4, 0], "trans": "fadewhite", "bg": "#EAD9BD", "flash": [S(4, 1)], "layers": [KR(), L("warm_glow", CX, 640, 2, 2.0, opacity=.6), L("sack", CX, 620, 1, 1.25, anims=popin(0)),
   L("price_tag", CX, 960, 1, 1.0, anims=fin(.4)), C(num(2, "R$ "), 2769.45, 1.0, 5.8, CX + 40, 955, 92, TERRA), Lb("saca de 60 kg · fev/2025 · Cepea", CX, 230, 34, ROAST, z=1e9, anims=fin(.6)),
   *chip("RECORDE", CX, 330, S(4, 1), "pill_terra", CREAM, .8, 60)],
  "camera": [[0, CX, 940, 1.0, 0], [S(4, 1), CX, 960, 1.04, 0]], "post": WARM, "sfx_at": [["bell", 5.8], ["hit", S(4, 1)]], "why": "o recorde preso à saca"},
 {"safe": SAFE, "id": "h-pergunta", "start": [5, 0], "trans": "cut", "bg": CREAM, "layers": [KR(), L("chart_axes", CX, 760, 1, .58), L("chart_up", CX, 760, 1, .58, anims={"reveal": [0, .7, "right"]}),
   L("chart_down", CX, 760, 1, .58, anims={"reveal": [.7, 2.2, "right", "lin"]}), T("POR QUE DEMOROU", CX, 300, 84, ESP, anims={**fin(0), "fadeout": [S(5, 1), S(5, 1, .3)]}), T("PRA BAIXAR?", CX, 410, 96, LEAF, anims={**fin(.15), "fadeout": [S(5, 1), S(5, 1, .3)]})]
   + [dict(x, anims={**x.get("anims", {}), "show": [S(5, 1), 99]}) for x in endcard(S(5, 1))],
  "camera": [[0, CX, 960, 1.0, 0], [S(5, 1), CX, 960, 1.0, 0]], "post": HOOK, "why": "gancho para o vídeo completo"},
]
