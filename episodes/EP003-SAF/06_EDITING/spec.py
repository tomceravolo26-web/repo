"""EP003 — "O quadro tático". Giz sobre quadro-negro de vestiário: a SAF explicada como uma jogada desenhada.
Decupagem: cada cena tem função narrativa (why). S(p, s, off) = início da frase; W(p, s, "palavra") = instante da palavra.
Direção: 00_DIRECAO/direcao-de-arte.md. Nenhum escudo ou marca real: clubes aparecem só pelo nome, escrito a giz."""
R = "04_VISUALS/saf/"
GIZ, AMA, VERM, VERDE, QUADRO, SOMBRA = "#F2EFE6", "#F2C94C", "#E06A5A", "#7FC8A0", "#284634", "#13261B"

SUBS = {"font": "DM Sans", "size": 58, "bold": -1, "primary": "&H00E6EFF2", "accent": "&H004CC9F2", "outline": "&H301B2613",
        "back": "&H00000000", "border_style": 3, "outline_w": 13, "shadow": 0, "spacing": 0.3, "margin_v": 58, "max_chars": 40, "music_db": -15,
        "audio_dir": "03_AUDIO/longo", "tag": "_ep3",
        "keywords": r"((?:\b(?:SAF|SAFs|dívidas?|dono|empresa|ações|associação|associações|investidor|juros|liminar|recorde)\b)|(?:R\$ ?[\d.,]+(?: (?:mi|bi)lhões?)?)|(?:\d+(?:,\d+)?%))",
        "spell": {"dois mil e vinte e um": "2021", "dois mil e vinte e dois": "2022", "dois mil e vinte e três": "2023", "dois mil e vinte e quatro": "2024",
                  "dois mil e vinte e seis": "2026", "quatrocentos milhões": "400 milhões", "seiscentos milhões": "600 milhões", "setecentos milhões": "700 milhões",
                  "novecentos e treze milhões": "913 milhões", "cento e trinta milhões": "130 milhões", "um vírgula quatro bilhão": "1,4 bilhão",
                  "um bilhão": "1 bilhão", "Noventa por cento": "90%", "setenta por cento": "70%", "setenta e cinco por cento": "75%", "cinco por cento": "5%",
                  "vinte por cento": "20%", "catorze mil cento e noventa e três": "14.193", "cem SAFs": "100 SAFs", "doze dos vinte": "12 dos 20",
                  "cinco anos": "5 anos", "seis anos": "6 anos", "Cinco anos": "5 anos", "cem anos": "100 anos", "Dois anos e meio": "2 anos e meio"}}

class Mk(list):
    def __add__(self, o): return Mk(["s", self[1], self[2], self[3] + o]) if isinstance(o, (int, float)) else list(self) + o
    __radd__ = __add__
def S(p, s, off=0.0): return Mk(["s", p, s, off])
class MkW(list):
    def __add__(self, o): return MkW(["w", self[1], self[2], self[3], self[4] + o]) if isinstance(o, (int, float)) else list(self) + o
    __radd__ = __add__
def W(p, s, palavra, off=0.0): return MkW(["w", p, s, palavra, off])

def L(img, x=960, y=540, z=1.0, scale=1.0, **kw): d = {"img": R + img + ".png", "x": x, "y": y, "z": z, "scale": scale}; d.update(kw); return d
def T(text, x, y, size=80, color=GIZ, z=1.0, font="mont", weight="ExtraBold", **kw):
    d = {"text": text, "x": x, "y": y, "size": size, "color": color, "z": z, "font": font, "weight": weight, "shadow": False}; d.update(kw); return d
def Lb(text, x, y, size=36, color=GIZ, z=1.0, **kw): return T(text, x, y, size, color, z, "dmsans", "Bold", **kw)
def C(fmt, to, t0, t1, x, y, size=150, color=AMA, frm=0.0, z=1.0, **kw):
    d = {"counter": {"fmt": fmt, "to": to, "from": frm, "t": [t0, t1], "size": size, "color": color, "font": "mont", "weight": "Black"}, "x": x, "y": y, "z": z}; d.update(kw); return d
def num(dec, pre="", suf=""):
    return f"lambda v: '{pre}' + ('{{:,.{dec}f}}'.format(v)).replace(',', 'X').replace('.', ',').replace('X', '.') + '{suf}'"
def fin(t0, d=.45): return {"fade": [t0, t0 + d], "slide": [t0, t0 + d + .15, 0, 26]}
def popin(t0): return {"pop": [t0, t0 + .45], "fade": [t0, t0 + .2]}
def draw(t0, d=.7): return {"reveal": [t0, t0 + d, "right"], "fade": [t0, t0 + .05]}        # giz sendo desenhado
def up(t0, d=.7): return {"reveal": [t0, t0 + d, "up"], "fade": [t0, t0 + .05]}
BOARD = L("board", 960, 540, 3, 1.3)
POST = {"vignette": .3, "grain_amt": .05}
POSTW = {"tint": "softwarm", "vignette": .3, "grain_amt": .05}
SOURCE = lambda text, t0=.8: Lb(text, 960, 60, 26, "#B9C4B8", z=1e9, anims={"fade": [t0, t0 + .5]})

