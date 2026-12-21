import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
SUBS = subs(7)
scenes = [
 sc("a-hook", [0, 0], [L("ic_cell_new", CX, 480, 1, 1.0), T("CELULAR NOVO?", CX, 820, 96, GELO), M("LIMITE R$ 200", CX, 990, 84, AMB, anims=popin(W(0, 1, "duzentos")))],
    [[0, CX, 960, 1.08, 0], [S(1, 0), CX, 960, 1.0, 0]], [["tick", 0], ["hit", W(0, 1, "duzentos")]], "gancho no 1º quadro"),
 sc("b-regra", [1, 0], [M("desde nov/2024", CX, 300, 56, CINZA, anims=fin(0)), Lb("aparelho não cadastrado", CX, 420, 50, anims=fin(W(1, 0, "aparelho"))),
    M("R$ 200", CX, 640, 130, AMB, anims=popin(W(1, 0, "duzentos"))), Lb("por Pix", CX, 760, 48, anims=fin(W(1, 0, "transação"))),
    M("R$ 1.000", CX, 940, 130, AMB, anims=popin(W(1, 0, "dia", -.7))), Lb("por dia", CX, 1060, 48, anims=fin(W(1, 0, "dia")))],
    None, [["tick", W(1, 0, "duzentos")], ["tick", W(1, 0, "mil")]], "a regra"),
 sc("c-golpe", [2, 0], [L("ic_alert", CX, 520, 1, 1.0, anims=popin(W(2, 0, "golpe"))), T("O MOTIVO: GOLPE", CX, 800, 84, VERM, anims=wipe(W(2, 0, "golpe"), .4)),
    Lb("velocidade atrai golpista", CX, 960, 48, anims=fin(W(2, 1, "golpista")))], None, [["hit", W(2, 0, "golpe")]], "o porquê"),
 sc("d-med", [3, 0], [L("ic_shield", CX, 520, 1, .9, anims=popin(W(3, 0, "devolução"))), T("DEVOLUÇÃO", CX, 820, 96, CIA, anims=wipe(W(3, 0, "devolução"), .4)),
    T("ESPECIAL", CX, 940, 96, CIA, anims=wipe(W(3, 0, "especial"), .4)), Lb("para tentar recuperar o dinheiro", CX, 1070, 44, anims=fin(W(3, 0, "recuperar")))],
    None, [["bell", W(3, 0, "devolução")]], "o mecanismo de devolução"),
 sc("e-fim", [4, 0], endcard(4, 0, .1), None, [["whoosh", S(4, 0)]], "convite"),
]
finalize(scenes)
