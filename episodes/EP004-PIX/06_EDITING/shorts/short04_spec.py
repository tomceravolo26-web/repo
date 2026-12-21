import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
SUBS = subs(4)
scenes = [
 sc("a-hook", [0, 0], [M("R$ 0,00", CX, 380, 150, CIA), Lb("para você", CX, 520, 50), T("MAS ALGUÉM", CX, 820, 104, AMB, anims=popin(S(0, 1))), T("PAGA", CX, 960, 130, AMB, anims=popin(W(0, 1, "paga")))],
    [[0, CX, 960, 1.08, 0], [S(1, 0), CX, 960, 1.0, 0]], [["tick", 0], ["hit", W(0, 1, "paga")]], "gancho no 1º quadro"),
 sc("b-regra", [1, 0], [L("ic_people", CX, 480, 1, .9, anims=wipe(0, .4)), Lb("pessoa física", CX, 640, 50, anims=fin(.2)), M("desde 2020", CX, 800, 70, AMB, anims=fin(W(1, 0, "lançamento"))),
    Lb("regra geral do Banco Central", CX, 920, 44, CIA, anims=fin(W(1, 0, "regra")))], None, [["tick", W(1, 0, "regra")]], "a regra"),
 sc("c-tarifa", [2, 0], [L("ic_bank", CX, 380, 1, .8, anims=popin(W(2, 0, "bancos"))), Lb("os bancos pagam", CX, 540, 54, anims=fin(W(2, 0, "bancos"))),
    M("R$ 0,01", CX, 800, 150, AMB, anims=popin(W(2, 1, "centavo"))), Lb("a cada 10 Pix recebidos", CX, 950, 48, anims=fin(W(2, 1, "dez"))), Lb("tarifa do Banco Central", CX, 1040, 40, CINZA, anims=fin(W(2, 1, "tarifa")))],
    [[0, CX, 960, 1.02, 0], [S(2, 1), CX, 960, 1.0, 0]], [["tick", W(2, 0, "bancos")], ["bell", W(2, 1, "centavo")]], "1 centavo a cada 10"),
 sc("d-80bi", [3, 0], [C(num(0, "≈ ", ""), 80, S(3, 0, .2), W(3, 0, "bilhões"), CX, 560, 220, AMB), Lb("bilhões de Pix em 2025", CX, 740, 50, anims=fin(W(3, 0, "bilhões")))],
    None, [["bell", W(3, 0, "bilhões")]], "a escala"),
 sc("e-fim", [4, 0], endcard(4, 0, .1), None, [["whoosh", S(4, 0)]], "convite"),
]
finalize(scenes)
