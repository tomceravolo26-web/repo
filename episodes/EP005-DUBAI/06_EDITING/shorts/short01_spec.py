import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
SUBS = subs(1)
scenes = [
 sc("a-hook", [0, 0], [T("+ DE 95%", CX, 380, 170, SOL), Lb("da economia de Dubai", CX, 540, 52), T("NÃO É PETRÓLEO", CX, 680, 92, AREIA),
    L("ic_drop", CX, 920, 1, .6), L("cross", CX, 920, 1, .6), SRC("Fonte: Governo de Dubai (dubai.ae)")],
    [[0, CX, 960, 1.08, 0], [S(1, 0), CX, 960, 1.0, 0]], [["riser", 0], ["hit", W(0, 0, "petróleo")]], "gancho no 1º quadro: o número que derruba a resposta óbvia"),
 sc("b-porto", [1, 0], [T("DE ONDE VEM?", CX, 330, 100, AREIA, anims=wipe(0, .4)), T("1", 200, 560, 120, SOL, anims=popin(W(1, 2, "Primeiro"))),
    L("ic_crane", 620, 640, 1, .55, anims=up(W(1, 2, "porto"), .5)), Lb("porto de Jebel Ali · 1979", CX, 880, 46, anims=fin(W(1, 2, "Jebel")))] + skyline("sk_vila", "sk_porto", t=W(1, 2, "porto")),
    [[0, CX, 960, 1.05, 0], [S(1, 2), CX, 960, 1.0, 0]], [["tick", W(1, 2, "Primeiro")], ["bell", W(1, 2, "Jebel")]], "1ª peça: o porto"),
 sc("c-zona-aviao", [2, 0], [T("2", 200, 380, 120, SOL, anims=popin(S(2, 0))), L("ic_box", 620, 380, 1, .55, anims=popin(W(2, 0, "zona"))), Lb("zona franca", 620, 520, 46, anims=fin(W(2, 0, "franca"))),
    T("3", 200, 720, 120, SOL, anims=popin(S(2, 1))), L("ic_plane", 620, 720, 1, .5, anims=popin(W(2, 1, "aérea"))), Lb("avião + aeroporto", 620, 860, 46, anims=fin(W(2, 1, "aeroporto")))] + skyline("sk_vila", "sk_porto", "sk_torres", t=W(2, 1, "passagem")),
    [[0, CX, 960, 1.04, 0], [S(2, 1), CX, 960, 1.0, 0]], [["tick", W(2, 0, "zona")], ["tick", W(2, 1, "aérea")]], "2ª e 3ª peças"),
 sc("d-comercio", [3, 0], [T("COMÉRCIO", CX, 420, 120, AREIA, anims=wipe(W(3, 0, "comércio"), .4)), T("≈ 1/4", CX, 640, 200, SOL, anims=popin(W(3, 0, "quarto"))),
    Lb("da economia de Dubai", CX, 800, 48, anims=fin(W(3, 0, "economia"))), SRC("Fonte: Dubai Statistics Center (2024–2025)")] + skyline("sk_vila", "sk_porto", "sk_torres", "sk_alta"),
    None, [["hit", W(3, 0, "quarto")]], "o tamanho do comércio hoje"),
 sc("e-fim", [4, 0], endcard(4, 0, .1), None, [["whoosh", S(4, 0)]], "convite para o longo"),
]
finalize(scenes)
