import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
SUBS = subs(4)
scenes = [
 sc("a-hook", [0, 0], [L("plane_small", CX, 340, 1, 1.2), L("plane_small", CX, 530, 1, 1.2), Lb("2 aviões alugados", CX, 660, 56),
    T("US$ 10 MI", CX, 860, 140, SOL)],
    [[0, CX, 960, 1.08, 0], [S(1, 0), CX, 960, 1.0, 0]], [["riser", 0], ["hit", W(0, 0, "milhões")]], "gancho no 1º quadro"),
 sc("b-1985", [1, 0], [T("1º VOO", CX, 420, 110, AREIA, anims=wipe(.1, .4)), T("OUT/1985", CX, 600, 120, SOL, anims=popin(W(1, 0, "oitenta"))),
    L("ic_plane", CX, 860, 1, .5, anims=travel(.2, S(1, 0, 4.0), -250, 80)), SRC("Fonte: The National (out/2025)")] + skyline("sk_vila", "sk_porto"),
    None, [["whoosh", W(1, 0, "voo")], ["bell", W(1, 0, "oitenta")]], "o começo"),
 sc("c-hoje", [2, 0], [T("≈ 270 AVIÕES", CX, 360, 100, AREIA, anims=popin(W(2, 0, "setenta"))),
    C(num(1, "", " mi"), 92.3, S(2, 1, .3), W(2, 1, "passageiros"), CX, 640, 170, SOL), Lb("de passageiros em 2024", CX, 790, 50, anims=fin(W(2, 1, "passageiros")))] + skyline("sk_vila", "sk_porto", "sk_torres"),
    None, [["tick", W(2, 0, "setenta")], ["hit", W(2, 1, "passageiros")]], "frota e passageiros"),
 sc("d-n1", [3, 0], [T("Nº 1", CX, 460, 220, SOL, anims=popin(W(3, 0, "movimentado"))), Lb("em voos internacionais", CX, 660, 54, anims=fin(W(3, 0, "internacionais"))),
    Lb("desde 2014", CX, 740, 50, LILAS, anims=fin(W(3, 0, "catorze"))), SRC("Fonte: Dubai Media Office (jan/2025)")] + skyline("sk_vila", "sk_porto", "sk_torres", "sk_alta"),
    None, [["hit", W(3, 0, "movimentado")]], "o ranking"),
 sc("e-fim", [4, 0], endcard(4, 0, .1), None, [["whoosh", S(4, 0)]], "convite"),
]
finalize(scenes)
