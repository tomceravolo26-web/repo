import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
SUBS = subs(6)
scenes = [
 sc("a-hook", [0, 0], [M("1 DIA", CX, 330, 110, GELO), M("≈ 320 mi", CX, 620, 150, AMB), T("DE PIX", CX, 820, 110, CIA)],
    [[0, CX, 960, 1.08, 0], [S(1, 0), CX, 960, 1.0, 0]], [["riser", 0], ["hit", W(0, 0, "milhões")]], "gancho no 1º quadro"),
 sc("b-recordes", [1, 0], [L("hbar_c", CX, 420, 1, .9, sx=.9, anims=wipe(0, .5)), M("nov/2026  ≈ 320 mi", CX, 330, 50, CIA, anims=fin(.2)),
    L("hbar_a", CX, 700, 1, .9, sx=.88, anims=wipe(S(1, 1), .5)), M("dez/2025  313 mi", CX, 610, 50, AMB, anims=fin(W(1, 1, "trezentos"))), Lb("recordes de um dia", CX, 880, 48, anims=fin(S(1, 1, .4)))],
    None, [["tick", 0], ["tick", W(1, 1, "trezentos")]], "os dois recordes"),
 sc("c-valor", [2, 0], [Lb("em valor", CX, 320, 54, CINZA, anims=fin(0)), M("19/12/2025", CX, 460, 64, GELO, anims=fin(.2)),
    C(num(0, "R$ ", " bi"), 193, S(2, 0, .5), W(2, 0, "reais"), CX, 720, 140, AMB), Lb("em um único dia (mais de)", CX, 880, 46, anims=fin(W(2, 0, "reais")))],
    None, [["bell", W(2, 0, "reais")]], "o maior dia em valor"),
 sc("d-99", [3, 0], [L("ic_server", CX, 430, 1, .8, anims=wipe(0, .4)), Lb("não pode parar", CX, 640, 52, anims=fin(W(3, 0, "parar"))),
    C(num(2, "", "%"), 99.98, W(3, 1, "noventa", -.3), W(3, 1, "tempo"), CX, 860, 150, CIA, frm=90), Lb("disponível · dez/2025", CX, 1000, 44, anims=fin(W(3, 1, "disponível")))],
    None, [["bell", W(3, 1, "tempo")]], "disponibilidade"),
 sc("e-fim", [4, 0], endcard(4, 0, .1), None, [["whoosh", S(4, 0)]], "convite"),
]
finalize(scenes)
