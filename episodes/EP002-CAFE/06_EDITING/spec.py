"""EP002 — "A viagem do grão". Decupagem: cada cena tem função narrativa (why), câmera própria e eventos presos às frases.
S(p, s, off) = início da frase (parágrafo p, frase s) + off, relativo ao início da cena. Direção: 00_DIRECAO/direcao-de-arte.md"""
R = "04_VISUALS/cafe/"
CREAM, ESP, TERRA, LEAF, ROAST, SUN = "#F3E7D3", "#2B1A12", "#C8643B", "#6E8B4E", "#8A5A3B", "#E9B35F"

SUBS = {"font": "DM Sans", "size": 58, "bold": -1, "primary": "&H00D3E7F3", "accent": "&H006FA9F0", "outline": "&H28121A2B",
        "back": "&H00000000", "border_style": 3, "outline_w": 13, "shadow": 0, "spacing": 0.3, "margin_v": 58, "max_chars": 40, "music_db": -14, "audio_dir": "03_AUDIO/voz_tom", "tag": "_tom",
        "keywords": r"((?:\b(?:sobe|subiu|caro|recorde|bolsa|dólar|queda|caiu|elevador|escada|estoques?)\b)|(?:R\$ ?[\d.]+)|(?:\d+(?:,\d+)?%))",
        "spell": {"Cepéa": "Cepea", "í bê gê é": "IBGE", "Nova Iórque": "Nova York",
                  "dois mil setecentos e sessenta e nove reais": "2.769 reais", "mil novecentos e noventa e seis": "1996",
                  "dois mil e vinte e quatro": "2024", "dois mil e vinte e cinco": "2025", "dois mil e vinte e seis": "2026",
                  "sessenta quilos": "60 kg", "trinta e nove vírgula seis por cento": "39,6%", "trinta e cinco vírgula seis por cento": "35,6%",
                  "oitenta e dois por cento": "82%", "noventa por cento": "90%", "sessenta e seis milhões": "66 milhões",
                  "Dezessete por cento": "17%", "dezessete por cento": "17%", "dez por cento": "10%", "vinte e três por cento": "23%", "doze meses": "12 meses"}}

class Mk(list):
    def __add__(self, o): return Mk(["s", self[1], self[2], self[3] + o]) if isinstance(o, (int, float)) else list(self) + o
    __radd__ = __add__
def S(p, s, off=0.0): return Mk(["s", p, s, off])
class MkW(list):
    def __add__(self, o): return MkW(["w", self[1], self[2], self[3], self[4] + o]) if isinstance(o, (int, float)) else list(self) + o
    __radd__ = __add__
def W(p, s, palavra, off=0.0):
    """instante em que 'palavra' é dita na frase (p, s); com a voz do Tom usa o tempo real da palavra"""
    return MkW(["w", p, s, palavra, off])
def L(img, x=960, y=540, z=1.0, scale=1.0, **kw): d = {"img": R + img + ".png", "x": x, "y": y, "z": z, "scale": scale}; d.update(kw); return d
def T(text, x, y, size=80, color=ESP, z=1.0, font="bitter", weight="ExtraBold", **kw):
    d = {"text": text, "x": x, "y": y, "size": size, "color": color, "z": z, "font": font, "weight": weight, "shadow": False}; d.update(kw); return d
def Lb(text, x, y, size=34, color=ESP, z=1.0, **kw): return T(text, x, y, size, color, z, "dmsans", "Bold", **kw)
def C(fmt, to, t0, t1, x, y, size=150, color=TERRA, frm=0.0, z=1.0, **kw):
    d = {"counter": {"fmt": fmt, "to": to, "from": frm, "t": [t0, t1], "size": size, "color": color, "font": "bitter", "weight": "Black"}, "x": x, "y": y, "z": z}; d.update(kw); return d
def num(dec, pre="", suf=""):
    return f"lambda v: '{pre}' + ('{{:,.{dec}f}}'.format(v)).replace(',', 'X').replace('.', ',').replace('X', '.') + '{suf}'"
def fin(t0, d=.45): return {"fade": [t0, t0 + d], "slide": [t0, t0 + d + .15, 0, 30]}
def popin(t0): return {"pop": [t0, t0 + .45], "fade": [t0, t0 + .2]}
def src(text, t0=.6, x=960, y=96): return Lb(text, x, y, 26, ROAST, z=1e9, anims={"fade": [t0, t0 + .5]})
def chip(text, x, y, t0, kind="pill", col=CREAM, w=1.0):
    return [L(kind, x, y, z=1e9, scale=w, anims=fin(t0)), Lb(text, x, y - 2, 40, col, z=1e9, anims=fin(t0 + .05))]
KR = L("kraft", 960, 540, 3, 1.3)
WARM = {"tint": "softwarm", "vignette": .18, "grain_amt": .04}
NEUTRAL = {"vignette": .16, "grain_amt": .04}
COLD = {"tint": "cold", "vignette": .4, "grain_amt": .07}
FIELD = [L("sky_morning", 960, 300, 8, 1.0), L("sun_glow", 1500, 300, 7, 1.0, opacity=.9), L("hills_far", 960, 560, 4, 1.0),
         L("hills_mid", 960, 700, 2.4, 1.0), L("field_front", 960, 800, 1.15, 1.05), L("dust", 960, 540, .8, 1.0, opacity=.6, anims={"drift": [-14, -6]})]
