import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
SUBS = subs(1)
scenes = [
 sc("a-hook", [0, 0], [M("00,0 s", CX, 300, 90, AMB), T("UM PIX", CX, 470, 130, CIA), T("4 PARADAS", CX, 640, 120, GELO, anims=popin(W(0, 1, "quatro"))),
    L("line_h_dim", CX, 900, 1, .5), L("line_h", CX, 900, 1, .5, anims=wipe(0, 2.5))] + [L("station_on", 140 + i * 267, 900, 1, .7, anims=popin(W(0, 1, "quatro") + i * .2)) for i in range(4)],
    [[0, CX, 960, 1.08, 0], [S(1, 0), CX, 960, 1.0, 0]], [["tick", 0], ["hit", W(0, 1, "quatro")]], "gancho no 1º quadro: 4 paradas"),
 sc("b-paradas", [1, 0], vline([(330, "diretório de chaves", S(1, 0, .2)), (600, "rede fechada → SPI", S(2, 0, .2)), (870, "banco de quem recebe", S(3, 0, .2)), (1140, "troca no Banco Central", S(3, 1, .2))], 220) +
    [L("ic_dir", 945, 330, 1, .28, anims=popin(W(1, 0, "diretório"))), L("ic_msg", 945, 600, 1, .28, anims=popin(W(2, 0, "rede"))),
     L("check", 945, 870, 1, .28, anims=popin(W(3, 0, "confirma"))), L("ic_receipt", 945, 1140, 1, .25, anims=popin(W(3, 1, "comprovante")))],
    [[0, CX, 960, 1.06, 0], [S(2, 0), CX, 960, 1.03, 0], [S(3, 0), CX, 960, 1.0, 0]],
    [["tick", S(1, 0, .2)], ["tick", S(2, 0, .2)], ["tick", S(3, 0, .2)], ["bell", S(3, 1, .2)]], "as 4 paradas numa linha vertical"),
 sc("c-fim", [4, 0], endcard(4, 0, .1), None, [["whoosh", S(4, 0)]], "convite para o longo"),
]
finalize(scenes)
