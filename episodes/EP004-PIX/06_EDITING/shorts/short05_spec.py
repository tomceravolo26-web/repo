import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
SUBS = subs(5)
scenes = [
 sc("a-hook", [0, 0], [L("ic_dir", CX, 520, 1, 1.0), T("1 BILHÃO", CX, 830, 130, AMB), T("DE CHAVES", CX, 980, 100, GELO), L("ic_central", CX, 300, 1, .5, anims=popin(S(0, 1)))],
    [[0, CX, 960, 1.08, 0], [S(1, 0), CX, 960, 1.0, 0]], [["hit", 0], ["bell", S(0, 1)]], "gancho no 1º quadro"),
 sc("b-numeros", [1, 0], [M("fim de 2025", CX, 320, 54, CINZA, anims=fin(0)), C(num(0, "", " mi"), 920, W(1, 0, "novecentos", -.3), W(1, 0, "chaves"), CX, 500, 150, GELO),
    L("arrow_d", CX, 720, 1, .6, anims=up(S(1, 1), .4)), M("2026", CX, 880, 54, CINZA, anims=fin(S(1, 1))), T("+ DE 1 BILHÃO", CX, 1020, 100, CIA, anims=popin(W(1, 1, "bilhão")))],
    None, [["tick", W(1, 0, "novecentos")], ["hit", W(1, 1, "bilhão")]], "os números"),
 sc("c-consulta", [2, 0], [L("ic_bank", 260, 420, 1, .5, anims=wipe(0, .3)), L("arrow_r_c", CX, 420, 1, .45, anims=wipe(W(2, 0, "consulta"), .4)), L("ic_dir", 820, 420, 1, .5, anims=popin(W(2, 0, "diretório"))),
    L("panel", CX, 860, 1, .8, anims=fin(S(2, 1))), M("PARA: Maria S.", CX, 800, 56, GELO, anims=wipe(W(2, 1, "nome"), .4)), M("banco: B", CX, 900, 52, AMB, anims=wipe(W(2, 1, "banco"), .4))],
    [[0, CX, 960, 1.04, 0], [S(2, 1), CX, 960, 1.0, 0]], [["whoosh", W(2, 0, "consulta")], ["tick", W(2, 1, "nome")]], "a consulta devolve o nome"),
 sc("d-2s", [3, 0], [L("ic_clock", CX, 460, 1, .8, anims=popin(0)), M("< 2 s", CX, 820, 200, AMB, anims=popin(.2)), Lb("em 99% das consultas", CX, 990, 48, anims=fin(W(3, 0, "noventa")))],
    None, [["bell", W(3, 0, "segundos")]], "a meta de tempo"),
 sc("e-fim", [4, 0], endcard(4, 0, .1), None, [["whoosh", S(4, 0)]], "convite"),
]
finalize(scenes)