ICONS = ["ic_plant", "ic_ship", "ic_board", "ic_roast", "ic_shelf", "ic_cup"]
NAMES = ["lavoura", "porto", "bolsa", "torrefadora", "prateleira", "xícara"]
XS = [160 + i * 320 for i in range(6)]

def route_card(stop, num_, title, dur=2.6):
    """vinheta de capítulo: a faixa de rota com o grão andando até a parada do capítulo"""
    ly = [L("kraft", 960, 540, 3, 1.3), L("route_line", 960, 520, 1, 1.0, anims={"reveal": [0, .7, "right"]})]
    for i, (ic, x) in enumerate(zip(ICONS, XS)):
        ly.append(L(ic, x, 520, 1, .55 if i != stop else .75, opacity=1.0 if i == stop else .45, anims=popin(.1 + i * .07)))
    x0 = XS[max(0, stop - 1)] if stop else XS[0] - 120
    ly += [L("bean_marker", XS[stop], 400, .9, .55, anims={"slide": [.2, 1.3, x0 - XS[stop], 0], "fade": [.2, .4]}),
           T(f"{num_}", 960, 250, 54, TERRA, anims=fin(.4)), T(title, 960, 700, 110, ESP, tracking=4, anims=fin(.55))]
    return {"id": f"cap{num_}", "insert": dur, "trans": "smoothleft", "sfx": "whoosh", "bg": CREAM, "layers": ly,
            "camera": [[0, 960, 520, 1.0, 0], [dur, 980, 520, 1.04, 0]], "post": NEUTRAL, "sfx_at": [["drop", 1.3]], "why": "vinheta: onde estamos no caminho do grão"}

