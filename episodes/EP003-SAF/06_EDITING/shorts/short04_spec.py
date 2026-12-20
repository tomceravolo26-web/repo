import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
SUBS = subs(4)
scenes = [
 sc("a-hook", [0, 0], [T("COMO A SAF", CX, 320, 110), T("PAGA A DÍVIDA", CX, 450, 110, VERM), T("ANTIGA?", CX, 580, 110), L("ic_queue", CX, 920, 1, .95, anims={"pop": [0, .4]})],
    [[0, CX, 960, 1.08, 0], [S(1, 0), CX, 960, 1.0, 0]], [["hit", 0]], "gancho no 1º quadro"),
 sc("b-fila", [1, 0], [T("A FILA", CX, 360, 140, AMA, anims=draw(W(1, 0, "fila"), .4)), Lb("Regime Centralizado", CX, 560, 52, anims=fin(W(1, 0, "Regime"))), Lb("de Execuções", CX, 630, 52, anims=fin(W(1, 0, "Execuções"))),
    L("ic_gavel", CX, 900, 1, .8, anims=draw(W(1, 0, "Regime"), .5))], None, [["paper", W(1, 0, "fila")]], "o nome da ferramenta"),
 sc("c-20", [2, 0], [L("ic_queue", CX, 480, 1, .95, anims=draw(.05, .5)), Lb("trabalhistas · cíveis", CX, 680, 46, anims=fin(W(2, 0, "trabalhistas"))),
    C(num(0, "até ", "%"), 20, W(2, 1, "vinte"), W(2, 1, "vinte", .6), CX, 900, 150, AMA), Lb("das receitas", CX, 1030, 50, anims=fin(W(2, 1, "receitas")))], None, [["bell", W(2, 1, "vinte")]], "quanto paga"),
 sc("d-prazo", [3, 0], [L("timeline", CX, 520, 1, .6, anims=draw(.05, .6)), C(num(0, "", " anos"), 6, W(3, 0, "seis"), W(3, 0, "seis", .5), CX, 720, 140, GIZ),
    Lb("pagou 60%?", CX, 880, 50, AMA, anims=fin(W(3, 1, "sessenta"))), C(num(0, "→ ", " anos"), 10, W(3, 1, "dez"), W(3, 1, "dez", .5), CX, 1040, 120, AMA, frm=6)], None, [["tick", W(3, 0, "seis")], ["bell", W(3, 1, "dez")]], "o prazo"),
 sc("e-lock", [4, 0], [L("ic_lock", CX, 560, 1, 1.0, anims=draw(.05, .5)), Lb("pagando em dia:", CX, 800, 50, anims=fin(.3)), Lb("sem bloqueio", CX, 880, 56, VERDE, anims=fin(W(4, 0, "bloqueados")))] + endcard(4, 1),
    None, [["drop", W(4, 0, "bloqueados")], ["whoosh", S(4, 1)]], "a proteção e o convite"),
]
finalize(scenes)
