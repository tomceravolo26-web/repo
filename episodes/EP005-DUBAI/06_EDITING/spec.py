"""EP005 — "A linha do horizonte". Dubai contada num horizonte de deserto ao entardecer: a régua de anos corre no horizonte e a silhueta
da cidade ganha uma peça por capítulo. S(p, s, off) = início da frase; W(p, s, "palavra") = instante da palavra.
Direção: 00_DIRECAO/direcao-de-arte.md. Nenhum logotipo, nenhum prédio reconhecível, nenhuma pessoa real."""
R = "04_VISUALS/dubai/"
AREIA, SOL, ROSA, LILAS, SILH, NOITE = "#F4E3C3", "#FF8A3D", "#E8577D", "#A99BD0", "#140C22", "#1E1433"

SUBS = {"font": "DM Sans", "size": 56, "bold": 1, "primary": "&H00C3E3F4", "accent": "&H003D8AFF", "outline": "&H0033141E",
        "back": "&H00000000", "border_style": 1, "outline_w": 4.5, "shadow": 0, "spacing": 0.3, "margin_v": 56, "max_chars": 40, "music_db": -16,
        "audio_dir": "03_AUDIO/longo", "tag": "_ep5",
        "keywords": r"((?:\b(?:Dubai|petróleo|pérolas?|Creek|Jebel Ali|Jafza|Emirates|zona franca|porto|aeroporto|Abu Dhabi|comércio|PIB)\b)|(?:US\$ ?[\d.,]+(?: (?:mil|mi|bi)lh(?:ão|ões))?)|(?:\d+(?:,\d+)?%)|(?:\b\d+(?:[.,]\d+)? (?:bilhões|milhões|mil|empresas|aviões|países)\b))",
        "spell": {"mil oitocentos e oitenta e um": "1881", "mil novecentos e sessenta e seis": "1966", "mil novecentos e noventa e um": "1991",
                  "mil novecentos e setenta e nove": "1979", "mil novecentos e oitenta e cinco": "1985",
                  "dois mil e vinte e cinco": "2025", "dois mil e vinte e quatro": "2024", "dois mil e catorze": "2014", "dois mil e nove": "2009",
                  "dois mil e trinta e três": "2033", "doze mil": "12 mil", "quatro milhões e meio": "4 milhões e meio",
                  "noventa e cinco por cento": "95%", "quatro por cento": "4%", "trinta e seis por cento": "36%",
                  "quatrocentos e dez mil": "410 mil", "quarenta quilômetros": "40 km", "dezenove empresas": "19 empresas",
                  "onze mil": "11 mil", "cento e cinquenta e sete": "157", "dez milhões de dólares": "US$ 10 milhões",
                  "duzentos e setenta": "270", "noventa e dois vírgula três milhões": "92,3 milhões",
                  "dezoito vírgula setenta e dois milhões": "18,72 milhões", "vinte e seis bilhões de dólares": "US$ 26 bilhões",
                  "dez bilhões de dólares": "US$ 10 bilhões", "quatro vírgula um bilhões": "4,1 bilhões", "D trinta e três": "D33",
                  "anos vinte e os anos trinta": "anos 20 e os anos 30", "anos cinquenta": "anos 50", "dois aviões": "2 aviões", "Três anos": "3 anos"}}

class Mk(list):
    def __add__(self, o): return Mk(["s", self[1], self[2], self[3] + o]) if isinstance(o, (int, float)) else list(self) + o
    __radd__ = __add__
def S(p, s, off=0.0): return Mk(["s", p, s, off])
class MkW(list):
    def __add__(self, o): return MkW(["w", self[1], self[2], self[3], self[4] + o]) if isinstance(o, (int, float)) else list(self) + o
    __radd__ = __add__
def W(p, s, palavra, off=0.0): return MkW(["w", p, s, palavra, off])

def L(img, x=960, y=540, z=1.0, scale=1.0, **kw): d = {"img": R + img + ".png", "x": x, "y": y, "z": z, "scale": scale}; d.update(kw); return d
def T(text, x, y, size=80, color=AREIA, z=1.0, font="mont", weight="ExtraBold", **kw):
    d = {"text": text, "x": x, "y": y, "size": size, "color": color, "z": z, "font": font, "weight": weight, "shadow": False}; d.update(kw); return d
def Lb(text, x, y, size=40, color=AREIA, z=1.0, **kw): return T(text, x, y, size, color, z, "dmsans", "Bold", **kw)
def num(dec, pre="", suf=""):
    return f"lambda v: '{pre}' + ('{{:,.{dec}f}}'.format(v)).replace(',', 'X').replace('.', ',').replace('X', '.') + '{suf}'"