scenes = [
 # ================= ABERTURA =================
 {"id": "01-pacote-dobra", "start": [0, 0], "trans": "fadeblack", "bg": CREAM,
  "layers": [KR, L("warm_glow", 760, 520, 2, 1.6, opacity=.55), L("package", 760, 540, 1, 1.15, anims={"grow": [.4, 7.0, .72]}),
             L("price_tag", 1330, 430, 1, .95, anims=fin(1.2)), C(num(1, "+", "%"), 99.46, 2.2, 7.0, 1360, 425, 120, TERRA),
             Lb("café moído · jan/2024 a jun/2025", 1330, 630, 30, ROAST, anims=fin(2.6)), src("Fonte: IPCA/IBGE", 3.0)],
  "camera": [[0, 900, 560, 1.12, 0], [S(1, 0), 1000, 520, 1.0, 0]], "sfx_at": [["bell", 7.0]], "post": WARM,
  "why": "gancho: o mesmo pacote quase dobra de preço diante do espectador"},
 {"id": "02-queda", "start": [1, 0], "trans": "cut", "bg": CREAM, "flash": [S(1, 0, .1)],
  "layers": [KR, L("green_glow", 760, 520, 2, 1.6, opacity=.5), L("package", 760, 540, 1, 1.15),
             L("price_tag", 1330, 430, 1, .95), C(num(1, "−", "%"), 17.2, .3, 2.6, 1360, 425, 120, LEAF),
             Lb("12 meses até jul/2026", 1330, 630, 30, ROAST, anims=fin(.8)), src("Fonte: IPCA/IBGE", 1.0)],
  "camera": [[0, 1000, 520, 1.0, 0], [S(1, 1), 1060, 500, 1.06, 0]], "sfx_at": [["hit", .1]], "post": WARM,
  "why": "virada no mesmo enquadramento: agora o número desce"},
 {"id": "03-mesmo-pacote", "start": [1, 1], "trans": "hblur", "sfx": "whoosh", "bg": CREAM,
  "layers": [KR] + [L("route_line", 960, 540, 2, 1.0, anims={"show": [S(1, 2), 99], "reveal": [S(1, 2, .2), S(1, 2, 1.6), "right"]})] +
            [L(ic, x, 540, 2, .5, anims={"show": [S(1, 2), 99], **popin(S(1, 2, .3 + i * .18))}) for i, (ic, x) in enumerate(zip(ICONS, XS))] +
            [L("package", 560 + i * 400, 560, 1, .95, anims={**popin(.15 + i * .6), "slide": [S(1, 2), S(1, 2, 1.2), 0, 0], "fadeout": [S(1, 2, .1), S(1, 2, 1.0)]}) for i in range(3)] +
            [Lb(w, 560 + i * 400, 870 - 70, 40, ESP, anims={**fin(.4 + i * .6), "fadeout": [S(1, 2), S(1, 2, .4)]}) for i, w in enumerate(["mesmo pacote", "mesmo pó", "mesma marca"])] +
            [T("o que mudou está por trás", 960, 300, 70, TERRA, z=1e9, anims={**fin(S(1, 2, 1.0)), "show": [S(1, 2), 99]})],
  "camera": [[0, 960, 540, 1.0, 0], [S(1, 2), 960, 540, 1.0, 0], [S(1, 2, 2.6), 960, 540, .9, 0]], "post": NEUTRAL,
  "sfx_at": [["paper", .15], ["paper", .75], ["paper", 1.35]], "why": "os pacotes iguais saem e revelam o caminho que estava atrás deles"},
 {"id": "04-caminho", "start": [2, 0], "trans": "cut", "bg": CREAM,
  "layers": [KR, L("route_line", 960, 500, 1, 1.0)] +
            [x for i, (ic, nm, xx) in enumerate(zip(ICONS, NAMES, XS)) for x in (L(ic, xx, 500, 1, .62, anims={"pulse": [.6 + i * .8, 1.2 + i * .8]}), Lb(nm, xx, 640, 30, ROAST, anims=fin(.5 + i * .8)))] +
            [L("bean_marker", XS[5], 370, .9, .6, anims={"slide": [.6, 5.6, -(XS[5] - XS[0]), 0]})] +
            chip("IBGE · Conab · Cepea", 960, 230, 4.0, "pill", CREAM, .8),
  "camera": [[0, 760, 500, 1.15, 0], [S(2, 1), 1160, 500, 1.15, 0]], "post": NEUTRAL, "sfx_at": [["tick", .6 + i * .8] for i in range(6)],
  "why": "o mapa do vídeo: o grão percorre as 6 paradas enquanto a fala anuncia a viagem"},
 {"id": "05-elevador-escada", "start": [2, 1], "trans": "cut", "bg": CREAM,
  "layers": [KR, L("chart_axes", 960, 520, 1, .9), L("chart_up", 960, 520, 1, .9, anims={"reveal": [.2, 1.6, "right", "inout"]}),
             L("elevator", 470, 300, 1, .6, anims=popin(.3)), T("SOBE DE ELEVADOR", 640, 140, 64, TERRA, anims=fin(.5)),
             L("chart_down", 960, 520, 1, .9, anims={"reveal": [S(2, 2), S(2, 2, 2.6), "right", "lin"]}),
             L("stairs", 1450, 300, 1, .6, anims=popin(S(2, 2))), T("DESCE DE ESCADA", 1330, 800 - 40, 64, LEAF, anims=fin(S(2, 2, .2)))],
  "camera": [[0, 760, 480, 1.12, 0], [S(2, 2), 900, 520, 1.0, 0], [S(2, 2, 2.6), 1120, 560, 1.06, 0]], "post": NEUTRAL,
  "sfx_at": [["riser", 0], ["tick", S(2, 2, .3)], ["tick", S(2, 2, .9)], ["tick", S(2, 2, 1.5)]],
  "why": "o gráfico-assinatura do episódio: alta em linha reta, queda em degraus"},
 route_card(0, 1, "O CAMPO"),
 # ================= 1. O CAMPO =================
 {"id": "06-lavoura", "start": [3, 0], "trans": "dissolve", "bg": "#F6E2BE",
  "layers": FIELD + [T("BRASIL", 960, 200, 120, ESP, z=1e9, anims=fin(.6)), Lb("maior produtor de café do mundo", 960, 300, 38, ROAST, z=1e9, anims=fin(.9))],
  "camera": [[0, 600, 540, 1.0, 0], [S(3, 1), 1300, 540, 1.04, 0]], "post": {"tint": "warm", "vignette": .22, "grain_amt": .05, "lift": 6},
  "why": "estabelecimento: travelling lateral pela lavoura na luz da manhã"},
 {"id": "07-planeta", "start": [3, 1], "trans": "cut", "bg": CREAM,
  "layers": [KR, L("world_coffee", 960, 520, 1.5, 1.0), L("warm_glow", 428, 691, 1.5, .5, opacity=.7, anims={"pulse": [0, 1.2]}),
             L("arrow_curve", 750, 500, 1, .7, rot=-25, anims={"reveal": [.8, 1.8, "right"]}), L("arrow_curve", 330, 450, 1, .6, rot=-110, anims={"reveal": [1.1, 2.1, "right"]}),
             L("arrow_curve", 1100, 580, 1, 1.4, rot=0, anims={"reveal": [1.4, 2.6, "right"]})],
  "camera": [[0, 428, 691, 1.8, 0], [S(4, 0), 960, 520, 1.0, 0]], "post": NEUTRAL,
  "why": "afasta do Brasil até o planeta: o impacto se espalha"},
 {"id": "08-seca", "start": [4, 0], "trans": "cut", "bg": "#C79D6A", "flash": [.05],
  "layers": [L("crack", 960, 870, 1.3, 1.2), L("sun_glow", 1250, 260, 3, 1.3), L("sun_icon", 1250, 260, 2, .9, anims={"spin": 4}),
             L("thermo", 560, 470, 1, .9), L("thermo_fill", 560, 470, 1, .9, anims={"reveal": [S(4, 1), S(4, 1, 3), "up"]}),
             T("CALOR + POUCA CHUVA", 1180, 560, 64, ESP, anims=fin(S(4, 1, .2)))],
  "camera": [[0, 960, 600, 1.1, 0], [S(4, 2), 900, 540, 1.0, 0]], "post": {"tint": "warm", "vignette": .45, "grain_amt": .09}, "sfx_at": [["hit", .05]],
  "why": "corte seco para a seca: o termômetro sobe na frase do calor"},
 {"id": "09-florada", "start": [4, 2], "trans": "dissolve", "bg": "#EAD9BD",
  "layers": [KR, L("branch_flower", 960, 470, 1, 1.4, anims={"fadeout": [S(4, 2, 2.4), S(4, 2, 3.4)]}), L("branch_cherry", 960, 470, 1, 1.4, anims={"fade": [S(4, 2, 2.4), S(4, 2, 3.4)]}),
             Lb("florada", 560, 760, 40, ROAST, anims={**fin(.8), "fadeout": [2.4, 2.9]}), Lb("colheita seguinte", 1360, 760, 40, TERRA, anims=fin(S(4, 2, 2.8))),
             T("planta perene", 960, 140, 64, ESP, anims=fin(.3))],
  "camera": [[0, 760, 420, 1.15, 0], [S(5, 0), 1160, 500, 1.15, 0]], "post": WARM,
  "why": "causa e efeito no tempo: a flor de hoje vira o fruto da próxima colheita"},
 {"id": "10-vietna", "start": [5, 0], "trans": "cut", "bg": CREAM,
  "layers": [KR, L("world_coffee", 960, 520, 1.0, 1.0), L("warm_glow", 1722, 400, 1, .45, opacity=.8, anims={"pulse": [1.5, 2.7]}),
             L("pill", 1722, 250, 1, .62, anims=fin(1.3)), T("VIETNÃ", 1722, 246, 50, CREAM, anims=fin(1.4)), L("pill_terra", 1722, 320, 1, .5, anims=fin(1.7)), Lb("2º maior produtor", 1722, 318, 26, CREAM, anims=fin(1.75))],
  "camera": [[0, 428, 691, 1.8, 0], [1.8, 1722, 400, 1.8, 0], [S(5, 1), 1722, 400, 1.9, 0]], "post": NEUTRAL, "sfx_at": [["whoosh", .2]],
  "why": "a câmera atravessa o mapa do Brasil até o Vietnã"},
 {"id": "11-estoques", "start": [5, 1], "trans": "cut", "bg": CREAM,
  "layers": [KR, L("warehouse_empty", 960, 520, 1, 1.0), *chip("estoques baixos no mundo", 960, 130, .4, "pill_terra", CREAM, 1.0)],
  "camera": [[0, 960, 520, 1.0, 0], [S(5, 2), 960, 660, 1.6, 0]], "post": WARM,
  "why": "dolly até a porta do armazém mundial"},
 {"id": "12-oferta-consumo", "start": [5, 2], "trans": "cut", "bg": CREAM,
  "layers": [KR, Lb("OFERTA", 300, 330, 44, TERRA, anims=fin(.2)), Lb("CONSUMO", 300, 600, 44, LEAF, anims=fin(.2))] +
            [L("sack_small", 560 + i * 200, 320, 1, .75, anims={**popin(.1 + i * .06), "fadeout": [1.2 + (i - 3) * .3, 1.5 + (i - 3) * .3]} if i >= 3 else popin(.1 + i * .06)) for i in range(6)] +
            [L("ic_cup", 560 + i * 200, 600, 1, .7, anims=popin(.2 + i * .06)) for i in range(6)] +
            [T("pouca oferta, mesmo consumo", 960, 790, 56, ESP, anims=fin(2.6))],
  "camera": [[0, 980, 480, 1.0, 0], [S(6, 0), 980, 470, 1.04, 0]], "post": NEUTRAL, "sfx_at": [["paper", 1.2], ["paper", 1.5], ["paper", 1.8]],
  "why": "oferta e demanda visível: as sacas somem, as xícaras ficam"},
 {"id": "13-recorde", "start": [6, 0], "trans": "fadewhite", "bg": "#EAD9BD", "flash": [S(6, 1, -0.2)],
  "layers": [KR, L("warm_glow", 640, 560, 2, 1.8, opacity=.6), L("sack", 640, 560, 1, 1.35, anims=popin(.2)),
             L("price_tag", 1290, 470, 1, 1.15, anims=fin(1.0)), C(num(2, "R$ "), 2769.45, W(6, 0, "arábica", 0.1), S(6, 1, -0.2), 1330, 465, 100, TERRA),
             Lb("saca de 60 kg · arábica · 12/02/2025", 1290, 680, 30, ROAST, anims=fin(1.4)),
             L("pill_terra", 1290, 780, 1, .8, anims=fin(S(6, 1))), Lb("recorde da série, desde 1996", 1290, 778, 36, CREAM, anims=fin(S(6, 1, .05))), src("Fonte: Cepea/Esalq-USP", 1.5)],
  "camera": [[0, 800, 560, 1.0, 0], [W(6, 0, "arábica"), 1150, 500, 1.12, 0], [S(7, 0), 1150, 500, 1.16, 0]], "post": WARM, "sfx_at": [["bell", S(6, 1, -0.2)]],
  "why": "o número-recorde preso à saca: contador termina com o sino"},
 route_card(2, 2, "A BOLSA"),
 # ================= 2. A BOLSA =================
 {"id": "14-bolsa", "start": [7, 0], "trans": "dissolve", "bg": "#DCD6CC",
  "layers": [L("kraft", 960, 540, 6, 1.3), L("ny_line", 960, 330, 4, 1.0), L("board", 960, 640, 1, .95, anims={"slide": [.2, 1.4, 0, 500]}),
             L("pill", 960, 96, 1e9, 1.0, anims=fin(S(7, 0, 3.8))), Lb("preço em dólar, em Nova York", 960, 94, 38, CREAM, z=1e9, anims=fin(S(7, 0, 3.85)))],
  "camera": [[0, 960, 260, 1.0, 0], [S(7, 0, 3.0), 960, 560, 1.0, 0], [S(8, 0), 960, 600, 1.1, 0]], "post": COLD, "sfx_at": [["bell", 1.2]],
  "why": "tilt do horizonte da cidade até o painel do pregão"},
 {"id": "15-contratos", "start": [8, 0], "trans": "cut", "bg": "#DCD6CC",
  "layers": [L("kraft", 960, 540, 3, 1.3)] +
            [L("contract", 560 + i * 400, 500, 1, .62, rot=r, anims={"slide": [.2 + i * .3, .9 + i * .3, 0, -700], "fade": [.2 + i * .3, .4 + i * .3], "show": [0, S(8, 1)]}) for i, r in enumerate((-6, 3, 8))] +
            [L("news", 960, 240, 1e9, 1.0, anims={"show": [S(8, 1), 99], "slide": [S(8, 1), S(8, 1, .5), -1400, 0]}),
             L("board", 960, 640, 1, .75, anims={"show": [S(8, 1), 99], "fade": [S(8, 1), S(8, 1, .3)]}),
             L("arrow_curve", 1300, 470, 1, .6, rot=-30, anims={"show": [S(8, 1), 99], "reveal": [S(8, 1, 1.2), S(8, 1, 2.2), "right"]})],
  "camera": [[0, 960, 540, 1.0, 0], [S(8, 1), 960, 520, 1.0, 0, "cut"], [S(9, 0), 1060, 520, 1.12, 0]], "post": COLD,
  "sfx_at": [["paper", .2], ["paper", .5], ["paper", .8], ["whoosh", S(8, 1, -.3)]],
  "why": "contratos voam para a mesa; a notícia de seca entra e a seta sobe antes da colheita"},
 {"id": "16-cambio", "start": [9, 0], "trans": "smoothleft", "sfx": "whoosh", "bg": CREAM,
  "layers": [KR, L("coin_brl", 620, 500, 1, 1.0, anims=popin(.2)), L("coin_usd", 1300, 500, 1, 1.0, anims={**popin(.6), "grow": [S(9, 1), S(9, 1, 1.2), .77]}),
             Lb("o produtor recebe em reais", 620, 720, 34, ROAST, anims=fin(.5)), Lb("o preço é em dólar", 1300, 720, 34, ROAST, anims=fin(.9)),
             L("arrow_curve_leaf", 960, 280, 1, .55, anims={"reveal": [S(9, 1, .5), S(9, 1, 1.5), "right"]}),
             T("DÓLAR ALTO = CAFÉ MAIS VALIOSO", 960, 140, 56, ESP, z=1e9, anims=fin(S(9, 1, .6)))],
  "camera": [[0, 960, 540, 1.05, 0], [S(9, 1), 1060, 520, 1.0, 0]], "post": NEUTRAL,
  "why": "as duas moedas lado a lado; a do dólar cresce na frase do câmbio"},
 {"id": "17-exportacao", "start": [10, 0], "trans": "cut", "bg": "#E3E9EA",
  "layers": [L("sky_morning", 960, 260, 8, 1.0), L("sea", 960, 900, 1.6, 1.0), L("waves", 960, 820, 1.6, 1.0, anims={"drift": [-30, 0]}),
             L("ship", 400, 680, 1, .9, anims={"drift": [55, 0]}),
             C(num(1, "", " mi"), 36.9, .8, 4.5, 960, 230, 120, TERRA, z=1e9), Lb("sacas de arábica exportadas em 2024 · recorde", 960, 340, 34, ESP, z=1e9, anims=fin(1.2)),
             *chip("mais café lá fora", 560, 470, S(10, 1), "pill_terra", CREAM, .7), *chip("menos café aqui dentro", 1360, 470, S(10, 2), "pill", CREAM, .8), src("Fonte: Cecafé/Cepea", 1.5, 960, 420)],
  "camera": [[0, 760, 540, 1.0, 0], [S(10, 2), 1260, 560, 1.0, 0], [S(11, 0), 1400, 580, 1.08, 0]], "post": {"vignette": .2, "grain_amt": .05},
  "why": "travelling acompanha o navio saindo; ficam duas sacas no cais"},
 route_card(4, 3, "A PRATELEIRA"),
 # ================= 3. A PRATELEIRA =================
 {"id": "18-torrefadora", "start": [11, 0], "trans": "dissolve", "bg": CREAM,
  "layers": [KR, T("do grão verde ao pacote", 960, 160, 70, ESP, z=1e9, anims=fin(.3))] +
            [x for i, (ic, nm) in enumerate([("bean", "compra"), ("ic_roast", "torra"), ("ic_grind", "mói"), ("package", "embala"), ("ic_shelf", "vende")]) for x in
             (L(ic, 300 + i * 330, 500, 1, .9 if ic in ("bean",) else (.45 if ic == "package" else .8), anims=popin(S(11, 1, .2 + i * .9))),
              Lb(nm, 300 + i * 330, 680, 38, TERRA if i else ROAST, anims=fin(S(11, 1, .3 + i * .9))))] +
            [L("axis", 960, 600, 1.2, .9, opacity=.25)],
  "camera": [[0, 500, 500, 1.2, 0], [S(12, 0), 1300, 520, 1.2, 0]], "post": NEUTRAL, "sfx_at": [["tick", S(11, 1, .2 + i * .9)] for i in range(5)],
  "why": "pan pela linha de produção, parada por parada, no ritmo dos verbos"},
 {"id": "19-atraso", "start": [12, 0], "trans": "cut", "bg": CREAM,
  "layers": [KR] + [L("ic_storage", 360 + i * 400, 330, 1, .55, anims=popin(.2 + i * .25)) for i in range(4)] + [L("ic_contract", 560 + i * 400, 330, 1, .45, anims=popin(.4 + i * .25)) for i in range(3)] +
            [Lb("estoque e contrato em cada etapa", 960, 120, 40, ESP, z=1e9, anims={**fin(.5), "fadeout": [S(12, 1, -.6), S(12, 1, -.2)]}),
             L("chart_axes", 960, 620, 1, .6, anims={"show": [S(12, 1), 99], "fade": [S(12, 1), S(12, 1, .4)]}),
             L("lag_bolsa", 960, 620, 1, .6, anims={"show": [S(12, 1), 99], "reveal": [S(12, 1, .3), S(12, 1, 2.2), "right"]}),
             L("lag_shelf", 960, 620, 1, .6, anims={"show": [S(12, 1), 99], "reveal": [S(12, 1, 1.2), S(12, 1, 5.0), "right"]}),
             Lb("bolsa", 700, 430, 32, TERRA, anims={"show": [S(12, 1), 99], **fin(S(12, 1, 1.6))}), Lb("prateleira", 1270, 430, 32, ROAST, anims={"show": [S(12, 1), 99], **fin(S(12, 1, 3.6))}),
             Lb("meses de atraso", 864, 640, 30, ESP, anims={"show": [S(12, 1), 99], **fin(S(12, 1, 4.2))})],
  "camera": [[0, 960, 400, 1.1, 0], [S(12, 1, -.4), 960, 410, 1.1, 0], [S(12, 1, .6), 960, 620, 1.25, 0], [S(13, 0), 1000, 600, 1.3, 0]], "post": NEUTRAL,
  "why": "o atraso desenhado: a curva da prateleira repete a da bolsa meses depois"},
 {"id": "20-ipca", "start": [13, 0], "trans": "cut", "bg": CREAM,
  "layers": [KR, L("axis", 760, 760, 1, .6), src("café moído no IPCA · Fonte: IBGE", .4, 960, 110),
             L("bar24", 560, 760 - 198, 1, 1.0, anims={"reveal": [S(13, 1, .5), S(13, 1, 3), "up"]}),
             C(num(1, "+", "%"), 39.6, S(13, 1, .5), S(13, 1, 3), 560, 300, 76, TERRA), Lb("2024", 560, 800, 38, ESP, anims=fin(S(13, 1, .3))),
             L("bar25", 900, 760 - 178.5, 1, 1.0, anims={"reveal": [S(13, 2, .3), S(13, 2, 2.4), "up"]}),
             C(num(1, "+", "%"), 35.6, S(13, 2, .3), S(13, 2, 2.4), 900, 340, 76, TERRA), Lb("2025", 900, 800, 38, ESP, anims=fin(S(13, 2, .1))),
             L("pill_terra", 1450, 470, 1, .9, anims=fin(S(13, 3))), C(num(1, "+", "%"), 89.4, S(13, 3, .1), S(13, 3, 2.2), 1450, 466, 76, CREAM),
             Lb("nos dois anos", 1450, 570, 36, ESP, anims=fin(S(13, 3, .5)))],
  "camera": [[0, 960, 540, 1.0, 0], [S(13, 3), 1050, 540, 1.0, 0], [S(14, 0), 1180, 520, 1.1, 0]], "post": NEUTRAL, "sfx_at": [["bell", S(13, 3, 2.2)]],
  "why": "as barras crescem na hora em que cada ano é falado; a soma fecha o argumento"},
 {"id": "21-termometro", "start": [14, 0], "trans": "cut", "bg": CREAM, "flash": [S(14, 1)],
  "layers": [KR, L("warm_glow", 560, 600, 2, 1.4, opacity=.6), L("thermo", 560, 500, 1, 1.05), L("thermo_fill", 560, 500, 1, 1.05, anims={"reveal": [.5, 5.0, "up", "out"]}),
             C(num(1, "+", "%"), 82.2, .5, 5.0, 1200, 400, 170, TERRA), Lb("12 meses até maio/2025", 1200, 530, 36, ROAST, anims=fin(1.0)),
             L("pill", 1200, 680, 1, 1.0, anims=fin(S(14, 1))), Lb("maior alta desde o Plano Real", 1200, 678, 36, CREAM, anims=fin(S(14, 1, .05)))],
  "camera": [[0, 760, 640, 1.2, 0], [S(14, 1), 960, 540, 1.0, 0]], "post": WARM, "sfx_at": [["riser", 3.4], ["hit", S(14, 1)]],
  "why": "o termômetro enche até o pico, e o selo do recorde bate com a fala"},
 {"id": "22-blend", "start": [15, 0], "trans": "dissolve", "bg": CREAM,
  "layers": [KR, L("scale", 960, 520, 1, 1.05), Lb("arábica", 690, 720, 40, ROAST, anims=fin(S(15, 0, 4.5))), Lb("conilon", 1250, 720, 40, ESP, anims=fin(S(15, 0, 5.4))),
             T("a receita muda com o preço", 960, 140, 64, ESP, z=1e9, anims=fin(1.0))],
  "camera": [[0, 960, 520, 1.15, -2], [S(15, 0, 4.0), 960, 520, 1.05, 2], [S(16, 0), 960, 520, 1.0, 0]], "post": NEUTRAL,
  "why": "a balança oscila entre os dois grãos: a mistura acompanha o custo"},
 route_card(0, 4, "A VIRADA"),
 # ================= 4. A VIRADA =================
 {"id": "23-chuva", "start": [16, 0], "trans": "dissolve", "bg": "#E3E9EA",
  "layers": FIELD + [L("cloud_rain", 260, 190, 3, .8, anims={"drift": [12, 0]}), L("cloud_rain", 1720, 160, 3.5, .65, anims={"drift": [-10, 0]}),
                     L("green_glow", 960, 700, 1.5, 2.0, opacity=.35),
                     C(num(1, "", " mi de sacas"), 66.2, S(16, 1, 1.5), S(16, 1, 5.5), 960, 230, 104, "#3F5A2B", z=1e9),
                     Lb("safra 2026 · estimativa Conab", 960, 330, 34, ESP, z=1e9, anims=fin(S(16, 1, 2))),
                     L("pill_leaf", 960, 440, 1e9, .6, anims=fin(S(16, 2))), Lb("+17,1%", 960, 437, 44, CREAM, z=1e9, anims=fin(S(16, 2, .05)))],
  "camera": [[0, 1300, 540, 1.04, 0], [S(17, 0), 650, 540, 1.0, 0]], "post": {"vignette": .2, "grain_amt": .05, "lift": 4}, "sfx_at": [["drop", .3], ["drop", .9], ["bell", S(16, 2)]],
  "why": "volta à lavoura, agora com chuva e câmera no sentido oposto"},
 {"id": "24-bolsa-cai", "start": [17, 0], "trans": "cut", "bg": "#DCD6CC",
  "layers": [L("kraft", 960, 540, 6, 1.3), L("ny_line", 960, 330, 4, 1.0), L("board_down", 760, 600, 1, .8),
             L("panel_cream", 1600, 520, 1e9, .5, anims=fin(S(17, 1, 2.3))), C(num(1, "−", "%"), 9.9, S(17, 1, 2.5), S(17, 1, 5.5), 1600, 490, 100, LEAF, z=1e9), Lb("preço internacional", 1600, 570, 26, ESP, z=1e9, anims=fin(S(17, 1, 2.6))),
             Lb("fev/2026 vs jan · OIC", 1600, 610, 22, ROAST, z=1e9, anims=fin(S(17, 1, 2.8)))],
  "camera": [[0, 760, 560, 1.15, 0], [S(17, 1), 960, 560, 1.0, 0, "cut"], [S(18, 0), 990, 560, 1.03, 0]], "post": COLD, "sfx_at": [["bell", .3]],
  "why": "o mesmo painel do pregão, agora todo verde e para baixo"},
 {"id": "25-prateleira-cai", "start": [18, 0], "trans": "smoothleft", "sfx": "whoosh", "bg": CREAM,
  "layers": [KR, L("green_glow", 760, 520, 2, 1.6, opacity=.45), L("package", 760, 540, 1, 1.15),
             L("price_tag", 1330, 430, 1, .95, anims=fin(S(18, 1))), C(num(1, "−", "%"), 17.2, S(18, 1, .3), S(18, 1, 4), 1360, 425, 120, LEAF),
             Lb("café moído · 12 meses até jul/2026", 1330, 630, 30, ROAST, anims=fin(S(18, 1, .5))),
             L("pill_leaf", 1330, 700, 1, .95, anims=fin(S(18, 2))), Lb("maior queda desde o Plano Real", 1330, 698, 34, CREAM, anims=fin(S(18, 2, .05))), src("Fonte: IPCA/IBGE", S(18, 1, 1))],
  "camera": [[0, 760, 540, 1.2, 0], [S(18, 1), 1000, 520, 1.0, 0]], "post": WARM,
  "why": "rima com a abertura: o mesmo pacote, agora com a etiqueta verde"},
 {"id": "26-bh", "start": [19, 0], "trans": "cut", "bg": CREAM,
  "layers": [KR, L("brazil", 960, 540, 1, 1.0), L("warm_glow", 1199, 670, 1, .3, opacity=.8, anims={"pulse": [1.0, 2.0]}),
             L("panel_cream", 1480, 420, 1e9, 1.0, anims=fin(.5)), T("BELO HORIZONTE", 1480, 310, 58, ESP, z=1e9, anims=fin(.6)), C(num(2, "−", "%"), 23.51, .8, 3.2, 1480, 425, 120, LEAF, z=1e9),
             Lb("maior queda entre as capitais", 1480, 520, 28, ROAST, z=1e9, anims=fin(1.2)), Lb("12 meses até jul/2026", 1480, 560, 24, ROAST, z=1e9, anims=fin(1.3))],
  "camera": [[0, 960, 540, 1.0, 0], [S(20, 0), 1150, 640, 1.7, 0]], "post": NEUTRAL, "sfx_at": [["drop", .8]],
  "why": "zoom do Brasil até BH, o recorte local do episódio"},
 {"id": "27-armazem", "start": [20, 0], "trans": "dissolve", "bg": CREAM,
  "layers": [KR, L("warehouse", 960, 560, 1, 1.0), L("pill", 960, 150, 1e9, 1.15, anims=fin(S(20, 0, 3.5))), Lb("produtores seguram as vendas", 960, 148, 38, CREAM, z=1e9, anims=fin(S(20, 0, 3.55)))],
  "camera": [[0, 960, 700, 1.7, 0], [S(21, 0), 960, 540, 1.0, 0]], "post": WARM,
  "why": "dolly para fora: o armazém cheio é o outro lado da queda"},
 # ================= RESPOSTA =================
 {"id": "28-resposta", "start": [21, 0], "trans": "fadeblack", "bg": ESP,
  "layers": [L("kraft_dark", 960, 540, 3, 1.3), T("Por que o café ficou tão caro?", 960, 220, 84, CREAM, anims=fin(S(21, 1)))] +
            [x for i, (ic, nm, t0) in enumerate([("sun_icon", "o clima", S(21, 2, 3.6)), ("ic_board", "a bolsa", S(21, 2, 5.2)), ("coin_usd", "o dólar", S(21, 2, 6.6))]) for x in
             (L(ic, 520 + i * 440, 560, 1, 1.3 if ic == "ic_board" else (.85 if ic == "sun_icon" else .9), anims=popin(t0)), T(nm, 520 + i * 440, 760, 54, SUN, anims=fin(t0 + .1)))],
  "camera": [[0, 960, 540, 1.08, 0], [S(22, 0), 960, 540, 1.0, 0]], "post": {"vignette": .35, "grain_amt": .06}, "sfx_at": [["hit", S(21, 2, 3.6)], ["hit", S(21, 2, 5.2)], ["hit", S(21, 2, 6.6)]],
  "why": "fundo escuro só aqui: a resposta em três cartas, uma por palavra"},
 {"id": "29-fila", "start": [22, 0], "trans": "cut", "bg": CREAM,
  "layers": [KR, L("chart_axes", 960, 470, 1, .7), L("chart_up", 960, 470, 1, .7, anims={"reveal": [.1, .9, "right"]}), L("chart_down", 960, 470, 1, .7, anims={"reveal": [.9, 2.6, "right", "lin"]}),
             L("route_line", 960, 815, 1e9, .8, anims={"show": [S(22, 1), 99], "reveal": [S(22, 1), S(22, 1, 1.5), "right"]})] +
            [L(ic, 420 + i * 270, 815, 1e9, .4, anims={"show": [S(22, 1), 99], **popin(S(22, 1, .4 + i * .5))}) for i, ic in enumerate(["ic_storage", "ic_contract", "ic_storage", "ic_contract", "ic_storage"])],
  "camera": [[0, 960, 520, 1.0, 0], [S(22, 1), 960, 560, 1.08, 0]], "post": NEUTRAL,
  "why": "volta o gráfico-assinatura; embaixo, a fila de estoques e contratos que explica a escada"},
 {"id": "30-xicara", "start": [23, 0], "trans": "dissolve", "bg": "#F6E2BE",
  "layers": [L("kraft", 960, 540, 6, 1.6), L("sun_glow", 1400, 220, 5, 1.0, opacity=.6), L("warm_glow", 960, 560, 2, 1.6, opacity=.5),
             L("cup", 960, 640, 1, 1.0), L("steam", 960, 360, .95, .9, anims={"float": 10}),
             L("panel_dark", 960, 170, 1e9, .95, anims={"show": [S(23, 1), 99], **fin(S(23, 1))}), L("logo", 960, 170, 1e9, .42, anims={"show": [S(23, 1), 99], **fin(S(23, 1))}),
             Lb("qual preço a gente investiga na próxima?", 960, 360, 40, ESP, z=1e9, anims={"show": [S(23, 1), 99], **fin(S(23, 1, .4))})],
  "camera": [[0, 960, 160, 1.0, 0], [S(23, 1), 960, 520, 1.0, 0], [S(23, 1, 6), 960, 540, 1.04, 0]], "post": {**WARM, "lift": 5}, "sfx_at": [["drop", S(23, 1, .2)]],
  "why": "crane-down do céu até a xícara: o fim da viagem do grão"},
]
