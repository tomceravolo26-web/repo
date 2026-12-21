import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
SUBS = subs(3)
scenes = [
 sc("a-hook", [0, 0], [L("ic_clock", CX, 420, 1, .9), M("40 s", CX, 760, 230, AMB),
    T("OU REJEITADO", CX, 1040, 100, VERM, anims=popin(W(0, 1, "rejeitado")))],
    [[0, CX, 960, 1.08, 0], [S(1, 0), CX, 960, 1.0, 0]], [["riser", 0], ["hit", W(0, 1, "rejeitado")]], "gancho no 1º quadro: o prazo"),
 sc("b-metas", [1, 0], [T("A META", CX, 280, 110, CIA, anims=wipe(0, .4)),
    L("gauge", CX, 560, 1, 1.1, anims=fin(S(1, 1))), L("gauge_fill", CX, 560, 1, 1.1, anims=wipe(W(1, 1, "metade"), .8)), C(num(0, "até ", " s"), 6, W(1, 1, "seis", -.4), W(1, 1, "segundos"), CX, 560, 70, FUNDO),
    Lb("metade dos Pix", CX, 680, 46, anims=fin(W(1, 1, "metade"))),
    L("gauge", CX, 900, 1, 1.1, anims=fin(S(2, 0))), L("gauge_fill", CX, 900, 1, 1.1, anims=wipe(S(2, 0), .8)), C(num(0, "até ", " s"), 10, S(2, 0, .3), W(2, 0, "segundos"), CX, 900, 70, FUNDO),
    Lb("99% dos Pix", CX, 1020, 46, anims=fin(W(2, 0, "noventa")))],
    [[0, CX, 960, 1.04, 0], [S(2, 0), CX, 960, 1.0, 0]], [["bell", W(1, 1, "segundos")], ["bell", W(2, 0, "segundos")]], "as metas de ponta a ponta"),
 sc("c-spi", [3, 0], [L("ic_server", CX, 450, 1, .9, anims=wipe(0, .4)), T("SPI", CX, 680, 90, CIA, anims=fin(.2)),
    C(num(1, "< ", " s"), 4.6, W(3, 0, "quatro", -.3), W(3, 0, "segundos"), CX, 900, 150, AMB, frm=0), Lb("em 99% dos casos (meta)", CX, 1040, 44, anims=fin(W(3, 0, "noventa")))],
    None, [["bell", W(3, 0, "segundos")]], "o tempo dentro do Banco Central"),
 sc("d-fim", [4, 0], endcard(4, 0, .1), None, [["whoosh", S(4, 0)]], "convite"),
]
finalize(scenes)
