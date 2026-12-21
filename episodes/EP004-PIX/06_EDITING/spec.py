"""EP004 — "A sala de controle". O Pix como uma viagem numa linha de metrô desenhada num painel escuro, com cronômetro.
Decupagem: cada cena tem função narrativa (why). S(p, s, off) = início da frase; W(p, s, "palavra") = instante da palavra.
Direção: 00_DIRECAO/direcao-de-arte.md. Nenhum logotipo (Pix, Banco Central, bancos)."""
R = "04_VISUALS/pix/"
CIA, AMB, GELO, VERM, CINZA, FUNDO = "#2FD5C0", "#FFB547", "#EAF2F5", "#FF5D5D", "#7F93A3", "#0B1620"

SUBS = {"font": "Fira Sans SemiBold", "size": 56, "bold": 0, "primary": "&H00F5F2EA", "accent": "&H0047B5FF", "outline": "&H00201610",
        "back": "&H00000000", "border_style": 1, "outline_w": 4.5, "shadow": 0, "spacing": 0.3, "margin_v": 56, "max_chars": 40, "music_db": -16,
        "audio_dir": "03_AUDIO/longo", "tag": "_ep4",
        "keywords": r"((?:\b(?:Pix|chaves?|Banco Central|segundos?|irrevogável|rejeitado|golpe|golpista|tarifa|centavo|grátis|graça)\b)|(?:R\$ ?[\d.,]+(?: (?:mil|mi|bi|tri)lh(?:ão|ões))?)|(?:\d+(?:,\d+)?%)|(?:\b\d+(?:[.,]\d+)? (?:bilhões|milhões|trilhões|segundos?)\b))",
        "spell": {"dois mil e vinte e cinco": "2025", "dois mil e vinte e seis": "2026", "dois mil e vinte": "2020",
                  "quase oitenta bilhões": "quase 80 bilhões", "novecentos e vinte milhões": "920 milhões", "um bilhão": "1 bilhão",
                  "noventa e nove por cento": "99%", "noventa e nove vírgula noventa e oito por cento": "99,98%", "dois segundos": "2 segundos",
                  "um vírgula quatro segundo": "1,4 segundo", "quatro vírgula seis segundos": "4,6 segundos", "seis segundos": "6 segundos",
                  "em até dez": "em até 10", "quarenta segundos": "40 segundos", "cinco de dezembro": "5 de dezembro",
                  "trezentos e treze milhões": "313 milhões", "quase trezentos e vinte milhões": "quase 320 milhões",
                  "um centavo": "1 centavo", "dez Pix": "10 Pix", "trinta e cinco trilhões de reais": "R$ 35 trilhões",
                  "cento e cinquenta e quatro milhões": "154 milhões", "nove em cada dez": "9 em cada 10",
                  "duzentos reais": "R$ 200", "mil reais": "R$ 1.000"}}

class Mk(list):
    def __add__(self, o): return Mk(["s", self[1], self[2], self[3] + o]) if isinstance(o, (int, float)) else list(self) + o
    __radd__ = __add__
def S(p, s, off=0.0): return Mk(["s", p, s, off])
class MkW(list):
    def __add__(self, o): return MkW(["w", self[1], self[2], self[3], self[4] + o]) if isinstance(o, (int, float)) else list(self) + o
    __radd__ = __add__
def W(p, s, palavra, off=0.0): return MkW(["w", p, s, palavra, off])

def L(img, x=960, y=540, z=1.0, scale=1.0, **kw): d = {"img": R + img + ".png", "x": x, "y": y, "z": z, "scale": scale}; d.update(kw); return d
def T(text, x, y, size=80, color=GELO, z=1.0, font="mont", weight="ExtraBold", **kw):
    d = {"text": text, "x": x, "y": y, "size": size, "color": color, "z": z, "font": font, "weight": weight, "shadow": False}; d.update(kw); return d
def Lb(text, x, y, size=40, color=GELO, z=1.0, **kw): return T(text, x, y, size, color, z, "dmsans", "Bold", **kw)
def M(text, x, y, size=60, color=AMB, z=1.0, **kw): return T(text, x, y, size, color, z, "mono", "Bold", **kw)
def C(fmt, to, t0, t1, x, y, size=150, color=AMB, frm=0.0, z=1.0, font="mono", **kw):
    d = {"counter": {"fmt": fmt, "to": to, "from": frm, "t": [t0, t1], "size": size, "color": color, "font": font, "weight": "Bold"}, "x": x, "y": y, "z": z}; d.update(kw); return d
def num(dec, pre="", suf=""):
    return f"lambda v: '{pre}' + ('{{:,.{dec}f}}'.format(v)).replace(',', 'X').replace('.', ',').replace('X', '.') + '{suf}'"
def fin(t0, d=.4): return {"fade": [t0, t0 + d], "slide": [t0, t0 + d + .1, 0, 24]}
def popin(t0): return {"pop": [t0, t0 + .4], "fade": [t0, t0 + .15]}
def wipe(t0, d=.6): return {"reveal": [t0, t0 + d, "right"], "fade": [t0, t0 + .05]}
def up(t0, d=.6): return {"reveal": [t0, t0 + d, "up"], "fade": [t0, t0 + .05]}
def travel(t0, t1, dx, dy=0): return {"slide": [t0, t1, dx, dy], "fade": [t0 + (-.1), t0]}
BOARD = L("board", 960, 540, 3, 1.25)
POST = {"vignette": .35, "grain_amt": .025}
SOURCE = lambda text, t0=.6: Lb(text, 960, 52, 24, CINZA, z=1e9, anims={"fade": [t0, t0 + .5]})

