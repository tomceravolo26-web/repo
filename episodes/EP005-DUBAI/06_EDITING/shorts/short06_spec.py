import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
SUBS = subs(6)
scenes = [
 sc("a-hook", [0, 0], [L("ic_drop", CX, 520, 1, .9), T("POUCO", CX, 820, 170, SOL), T("PETRÓLEO", CX, 980, 100, AREIA)],
    [[0, CX, 960, 1.08, 0], [S(1, 0), CX, 960, 1.0, 0]], [["drop", 0]], "gancho no 1º quadro"),
 sc("b-4", [1, 0], [Lb("reservas de petróleo do país", CX, 360, 50, LILAS, anims=fin(W(1, 0, "reservas"))), L("dots", CX, 560, 1, .8, anims=wipe(W(1, 0, "reservas"), .6)),
    T("≈ 4%", CX, 760, 200, SOL, anims=popin(W(1, 0, "quatro"))), Lb("eram de Dubai", CX, 900, 52, anims=fin(W(1, 0, "emirado", 1.5))), SRC("Fonte: MEED (abr/2015)")] + skyline("sk_vila"),
    None, [["hit", W(1, 0, "quatro")]], "a fatia de Dubai"),
 sc("c-pico", [2, 0], [T("1991", CX, 360, 120, AREIA, anims=popin(S(2, 0, .2))), T("410 MIL", CX, 560, 150, SOL, anims=popin(W(2, 0, "pico", .6))),
    Lb("barris por dia (pico)", CX, 690, 52, anims=fin(W(2, 0, "pico", .8))), L("arrow_d", CX, 900, 1, .6, anims=up(W(2, 1, "caiu"), .4)), SRC("Fontes: Gulf News; MEED")] + skyline("sk_vila"),
    None, [["riser", S(2, 0)], ["hit", W(2, 0, "barris")], ["drop", W(2, 1, "caiu")]], "o pico e a queda"),
 sc("d-virada", [3, 0], [L("ic_drop", 330, 420, 1, .5), L("arrow_r", CX, 420, 1, .35), L("ic_coin", 760, 420, 1, .5, anims=popin(W(3, 0, "dinheiro"))),
    Lb("porto", CX, 640, 58, SOL, anims=fin(W(3, 0, "porto"))), Lb("zona franca", CX, 720, 58, SOL, anims=fin(W(3, 0, "franca"))), Lb("aeroporto", CX, 800, 58, SOL, anims=fin(W(3, 0, "aeroporto")))] + skyline("sk_vila", "sk_porto", "sk_torres", t=W(3, 0, "aeroporto")),
    None, [["tick", W(3, 0, "porto")], ["tick", W(3, 0, "franca")], ["bell", W(3, 0, "aeroporto")]], "a virada"),
 sc("e-fim", [4, 0], endcard(4, 0, .1), None, [["whoosh", S(4, 0)]], "convite"),
]
finalize(scenes)
