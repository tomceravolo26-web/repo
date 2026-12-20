import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
SUBS = subs(2)
scenes = [
 sc("a-hook", [0, 0], [T("POR QUE", CX, 300, 120), T("SEU CLUBE", CX, 440, 120), T("DEVE TANTO?", CX, 580, 120, VERM), L("ic_bag", CX, 920, 1, .9, anims={"pop": [0, .4]})],
    [[0, CX, 960, 1.08, 0], [S(1, 0), CX, 960, 1.0, 0]], [["hit", 0]], "gancho no 1º quadro"),
 sc("b-assoc", [1, 0], [L("ic_assoc", CX, 520, 1, 1.0, anims=draw(.05, .6)), T("ASSOCIAÇÃO", CX, 830, 86, anims=fin(W(1, 0, "associação", -.3))),
    L("ic_crown", CX, 1060, 1, .5, anims=fin(S(1, 1))), L("cross", CX, 1060, 1e9, .5, anims=draw(W(1, 1, "dono"), .3))], None, [["paper", .05], ["hit", W(1, 1, "dono")]], "sem dono"),
 sc("c-presidente", [2, 0], [L("ic_people", CX, 480, 1, .9, anims=draw(W(2, 0, "sócios"), .5)), L("ic_ballot", CX, 860, 1, .8, anims=draw(W(2, 0, "presidente"), .5)),
    Lb("presidente eleito", CX, 1060, 50, AMA, anims=fin(W(2, 0, "presidente")))], None, [["tick", W(2, 0, "sócios")], ["tick", W(2, 0, "presidente")]], "quem manda"),
 sc("d-passa", [3, 0], [L("ic_queue", CX, 760, 1, .95, anims=draw(.05, .6)), L("ic_bag", 260, 450, 1, .55, anims=popin(W(3, 0, "gasta"))), L("arrow_r_y", CX, 450, 1, .55, anims=draw(W(3, 1, "próximo", -.2), .4)),
    L("ic_bag", 820, 450, 1, .8, anims=popin(W(3, 1, "próximo"))), Lb("a dívida fica para o próximo", CX, 1060, 44, VERM, anims=fin(W(3, 1, "próximo")))], None, [["drop", W(3, 0, "gasta")], ["whoosh", W(3, 1, "próximo", -.2)]], "a dívida passa"),
 sc("e-bilionarias", [4, 0], [L("debt_curve", CX, 600, 1, .95, anims=draw(.05, .9)), T("BILHÕES", CX, 960, 120, VERM, anims=fin(W(4, 0, "bilionárias")))] + endcard(4, 1),
    None, [["riser", .05], ["whoosh", S(4, 1)]], "consequência e convite"),
]
finalize(scenes)
