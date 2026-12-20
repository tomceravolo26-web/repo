import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
SUBS = subs(7)
scenes = [
 sc("a-hook", [0, 0], [Lb("Flamengo", CX, 300, 76), Lb("Corinthians", CX, 410, 76), Lb("São Paulo", CX, 520, 76), Lb("Palmeiras", CX, 630, 76),
    T("NÃO SÃO SAF", CX, 860, 110, VERM, anims=popin(W(0, 0, "não")))], [[0, CX, 960, 1.06, 0], [S(1, 0), CX, 960, 1.0, 0]], [["hit", 0], ["hit", W(0, 0, "não")]], "gancho no 1º quadro"),
 sc("b-cem", [1, 0], [C(num(0, "+ de ", ""), 100, .1, 1.2, CX, 420, 180, AMA), Lb("SAFs no Brasil", CX, 560, 56, anims=fin(.4))] +
    [L("ic_ball", 230 + (i % 4) * 207, 780 + (i // 4) * 160, 1, .25, anims=popin(S(1, 1, -.2) + i * .05)) for i in range(8)] + [Lb("a maioria: times pequenos", CX, 1160, 44, GIZ, z=1e9, anims=fin(W(1, 1, "pequenos")))],
    None, [["tick", .1], ["bell", 1.2]], "o tamanho"),
 sc("c-serie-a", [2, 0], [T("SÉRIE A 2026", CX, 300, 90, anims=draw(.05, .5))] + [L("ic_shield", 230 + (i % 5) * 155, 520 + (i // 5) * 150, 1, .3, opacity=1.0 if i < 12 else .5, anims=popin(.2 + i * .04)) for i in range(20)] +
    [C(num(0, "", " de 20"), 12, W(2, 0, "doze"), W(2, 0, "vinte", .3), CX, 1160, 110, AMA, z=1e9)], None, [["tick", W(2, 0, "doze")]], "12 de 20"),
 sc("d-pergunta", [3, 0], [L("ic_scale", CX, 520, 1, .9, anims=draw(.05, .5)), Lb("nem milagre, nem vilã", CX, 760, 52, anims=fin(.3)),
    T("O QUE O DONO", CX, 920, 84, AMA, anims=draw(W(3, 1, "dono", -.3), .5)), T("QUER COM O CLUBE?", CX, 1030, 84, AMA, anims=draw(W(3, 1, "clube", -.3), .5))], None, [["paper", W(3, 1, "dono", -.3)]], "a pergunta"),
 sc("e-fim", [4, 0], [L("ic_question", CX, 800, 1, .7, anims=popin(.05))] + endcard(4, 0, .2), None, [["whoosh", .2]], "convite"),
]
finalize(scenes)
