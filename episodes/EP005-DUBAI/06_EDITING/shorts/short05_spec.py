import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
SUBS = subs(5)
scenes = [
 sc("a-hook", [0, 0], [T("2009", CX, 420, 220, ROSA), L("ic_vault_crack", CX, 760, 1, .6), Lb("Dubai precisou de ajuda", CX, 980, 56, anims=fin(W(0, 0, "ajuda")))],
    [[0, CX, 960, 1.08, 0], [S(1, 0), CX, 960, 1.0, 0]], [["drop", 0], ["tick", W(0, 0, "vizinho")]], "gancho no 1º quadro"),
 sc("b-26bi", [1, 0], [Lb("novembro · Dubai World", CX, 360, 54, LILAS, anims=fin(W(1, 0, "World"))), T("PEDIU PRA ADIAR", CX, 520, 90, ROSA, anims=wipe(W(1, 0, "adiar"), .4)),
    T("US$ 26 BI", CX, 740, 170, SOL, anims=popin(W(1, 0, "bilhões"))), Lb("em dívidas", CX, 880, 54, anims=fin(W(1, 0, "dívidas")))] + skyline("sk_vila", "sk_porto", "sk_torres"),
    None, [["hit", W(1, 0, "bilhões")]], "o pedido"),
 sc("c-abu-dhabi", [2, 0], [L("ic_hands", CX, 420, 1, .6, anims=popin(.1)), Lb("Abu Dhabi, a capital", CX, 560, 54, anims=fin(W(2, 0, "capital"))),
    T("US$ 10 BI", CX, 720, 150, SOL, anims=popin(W(2, 0, "bilhões"))), Lb("US$ 4,1 bi: título que", CX, 900, 46, anims=fin(S(2, 1))),
    Lb("vencia naquele dia", CX, 960, 46, anims=fin(W(2, 1, "vencia"))), SRC("Fonte: Al Jazeera (14/12/2009)")] + skyline("sk_vila", "sk_porto", "sk_torres"),
    [[0, CX, 960, 1.04, 0], [S(2, 1), CX, 960, 1.0, 0]], [["tick", W(2, 0, "Abu")], ["hit", W(2, 0, "bilhões")]], "o socorro"),
 sc("d-risco", [3, 0], [T("NÃO QUEBROU.", CX, 500, 100, AREIA, anims=wipe(W(3, 0, "quebrou"), .4)), T("MAS TINHA", CX, 700, 96, ROSA, anims=wipe(S(3, 1), .4)),
    T("RISCO.", CX, 820, 120, ROSA, anims=popin(S(3, 1, .7)))] + skyline("sk_vila", "sk_porto", "sk_torres"),
    None, [["hit", W(3, 1, "risco")]], "a lição"),
 sc("e-fim", [4, 0], endcard(4, 0, .1), None, [["whoosh", S(4, 0)]], "convite"),
]
finalize(scenes)