def fin(t0, d=.4): return {"fade": [t0, t0 + d], "slide": [t0, t0 + d + .1, 0, 24]}
def popin(t0): return {"pop": [t0, t0 + .4], "fade": [t0, t0 + .15]}
def C(fmt, to, t0, t1, x, y, size=150, color=SOL, frm=0.0, z=1.0, **kw):
    """número FIXO que entra com pop no instante t0 (contador animado mostrava valores intermediários enganosos, ex.: "< 6.319")"""
    return T(eval(fmt)(to), x, y, size, color, z, "mont", "ExtraBold", anims=popin(t0), **kw)
def wipe(t0, d=.6): return {"reveal": [t0, t0 + d, "right"], "fade": [t0, t0 + .05]}
def up(t0, d=.6): return {"reveal": [t0, t0 + d, "up"], "fade": [t0, t0 + .05]}
def travel(t0, t1, dx, dy=0): return {"slide": [t0, t1, dx, dy], "fade": [t0 + (-.1), t0]}

SKY = L("sky", 960, 540, 3, 1.25)
POST = {"vignette": .3, "grain_amt": .02}
SOURCE = lambda text, t0=.6: Lb(text, 960, 46, 24, LILAS, z=1e9, anims={"fade": [t0, t0 + .5]})
STAGES = ["sk_vila", "sk_porto", "sk_torres", "sk_alta"]
def city(n, t_new=None):
    """silhueta da cidade até a fase n (0 = vazio); a peça nova sobe do horizonte em t_new"""
    out = []
    for i in range(n):
        a = up(t_new, 1.0) if (t_new is not None and i == n - 1) else None
        out.append(L(STAGES[i], 960, 600, 1.0, 1.0, **({"anims": a} if a else {})))
    return out
def ruler(marks, t_on=.1):
    """régua de anos no horizonte (y 880); marks = [(x, ano, instante)]"""
    out = [L("ruler", 960, 880, 1.3, 1.0), L("ruler_on", 960, 880, 1.3, 1.0, anims=wipe(t_on, max(.6, marks[-1][2] - t_on if marks else .6)))]
    for x, ano, t in marks:
        out += [L("tick_on", x, 880, 1.3, 1.0, anims=popin(t)), Lb(ano, x, 940, 36, SOL, z=1.3, anims=fin(t))]
    return out

def cap(n, ano, title, stage, dur=2.6):
    """vinheta de capítulo: o ano acende na régua do horizonte e a cidade daquele momento aparece"""
    return {"id": f"cap{n}", "insert": dur, "trans": "fade", "sfx": "whoosh", "bg": NOITE, "layers": [SKY] + city(stage) + [
        L("ruler", 960, 880, 1.3, 1.0), L("ruler_on", 960, 880, 1.3, 1.0, anims=wipe(.1, 1.2)),
        T(ano, 960, 260, 150, SOL, anims=popin(.4)), T(title, 960, 430, 96, AREIA, tracking=6, anims=wipe(.7, .8)),
        Lb(f"CAPÍTULO {n} DE 5", 960, 520, 32, LILAS, tracking=6, anims=fin(1.1))],
        "camera": [[0, 880, 540, 1.04, 0], [dur, 1040, 540, 1.0, 0]], "post": POST, "sfx_at": [["bell", .5]], "why": "vinheta: em que ponto da linha do tempo estamos"}

