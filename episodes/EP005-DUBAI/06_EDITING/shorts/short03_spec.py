import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
SUBS = subs(3)
scenes = [
 sc("a-hook", [0, 0], [T("19", CX, 480, 300, SOL), T("EMPRESAS", CX, 700, 110, AREIA), Lb("zona franca de Dubai · 1985", CX, 860, 48, anims=fin(W(0, 1, "oitenta"))),
    L("ic_box", CX, 1060, 1, .5, anims=popin(W(0, 1, "zona")))],
    [[0, CX, 960, 1.08, 0], [S(1, 0), CX, 960, 1.0, 0]], [["riser", 0], ["bell", W(0, 1, "zona")]], "gancho no 1º quadro"),
 sc("b-porto", [1, 0], [L("ic_crane", 380, 560, 1, .55, anims=up(0, .5)), L("ic_ship", 700, 760, 1, .45, anims=travel(.1, 2.5, -200)),
    T("JEBEL ALI", CX, 330, 100, AREIA, anims=wipe(W(1, 0, "Jebel"), .4)), Lb("o maior porto artificial", CX, 960, 50, SOL, anims=fin(W(1, 0, "maior"))),
    Lb("do mundo, quando abriu", CX, 1030, 50, SOL, anims=fin(W(1, 0, "mundo"))), SRC("Fonte: Gulf News (2019)")] + skyline("sk_vila", "sk_porto"),
    None, [["bell", W(1, 0, "Jebel")], ["tick", W(1, 0, "maior")]], "o porto ao lado"),
 sc("c-11mil", [2, 0], [C(num(0, "+ de ", ""), 11000, .2, W(2, 0, "empresas"), CX, 520, 150, SOL), Lb("empresas", CX, 660, 56, anims=fin(W(2, 0, "empresas"))),
    T("157 PAÍSES", CX, 860, 100, AREIA, anims=popin(W(2, 0, "países")))] + skyline("sk_vila", "sk_porto", "sk_torres"),
    None, [["hit", W(2, 0, "empresas")], ["tick", W(2, 0, "países")]], "o tamanho de hoje (número fixo no fim)"),
 sc("d-36", [3, 0], [T("PORTO + ZONA FRANCA", CX, 380, 70, AREIA, anims=wipe(W(3, 0, "porto"), .5)), T("36%", CX, 640, 240, SOL, anims=popin(W(3, 0, "seis"))),
    Lb("do PIB de Dubai", CX, 820, 56, anims=fin(W(3, 0, "PIB"))), SRC("Fonte: Dubai Media Office (mai/2025)")] + skyline("sk_vila", "sk_porto", "sk_torres"),
    None, [["hit", W(3, 0, "seis")]], "o peso no PIB"),
 sc("e-fim", [4, 0], endcard(4, 0, .1), None, [["whoosh", S(4, 0)]], "convite"),
]
finalize(scenes)
