import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
SUBS = subs(7)
scenes = [
 sc("a-hook", [0, 0], [T("1881", CX, 420, 180, SOL), Lb("menos de", CX, 600, 56), T("12 MIL", CX, 720, 150, AREIA), Lb("moradores", CX, 840, 56)] + skyline("sk_vila"),
    [[0, CX, 960, 1.08, 0], [S(1, 0), CX, 960, 1.0, 0]], [["riser", 0], ["bell", W(0, 0, "moradores")]], "gancho no 1º quadro"),
 sc("b-2025", [1, 0], [T("2025", CX, 400, 160, SOL, anims=popin(.05)), T("4,58 MI", CX, 620, 170, AREIA, anims=popin(S(1, 0, 1.0))), Lb("moradores", CX, 760, 56, anims=fin(S(1, 0, 1.2))),
    SRC("Fonte: Dubai Statistics Center, via Gulf News")] + skyline("sk_vila", "sk_porto", "sk_torres", "sk_alta", t=S(1, 0, .3)),
    None, [["hit", W(1, 0, "milhões")]], "o salto"),
 sc("c-1-ano", [2, 0], [Lb("só em 2025", CX, 360, 58, LILAS, anims=fin(.1)), T("+332 MIL", CX, 560, 160, SOL, anims=popin(S(2, 0, 1.2))),
    Lb("moradores", CX, 700, 56, anims=fin(S(2, 0, 1.4))), T("+7,5%", CX, 880, 130, AREIA, anims=popin(W(2, 1, "cinco")))] + skyline("sk_vila", "sk_porto", "sk_torres", "sk_alta"),
    None, [["hit", W(2, 0, "moradores")], ["tick", W(2, 1, "cinco")]], "o crescimento de um ano"),
 sc("d-2033", [3, 0], [L("arrow_u", CX, 470, 1, .6, anims=up(W(3, 0, "dobrar"), .5)), T("DOBRAR A ECONOMIA", CX, 700, 76, SOL, anims=wipe(W(3, 0, "dobrar"), .5)),
    T("ATÉ 2033", CX, 840, 110, AREIA, anims=popin(W(3, 0, "economia"))), SRC("Fonte: Governo de Dubai (plano D33)")] + skyline("sk_vila", "sk_porto", "sk_torres", "sk_alta"),
    None, [["bell", W(3, 0, "dobrar")]], "a meta"),
 sc("e-fim", [4, 0], endcard(4, 0, .1), None, [["whoosh", S(4, 0)]], "convite"),
]
finalize(scenes)
