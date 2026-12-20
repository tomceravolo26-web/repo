import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
SUBS = subs(1)
scenes = [
 sc("a-hook", [0, 0], [T("RONALDO", CX, 300, 130, AMA), T("COMPROU", CX, 440, 110), T("UM CLUBE", CX, 570, 110), L("ic_crown", CX, 860, 1, .9, anims={"pop": [0, .4]}),
    T("E VENDEU.", CX, 1100, 120, VERM, anims=popin(S(0, 1)))], [[0, CX, 960, 1.08, 0], [S(1, 0), CX, 960, 1.0, 0]], [["hit", 0], ["hit", S(0, 1)]], "gancho no 1º quadro"),
 sc("b-cruzeiro", [1, 0], [T("2021", CX, 260, 110, AMA, anims=draw(0)), L("ic_shield", CX, 620, 1, 1.0, anims=draw(.1, .6)), T("CRUZEIRO", CX, 620, 76, anims=fin(.4)),
    Lb("Série B", 300, 900, 50, anims=fin(W(1, 0, "Série"))), C(num(0, "R$ ", " mi"), 962, W(1, 0, "devia"), W(1, 0, "reais", .3), CX, 1060, 96, VERM), Lb("de dívida", CX, 1150, 40, VERM, anims=fin(W(1, 0, "reais")))],
    [[0, CX, 900, 1.04, 0], [S(2, 0), CX, 960, 1.0, 0]], [["paper", 0], ["drop", W(1, 0, "devia")]], "o clube endividado"),
 sc("c-90-400", [2, 0], [L("pie_90", CX, 560, 1, 1.0, anims=draw(.05, .6)), C(num(0, "", "%"), 90, W(2, 0, "noventa"), W(2, 0, "noventa", .8), CX, 560, 110, SOMBRA),
    Lb("do futebol do clube", CX, 820, 46, anims=fin(W(2, 0, "futebol"))), C(num(0, "R$ ", " mi"), 400, W(2, 0, "quatrocentos"), W(2, 0, "reais", .3), CX, 1020, 120, AMA), Lb("dez/2021", CX, 1120, 40, CINZA, anims=fin(W(2, 0, "quatrocentos")))],
    None, [["bell", W(2, 0, "quatrocentos")]], "a compra"),
 sc("d-600", [3, 0], [Lb("abril/2024", CX, 300, 56, anims=fin(0)), L("arrow_d", CX, 520, 1, .9, anims=up(.2, .5)), C(num(0, "≈ R$ ", " mi"), 600, S(3, 0, .8), W(3, 0, "seiscentos", .4), CX, 780, 130, VERDE, frm=400),
    Lb("para Pedro Lourenço", CX, 920, 50, AMA, anims=fin(W(3, 0, "Pedro")))], None, [["riser", .2], ["hit", W(3, 0, "seiscentos")]], "a venda"),
 sc("e-saf", [4, 0], [L("ic_ball", 260, 420, 1, .55, anims=draw(0, .4)), L("arrow_r_y", CX, 420, 1, .55, anims=draw(.4, .4)), L("ic_company", 820, 420, 1, .55, anims=draw(.8, .4)), Lb("clube que virou empresa", CX, 640, 46, anims=fin(1.0)), T("SAF", CX, 860, 220, AMA, anims=popin(W(4, 0, "SAF"))), L("circle_mark", CX, 870, 1, .9, anims=draw(W(4, 0, "SAF", .2), .4))] + endcard(4, 1),
    None, [["bell", W(4, 0, "SAF")], ["whoosh", S(4, 1)]], "a palavra-chave e o convite"),
]
finalize(scenes)
