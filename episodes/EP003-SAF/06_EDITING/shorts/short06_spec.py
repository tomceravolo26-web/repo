import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
SUBS = subs(6)
scenes = [
 sc("a-hook", [0, 0], [T("QUANDO", CX, 320, 120), T("A SAF", CX, 460, 140, AMA), T("DÁ ERRADO", CX, 610, 130, VERM), L("cross", CX, 930, 1, .9, anims={"pop": [0, .4]})],
    [[0, CX, 960, 1.08, 0], [S(1, 0), CX, 960, 1.0, 0]], [["hit", 0]], "gancho no 1º quadro"),
 sc("b-vasco", [1, 0], [T("2022", CX, 230, 90, AMA, anims={"reveal": [.05, .45, "right"], "fade": [.05, .1], "fadeout": [W(1, 0, "Vasco", -.6), W(1, 0, "Vasco", -.4)]}), T("777 PARTNERS", CX, 420, 100, anims={"reveal": [.4, 1.0, "right"], "fade": [.4, .45], "fadeout": [W(1, 0, "Vasco", -.6), W(1, 0, "Vasco", -.4)]}), Lb("empresa americana", CX, 540, 48, CINZA, anims={"fade": [.9, 1.2], "fadeout": [W(1, 0, "Vasco", -.6), W(1, 0, "Vasco", -.4)]}), T("VASCO", CX, 300, 130, anims=draw(W(1, 0, "Vasco", -.4), .5)), L("pie_70", CX, 620, 1, .8, anims=draw(W(1, 0, "setenta"), .5)),
    Lb("70% da SAF", CX, 850, 54, AMA, anims=fin(W(1, 0, "setenta"))), C(num(0, "R$ ", " mi"), 700, W(1, 0, "setecentos"), W(1, 0, "reais", .3), CX, 1010, 110, AMA), Lb("777 Partners · 2022", CX, 1110, 42, GIZ, anims=fin(W(1, 0, "777", -.2)))],
    None, [["paper", .05], ["bell", W(1, 0, "setecentos")]], "a compra"),
 sc("c-parcelas", [2, 0], [L("ic_coins", CX, 470, 1, .8, anims=popin(.05)), L("timeline", CX, 800, 1, .6, anims=draw(W(2, 0, "parcelas", -.2), .6)), Lb("em parcelas, ao longo de 3 anos", CX, 940, 50, AMA, anims=fin(W(2, 0, "parcelas")))], None, [["tick", W(2, 0, "parcelas")]], "como pagaria"),
 sc("d-liminar", [3, 0], [Lb("777 Partners", CX, 360, 64, anims=fin(.05)), L("cross", CX, 360, 1e9, .5, anims=draw(W(3, 0, "temerária"), .3)),
    L("ic_gavel", CX, 680, 1, .9, anims=draw(W(3, 1, "Justiça", -.2), .5)), Lb("maio/2024 · liminar", CX, 900, 50, AMA, anims=fin(W(3, 1, "liminar", -.5))),
    Lb("controle volta ao Vasco", CX, 1000, 46, GIZ, anims=fin(W(3, 1, "devolveu")))], None, [["hit", W(3, 0, "temerária")], ["drop", W(3, 1, "Justiça")]], "a reviravolta"),
 sc("e-dono", [4, 0], [L("ledger", CX, 620, 1, .9, anims=draw(.05, .6)), T("SÓ MUDA DE DONO", CX, 920, 80, VERM, anims=fin(W(4, 1, "muda")))] + endcard(4, 2),
    None, [["hit", W(4, 1, "muda")], ["whoosh", S(4, 2)]], "a lição e o convite"),
]
finalize(scenes)