def cap(n, title, dur=2.6):
    """vinheta de capítulo: número circulado a giz e título escrito na lousa"""
    return {"id": f"cap{n}", "insert": dur, "trans": "fade", "sfx": "whoosh", "bg": QUADRO, "layers": [
        BOARD, L("eraser_smudge", 960, 560, 2, 1.4, opacity=.7, anims={"slide": [0, .9, -500, 0], "fade": [0, .3]}),
        T(str(n), 960, 330, 120, AMA, anims=popin(.15)), L("circle_mark", 960, 335, 1, .45, anims=draw(.3, .5)),
        T(title, 960, 560, 120, GIZ, tracking=3, anims=draw(.55, .9)), L("underline", 960, 660, 1, 1.0, anims=draw(1.25, .5))],
        "camera": [[0, 960, 520, 1.0, 0], [dur, 960, 520, 1.05, 0]], "post": POST, "sfx_at": [["paper", .55], ["tick", .3]], "why": "vinheta: em que parte da jogada estamos"}

scenes = [
 # ---------- GANCHO ----------
 {"id": "a-cruzeiro-2021", "start": [0, 0], "trans": "cut", "bg": QUADRO, "layers": [BOARD,
   T("2021", 360, 210, 130, AMA), L("ic_shield", 960, 470, 1, 1.05), T("CRUZEIRO", 960, 470, 70, GIZ),
   T("SÉRIE B", 360, 330, 56, GIZ),
   C(num(0, "R$ ", " mi"), 962, W(0, 0, "devia"), W(0, 0, "reais", .4), 960, 830, 110, VERM),
   Lb("de dívida", 960, 930, 40, VERM, anims=fin(W(0, 0, "reais"))),
   T("VENDIDO", 1500, 700, 120, AMA, rot=-12, z=1e9, anims={"pop": [W(0, 1, "vendido"), W(0, 1, "vendido", .45)], "fade": [W(0, 1, "vendido"), W(0, 1, "vendido", .15)]}),
   L("ic_crown", 1500, 330, 1e9, .55, anims={"pop": [W(0, 2, "Ronaldo"), W(0, 2, "Ronaldo", .5)], "fade": [W(0, 2, "Ronaldo"), W(0, 2, "Ronaldo", .2)]}),
   T("RONALDO", 1500, 480, 96, AMA, z=1e9, anims=draw(W(0, 2, "Ronaldo"), .55))],
  "camera": [[0, 960, 540, 1.08, 0], [S(0, 1), 960, 560, 1.0, 0], [S(1, 0), 980, 520, 1.04, 0]], "post": POST,
  "sfx_at": [["paper", 0], ["hit", W(0, 1, "vendido")], ["bell", W(0, 2, "Ronaldo")]], "why": "gancho: o clube endividado vendido para um ídolo, tudo desenhado na hora"},
 {"id": "b-90-400-600", "start": [1, 0], "trans": "cut", "bg": QUADRO, "layers": [BOARD,
   L("pie_90", 430, 470, 1, 1.0, anims=draw(.1, .8)), C(num(0, "", "%"), 90, .3, 1.4, 430, 470, 110, SOMBRA),
   Lb("do futebol do clube", 430, 720, 40, GIZ, anims=fin(.8)),
   C(num(0, "R$ ", " mi"), 400, W(0 + 1, 0, "quatrocentos"), W(1, 0, "reais", .3), 1050, 380, 120, AMA), Lb("dez/2021", 1050, 490, 40, GIZ, anims=fin(W(1, 0, "quatrocentos"))),
   L("arrow_d", 1050, 640, 1, .7, anims=up(S(1, 1), .6)),
   C(num(0, "≈ R$ ", " mi"), 600, W(1, 1, "seiscentos"), W(1, 1, "seiscentos", 1.0), 1050, 830, 120, VERDE, frm=400), Lb("abr/2024 · venda para Pedro Lourenço", 1050, 935, 36, GIZ, anims=fin(W(1, 1, "seiscentos")))],
  "camera": [[0, 900, 540, 1.0, 0], [S(1, 1), 960, 600, 1.05, 0], [S(2, 0), 980, 620, 1.08, 0]], "post": POST,
  "sfx_at": [["tick", .3], ["bell", W(1, 0, "quatrocentos")], ["riser", S(1, 1)], ["hit", W(1, 1, "seiscentos")]], "why": "a conta de compra e venda, do jeito que um treinador anota no quadro"},
 {"id": "c-clube-empresa", "start": [2, 0], "trans": "cut", "bg": QUADRO, "layers": [BOARD,
   L("ic_ball", 520, 430, 1, .9, anims=draw(.05, .6)), Lb("clube", 520, 620, 46, GIZ, anims=fin(.4)),
   L("arrow_r_y", 960, 430, 1, 1.0, anims=draw(W(2, 0, "comprado"), .5)),
   L("ic_company", 1400, 430, 1, .8, anims=draw(W(2, 0, "empresa", -.3), .6)), Lb("empresa", 1400, 620, 46, AMA, anims=fin(W(2, 0, "empresa"))),
   L("ic_contract", 960, 800, 1e9, .5, anims=popin(W(2, 1, "lei"))), T("LEI DE 2021", 1300, 820, 64, AMA, z=1e9, anims=draw(W(2, 1, "lei", .1), .6))],
  "camera": [[0, 960, 500, 1.04, 0], [S(2, 1), 960, 600, 1.0, 0]], "post": POST,
  "sfx_at": [["paper", .05], ["whoosh", W(2, 0, "comprado")], ["bell", W(2, 1, "lei")]], "why": "a transformação central do vídeo em uma seta"},
 {"id": "d-perguntas", "start": [3, 0], "trans": "cut", "bg": QUADRO, "layers": [BOARD,
   T("1.  O que é uma SAF?", 960, 330, 76, GIZ, anims=draw(S(3, 0, .15), .6)),
   T("2.  Por que viraram empresa?", 960, 520, 76, GIZ, anims=draw(W(3, 0, "por", -.2), .7)),
   T("3.  Quem paga a conta?", 960, 710, 76, AMA, anims=draw(W(3, 0, "quem", -.1), .7)), L("underline", 960, 780, 1, .9, anims=draw(W(3, 0, "errado"), .5))],
  "camera": [[0, 960, 520, 1.0, 0], [S(4, 0), 960, 560, 1.05, 0]], "post": POST,
  "sfx_at": [["tick", S(3, 0, .15)], ["tick", W(3, 0, "por", -.2)], ["tick", W(3, 0, "quem", -.1)]], "why": "promessa do vídeo: as 3 perguntas que vamos responder"},
 cap(1, "O CLUBE SEM DONO"),
 {"id": "e-associacao", "start": [4, 0], "trans": "cut", "bg": QUADRO, "layers": [BOARD,
   L("ic_assoc", 960, 360, 1, 1.0, anims=draw(.1, .9)), T("ASSOCIAÇÃO", 960, 590, 90, GIZ, anims=fin(W(4, 0, "associação", -.3))),
   L("ic_crown", 400, 300, 1, .6, opacity=.85, anims=fin(S(4, 1))), L("cross", 400, 300, 1e9, .6, anims=draw(W(4, 1, "dono"), .35)), Lb("sem dono", 400, 440, 44, VERM, anims=fin(W(4, 1, "dono"))),
   L("ic_people", 600, 820, 1, .55, anims=draw(W(4, 2, "sócios"), .5)), Lb("sócios", 600, 930, 36, GIZ, anims=fin(W(4, 2, "sócios"))),
   L("ic_ballot", 1320, 820, 1, .5, anims=draw(W(4, 2, "presidente"), .5)), Lb("presidente eleito", 1320, 930, 36, AMA, anims=fin(W(4, 2, "presidente")))],
  "camera": [[0, 960, 480, 1.05, 0], [S(4, 2), 960, 620, 1.0, 0]], "post": POST,
  "sfx_at": [["paper", .1], ["hit", W(4, 1, "dono")], ["tick", W(4, 2, "sócios")], ["tick", W(4, 2, "presidente")]], "why": "o modelo antigo: dono nenhum, presidente que muda"},
 {"id": "f-divida-passa", "start": [5, 0], "trans": "cut", "bg": QUADRO, "layers": [BOARD,
   L("ic_queue", 960, 660, 1, 1.05, anims=draw(.1, .9)), Lb("presidente 1", 380, 820, 34, GIZ, anims=fin(.5)), Lb("presidente 2", 960, 820, 34, GIZ, anims=fin(.7)), Lb("presidente 3", 1540, 820, 34, GIZ, anims=fin(.9)),
   L("ic_bag", 380, 260, 1, .45, anims={"pop": [W(5, 0, "gasta"), W(5, 0, "gasta", .4)], "fade": [W(5, 0, "gasta"), W(5, 0, "gasta", .2)],
                                        "slide": [S(5, 1), S(5, 1, 1.0), 0, 0]}),
   L("arrow_r", 670, 260, 1, .8, anims=draw(W(5, 1, "próximo", -.2), .45)),
   L("ic_bag", 960, 260, 1, .55, anims=popin(W(5, 1, "próximo"))), L("arrow_r", 1250, 260, 1, .8, anims=draw(W(5, 2, "mesmo", -.3), .45)),
   L("ic_bag", 1540, 260, 1, .7, anims=popin(W(5, 2, "mesmo"))), Lb("a dívida cresce", 1540, 440, 40, VERM, anims=fin(W(5, 2, "mesmo", .2)))],
  "camera": [[0, 760, 540, 1.08, 0], [S(5, 1), 960, 540, 1.04, 0], [S(5, 2), 1160, 540, 1.04, 0]], "post": POST,
  "sfx_at": [["drop", W(5, 0, "gasta")], ["whoosh", W(5, 1, "próximo", -.2)], ["whoosh", W(5, 2, "mesmo", -.3)]], "why": "a dívida passa de mão em mão e engorda"},
 {"id": "g-bilionarias", "start": [6, 0], "trans": "cut", "bg": QUADRO, "layers": [BOARD,
   L("debt_curve", 960, 470, 1, 1.3, anims=draw(.05, 1.2)), T("DÍVIDAS BILIONÁRIAS", 960, 860, 88, VERM, anims=draw(W(6, 0, "dívidas", -.2), .7))],
  "camera": [[0, 900, 520, 1.0, 0], [S(7, 0), 1000, 480, 1.08, 0]], "post": POST, "sfx_at": [["riser", .05], ["hit", W(6, 0, "bilionárias")]], "why": "a consequência em uma curva"},
 cap(2, "A LEI"),
 {"id": "h-lei", "start": [7, 0], "trans": "cut", "bg": QUADRO, "layers": [BOARD,
   L("ic_contract", 470, 520, 1, 1.15, anims=draw(.05, .8)),
   T("LEI 14.193", 1220, 330, 110, GIZ, anims=draw(W(7, 0, "lei", -.1), .7)), Lb("agosto de 2021", 1220, 440, 44, GIZ, anims=fin(W(7, 0, "agosto"))),
   T("SAF", 1220, 700, 200, AMA, anims=popin(W(7, 0, "SAF"))), L("circle_mark", 1220, 705, 1, 1.0, anims=draw(W(7, 0, "SAF", .2), .5)),
   Lb("Sociedade Anônima do Futebol", 1220, 860, 40, GIZ, anims=fin(W(7, 0, "Sociedade")))],
  "camera": [[0, 960, 540, 1.0, 0], [W(7, 0, "SAF"), 1100, 600, 1.06, 0]], "post": POST,
  "sfx_at": [["paper", .05], ["bell", W(7, 0, "SAF")]], "why": "o nome do jogo: a lei e a sigla"},
 {"id": "i-como-funciona", "start": [8, 0], "trans": "cut", "bg": QUADRO, "layers": [BOARD,
   L("ic_assoc", 380, 420, 1, .8, anims=draw(.05, .6)), Lb("clube", 380, 590, 42, GIZ, anims=fin(.3)),
   L("arrow_r", 800, 420, 1, 1.0, anims=draw(W(8, 0, "passa", -.1), .5)), L("ic_ball", 800, 330, 1, .3, anims={"slide": [W(8, 0, "futebol", -.3), W(8, 0, "futebol", .5), -300, 0], "fade": [W(8, 0, "futebol", -.3), W(8, 0, "futebol", -.1)]}),
   L("ic_company", 1230, 420, 1, .8, anims=draw(W(8, 0, "empresa", -.2), .6)), Lb("SAF", 1230, 660, 46, AMA, anims=fin(W(8, 0, "empresa"))),
   Lb("elenco", 1050, 770, 38, GIZ, anims=popin(W(8, 1, "Elenco"))), Lb("base", 1230, 770, 38, GIZ, anims=popin(W(8, 1, "base"))), Lb("contratos", 1430, 770, 38, GIZ, anims=popin(W(8, 1, "contratos"))),
   L("ic_coins", 1230, 860, 1e9, .5, anims=popin(W(8, 2, "ações"))), Lb("ações", 1230, 975, 36, AMA, z=1e9, anims=fin(W(8, 2, "ações"))),
   L("arrow_r_y", 1560, 860, 1e9, .55, anims=draw(W(8, 2, "vendidas"), .4)), L("ic_bag", 1780, 840, 1e9, .45, anims=popin(W(8, 2, "investidor"))),
   Lb("investidor", 1780, 975, 34, AMA, z=1e9, anims=fin(W(8, 2, "investidor")))],
  "camera": [[0, 960, 520, 1.0, 0], [S(8, 2), 960, 560, 1.03, 0]], "post": POST,
  "sfx_at": [["whoosh", W(8, 0, "passa")], ["tick", W(8, 1, "Elenco")], ["tick", W(8, 1, "base")], ["tick", W(8, 1, "contratos")], ["bell", W(8, 2, "investidor")]],
  "why": "o mecanismo inteiro desenhado como uma jogada: clube → empresa → ações → investidor"},
 {"id": "j-duas-ferramentas", "start": [9, 0], "trans": "cut", "bg": QUADRO, "layers": [BOARD,
   L("ic_assoc", 520, 430, 1, .75, anims=draw(.05, .6)), Lb("o clube antigo continua, como sócio", 520, 620, 38, GIZ, anims=fin(.4)),
   L("ic_company", 1400, 430, 1, .7, anims=draw(.2, .6)), L("ic_chain", 960, 430, 1, .7, anims=draw(.5, .5)),
   T("2 FERRAMENTAS", 960, 840, 100, AMA, anims=draw(W(9, 1, "duas", -.1), .7))],
  "camera": [[0, 960, 480, 1.0, 0], [S(9, 1), 960, 640, 1.06, 0]], "post": POST, "sfx_at": [["paper", .05], ["hit", W(9, 1, "duas")]], "why": "o clube não some e a lei dá dois incentivos"},
 {"id": "k-imposto", "start": [10, 0], "trans": "cut", "bg": QUADRO, "layers": [BOARD,
   T("1", 260, 220, 120, AMA, anims=popin(0)), L("circle_mark", 262, 225, 1, .4, anims=draw(.1, .4)),
   T("IMPOSTO ÚNICO", 1050, 220, 80, GIZ, anims=draw(.2, .6)), L("ic_percent", 520, 540, 1, 1.0, anims=draw(W(10, 0, "imposto", -.2), .6)),
   C(num(0, "", "%"), 5, W(10, 0, "cinco"), W(10, 0, "cinco", .6), 1150, 420, 220, AMA), Lb("da receita, nos primeiros 5 anos", 1150, 580, 44, GIZ, anims=fin(W(10, 0, "primeiros"))),
   L("ic_ball", 1000, 800, 1, .35, anims=fin(W(10, 0, "venda", -.2))), L("cross", 1000, 800, 1e9, .35, anims=draw(W(10, 0, "jogadores"), .3)),
   Lb("venda de jogadores fica de fora", 1450, 800, 38, GIZ, anims=fin(W(10, 0, "jogadores")))],
  "camera": [[0, 900, 520, 1.0, 0], [W(10, 0, "venda"), 1050, 620, 1.06, 0]], "post": POST,
  "sfx_at": [["tick", 0], ["bell", W(10, 0, "cinco")], ["drop", W(10, 0, "jogadores")]], "why": "ferramenta 1: imposto único sobre a receita"},
 {"id": "l-fila", "start": [11, 0], "trans": "cut", "bg": QUADRO, "layers": [BOARD,
   T("2", 260, 220, 120, AMA, anims=popin(0)), L("circle_mark", 262, 225, 1, .4, anims=draw(.1, .4)),
   T("REGIME CENTRALIZADO DE EXECUÇÕES", 1150, 220, 58, GIZ, anims=draw(.3, .9)),
   L("ic_queue", 800, 520, 1, 1.0, anims=draw(S(11, 0, .9), 1.2)), L("ic_gavel", 1660, 500, 1, .75, anims=draw(S(11, 0, 1.6), .5)), Lb("dívidas trabalhistas e cíveis", 800, 330, 40, VERM, anims=fin(W(11, 1, "trabalhistas"))),
   C(num(0, "até ", "%"), 20, W(11, 1, "vinte"), W(11, 1, "vinte", .6), 600, 850, 90, AMA), Lb("das receitas", 600, 945, 38, GIZ, anims=fin(W(11, 1, "receitas"))),
   L("timeline", 1350, 860, 1, .5, anims=draw(W(11, 1, "seis", -.2), .6)), Lb("6 anos", 1180, 950, 38, GIZ, anims=fin(W(11, 1, "seis"))), Lb("→ até 10", 1520, 950, 38, AMA, anims=fin(W(11, 1, "dez")))],
  "camera": [[0, 960, 420, 1.0, 0], [S(11, 1), 1000, 600, 1.04, 0]], "post": POST,
  "sfx_at": [["tick", 0], ["paper", .3], ["tick", W(11, 1, "vinte")], ["bell", W(11, 1, "dez")]], "why": "ferramenta 2: a fila das dívidas, paga com parte da receita"},
 cap(3, "O CHEQUE"),
 {"id": "m-vasco-compra", "start": [12, 0], "trans": "cut", "bg": QUADRO, "layers": [BOARD,
   L("ic_coins", 960, 330, 1, .75, anims={"pop": [.1, .6], "fade": [.1, .3]}), T("OS CHEQUES", 960, 110, 80, AMA, anims=draw(W(12, 0, "cheques", -.3), .5)),
   T("VASCO", 560, 560, 120, GIZ, anims=draw(W(12, 1, "Vasco", -.4), .5)), L("pie_70", 560, 820, 1, .55, anims=draw(W(12, 1, "setenta"), .5)),
   Lb("70% da SAF", 860, 820, 44, AMA, anims=fin(W(12, 1, "setenta"))),
   C(num(0, "R$ ", " mi"), 700, W(12, 1, "setecentos"), W(12, 1, "reais", .3), 1390, 560, 120, AMA), T("777 PARTNERS", 960, 640, 100, GIZ, anims={"reveal": [W(12, 1, "777", -.2), W(12, 1, "777", .4), "right"], "fade": [W(12, 1, "777", -.2), W(12, 1, "777", -.1)], "fadeout": [W(12, 1, "Vasco", -.6), W(12, 1, "Vasco", -.4)]}), Lb("empresa americana · 2022", 960, 760, 40, CINZA if False else "#B9C4B8", anims={"fade": [W(12, 1, "americana"), W(12, 1, "americana", .3)], "fadeout": [W(12, 1, "Vasco", -.6), W(12, 1, "Vasco", -.4)]}), Lb("777 Partners · 2022", 1390, 670, 40, GIZ, anims=fin(W(12, 1, "Vasco"))),
   Lb("em parcelas", 1390, 740, 34, "#B9C4B8", anims=fin(W(12, 1, "reais")))],
  "camera": [[0, 960, 380, 1.08, 0], [S(12, 1), 960, 620, 1.0, 0]], "post": POSTW,
  "sfx_at": [["drop", .1], ["hit", W(12, 1, "setecentos")]], "why": "o primeiro grande cheque estrangeiro"},
 {"id": "n-atletico", "start": [13, 0], "trans": "cut", "bg": QUADRO, "layers": [BOARD,
   T("ATLÉTICO-MG", 600, 300, 110, GIZ, anims=draw(W(13, 0, "Atlético", -.3), .6)), Lb("2023", 600, 410, 46, GIZ, anims=fin(.3)),
   L("ic_people", 600, 600, 1, .6, anims=draw(W(13, 1, "empresários"), .5)), Lb("Galo Holding", 600, 820, 48, AMA, anims=fin(W(13, 1, "Galo"))),
   L("pie_75", 1250, 380, 1, .6, anims=draw(W(13, 1, "setenta"), .5)), Lb("75% da SAF", 1250, 590, 44, AMA, anims=fin(W(13, 1, "setenta"))),
   C(num(0, "R$ ", " mi"), 913, W(13, 1, "novecentos"), W(13, 1, "milhões", .3), 1250, 780, 120, AMA), Lb("aporte anunciado", 1250, 890, 36, GIZ, anims=fin(W(13, 1, "aporte")))],
  "camera": [[0, 960, 500, 1.02, 0], [S(13, 1), 960, 540, 1.0, 0]], "post": POSTW,
  "sfx_at": [["paper", W(13, 0, "Atlético", -.3)], ["tick", W(13, 1, "setenta")], ["bell", W(13, 1, "novecentos")]], "why": "o caso mineiro, com o número anunciado"},
 {"id": "o-dinheiro-novo", "start": [14, 0], "trans": "cut", "bg": QUADRO, "layers": [BOARD,
   L("bar_frame", 960, 560, 1, 1.0, anims=draw(.05, .6)),
   L("bar_y", 760, 570, 1, 1.0, anims=up(W(14, 0, "seiscentos", -.3), .7)), Lb("R$ 600 mi", 760, 230, 52, AMA, anims=fin(W(14, 0, "seiscentos"))), Lb("dinheiro novo", 700, 920, 38, AMA, anims=fin(W(14, 0, "novo"))),
   L("bar_b", 1260, 570, 1, 1.0, opacity=.9, anims=up(W(14, 1, "dívida", -.3), .6)), Lb("R$ 313 mi", 1260, 470, 52, GIZ, anims=fin(W(14, 1, "dívida"))), Lb("dívida com os investidores", 1300, 920, 36, GIZ, anims=fin(W(14, 1, "investidores", -.3))),
   Lb("total anunciado: R$ 913 mi", 960, 140, 40, "#B9C4B8", anims=fin(.4))],
  "camera": [[0, 960, 560, 1.06, 0], [S(14, 1), 1060, 560, 1.0, 0]], "post": POSTW,
  "sfx_at": [["tick", W(14, 0, "seiscentos")], ["drop", W(14, 1, "dívida")]], "why": "o detalhe que quase ninguém conta: nem tudo era dinheiro novo"},
 cap(4, "A CONTA"),
 {"id": "p-muda-de-dono", "start": [15, 0], "trans": "cut", "bg": QUADRO, "layers": [BOARD,
   L("ledger", 960, 440, 1, .7, anims=draw(.05, .8)),
   L("eraser_smudge", 960, 470, 1e9, .9, opacity=.8, anims={"slide": [W(15, 0, "apaga", -.2), W(15, 0, "apaga", .8), -700, 0], "fade": [W(15, 0, "apaga", -.2), W(15, 0, "apaga", 0)], "fadeout": [W(15, 0, "apaga", .8), W(15, 0, "apaga", 1.1)]}),
   T("CONTINUA LÁ", 960, 470, 90, VERM, z=1e9, rot=-6, anims=popin(W(15, 0, "dívida"))),
   L("ic_assoc", 520, 870, 1, .45, anims=fin(S(15, 1))), L("arrow_r_y", 960, 870, 1, .7, anims=draw(W(15, 1, "muda"), .4)), L("ic_crown", 1400, 870, 1, .45, anims=popin(W(15, 1, "dono")))],
  "camera": [[0, 960, 480, 1.0, 0], [S(15, 1), 960, 640, 1.06, 0]], "post": POST,
  "sfx_at": [["paper", W(15, 0, "apaga", -.2)], ["hit", W(15, 0, "dívida")], ["whoosh", W(15, 1, "muda")]], "why": "a virada: apagar não funciona, a dívida só troca de mãos"},
 {"id": "q-atletico-divida", "start": [16, 0], "trans": "cut", "bg": QUADRO, "layers": [BOARD,
   SOURCE("Fontes: balanços e relatórios do Atlético-MG (2023–2024)"),
   Lb("ATLÉTICO-MG", 560, 200, 46, GIZ, anims=fin(.1)), Lb("a SAF assumiu 100% das dívidas", 560, 270, 36, GIZ, anims=fin(W(16, 0, "todas", -.2))),
   L("debt_curve", 960, 560, 1, 1.15, anims=draw(S(16, 1), 1.0)), Lb("receita recorde em 2024", 680, 760, 38, VERDE, anims=fin(W(16, 1, "recorde"))),
   C(num(1, "R$ ", " bi"), 1.4, W(16, 1, "subiu"), W(16, 1, "bilhão", .3), 1480, 320, 120, VERM, frm=1.3), Lb("dívida", 1480, 430, 40, VERM, anims=fin(W(16, 1, "subiu"))),
   C(num(0, "≈ R$ ", " mi/ano"), 130, W(16, 2, "juros"), W(16, 2, "ano", .2), 1300, 880, 80, AMA), Lb("só de juros", 1300, 960, 34, AMA, anims=fin(W(16, 2, "juros")))],
  "camera": [[0, 960, 500, 1.0, 0], [S(16, 2), 1000, 600, 1.04, 0]], "post": POST,
  "sfx_at": [["riser", S(16, 1)], ["hit", W(16, 1, "subiu")], ["drop", W(16, 2, "juros")]], "why": "o número que mostra que SAF não é varinha mágica"},
 {"id": "r-vasco-liminar", "start": [17, 0], "trans": "cut", "bg": QUADRO, "layers": [BOARD,
   T("VASCO", 960, 230, 110, GIZ, anims=draw(.05, .5)),
   Lb("777 Partners", 560, 480, 60, GIZ, anims=fin(W(17, 1, "777", -.2))), L("cross", 560, 480, 1e9, .55, anims=draw(W(17, 1, "temerária"), .35)),
   L("ic_gavel", 1000, 520, 1, .7, anims=draw(W(17, 1, "Justiça", -.2), .5)), Lb("maio/2024 · liminar", 1000, 720, 40, AMA, anims=fin(W(17, 1, "maio"))),
   L("arrow_r_y", 1300, 520, 1, .5, anims=draw(W(17, 1, "devolveu"), .4)), L("ic_assoc", 1580, 500, 1, .55, anims=popin(W(17, 1, "controle"))), Lb("controle volta ao clube", 1580, 680, 36, GIZ, anims=fin(W(17, 1, "controle")))],
  "camera": [[0, 960, 380, 1.06, 0], [S(17, 1), 1000, 540, 1.0, 0]], "post": POST,
  "sfx_at": [["hit", W(17, 1, "temerária")], ["drop", W(17, 1, "Justiça")], ["whoosh", W(17, 1, "devolveu")]], "why": "o lado em que dá errado"},
 cap(5, "O PLACAR"),
 {"id": "s-cem-safs", "start": [18, 0], "trans": "cut", "bg": QUADRO, "layers": [BOARD,
   SOURCE("Fonte: levantamento IBESAF (117 SAFs registradas até o fim de 2025)"),
   C(num(0, "+ de ", ""), 100, .2, 1.6, 960, 330, 200, AMA), Lb("SAFs registradas no Brasil", 960, 470, 46, GIZ, anims=fin(.6))] +
   [L("ic_ball", 260 + (i % 10) * 156, 650 + (i // 10) * 140, 1, .22, opacity=.9, anims=popin(S(18, 1, -.3) + i * .04)) for i in range(20)] +
   [Lb("a maioria: times pequenos", 960, 960, 42, GIZ, z=1e9, anims=fin(W(18, 1, "pequenos")))],
  "camera": [[0, 960, 420, 1.04, 0], [S(18, 1), 960, 620, 1.0, 0]], "post": POST, "sfx_at": [["tick", .2], ["bell", 1.6]], "why": "o tamanho do movimento"},
 {"id": "t-serie-a", "start": [19, 0], "trans": "cut", "bg": QUADRO, "layers": [BOARD,
   SOURCE("Série A 2026 · clubes associativos e SAFs"),
   T("SÉRIE A 2026", 960, 150, 70, GIZ, anims=draw(.05, .5))] +
   [L("ic_shield", 300 + (i % 10) * 147, 380 + (i // 10) * 200, 1, .38, opacity=1.0 if i < 12 else .55, anims=popin(.3 + i * .05)) for i in range(20)] +
   [C(num(0, "", " de 20"), 12, W(19, 0, "doze"), W(19, 0, "vinte", .3), 960, 760, 120, AMA), Lb("continuam associações", 960, 860, 44, GIZ, anims=fin(W(19, 0, "associações"))),
    Lb("Flamengo · Corinthians · São Paulo · Palmeiras", 960, 950, 42, AMA, z=1e9, anims=fin(W(19, 1, "Flamengo", -.2)))],
  "camera": [[0, 960, 440, 1.02, 0], [S(19, 1), 960, 640, 1.04, 0]], "post": POST, "sfx_at": [["tick", W(19, 0, "doze")], ["bell", W(19, 1, "Flamengo")]], "why": "quem ainda não entrou: as maiores torcidas"},
 {"id": "u-nem-milagre", "start": [20, 0], "trans": "cut", "bg": QUADRO, "layers": [BOARD,
   L("ic_scale", 960, 430, 1, 1.1, anims=draw(.05, .7)), Lb("milagre", 640, 640, 48, GIZ, anims=fin(W(20, 0, "milagre"))), Lb("vilã", 1280, 640, 48, GIZ, anims=fin(W(20, 0, "vilã"))),
   L("cross", 640, 640, 1e9, .35, anims=draw(W(20, 0, "milagre", .2), .3)), L("cross", 1280, 640, 1e9, .35, anims=draw(W(20, 0, "vilã", .2), .3)),
   L("ic_question", 960, 840, 1, .5, anims=popin(W(20, 1, "pergunta")))],
  "camera": [[0, 960, 500, 1.0, 0], [S(20, 1), 960, 600, 1.06, 0]], "post": POST, "sfx_at": [["drop", W(20, 0, "milagre", .2)], ["drop", W(20, 0, "vilã", .2)]], "why": "conclusão equilibrada"},
 {"id": "v-antes-agora", "start": [21, 0], "trans": "cut", "bg": QUADRO, "layers": [BOARD,
   T("ANTES", 960, 220, 70, "#B9C4B8", anims=fin(.1)), T("Quem paga a dívida do presidente?", 960, 340, 66, GIZ, anims=draw(W(21, 0, "quem", -.2), .9)),
   L("underline", 960, 480, 1, 1.9, opacity=.5, anims=draw(S(21, 1, -.3), .4)),
   T("AGORA", 960, 620, 70, AMA, anims=fin(S(21, 1))), T("O que o dono quer com o clube?", 960, 740, 66, AMA, anims=draw(W(21, 1, "dono", -.4), .9))],
  "camera": [[0, 960, 420, 1.04, 0], [S(21, 1), 960, 640, 1.06, 0]], "post": POST, "sfx_at": [["paper", W(21, 0, "quem", -.2)], ["paper", W(21, 1, "dono", -.4)]], "why": "a pergunta que muda"},
 {"id": "w-final", "start": [22, 0], "trans": "fade", "bg": QUADRO, "layers": [BOARD,
   L("ic_bag", 960, 420, 1, .9, anims=draw(.05, .7)), L("arrow_r_y", 1320, 420, 1, .7, rot=180, anims=draw(W(22, 0, "volta", -.3), .5)),
   Lb("alguém espera esse dinheiro de volta", 960, 680, 50, AMA, anims=fin(W(22, 0, "esperando"))),
   T("POR TRÁS DE TUDO", 960, 880, 64, GIZ, tracking=6, z=1e9, anims={"fade": [S(22, 0, 3.2), S(22, 0, 3.8)]})],
  "camera": [[0, 960, 520, 1.04, 0], [S(22, 0, 4.5), 960, 560, 1.0, 0]], "post": POSTW, "sfx_at": [["bell", W(22, 0, "volta")]], "why": "fecho: o dinheiro quer voltar"},
]

# ícones e gráficos 20% maiores (a 1.ª prévia ficou vazia demais na lousa); fundos e linhas de largura total ficam como estão
for _s in scenes:
    for _l in _s["layers"]:
        if "img" in _l and not any(k in _l["img"] for k in ("board", "eraser", "timeline", "underline", "bar_frame", "debt_curve")):
            _l["scale"] = round(_l["scale"] * 1.45, 3)
        if "text" in _l: _l["size"] = int(_l["size"] * (1.2 if _l.get("font") == "dmsans" else 1.1))