def line(stations, y, t_on, dim_first=True):
    """linha de metrô horizontal com estações; stations = [(x, rótulo, instante em que acende)]"""
    out = [L("line_h_dim", 960, y, 1, 1.0)]
    out.append(L("line_h", 960, y, 1, 1.0, anims=wipe(t_on, max(.6, stations[-1][2] - t_on if not isinstance(stations[-1][2], list) else .6))))
    for x, lab, t in stations:
        out += [L("station", x, y, 1, .8), L("station_on", x, y, 1, .8, anims=popin(t)), Lb(lab, x, y + 80, 34, GELO, anims=fin(t))]
    return out

def cap(n, title, dur=2.6):
    """vinheta de capítulo: estação numerada que acende na linha"""
    return {"id": f"cap{n}", "insert": dur, "trans": "fade", "sfx": "whoosh", "bg": FUNDO, "layers": [
        BOARD, L("line_h_dim", 960, 600, 1, 1.0), L("line_h", 960, 600, 1, 1.0, anims=wipe(.1, 1.2)),
        L("ring", 960, 600, 1, 1.1, anims=popin(.5)), M(str(n), 960, 600, 110, CIA, anims=popin(.55)),
        T(title, 960, 400, 110, GELO, tracking=4, anims=wipe(.7, .8)), Lb(f"ESTAÇÃO {n} DE 5", 960, 760, 36, CINZA, tracking=6, anims=fin(1.1))],
        "camera": [[0, 900, 540, 1.0, 0], [dur, 1020, 540, 1.05, 0]], "post": POST, "sfx_at": [["tick", .5], ["bell", .6]], "why": "vinheta: em que estação do caminho estamos"}

