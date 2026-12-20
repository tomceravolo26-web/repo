import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
SUBS = subs(5)
scenes = [
 sc("a-hook", [0, 0], [T("R$ 913 MI", CX, 360, 150, AMA), T("...SERÁ?", CX, 540, 120, VERM, anims=popin(W(0, 1, "exatamente"))), L("ic_bag", CX, 900, 1, .9, anims={"pop": [0, .4]})],
    [[0, CX, 960, 1.08, 0], [S(1, 0), CX, 960, 1.0, 0]], [["hit", 0], ["hit", W(0, 1, "exatamente")]], "gancho no 1º quadro"),
 sc("b-galo", [1, 0], [T("ATLÉTICO-MG", CX, 300, 100, anims=draw(W(1, 0, "Atlético", -.3), .5)), Lb("Galo Holding · 2023", CX, 410, 48, AMA, anims=fin(W(1, 0, "Galo"))),
    L("pie_75", CX, 760, 1, .9, anims=draw(W(1, 0, "setenta"), .5)), Lb("75% da SAF", CX, 1020, 54, AMA, anims=fin(W(1, 0, "setenta")))], None, [["paper", .05], ["tick", W(1, 0, "setenta")]], "quem comprou"),
 sc("c-barras", [2, 0], [L("bar_frame", CX, 760, 1, .85, anims=draw(.05, .5)), L("bar_y", 380, 747, 1, .65, anims=up(W(2, 1, "seiscentos", -.3), .6)), Lb("R$ 600 mi", 380, 500, 50, AMA, anims=fin(W(2, 1, "seiscentos"))),
    Lb("dinheiro novo", 380, 990, 40, AMA, anims=fin(W(2, 1, "novo"))), Lb("anunciado: R$ 913 mi", CX, 330, 46, CINZA, anims=fin(W(2, 0, "novecentos")))], None, [["bell", W(2, 0, "novecentos")], ["tick", W(2, 1, "seiscentos")]], "o que era dinheiro novo"),
 sc("d-resto", [3, 0], [L("bar_frame", CX, 760, 1, .85), L("bar_y", 380, 747, 1, .65), Lb("R$ 600 mi", 380, 500, 50, AMA), L("bar_b", 720, 747, 1, .65, anims=up(.1, .6)),
    Lb("R$ 313 mi", 720, 630, 50, GIZ, anims=fin(.5)), Lb("dívida com os investidores", CX, 1100, 42, GIZ, anims=fin(W(3, 0, "investidores", -.2)))], None, [["drop", .1]], "o resto"),
 sc("e-divida", [4, 0], [L("debt_curve", CX, 560, 1, .9, anims=draw(.05, .8)), C(num(1, "R$ ", " bi"), 1.4, W(4, 0, "subiu"), W(4, 0, "bilhão", .3), CX, 860, 140, VERM, frm=1.3),
    Lb("dívida em 2024", CX, 980, 46, VERM, anims=fin(W(4, 0, "subiu")))] + endcard(4, 1), None, [["riser", .05], ["hit", W(4, 0, "subiu")], ["whoosh", S(4, 1)]], "a dívida e o convite"),
]
finalize(scenes)
