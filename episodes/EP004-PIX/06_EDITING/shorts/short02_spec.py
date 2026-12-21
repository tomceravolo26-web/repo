import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
SUBS = subs(2)
scenes = [
 sc("a-hook", [0, 0], [T("SEU DINHEIRO", CX, 330, 104, GELO), T("NÃO VIAJA", CX, 470, 120, AMB), L("ic_coin", CX, 900, 1, 1.0, anims={"pulse": [0, 1.2]}), L("cross", CX, 900, 1e9, .9, anims=popin(W(0, 0, "nenhum")))],
    [[0, CX, 960, 1.08, 0], [S(1, 0), CX, 960, 1.0, 0]], [["hit", 0], ["drop", W(0, 0, "nenhum")]], "gancho no 1º quadro: contraintuitivo"),
 sc("b-conta-bc", [1, 0], [L("ic_central", CX, 560, 1, .8, anims=wipe(0, .5)), L("ic_vault", 330, 880, 1, .55, anims=popin(W(1, 0, "conta"))), L("ic_vault", 750, 880, 1, .55, anims=popin(W(1, 0, "conta", .2))),
    Lb("banco A", 330, 1080, 44, anims=fin(W(1, 0, "conta"))), Lb("banco B", 750, 1080, 44, anims=fin(W(1, 0, "conta", .2))), Lb("cada um tem conta no Banco Central", CX, 260, 42, CIA, anims=fin(W(1, 0, "Central")))],
    None, [["tick", W(1, 0, "conta")]], "os bancos têm conta no BC"),
 sc("c-lancamentos", [2, 0], [L("ledger_minus", CX, 400, 1, .6, anims=wipe(0, .4)), M("− R$ 50", CX, 300, 70, VERM, anims=popin(W(2, 0, "tira"))),
    L("ledger_plus", CX, 860, 1, .6, anims=wipe(W(2, 0, "coloca"), .4)), M("+ R$ 50", CX, 760, 70, CIA, anims=popin(W(2, 0, "recebe"))),
    L("ic_coin", CX, 860, 1e9, .4, anims={"slide": [W(2, 0, "coloca", -.2), W(2, 0, "recebe"), 0, -460], "fade": [W(2, 0, "tira"), W(2, 0, "tira", .2)]}),
    T("2 LANÇAMENTOS", CX, 1170, 80, AMB, z=1e9, anims=wipe(W(2, 1, "dois"), .4))],
    [[0, CX, 960, 1.02, 0], [S(2, 1), CX, 960, 1.0, 0]], [["drop", W(2, 0, "tira")], ["bell", W(2, 0, "recebe")], ["tick", W(2, 1, "dois")]], "menos de um lado, mais do outro"),
 sc("d-irrevogavel", [3, 0], [Lb("um Pix por vez · na hora", CX, 300, 50, anims=fin(0))] + [L("pulse", 200 + i * 170, 480, 1, .55, anims=popin(S(3, 0, .2) + i * .3)) for i in range(5)] +
    [L("ic_lock", CX, 820, 1, .9, anims=popin(W(3, 1, "irrevogável", -.2))), T("IRREVOGÁVEL", CX, 1080, 96, CIA, anims=wipe(W(3, 1, "irrevogável"), .4))],
    None, [["tick", S(3, 0, .2)], ["hit", W(3, 1, "irrevogável")]], "liquidação um a um, sem volta"),
 sc("e-fim", [4, 0], endcard(4, 0, .1), None, [["whoosh", S(4, 0)]], "convite"),
]
finalize(scenes)