scenes = [
 # ---------- GANCHO ----------
 {"id": "a-confirmar", "start": [0, 0], "trans": "cut", "bg": FUNDO, "layers": [BOARD,
   L("ic_phone", 330, 470, 1, 1.15), M("R$ 50,00", 330, 470, 32, GELO), T("CONFIRMAR", 330, 820, 54, CIA, anims=popin(W(0, 0, "confirmar"))),
   L("line_h_dim", 1010, 470, 1, .55), L("line_h", 1010, 470, 1, .55, anims=wipe(S(0, 1), 1.6)),
   L("pulse", 1480, 470, 1e9, 1.0, anims=travel(S(0, 1), S(0, 1, 1.8), -950)),
   L("ic_bank_c", 1620, 450, 1, .9, anims=popin(W(0, 1, "banco"))), Lb("outra pessoa, outro banco", 1620, 660, 40, GELO, anims=fin(W(0, 1, "outra"))),
   Lb("do outro lado do país", 1620, 720, 36, CINZA, anims=fin(W(0, 1, "país", -.3)))],
  "camera": [[0, 760, 540, 1.06, 0], [S(0, 1), 960, 540, 1.0, 0]], "post": POST,
  "sfx_at": [["tick", W(0, 0, "confirmar")], ["whoosh", S(0, 1)], ["bell", W(0, 1, "banco")]], "why": "gancho: o gesto que todo mundo faz, e o dinheiro chegando do outro lado"},
 {"id": "b-quatro-paradas", "start": [1, 0], "trans": "cut", "bg": FUNDO, "layers": [BOARD] +
   line([(260, "seu banco", W(1, 1, "seu")), (720, "banco de quem recebe", W(1, 1, "recebe")), (1200, "sistema 1", W(1, 1, "dois")), (1660, "sistema 2", W(1, 1, "sistemas"))], 560, S(1, 1)) +
   [T("PARECE SIMPLES", 960, 230, 90, GELO, anims=wipe(.05, .6)),
    L("ic_central", 1430, 860, 1, .55, anims=popin(W(1, 1, "Banco"))), Lb("dentro do Banco Central", 1430, 1000, 36, AMB, anims=fin(W(1, 1, "Central")))],
  "camera": [[0, 960, 420, 1.04, 0], [S(1, 1), 960, 560, 1.0, 0]], "post": POST,
  "sfx_at": [["tick", W(1, 1, "seu")], ["tick", W(1, 1, "recebe")], ["tick", W(1, 1, "dois")], ["bell", W(1, 1, "Central")]], "why": "a promessa: um trajeto escondido com 4 paradas"},
 {"id": "c-80-bilhoes", "start": [2, 0], "trans": "cut", "bg": FUNDO, "layers": [BOARD,
   SOURCE("Fonte: Banco Central, Relatório de Gestão do Pix (2025)"),
   M("2025", 960, 250, 70, CINZA, anims=fin(.05)),
   C(num(0, "≈ ", " bilhões"), 80, S(2, 0, .3), W(2, 0, "bilhões", .3), 960, 450, 150, AMB), Lb("de Pix em um ano", 960, 580, 44, GELO, anims=fin(W(2, 0, "vezes"))),
   T("O CAMINHO", 600, 820, 74, CIA, anims=wipe(W(2, 1, "caminho"), .5)), T("QUEM PAGA", 1320, 820, 74, AMB, anims=wipe(W(2, 1, "paga"), .5)),
   L("underline", 600, 880, 1, .5, anims=wipe(W(2, 1, "passo"), .4))],
  "camera": [[0, 960, 420, 1.06, 0], [S(2, 1), 960, 600, 1.02, 0]], "post": POST,
  "sfx_at": [["riser", .1], ["hit", W(2, 0, "bilhões")], ["tick", W(2, 1, "caminho")], ["tick", W(2, 1, "paga")]], "why": "escala + as duas perguntas do vídeo"},
 cap(1, "A CHAVE"),
 {"id": "d-chaves", "start": [3, 0], "trans": "cut", "bg": FUNDO, "layers": [BOARD,
   L("ic_key", 960, 300, 1, 1.0, anims=wipe(.05, .6)), T("A CHAVE", 960, 470, 90, AMB, anims=fin(.3)),
   Lb("CPF", 420, 760, 54, GELO, anims=popin(W(3, 1, "CPF"))), Lb("celular", 800, 760, 54, GELO, anims=popin(W(3, 1, "celular"))),
   Lb("e-mail", 1160, 760, 54, GELO, anims=popin(W(3, 1, "mail", -.1))), Lb("aleatória", 1540, 760, 54, CIA, anims=popin(W(3, 1, "aleatória"))),
   M("7f3a-9c21-…", 1540, 850, 32, CINZA, anims=fin(W(3, 1, "aleatória", .2)))],
  "camera": [[0, 960, 420, 1.05, 0], [S(3, 1), 960, 600, 1.0, 0]], "post": POST,
  "sfx_at": [["tick", W(3, 1, "CPF")], ["tick", W(3, 1, "celular")], ["tick", W(3, 1, "mail")], ["tick", W(3, 1, "aleatória")]], "why": "os 4 tipos de chave, um por palavra"},
 {"id": "e-diretorio", "start": [4, 0], "trans": "cut", "bg": FUNDO, "layers": [BOARD,
   L("ic_bank", 330, 500, 1, .8, anims=wipe(.05, .5)), Lb("seu banco", 330, 660, 40, GELO, anims=fin(.2)),
   T("?", 640, 360, 150, AMB, anims=popin(S(4, 0, .8))), Lb("quem recebe?", 640, 500, 36, AMB, anims=fin(S(4, 0, 1.0))),
   L("arrow_r_c", 960, 520, 1, .9, anims=wipe(W(4, 1, "consulta"), .5)),
   L("ic_dir", 1440, 490, 1, 1.05, anims=popin(W(4, 1, "catálogo"))), L("ic_central", 1440, 210, 1, .4, anims=fin(W(4, 1, "Banco"))),
   T("DIRETÓRIO DE CHAVES", 1440, 790, 58, CIA, anims=wipe(W(4, 1, "diretório", -.1), .6)), M("(DICT)", 1440, 870, 40, CINZA, anims=fin(W(4, 1, "chaves")))],
  "camera": [[0, 760, 540, 1.04, 0], [S(4, 1), 1060, 540, 1.0, 0]], "post": POST,
  "sfx_at": [["tick", W(4, 0, "sabe")], ["whoosh", W(4, 1, "consulta")], ["bell", W(4, 1, "diretório")]], "why": "a 1ª parada: o catálogo do Banco Central"},
 {"id": "f-920-milhoes", "start": [5, 0], "trans": "cut", "bg": FUNDO, "layers": [BOARD,
   SOURCE("Fontes: Banco Central, Relatório de Gestão do Pix; Agência Gov (nov/2026)"),
   L("ic_key", 520, 210, 1, .55, anims=wipe(.05, .5)), T("CHAVES CADASTRADAS", 1100, 210, 70, GELO, anims=wipe(.2, .6)),
   L("bar_frame", 960, 600, 1, 1.0),
   L("hbar_g", 720, 500, 1, 1.0, sx=.62, anims=wipe(S(5, 0, .4), 1.2)), M("fim de 2025", 330, 410, 34, CINZA, anims=fin(W(5, 0, "fim"))),
   C(num(0, "", " milhões"), 920, S(5, 0, .4), W(5, 0, "chaves"), 1330, 500, 60, GELO),
   L("hbar_c", 760, 720, 1, 1.0, sx=.70, anims=wipe(W(5, 1, "passou"), .7)), M("2026", 330, 630, 34, CINZA, anims=fin(S(5, 1))),
   T("+ DE 1 BILHÃO", 1530, 720, 62, CIA, anims=popin(W(5, 1, "bilhão")))],
  "camera": [[0, 900, 560, 1.02, 0], [S(5, 1), 1020, 600, 1.04, 0]], "post": POST,
  "sfx_at": [["tick", W(5, 0, "novecentos")], ["hit", W(5, 1, "bilhão")]], "why": "o tamanho do catálogo"},
 {"id": "g-nome-2s", "start": [6, 0], "trans": "cut", "bg": FUNDO, "layers": [BOARD,
   L("panel", 560, 480, 1, .82, anims=fin(.05)), M("PARA:", 330, 330, 40, CINZA, anims=fin(.2)), T("Maria S.", 560, 410, 64, GELO, anims=wipe(W(6, 0, "nome"), .4)),
   M("banco: B", 400, 520, 40, GELO, anims=fin(W(6, 0, "banco"))), M("CPF: ***.123.456-**", 560, 600, 34, CINZA, anims=fin(W(6, 0, "banco", .3))),
   T("CONFIRMAR", 560, 760, 56, CIA, anims=popin(W(6, 1, "confirmar"))),
   L("ic_clock", 1450, 420, 1, .8, anims=popin(S(6, 2))),
   M("< 2 s", 1450, 720, 130, AMB, anims=popin(W(6, 2, "dois", -.2))),
   Lb("em 99% das consultas (meta)", 1450, 850, 38, GELO, anims=fin(W(6, 2, "noventa")))],
  "camera": [[0, 760, 520, 1.04, 0], [S(6, 2), 1100, 560, 1.0, 0]], "post": POST,
  "sfx_at": [["tick", W(6, 0, "nome")], ["tick", W(6, 1, "confirmar")], ["bell", W(6, 2, "segundos")]], "why": "por que o nome aparece antes; a meta de tempo da consulta"},
 cap(2, "A ORDEM"),
 {"id": "h-relogio-corre", "start": [7, 0], "trans": "cut", "bg": FUNDO, "layers": [BOARD,
   L("ic_phone", 560, 520, 1, 1.1), T("CONFIRMAR", 560, 520, 44, CIA, anims=popin(W(7, 0, "confirmar"))),
   L("ic_clock", 1360, 480, 1, 1.0, anims=popin(S(7, 1))), C(num(1, "", " s"), 1.0, S(7, 1), S(7, 1, 1.0), 1360, 520, 80, GELO, frm=0),
   Lb("o relógio começa a contar", 1360, 790, 40, AMB, anims=fin(W(7, 1, "relógio")))],
  "camera": [[0, 760, 540, 1.04, 0], [S(7, 1), 1160, 540, 1.04, 0]], "post": POST,
  "sfx_at": [["tick", W(7, 0, "confirmar")], ["riser", S(7, 1)]], "why": "começa a contagem"},
 {"id": "i-checa-monta", "start": [8, 0], "trans": "cut", "bg": FUNDO, "layers": [BOARD,
   L("ic_bank", 360, 330, 1, .7, anims=wipe(.05, .5)), Lb("seu banco confere", 360, 470, 40, GELO, anims=fin(.2)),
   M("✓ saldo", 260, 600, 40, CIA, anims=popin(W(8, 0, "saldo"))), M("✓ limite", 260, 680, 40, CIA, anims=popin(W(8, 0, "limite"))),
   M("✓ cara de golpe?", 360, 760, 40, AMB, anims=popin(W(8, 0, "golpe"))),
   L("panel", 1300, 560, 1, .9, anims=fin(S(8, 1))), M("mensagem pacs.008", 1300, 380, 36, CINZA, anims=fin(W(8, 1, "mensagem"))),
   M("valor:   R$ 50,00", 1300, 500, 42, AMB, anims=wipe(W(8, 1, "valor"), .4)), M("origem:  seu banco", 1300, 590, 42, GELO, anims=wipe(W(8, 1, "origem"), .4)),
   M("destino: banco B", 1300, 680, 42, GELO, anims=wipe(W(8, 1, "destino"), .4))],
  "camera": [[0, 760, 540, 1.03, 0], [S(8, 1), 1080, 540, 1.0, 0]], "post": POST,
  "sfx_at": [["tick", W(8, 0, "saldo")], ["tick", W(8, 0, "limite")], ["drop", W(8, 0, "golpe")], ["tick", W(8, 1, "valor")]], "why": "o que o banco faz antes de soltar a ordem"},
 {"id": "j-rede-spi", "start": [9, 0], "trans": "cut", "bg": FUNDO, "layers": [BOARD,
   L("tunnel", 860, 560, 1, 1.0, anims=wipe(.05, .9)), L("ic_msg", 330, 560, 1, .5, anims=travel(W(9, 0, "viaja"), W(9, 0, "Nacional"), -300)),
   Lb("rede fechada (RSFN)", 860, 400, 42, CINZA, anims=fin(.4)),
   L("pulse", 1450, 560, 1e9, .9, anims=travel(W(9, 0, "Nacional"), W(9, 0, "coração"), -1000)),
   L("ic_server", 1650, 540, 1, .75, anims=popin(W(9, 0, "coração"))), T("SPI", 1650, 830, 80, CIA, anims=popin(W(9, 0, "Sistema", -.1))),
   Lb("Sistema de Pagamentos Instantâneos", 1360, 920, 34, GELO, anims=fin(W(9, 0, "Instantâneos", -.3))),
   L("ic_central", 1650, 230, 1, .4, anims=fin(W(9, 0, "Banco")))],
  "camera": [[0, 700, 540, 1.04, 0], [W(9, 0, "coração"), 1200, 540, 1.0, 0]], "post": POST,
  "sfx_at": [["whoosh", W(9, 0, "viaja")], ["whoosh", W(9, 0, "Nacional")], ["bell", W(9, 0, "Sistema")]], "why": "a viagem pela rede até o coração do Pix (travelling acompanha o pulso)"},
 cap(3, "O DINHEIRO"),
 {"id": "k-pergunta-recebedor", "start": [10, 0], "trans": "cut", "bg": FUNDO, "layers": [BOARD,
   L("ic_server", 420, 480, 1, .7, anims=wipe(.05, .5)), T("SPI", 420, 720, 60, CIA, anims=fin(.2)),
   L("arrow_r", 960, 420, 1, .9, anims=wipe(W(10, 0, "pergunta"), .4)), Lb("a conta existe?", 960, 330, 38, AMB, anims=fin(W(10, 0, "existe"))),
   L("ic_bank_c", 1500, 470, 1, .8, anims=popin(W(10, 0, "recebe"))), Lb("banco de quem recebe", 1500, 670, 38, GELO, anims=fin(W(10, 0, "recebe"))),
   L("check", 1500, 470, 1e9, .5, anims=popin(W(10, 0, "receber", .1))),
   C(num(1, "", " s"), 1.4, W(10, 1, "metade"), W(10, 1, "segundo"), 960, 840, 110, AMB, frm=0), Lb("meta para metade das respostas", 960, 950, 36, GELO, anims=fin(W(10, 1, "metade")))],
  "camera": [[0, 960, 500, 1.03, 0], [S(10, 1), 960, 600, 1.0, 0]], "post": POST,
  "sfx_at": [["whoosh", W(10, 0, "pergunta")], ["tick", W(10, 0, "receber", .1)], ["bell", W(10, 1, "segundo")]], "why": "a 3ª parada: o banco recebedor diz sim"},
 {"id": "l-conta-no-bc", "start": [11, 0], "trans": "cut", "bg": FUNDO, "layers": [BOARD,
   T("O DETALHE", 960, 200, 84, AMB, anims=wipe(.05, .5)),
   L("ic_central", 960, 470, 1, 1.15, anims=fin(.3)),
   L("ic_vault", 700, 760, 1e9, .4, anims=popin(W(11, 1, "conta"))), L("ic_vault", 1220, 760, 1e9, .4, anims=popin(W(11, 1, "conta", .2))),
   Lb("conta do banco A", 700, 870, 34, GELO, z=1e9, anims=fin(W(11, 1, "conta"))), Lb("conta do banco B", 1220, 870, 34, GELO, z=1e9, anims=fin(W(11, 1, "conta", .2))),
   Lb("cada banco direto do Pix tem uma conta no Banco Central", 960, 975, 38, CIA, anims=fin(W(11, 1, "Central")))],
  "camera": [[0, 960, 420, 1.04, 0], [S(11, 1), 960, 600, 1.02, 0]], "post": POST,
  "sfx_at": [["hit", W(11, 0, "detalhe")], ["tick", W(11, 1, "conta")]], "why": "a revelação: o dinheiro não viaja, os bancos têm conta no BC"},
 {"id": "m-lancamentos", "start": [12, 0], "trans": "cut", "bg": FUNDO, "layers": [BOARD,
   L("ledger_minus", 520, 520, 1, 1.0, anims=wipe(.05, .5)), Lb("conta do seu banco", 520, 220, 40, GELO, anims=fin(.1)),
   L("ledger_plus", 1400, 520, 1, 1.0, anims=wipe(.2, .5)), Lb("conta do banco de quem recebe", 1400, 220, 40, GELO, anims=fin(.3)),
   M("− R$ 50", 520, 810, 64, VERM, anims=popin(W(12, 0, "tira"))),
   L("ic_coin", 520, 640, 1e9, .45, anims={"slide": [W(12, 0, "coloca", -.2), W(12, 0, "recebe"), -880, 0], "fade": [W(12, 0, "tira"), W(12, 0, "tira", .2)]}),
   M("+ R$ 50", 1400, 810, 64, CIA, anims=popin(W(12, 0, "recebe"))),
   T("2 LANÇAMENTOS", 960, 950, 76, AMB, anims=wipe(W(12, 1, "dois", -.1), .5)), Lb("nenhum dinheiro viaja", 960, 1030, 36, CINZA, anims=fin(W(12, 1, "viajando")))],
  "camera": [[0, 760, 540, 1.04, 0], [W(12, 0, "coloca"), 1100, 540, 1.04, 0], [S(12, 1), 960, 600, 1.0, 0]], "post": POST,
  "sfx_at": [["drop", W(12, 0, "tira")], ["whoosh", W(12, 0, "coloca", -.2)], ["bell", W(12, 0, "recebe")], ["tick", W(12, 1, "dois")]], "why": "os livros-razão: menos de um lado, mais do outro"},
 {"id": "n-lbtr", "start": [13, 0], "trans": "cut", "bg": FUNDO, "layers": [BOARD,
   SOURCE("Fonte: Banco Central, Relatório Anual do SPI 2025"),
   Lb("1 Pix por vez · na hora", 960, 170, 50, GELO, anims=fin(.05))] +
   [L("pulse", 300 + i * 220, 290, 1, .6, anims=popin(S(13, 0, .3) + i * .25)) for i in range(7)] +
   [L("ic_server", 330, 600, 1, .6, anims=wipe(S(13, 0, 1.0), .5)), T("LIQUIDAÇÃO BRUTA", 1050, 420, 60, CIA, anims=wipe(W(13, 0, "hora"), .5)), Lb("em tempo real, sem esperar o fim do dia", 1050, 500, 38, GELO, anims=fin(W(13, 0, "esperar"))),
    M("< 4,6 s", 1050, 640, 130, AMB, anims=popin(W(13, 1, "quatro", -.2))), Lb("dentro do SPI, em 99% dos Pix (meta)", 1050, 750, 40, GELO, anims=fin(W(13, 1, "noventa"))),
    L("ic_lock", 760, 900, 1, .55, anims=popin(W(13, 2, "irrevogável", -.2))), T("IRREVOGÁVEL", 1160, 910, 64, CIA, anims=wipe(W(13, 2, "irrevogável"), .5))],
  "camera": [[0, 960, 400, 1.06, 0], [S(13, 0, 1.0), 860, 480, 1.03, 0], [S(13, 1), 1000, 560, 1.0, 0], [S(13, 2), 1000, 680, 1.04, 0]], "post": POST,
  "sfx_at": [["tick", S(13, 0, .3)], ["bell", W(13, 1, "segundos")], ["hit", W(13, 2, "irrevogável")]], "why": "liquidação um a um, a meta do SPI e o ponto sem volta"},
 {"id": "o-comprovante", "start": [14, 0], "trans": "cut", "bg": FUNDO, "layers": [BOARD] +
   line([(260, "você", .05), (720, "diretório", .15), (1200, "SPI", .25), (1660, "banco de quem recebe", W(14, 1, "credita"))], 330, .05) +
   [T("O ÚLTIMO PASSO", 960, 160, 76, GELO, anims=wipe(.05, .5)), L("ic_bank_c", 1660, 640, 1, .6, anims=popin(W(14, 1, "credita"))), Lb("credita a conta", 1660, 780, 36, CIA, anims=fin(W(14, 1, "credita"))),
    L("ic_receipt", 960, 760, 1, .8, anims=up(W(14, 1, "comprovante", -.2), .5)), Lb("comprovante", 1260, 780, 44, CIA, anims=fin(W(14, 1, "comprovante")))],
  "camera": [[0, 960, 420, 1.02, 0], [S(14, 1), 960, 580, 1.0, 0]], "post": POST,
  "sfx_at": [["tick", W(14, 1, "credita")], ["bell", W(14, 1, "comprovante")]], "why": "última parada: a linha completa acende e o comprovante aparece"},
 cap(4, "O RELÓGIO"),
 {"id": "p-meta-6-10", "start": [15, 0], "trans": "cut", "bg": FUNDO, "layers": [BOARD,
   SOURCE("Fonte: Banco Central, Manual de Tempos do Pix"),
   T("QUANTO TEMPO?", 960, 200, 90, GELO, anims=wipe(.05, .5)), Lb("o Banco Central mede", 960, 300, 40, CINZA, anims=fin(S(15, 1))),
   L("ic_clock", 960, 640, 1, .8, anims={"pop": [.2, .6], "fade": [.2, .35], "fadeout": [S(15, 2, -.2), S(15, 2, .1)]}),
   L("gauge", 960, 520, 1, 1.6, anims=fin(S(15, 2))), L("gauge_fill", 960, 520, 1, 1.6, sx=1.0, anims=wipe(W(15, 2, "metade"), 1.0)),
   C(num(0, "até ", " s"), 6, W(15, 2, "seis", -.4), W(15, 2, "segundos"), 960, 520, 70, FUNDO, frm=0, z=1e9),
   Lb("metade dos Pix · do confirmar ao comprovante", 960, 640, 40, GELO, anims=fin(W(15, 2, "metade"))),
   L("gauge", 960, 800, 1, 1.6, anims=fin(S(15, 3))), L("gauge_fill", 960, 800, 1, 1.6, anims=wipe(S(15, 3), 1.0)),
   C(num(0, "até ", " s"), 10, W(15, 3, "noventa"), W(15, 3, "dez"), 960, 800, 70, FUNDO, frm=0, z=1e9), Lb("99% dos Pix", 960, 920, 40, GELO, anims=fin(W(15, 3, "noventa")))],
  "camera": [[0, 960, 380, 1.04, 0], [S(15, 2), 960, 560, 1.0, 0], [S(15, 3), 960, 660, 1.02, 0]], "post": POST,
  "sfx_at": [["tick", S(15, 1)], ["bell", W(15, 2, "segundos")], ["bell", W(15, 3, "dez")]], "why": "as metas de ponta a ponta"},
 {"id": "q-40s", "start": [16, 0], "trans": "cut", "bg": FUNDO, "layers": [BOARD,
   T("LIMITE DURO", 960, 190, 90, VERM, anims=wipe(W(16, 0, "limite", -.2), .5)),
   L("ic_clock", 520, 560, 1, 1.0, anims=popin(.15)),
   C(num(0, "", " s"), 40, S(16, 1, .2), W(16, 1, "segundos"), 1250, 520, 220, AMB, frm=0),
   L("cross", 1170, 520, 1e9, .8, anims=popin(W(16, 1, "rejeitado"))), T("REJEITADO", 1250, 760, 86, VERM, anims=popin(W(16, 1, "rejeitado"))),
   Lb("o dinheiro nem sai da conta", 1250, 880, 42, GELO, anims=fin(S(16, 2)))],
  "camera": [[0, 960, 420, 1.06, 0], [S(16, 1), 960, 540, 1.0, 0], [W(16, 1, "rejeitado"), 1100, 600, 1.06, 0]], "post": POST,
  "sfx_at": [["riser", S(16, 1)], ["hit", W(16, 1, "rejeitado")]], "why": "o prazo de 40 s e o que acontece se estourar"},
 {"id": "r-disponivel", "start": [17, 0], "trans": "cut", "bg": FUNDO, "layers": [BOARD,
   SOURCE("Fonte: Banco Central, Relatório Anual do SPI 2025"),
   L("ic_server", 520, 520, 1, 1.0, anims=wipe(.05, .6)), Lb("não pode parar", 520, 800, 44, GELO, anims=fin(W(17, 0, "parar"))),
   C(num(2, "", "%"), 99.98, W(17, 1, "noventa", -.3), W(17, 1, "tempo"), 1300, 500, 150, CIA, frm=90),
   Lb("do tempo disponível · dez/2025", 1300, 630, 40, GELO, anims=fin(W(17, 1, "disponível")))],
  "camera": [[0, 760, 540, 1.04, 0], [S(17, 1), 1100, 540, 1.0, 0]], "post": POST,
  "sfx_at": [["tick", W(17, 0, "parar")], ["bell", W(17, 1, "tempo")]], "why": "disponibilidade"},
 {"id": "s-recordes", "start": [18, 0], "trans": "cut", "bg": FUNDO, "layers": [BOARD,
   SOURCE("Fontes: Banco Central (Relatório SPI 2025); Agência Gov (nov/2026)"),
   T("PICOS ENORMES", 960, 180, 86, GELO, anims=wipe(.05, .5)),
   L("bar_frame", 960, 620, 1, 1.0),
   L("hbar_a", 880, 520, 1, 1.0, sx=.98, anims=wipe(S(18, 0, .3), 1.5)), M("05/12/2025", 300, 440, 34, CINZA, anims=fin(S(18, 0, .3))),
   C(num(0, "", " mi"), 313, S(18, 0, .3), W(18, 1, "milhões"), 1560, 520, 60, GELO),
   L("hbar_c", 900, 740, 1, 1.0, anims=wipe(W(18, 2, "recorde"), .8)), M("nov/2026", 300, 660, 34, CINZA, anims=fin(S(18, 2))),
   C(num(0, "≈ ", " mi"), 320, W(18, 2, "trezentos", -.3), W(18, 2, "vinte", .3), 1600, 740, 60, CIA, frm=313),
   Lb("Pix em um único dia", 960, 960, 40, AMB, anims=fin(W(18, 1, "Pix")))],
  "camera": [[0, 960, 420, 1.04, 0], [S(18, 1), 960, 600, 1.0, 0]], "post": POST,
  "sfx_at": [["tick", W(18, 1, "trezentos")], ["riser", S(18, 2)], ["hit", W(18, 2, "milhões")]], "why": "os recordes de um dia"},
 cap(5, "A CONTA"),
 {"id": "t-gratis", "start": [19, 0], "trans": "cut", "bg": FUNDO, "layers": [BOARD,
   T("QUEM PAGA?", 960, 220, 100, AMB, anims=wipe(.05, .5)),
   L("ic_people", 560, 580, 1, .9, anims=popin(W(19, 1, "pessoa"))), Lb("pessoa física", 560, 760, 44, GELO, anims=fin(W(19, 1, "pessoa"))),
   M("R$ 0,00", 1300, 560, 120, CIA, anims=popin(W(19, 1, "graça"))), Lb("regra do Banco Central desde 2020", 1300, 700, 38, GELO, anims=fin(S(19, 2)))],
  "camera": [[0, 960, 380, 1.05, 0], [S(19, 1), 960, 560, 1.0, 0]], "post": POST,
  "sfx_at": [["hit", W(19, 0, "paga")], ["bell", W(19, 1, "graça")]], "why": "a resposta curta: para você, é grátis"},
 {"id": "u-tarifa", "start": [20, 0], "trans": "cut", "bg": FUNDO, "layers": [BOARD,
   SOURCE("Fonte: Banco Central, Relatório Anual do SPI 2025"),
   L("ic_bank", 400, 470, 1, .9, anims=popin(.1)), Lb("os bancos", 400, 650, 44, GELO, anims=fin(.3)),
   L("arrow_r_c", 860, 470, 1, .8, anims=wipe(W(20, 1, "cobra"), .4)), L("ic_central", 1400, 430, 1, .8, anims=fin(W(20, 1, "Banco"))),
   M("R$ 0,01", 1050, 780, 120, AMB, anims=popin(W(20, 1, "centavo"))), Lb("a cada 10 Pix que o banco recebe", 1050, 900, 44, GELO, anims=fin(W(20, 1, "dez")))],
  "camera": [[0, 760, 520, 1.04, 0], [S(20, 1), 1000, 620, 1.0, 0]], "post": POST,
  "sfx_at": [["tick", W(20, 0, "bancos")], ["bell", W(20, 1, "centavo")]], "why": "quem paga de verdade: a tarifa de 1 centavo"},
 {"id": "v-escala", "start": [21, 0], "trans": "cut", "bg": FUNDO, "layers": [BOARD,
   SOURCE("Fonte: Banco Central, Relatório de Gestão do Pix (2025)"),
   T("TOMOU CONTA DO PAÍS", 960, 200, 80, GELO, anims=wipe(.05, .6)),
   C(num(0, "≈ ", " bilhões"), 80, S(21, 0, .5), W(21, 1, "bilhões"), 560, 520, 90, AMB), Lb("de transações em 2025", 560, 630, 40, GELO, anims=fin(W(21, 1, "transações"))),
   C(num(0, "R$ ", " tri"), 35, W(21, 1, "trinta", -.3), W(21, 1, "trilhões"), 1360, 520, 90, CIA), Lb("movimentados (mais de)", 1360, 630, 40, GELO, anims=fin(W(21, 1, "reais")))],
  "camera": [[0, 960, 380, 1.04, 0], [S(21, 1), 960, 560, 1.0, 0]], "post": POST,
  "sfx_at": [["tick", W(21, 1, "oitenta")], ["bell", W(21, 1, "reais")]], "why": "o resultado do custo baixo"},
 {"id": "w-154mi", "start": [22, 0], "trans": "cut", "bg": FUNDO, "layers": [BOARD,
   SOURCE("Fonte: Agência Gov, com dados do Banco Central (out/2026)"),
   C(num(0, "", " milhões"), 154, S(22, 0, .2), W(22, 0, "pessoas"), 960, 330, 130, AMB), Lb("de pessoas usavam o Pix · out/2026", 960, 460, 44, GELO, anims=fin(W(22, 0, "usavam"))),
   L("dots_people", 960, 700, 1, 1.4, anims=wipe(S(22, 1), .8)), T("9 EM CADA 10 ADULTOS", 960, 880, 70, CIA, anims=wipe(W(22, 1, "nove"), .6))],
  "camera": [[0, 960, 420, 1.04, 0], [S(22, 1), 960, 640, 1.02, 0]], "post": POST,
  "sfx_at": [["bell", W(22, 0, "pessoas")], ["tick", W(22, 1, "nove")]], "why": "quantas pessoas usam"},
 {"id": "x-golpe", "start": [23, 0], "trans": "cut", "bg": FUNDO, "layers": [BOARD,
   L("ic_alert", 960, 300, 1, .9, anims=popin(.1)), T("A VELOCIDADE ATRAI GOLPISTA", 960, 500, 66, VERM, anims=wipe(.3, .7)),
   L("ic_shield", 420, 780, 1, .55, anims=popin(W(23, 1, "devolução"))), Lb("devolução especial (MED)", 420, 940, 36, CIA, anims=fin(W(23, 1, "devolução"))),
   L("ic_cell_new", 1200, 780, 1, .55, anims=popin(W(23, 1, "celular", -.6))),
   M("R$ 200 / Pix", 1580, 740, 46, AMB, anims=popin(W(23, 1, "duzentos"))), M("R$ 1.000 / dia", 1580, 820, 46, AMB, anims=popin(W(23, 1, "mil"))),
   Lb("celular não cadastrado", 1400, 940, 36, GELO, anims=fin(W(23, 1, "cadastrado")))],
  "camera": [[0, 960, 420, 1.03, 0], [S(23, 1), 960, 620, 1.0, 0]], "post": POST,
  "sfx_at": [["hit", W(23, 0, "golpista")], ["tick", W(23, 1, "devolução")], ["tick", W(23, 1, "duzentos")], ["tick", W(23, 1, "mil")]], "why": "o outro lado da velocidade e as regras novas"},
 {"id": "y-recap", "start": [24, 0], "trans": "cut", "bg": FUNDO, "layers": [BOARD] +
   line([(260, "você", S(24, 0, .3)), (720, "1 bilhão de chaves", W(24, 1, "catálogo")), (1200, "rede fechada", W(24, 2, "rede")), (1660, "Banco Central", W(24, 3, "Banco"))], 560, S(24, 0, .3)) +
   [L("pulse", 1660, 560, 1e9, 1.0, anims={"slide": [W(24, 1, "consultou"), W(24, 3, "Central"), -1400, 0], "fade": [S(24, 1), S(24, 1, .1)]}),
    T("DA PRÓXIMA VEZ…", 960, 260, 80, GELO, anims=wipe(.05, .5))],
  "camera": [[0, 700, 540, 1.06, 0], [W(24, 3, "Central"), 1220, 540, 1.06, 0]], "post": POST,
  "sfx_at": [["tick", W(24, 1, "catálogo")], ["tick", W(24, 2, "rede")], ["bell", W(24, 3, "Banco")]], "why": "recapitulação: o trajeto inteiro numa linha só (travelling)"},
 {"id": "z-bolso", "start": [25, 0], "trans": "fade", "bg": FUNDO, "layers": [BOARD,
   L("ic_phone", 960, 450, 1, 1.0, anims={"slide": [W(25, 0, "guardar"), W(25, 0, "bolso", .4), 0, 0], "fadeout": [W(25, 0, "bolso"), W(25, 0, "bolso", .6)]}),
   L("check", 960, 450, 1e9, .45, anims=popin(.1)),
   T("POR TRÁS DE TUDO", 960, 820, 64, GELO, tracking=6, z=1e9, anims={"fade": [W(25, 0, "bolso", .3), W(25, 0, "bolso", .9)]})],
  "camera": [[0, 960, 520, 1.04, 0], [S(25, 0, 3.5), 960, 560, 1.0, 0]], "post": POST, "sfx_at": [["bell", W(25, 0, "bolso")]], "why": "fecho: tudo isso antes de guardar o celular"},
]
for _s in scenes:          # tudo na mesma profundidade da cena (só a fonte no topo e a assinatura final ficam presas à tela)
    for _l in _s["layers"]:
        _l.pop("prefix", None)
        if _l.get("z") == 1e9 and not (_l.get("text", "").startswith("Fonte") or _l.get("text") == "POR TRÁS DE TUDO"): _l["z"] = 1.0