scenes = [
 # ---------- GANCHO ----------
 {"id": "a-1881", "start": [0, 0], "trans": "cut", "bg": NOITE, "layers": [SKY,
   SOURCE("Fonte: Dubai Statistics Center, via Gulf News (jul/2026)"),
   T("1881", 520, 200, 120, SOL, anims=popin(.05)), C(num(0, "< ", ""), 12000, .2, W(0, 0, "moradores"), 520, 330, 110, AREIA), Lb("moradores", 520, 420, 40, AREIA, anims=fin(W(0, 0, "moradores"))),
   T("2025", 1400, 200, 120, SOL, anims=popin(S(0, 1))), T("+ DE 4,5 MILHÕES", 1440, 330, 66, AREIA, anims=popin(W(0, 1, "passava"))), Lb("moradores", 1400, 420, 40, AREIA, anims=fin(W(0, 1, "passava", .3))),
   L("arrow_r", 940, 330, 1, .4, anims=wipe(S(0, 1), .5))] + city(1) + [L("sk_alta", 960, 600, 1.0, 1.0, anims=up(S(0, 1, .3), 1.2)), L("sk_torres", 960, 600, 1.0, 1.0, anims=up(S(0, 1, .6), 1.2)), L("sk_porto", 960, 600, 1.0, 1.0, anims=up(S(0, 1, .9), 1.0))],
  "camera": [[0, 760, 520, 1.06, 0], [S(0, 1), 1160, 540, 1.0, 0]], "post": POST,
  "sfx_at": [["bell", W(0, 0, "moradores")], ["riser", S(0, 1)], ["hit", W(0, 1, "passava")]], "why": "gancho: o salto de escala, do vazio à cidade (pan da esquerda para a direita = do passado ao presente)"},
 {"id": "b-nao-petroleo", "start": [1, 0], "trans": "cut", "bg": NOITE, "layers": [SKY,
   SOURCE("Fonte: Governo de Dubai, portal oficial (dubai.ae)"),
   L("ic_drop", 960, 330, 1, .8, anims=popin(.1)), T("PETRÓLEO?", 960, 560, 90, AREIA, anims=wipe(.3, .4)),
   L("cross", 960, 330, 1, .7, anims=popin(W(1, 1, "problema"))),
   L("stack", 960, 760, 1, 1.1, anims=wipe(S(1, 2), 1.0)), T("+ DE 95% NÃO VEM DO PETRÓLEO", 900, 760, 54, NOITE, anims=fin(W(1, 2, "cinco"))),
   Lb("petróleo", 1560, 860, 32, LILAS, anims=fin(W(1, 2, "petróleo")))],
  "camera": [[0, 960, 420, 1.05, 0], [S(1, 2), 960, 600, 1.0, 0]], "post": POST,
  "sfx_at": [["tick", W(1, 0, "petróleo")], ["drop", W(1, 1, "problema")], ["hit", W(1, 2, "cinco")]], "why": "derruba a resposta óbvia com o dado do governo"},
 {"id": "c-promessa", "start": [2, 0], "trans": "cut", "bg": NOITE, "layers": [SKY] + city(0) + [
   T("DE ONDE VEIO", 960, 260, 100, AREIA, anims=wipe(.05, .6)), T("O DINHEIRO?", 960, 380, 100, SOL, anims=wipe(.4, .6)),
   L("ic_pearl", 520, 640, 1, .55, anims=popin(S(2, 1, .3))), L("arrow_r", 960, 640, 1, .7, anims=wipe(W(2, 1, "pérola"), .6)),
   L("sk_alta", 960, 600, 1.0, 1.0, anims=up(W(2, 1, "movimentadas"), 1.0))],
  "camera": [[0, 900, 400, 1.06, 0], [S(2, 1), 1000, 560, 1.0, 0], [S(2, 1, 7.0), 1040, 530, 1.05, 0]], "post": POST,
  "sfx_at": [["tick", W(2, 1, "pérola")], ["whoosh", W(2, 1, "movimentadas")]], "why": "a promessa: da pérola à cidade"},
 cap(1, "1881", "A PÉROLA", 0),
 {"id": "d-mar", "start": [3, 0], "trans": "cut", "bg": NOITE, "layers": [SKY] + city(1) + [
   L("ic_dhow", 640, 700, 1, .9, anims=travel(.05, S(3, 1, 3.0), -300)), Lb("Golfo", 1400, 330, 44, LILAS, anims=fin(W(3, 1, "Golfo"))),
   L("ic_shell", 1350, 600, 1, .7, anims=popin(W(3, 1, "pérolas"))), L("ic_pearl", 1350, 600, 1, .3, anims=popin(W(3, 1, "pérolas", .2))),
   T("DUBAI VIVIA DO MAR", 960, 200, 80, AREIA, anims=wipe(.1, .6))],
  "camera": [[0, 800, 560, 1.05, 0], [S(3, 1, 3.0), 1100, 560, 1.0, 0]], "post": POST,
  "sfx_at": [["whoosh", .1], ["tick", W(3, 1, "pérolas")]], "why": "antes do petróleo: o barco de pérola (travelling acompanha o barco)"},
 {"id": "e-desabou", "start": [4, 0], "trans": "cut", "bg": NOITE, "layers": [SKY] + city(1) + [
   Lb("anos 20 e 30", 960, 180, 52, SOL, anims=fin(W(4, 0, "vinte"))), L("ic_pearl", 960, 360, 1, .6), L("arrow_d", 960, 360, 1, .9, anims=up(W(4, 0, "desabou"), .5)),
   Lb("pérola cultivada no Japão", 480, 560, 42, AREIA, anims=fin(W(4, 1, "Japão"))), Lb("Grande Depressão", 1440, 560, 42, AREIA, anims=fin(W(4, 1, "Depressão"))),
   T("A RENDA SUMIU", 960, 700, 86, ROSA, anims=wipe(W(4, 1, "sumiu", -.2), .5))],
  "camera": [[0, 960, 420, 1.05, 0], [S(4, 1), 960, 560, 1.0, 0]], "post": POST,
  "sfx_at": [["drop", W(4, 0, "desabou")], ["tick", W(4, 1, "Japão")], ["tick", W(4, 1, "Depressão")], ["hit", W(4, 1, "sumiu")]], "why": "as duas causas da queda, uma por palavra"},
 {"id": "f-creek", "start": [5, 0], "trans": "cut", "bg": NOITE, "layers": [SKY] + city(1) + [
   L("ic_creek", 960, 760, 1, 1.4, anims=wipe(.1, 1.0)), T("O CREEK", 960, 220, 96, AREIA, anims=wipe(W(5, 0, "Creek"), .5)),
   Lb("o braço de mar que corta a cidade", 960, 320, 40, LILAS, anims=fin(W(5, 0, "braço"))),
   L("ic_dredge", 620, 520, 1, .8, anims=popin(S(5, 1, .2))), Lb("fim dos anos 50: dragagem", 620, 650, 38, SOL, anims=fin(W(5, 1, "cinquenta"))),
   L("ic_ship", 1350, 560, 1, .45, anims=travel(W(5, 1, "navios"), W(5, 1, "entrar", .4), 400))],
  "camera": [[0, 760, 540, 1.04, 0], [S(5, 1), 1140, 540, 1.0, 0]], "post": POST,
  "sfx_at": [["tick", W(5, 0, "Creek")], ["bell", W(5, 1, "dragar")], ["whoosh", W(5, 1, "navios")]], "why": "o que sobrou e a 1ª grande obra"},
 {"id": "g-repara", "start": [6, 0], "trans": "cut", "bg": NOITE, "layers": [SKY] + city(1) + [
   T("ANTES DO PETRÓLEO", 960, 300, 90, LILAS, anims=wipe(.1, .5)), T("A 1ª OBRA FOI PRO COMÉRCIO", 960, 450, 80, SOL, anims=wipe(W(6, 0, "comércio", -.4), .6)),
   L("underline", 960, 520, 1, .9, anims=wipe(W(6, 0, "comércio"), .4))],
  "camera": [[0, 960, 500, 1.0, 0], [S(6, 0, 5.0), 960, 470, 1.06, 0]], "post": POST,
  "sfx_at": [["hit", W(6, 0, "comércio")]], "why": "a ideia que guia o vídeo inteiro"},
 cap(2, "1966", "O PETRÓLEO", 1),
 {"id": "h-fateh", "start": [7, 0], "trans": "cut", "bg": NOITE, "layers": [SKY,
   SOURCE("Fontes: Gulf News (2018); DEWA, governo de Dubai")] + city(1) + [
   L("ic_rig", 1400, 560, 1, .9, anims=up(.1, .8)), T("1966", 640, 280, 130, SOL, anims=popin(W(7, 0, "sessenta"))), Lb("campo de Fateh, no mar", 640, 400, 44, AREIA, anims=fin(W(7, 0, "Fateh"))),
   T("1969", 640, 560, 100, AREIA, anims=popin(S(7, 1))), Lb("1º navio carregado", 640, 660, 40, AREIA, anims=fin(W(7, 1, "navio"))),
   L("ic_ship", 1000, 760, 1, .5, anims=travel(W(7, 1, "navio"), W(7, 1, "carregado", 1.0), -400))],
  "camera": [[0, 760, 520, 1.04, 0], [S(7, 1), 1100, 560, 1.0, 0]], "post": POST,
  "sfx_at": [["bell", W(7, 0, "sessenta")], ["whoosh", W(7, 1, "navio")]], "why": "a descoberta e a 1ª exportação"},
 {"id": "i-pouco", "start": [8, 0], "trans": "cut", "bg": NOITE, "layers": [SKY,
   SOURCE("Fonte: MEED (abr/2015)")] + city(1) + [
   T("DUBAI TINHA POUCO", 960, 200, 90, AREIA, anims=wipe(.05, .6)),
   L("dots", 960, 470, 1, 1.0, anims=wipe(S(8, 1), .8)), Lb("reservas de petróleo do país", 960, 380, 40, LILAS, anims=fin(S(8, 1))),
   L("ring", 1408, 470, 1, .5, anims=popin(W(8, 1, "quatro"))), T("≈ 4%", 1408, 620, 96, SOL, anims=popin(W(8, 1, "quatro"))), Lb("eram de Dubai", 1408, 700, 38, AREIA, anims=fin(W(8, 1, "emirado", 2.0)))],
  "camera": [[0, 960, 420, 1.04, 0], [S(8, 1), 1060, 540, 1.0, 0]], "post": POST,
  "sfx_at": [["drop", W(8, 0, "pouco")], ["hit", W(8, 1, "quatro")]], "why": "a fatia pequena de Dubai nas reservas do país"},
 {"id": "j-pico", "start": [9, 0], "trans": "cut", "bg": NOITE, "layers": [SKY,
   SOURCE("Fontes: Gulf News (2018); MEED (2015)")] + city(1) + [
   L("bar_frame", 960, 520, 1, 1.0),
   L("vbar_s", 560, 560, 1, .45, sy=.35, anims=up(S(9, 0, .2), .6)), L("vbar_s", 760, 520, 1, .45, sy=.55, anims=up(S(9, 0, .6), .6)),
   L("vbar_s", 960, 470, 1, .45, sy=.8, anims=up(W(9, 0, "pico"), .6)), T("1991", 960, 700, 50, AREIA, anims=fin(W(9, 0, "noventa"))),
   C(num(0, "", " mil barris/dia"), 410, W(9, 0, "pico"), W(9, 0, "barris"), 960, 260, 70, SOL),
   L("vbar_l", 1160, 560, 1, .45, sy=.35, anims=up(S(9, 1), .5)), L("vbar_l", 1360, 600, 1, .45, sy=.15, anims=up(S(9, 1, .3), .5)),
   L("arrow_d", 1500, 420, 1, .7, anims=up(W(9, 1, "caiu"), .4))],
  "camera": [[0, 900, 540, 1.04, 0], [S(9, 1), 1060, 540, 1.0, 0]], "post": POST,
  "sfx_at": [["riser", S(9, 0)], ["hit", W(9, 0, "barris")], ["drop", W(9, 1, "caiu")]], "why": "o pico de 1991 e a queda (barras que sobem e descem)"},
 {"id": "k-outra-coisa", "start": [10, 0], "trans": "cut", "bg": NOITE, "layers": [SKY] + city(1) + [
   L("ic_drop", 620, 500, 1, .6, anims=popin(.1)), L("arrow_r", 960, 500, 1, .6, anims=wipe(W(10, 0, "dinheiro"), .5)), L("ic_coin", 1300, 500, 1, .7, anims=popin(W(10, 0, "dinheiro"))),
   T("O PETRÓLEO VIROU", 960, 220, 76, AREIA, anims=wipe(.2, .5)), T("O DINHEIRO PRA CONSTRUIR", 960, 320, 64, SOL, anims=wipe(W(10, 0, "construir"), .6)),
   L("sk_porto", 960, 600, 1.0, 1.0, anims=up(W(10, 0, "depois"), .9))],
  "camera": [[0, 900, 480, 1.04, 0], [S(10, 0, 4.0), 1020, 540, 1.0, 0]], "post": POST,
  "sfx_at": [["tick", W(10, 0, "dinheiro")], ["whoosh", W(10, 0, "depois")]], "why": "virada: petróleo vira capital para construir"},
 cap(3, "1979", "O PORTO", 2),
 {"id": "l-jebel-ali", "start": [11, 0], "trans": "cut", "bg": NOITE, "layers": [SKY,
   SOURCE("Fonte: Gulf News (dez/2019)")] + city(2) + [
   T("JEBEL ALI", 960, 200, 100, AREIA, anims=wipe(.2, .5)), Lb("aberto em 1979, a ~40 km do centro", 960, 300, 42, LILAS, anims=fin(W(11, 0, "quilômetros"))),
   L("ic_crane", 1450, 540, 1, .8, anims=up(.1, .6)), L("ic_ship", 700, 600, 1, .8, anims=travel(S(11, 0, .3), S(11, 1), -500)),
   T("O MAIOR PORTO ARTIFICIAL DO MUNDO", 960, 430, 54, SOL, anims=wipe(W(11, 1, "maior"), .6)), Lb("na época", 960, 495, 34, LILAS, anims=fin(W(11, 1, "época", 1.0)))],
  "camera": [[0, 760, 540, 1.05, 0], [S(11, 1), 1100, 520, 1.0, 0]], "post": POST,
  "sfx_at": [["whoosh", S(11, 0, .3)], ["bell", W(11, 0, "Jebel")], ["hit", W(11, 1, "maior")]], "why": "o porto: navio entra, guindaste sobe"},
 {"id": "m-jafza-19", "start": [12, 0], "trans": "cut", "bg": NOITE, "layers": [SKY] + city(2) + [
   T("1985", 520, 230, 110, SOL, anims=popin(.1)), T("ZONA FRANCA", 520, 360, 76, AREIA, anims=wipe(W(12, 0, "zona"), .5)), Lb("Jafza, do lado do porto", 520, 440, 40, LILAS, anims=fin(W(12, 0, "Jafza"))),
   L("ic_box", 1350, 300, 1, .6, anims=popin(S(12, 1))), T("19", 1350, 470, 150, SOL, anims=popin(W(12, 1, "dezenove"))), Lb("empresas no começo", 1350, 570, 40, AREIA, anims=fin(W(12, 1, "empresas")))],
  "camera": [[0, 760, 480, 1.04, 0], [S(12, 1), 1140, 520, 1.0, 0]], "post": POST,
  "sfx_at": [["bell", W(12, 0, "zona")], ["hit", W(12, 1, "dezenove")]], "why": "a zona franca nasce pequena"},
 {"id": "n-ideia", "start": [13, 0], "trans": "cut", "bg": NOITE, "layers": [SKY,
   SOURCE("Fontes: Dubai Media Office (mai/2025); DP World")] + city(2) + [
   L("ic_ship", 380, 500, 1, .55, anims=travel(.1, W(13, 0, "chegassem"), -300)), Lb("chegam", 380, 620, 38, AREIA, anims=fin(W(13, 0, "chegassem"))),
   L("ic_box", 960, 500, 1, .55, anims=popin(W(13, 0, "distribuídas"))), Lb("são distribuídas", 960, 620, 38, AREIA, anims=fin(W(13, 0, "distribuídas"))),
   L("ic_ship", 1540, 500, 1, .55, anims=travel(W(13, 0, "saíssem"), W(13, 0, "Dubai", .8), 300)), Lb("e saem de novo", 1540, 620, 38, AREIA, anims=fin(W(13, 0, "saíssem"))),
   T("A IDEIA DA ZONA FRANCA", 960, 250, 76, AREIA, anims={"reveal": [.1, .6, "right"], "fade": [.1, .15], "fadeout": [S(13, 1, -.3), S(13, 1)]}), C(num(0, "+ de ", ""), 11000, S(13, 1), W(13, 1, "empresas"), 960, 250, 110, SOL), Lb("empresas de 157 países", 960, 360, 44, AREIA, anims=fin(W(13, 1, "países", -.4)))],
  "camera": [[0, 700, 560, 1.03, 0], [S(13, 1), 1100, 480, 1.03, 0]], "post": POST,
  "sfx_at": [["tick", W(13, 0, "chegassem")], ["tick", W(13, 0, "distribuídas")], ["whoosh", W(13, 0, "saíssem")], ["hit", W(13, 1, "empresas")]], "why": "como funciona a zona franca, em 3 passos, e o tamanho de hoje"},
 {"id": "o-36", "start": [14, 0], "trans": "cut", "bg": NOITE, "layers": [SKY,
   SOURCE("Fonte: Dubai Media Office (mai/2025)")] + city(2) + [
   T("PORTO + ZONA FRANCA", 960, 220, 84, AREIA, anims=wipe(.1, .6)),
   L("hbar_l", 960, 450, 1, 1.0), L("hbar_s", 960 - 550 * .64, 450, 1, 1.0, sx=.36, anims=wipe(W(14, 0, "trinta"), .8)),
   T("36%", 600, 340, 110, SOL, anims=popin(W(14, 0, "seis"))), Lb("do PIB de Dubai", 1320, 340, 44, AREIA, anims=fin(W(14, 0, "PIB")))],
  "camera": [[0, 960, 420, 1.04, 0], [W(14, 0, "trinta"), 960, 480, 1.0, 0]], "post": POST,
  "sfx_at": [["riser", W(14, 0, "juntos")], ["hit", W(14, 0, "seis")]], "why": "o peso do porto e da zona franca na economia"},
 cap(4, "1985", "O AVIÃO", 3),
 {"id": "p-emirates", "start": [15, 0], "trans": "cut", "bg": NOITE, "layers": [SKY,
   SOURCE("Fonte: The National (out/2025)")] + city(3) + [
   T("OUTRA APOSTA", 960, 200, 84, AREIA, anims=wipe(.05, .5)),
   L("plane_small", 520, 440, 1, 1.0, anims=popin(W(15, 1, "dois"))), L("plane_small", 520, 540, 1, 1.0, anims=popin(W(15, 1, "dois", .2))), Lb("2 aviões alugados", 520, 640, 40, AREIA, anims=fin(W(15, 1, "alugados"))),
   T("US$ 10 MI", 1350, 480, 110, SOL, anims=popin(W(15, 1, "milhões"))), Lb("de capital inicial", 1350, 580, 40, AREIA, anims=fin(W(15, 1, "capital"))),
   Lb("1º voo: outubro de 1985", 960, 300, 40, LILAS, anims=fin(S(15, 1, .2))), L("ic_plane", 1500, 410, 1, .45, anims={"slide": [S(15, 1, .2), W(15, 1, "dois"), -1100, 60], "fade": [S(15, 1, .1), S(15, 1, .3)], "fadeout": [W(15, 1, "dois", -.3), W(15, 1, "dois")]})],
  "camera": [[0, 960, 420, 1.04, 0], [S(15, 1), 960, 540, 1.0, 0]], "post": POST,
  "sfx_at": [["tick", W(15, 1, "dois")], ["hit", W(15, 1, "milhões")]], "why": "o começo pequeno da companhia aérea"},
 {"id": "q-aeroporto", "start": [16, 0], "trans": "cut", "bg": NOITE, "layers": [SKY,
   SOURCE("Fontes: The National (2025); Dubai Media Office (jan/2025)")] + city(3) + [
   L("plane_small", 1600, 200, 1, .8, anims={"slide": [.1, S(16, 2, 3.0), -1300, 60], "fade": [0, .1]}),
   T("≈ 270 AVIÕES", 500, 380, 70, AREIA, anims=popin(W(16, 0, "setenta"))),
   C(num(1, "", " mi"), 92.3, S(16, 1, .3), W(16, 1, "passageiros"), 1300, 400, 130, SOL), Lb("de passageiros em 2024", 1300, 500, 40, AREIA, anims=fin(W(16, 1, "passageiros"))),
   T("Nº 1 DO MUNDO EM VOOS INTERNACIONAIS", 960, 610, 50, SOL, anims=wipe(W(16, 2, "movimentado"), .6)), Lb("desde 2014", 960, 670, 36, LILAS, anims=fin(W(16, 2, "catorze")))],
  "camera": [[0, 760, 460, 1.04, 0], [S(16, 1), 1100, 500, 1.0, 0], [S(16, 2), 960, 560, 1.02, 0]], "post": POST,
  "sfx_at": [["whoosh", .1], ["tick", W(16, 0, "setenta")], ["hit", W(16, 1, "passageiros")], ["bell", W(16, 2, "movimentado")]], "why": "o tamanho de hoje: frota e aeroporto"},
 {"id": "r-turista", "start": [17, 0], "trans": "cut", "bg": NOITE, "layers": [SKY,
   SOURCE("Fonte: Dubai Media Office / DET (fev/2025)")] + city(3) + [
   L("ic_bag", 960, 300, 1, .7, anims=popin(W(17, 0, "turista"))),
   C(num(2, "", " milhões"), 18.72, S(17, 1, .3), W(17, 1, "milhões"), 960, 500, 120, SOL), Lb("de visitantes internacionais dormiram em Dubai (2024)", 960, 610, 40, AREIA, anims=fin(W(17, 1, "dormiram")))],
  "camera": [[0, 960, 440, 1.05, 0], [S(17, 1), 960, 520, 1.0, 0]], "post": POST,
  "sfx_at": [["tick", W(17, 0, "turista")], ["hit", W(17, 1, "milhões")]], "why": "o avião traz o turista"},
 cap(5, "2009", "O TROPEÇO", 3),
 {"id": "s-dubai-world", "start": [18, 0], "trans": "cut", "bg": NOITE, "layers": [SKY,
   SOURCE("Fontes: Al Jazeera (14/12/2009); Dubai World")] + city(3) + [
   L("ic_vault_crack", 960, 250, 1, .65, anims=popin(.1)),
   Lb("novembro de 2009: Dubai World, do governo", 960, 430, 42, AREIA, anims=fin(W(18, 1, "World"))),
   T("PEDIU PRA ADIAR", 960, 520, 70, ROSA, anims=wipe(W(18, 1, "adiar"), .5)), T("US$ 26 BILHÕES", 960, 630, 96, SOL, anims=popin(W(18, 1, "bilhões")))],
  "camera": [[0, 960, 420, 1.05, 0], [S(18, 1), 960, 580, 1.0, 0]], "post": POST,
  "sfx_at": [["drop", W(18, 0, "tropeço")], ["hit", W(18, 1, "bilhões")]], "why": "o dado-virada: a crise de 2009"},
 {"id": "t-abu-dhabi", "start": [19, 0], "trans": "cut", "bg": NOITE, "layers": [SKY,
   SOURCE("Fonte: Al Jazeera (14/12/2009)")] + city(3) + [
   T("QUEM SEGUROU FOI O VIZINHO", 960, 200, 70, AREIA, anims=wipe(.05, .6)),
   L("ic_hands", 960, 340, 1, .8, anims=popin(W(19, 1, "Abu"))), Lb("Abu Dhabi, a capital do país", 960, 460, 42, LILAS, anims=fin(W(19, 1, "capital"))),
   T("US$ 10 BILHÕES", 960, 560, 96, SOL, anims=popin(W(19, 1, "bilhões"))),
   Lb("US$ 4,1 bilhões pagaram um título que vencia naquele dia", 960, 660, 40, AREIA, anims=fin(W(19, 2, "título")))],
  "camera": [[0, 960, 420, 1.04, 0], [S(19, 2), 960, 580, 1.0, 0]], "post": POST,
  "sfx_at": [["tick", W(19, 1, "Abu")], ["hit", W(19, 1, "bilhões")], ["tick", W(19, 2, "título")]], "why": "o socorro de Abu Dhabi"},
 {"id": "u-risco", "start": [20, 0], "trans": "cut", "bg": NOITE, "layers": [SKY] + city(3) + [
   T("NÃO QUEBROU.", 960, 300, 100, AREIA, anims=wipe(.1, .5)), T("MAS A APOSTA TINHA RISCO.", 960, 440, 80, ROSA, anims=wipe(W(20, 1, "risco", -.3), .6))],
  "camera": [[0, 960, 480, 1.0, 0], [S(20, 1, 2.0), 960, 450, 1.06, 0]], "post": POST,
  "sfx_at": [["hit", W(20, 1, "risco")]], "why": "a lição da crise"},
 {"id": "v-resposta", "start": [21, 0], "trans": "fade", "bg": NOITE, "layers": [SKY] + city(3) + [
   T("COMO DUBAI FICOU RICA?", 960, 200, 80, AREIA, anims=wipe(.05, .6)), T("NÃO FOI SÓ O PETRÓLEO", 960, 300, 64, LILAS, anims=wipe(S(21, 1), .5)),
   L("ic_ship", 360, 500, 1, .4, anims=popin(W(21, 2, "porto"))), Lb("porto", 360, 600, 38, SOL, anims=fin(W(21, 2, "porto"))),
   L("ic_box", 760, 500, 1, .45, anims=popin(W(21, 2, "franca"))), Lb("zona franca", 760, 600, 38, SOL, anims=fin(W(21, 2, "franca"))),
   L("plane_small", 1160, 500, 1, .9, anims=popin(W(21, 2, "aérea"))), Lb("companhia aérea", 1160, 600, 38, SOL, anims=fin(W(21, 2, "aérea"))),
   L("ic_bag", 1560, 500, 1, .45, anims=popin(W(21, 2, "aeroporto"))), Lb("aeroporto", 1560, 600, 38, SOL, anims=fin(W(21, 2, "aeroporto"))),
   T("UM PONTO DE PASSAGEM", 960, 400, 70, SOL, anims=wipe(W(21, 2, "passagem"), .5)),
   L("sk_alta", 960, 600, 1.0, 1.0, anims=up(W(21, 2, "aeroporto", .4), 1.0))],
  "camera": [[0, 960, 420, 1.04, 0], [S(21, 2), 960, 520, 1.0, 0]], "post": POST,
  "sfx_at": [["riser", S(21, 0)], ["tick", W(21, 2, "porto")], ["tick", W(21, 2, "franca")], ["tick", W(21, 2, "aérea")], ["bell", W(21, 2, "aeroporto")]], "why": "a resposta: as 4 peças, e a silhueta fica completa"},
 {"id": "w-hoje-d33", "start": [22, 0], "trans": "cut", "bg": NOITE, "layers": [SKY,
   SOURCE("Fontes: Dubai Statistics Center (2024–2025); Governo de Dubai (D33)")] + city(4) + [
   T("COMÉRCIO ≈ 1/4 DA ECONOMIA", 960, 220, 76, SOL, anims=wipe(.2, .6)),
   L("ruler", 960, 880, 1.3, 1.0), L("ruler_on", 960, 880, 1.3, 1.0, anims=wipe(S(22, 1), 2.0)),
   L("tick_on", 1700, 880, 1.3, 1.0, anims=popin(W(22, 1, "trinta", .2))), Lb("2033", 1700, 940, 36, SOL, z=1.3, anims=fin(W(22, 1, "trinta", .2))),
   T("PLANO D33: DOBRAR A ECONOMIA", 960, 360, 64, AREIA, anims=wipe(W(22, 1, "dobrar"), .6)), Lb("até 2033", 960, 440, 40, LILAS, anims=fin(W(22, 1, "até")))],
  "camera": [[0, 900, 440, 1.04, 0], [S(22, 1), 1080, 540, 1.0, 0]], "post": POST,
  "sfx_at": [["tick", W(22, 0, "comércio")], ["bell", W(22, 1, "dobrar")]], "why": "hoje e a meta do governo na régua"},
 {"id": "z-fim", "start": [23, 0], "trans": "fade", "bg": NOITE, "layers": [SKY] + city(4) + [
   T("POR TRÁS DE TUDO", 960, 360, 84, AREIA, tracking=8, z=1e9, anims={"fade": [.4, 1.2]}),
   Lb("se inscreve no canal", 960, 460, 40, SOL, anims=fin(W(23, 0, "inscreve")))],
  "camera": [[0, 960, 600, 1.0, 0], [S(23, 1, 2.0), 960, 480, 1.04, 0]], "post": POST, "sfx_at": [["bell", W(23, 0, "inscreve")]], "why": "fecho: a silhueta completa ao pôr do sol"},
]
for _s in scenes:          # tudo na profundidade da cena (só a fonte no topo e a assinatura final ficam presas à tela)
    for _l in _s["layers"]:
        if _l.get("z") == 1e9 and not (_l.get("text", "").startswith("Fonte") or _l.get("text") == "POR TRÁS DE TUDO"): _l["z"] = 1.0
for _s in scenes:          # deriva lenta da câmera até o corte: nenhum plano parado por 3 s ou mais (QC: 20 s, 84 s, 216 s)
    if "insert" not in _s:
        _k = _s["camera"][-1]; _s["camera"].append([18.0, _k[1] + 90, _k[2] - 12, round(_k[3] * 1.06, 3), 0, "", "lin"])
