import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
SUBS = subs(3)
scenes = [
 sc("a-hook", [0, 0], [T("O QUE É", CX, 330, 120), T("SAF?", CX, 520, 220, AMA), L("circle_mark", CX, 530, 1, .9, anims=draw(.1, .4)), Lb("em 40 segundos", CX, 760, 56, anims=fin(.3))],
    [[0, CX, 960, 1.08, 0], [S(1, 0), CX, 960, 1.0, 0]], [["hit", 0]], "gancho no 1º quadro"),
 sc("b-lei", [1, 0], [L("ic_contract", CX, 560, 1, 1.0, anims=draw(.05, .6)), T("LEI 14.193", CX, 860, 100, anims=draw(W(1, 0, "lei"), .5)), Lb("agosto de 2021", CX, 970, 46, AMA, anims=fin(W(1, 0, "agosto")))],
    None, [["paper", .05], ["bell", W(1, 0, "lei")]], "a lei"),
 sc("c-empresa", [2, 0], [L("ic_assoc", 300, 500, 1, .6, anims=draw(.05, .4)), L("arrow_r", CX, 500, 1, .5, anims=draw(W(2, 0, "passa"), .4)), L("ic_company", 800, 500, 1, .6, anims=draw(W(2, 0, "empresa", -.2), .4)),
    Lb("elenco", CX, 800, 50, anims=popin(W(2, 0, "elenco"))), Lb("base", CX, 900, 50, anims=popin(W(2, 0, "base"))), Lb("contratos", CX, 1000, 50, anims=popin(W(2, 0, "contratos")))],
    None, [["whoosh", W(2, 0, "passa")], ["tick", W(2, 0, "elenco")], ["tick", W(2, 0, "base")], ["tick", W(2, 0, "contratos")]], "o mecanismo"),
 sc("d-acoes", [3, 0], [L("ic_coins", CX, 520, 1, 1.0, anims=popin(S(3, 0, .2))), T("AÇÕES", CX, 820, 110, AMA, anims=fin(W(3, 0, "ações"))),
    L("arrow_d", CX, 960, 1, .5, anims=up(W(3, 1, "vendidas"), .4)), L("ic_bag", CX, 1080, 1, .5, anims=popin(W(3, 1, "investidor"))), Lb("investidor", CX, 1180, 44, AMA, anims=fin(W(3, 1, "investidor")))],
    None, [["bell", W(3, 1, "investidor")]], "as ações"),
 sc("e-socio", [4, 0], [L("ic_assoc", CX, 560, 1, .9, anims=draw(.05, .5)), Lb("continua como sócio", CX, 800, 52, anims=fin(.3))] + endcard(4, 1),
    None, [["whoosh", S(4, 1)]], "o clube antigo e o convite"),
]
finalize(scenes)
