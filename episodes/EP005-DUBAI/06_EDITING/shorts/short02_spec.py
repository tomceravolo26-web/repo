import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
SUBS = subs(2)
scenes = [
 sc("a-hook", [0, 0], [T("ANTES DO", CX, 330, 100, AREIA), T("PETRÓLEO", CX, 450, 120, SOL), L("ic_pearl", CX, 720, 1, .9),
    T("PÉROLA", CX, 950, 110, AREIA)],
    [[0, CX, 960, 1.08, 0], [S(1, 0), CX, 960, 1.0, 0]], [["riser", 0], ["bell", W(0, 0, "pérola")]], "gancho no 1º quadro"),
 sc("b-barcos", [1, 0], [L("ic_dhow", CX, 520, 1, .8, anims=travel(0, S(1, 1), -200)), Lb("Golfo", CX, 330, 52, LILAS, anims=fin(W(1, 0, "Golfo"))),
    Lb("anos 20 e 30", CX, 760, 60, SOL, anims=fin(W(1, 1, "vinte"))), L("arrow_d", CX, 950, 1, .6, anims=up(W(1, 1, "desabou"), .4))] + skyline("sk_vila"),
    [[0, CX, 960, 1.05, 0], [S(1, 1), CX, 960, 1.0, 0]], [["whoosh", 0], ["drop", W(1, 1, "desabou")]], "os barcos e a queda"),
 sc("c-causas", [2, 0], [Lb("Japão:", CX, 360, 58, anims=fin(W(2, 0, "Japão"))), Lb("pérola cultivada", CX, 430, 58, anims=fin(W(2, 0, "cultivar"))),
    Lb("Grande Depressão", CX, 600, 58, anims=fin(W(2, 0, "Depressão"))), T("A RENDA SUMIU", CX, 850, 100, ROSA, anims=wipe(S(2, 1), .4))] + skyline("sk_vila"),
    None, [["tick", W(2, 0, "Japão")], ["tick", W(2, 0, "Depressão")], ["hit", W(2, 1, "sumiu")]], "as duas causas"),
 sc("d-creek", [3, 0], [L("ic_creek", CX, 600, 1, .6, anims=wipe(0, .6)), T("O CREEK", CX, 360, 110, AREIA, anims=wipe(W(3, 0, "Creek"), .4)),
    Lb("dragado no fim dos anos 50", CX, 760, 46, SOL, anims=fin(W(3, 0, "dragar"))), T("A APOSTA: COMÉRCIO", CX, 940, 76, SOL, anims=wipe(W(3, 1, "comércio", -.2), .4))] + skyline("sk_vila"),
    [[0, CX, 960, 1.04, 0], [S(3, 1), CX, 960, 1.0, 0]], [["bell", W(3, 0, "dragar")], ["hit", W(3, 1, "comércio")]], "a resposta de Dubai"),
 sc("e-fim", [4, 0], endcard(4, 0, .1), None, [["whoosh", S(4, 0)]], "convite"),
]
finalize(scenes)
