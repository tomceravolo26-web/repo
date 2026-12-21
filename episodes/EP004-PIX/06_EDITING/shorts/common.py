"""Base dos Shorts verticais (1080x1920) do EP004, direção "a sala de controle" (linha de metrô, cronômetro), gancho no 1º quadro.
Zona segura de Shorts/Reels/TikTok: y 288–1248, x 120–888. SAFE encolhe o layout para a zona; a legenda tem base em y ~1240."""
SAFE = [0.84, 540, 690, 504, 715]
R = "04_VISUALS/pix/"
CIA, AMB, GELO, VERM, CINZA, FUNDO = "#2FD5C0", "#FFB547", "#EAF2F5", "#FF5D5D", "#7F93A3", "#0B1620"
CX, CY = 540, 960
def subs(n):
    return {"font": "Fira Sans SemiBold", "size": 64, "bold": 0, "primary": "&H00F5F2EA", "accent": "&H0047B5FF", "outline": "&H00201610",
            "back": "&H00000000", "border_style": 1, "outline_w": 5, "shadow": 0, "spacing": 0.2, "margin_v": 680, "margin_lr": 150,
            "max_chars": 20, "karaoke": True, "active": "&H00C0D52F", "music_db": -16, "tail": 1.2, "audio_dir": f"03_AUDIO/short0{n}", "tag": f"_ep4s{n}",
            "keywords": r"((?:\b(?:Pix|chaves?|Banco Central|segundos?|irrevogável|rejeitado|golpe|golpista|tarifa|centavo|graça)\b)|(?:R\$ ?[\d.,]+)|(?:\d+(?:,\d+)?%)|(?:\b\d+(?:[.,]\d+)?\b))",
            "spell": {"dois mil e vinte e cinco": "2025", "dois mil e vinte e seis": "2026", "dois mil e vinte e quatro": "2024", "dois mil e vinte": "2020",
                      "quase oitenta bilhões": "quase 80 bilhões", "novecentos e vinte milhões": "920 milhões", "um bilhão": "1 bilhão",
                      "noventa e nove por cento": "99%", "noventa e nove vírgula noventa e oito por cento": "99,98%", "dois segundos": "2 segundos",
                      "quatro vírgula seis segundos": "4,6 segundos", "seis segundos": "6 segundos", "dez segundos": "10 segundos",
                      "quarenta segundos": "40 segundos", "trezentos e treze milhões": "313 milhões", "quase trezentos e vinte milhões": "quase 320 milhões",
                      "um centavo": "1 centavo", "dez Pix": "10 Pix", "cento e noventa e três bilhões de reais": "R$ 193 bilhões",
                      "duzentos reais": "R$ 200", "mil reais": "R$ 1.000", "quatro paradas": "4 paradas", "dezenove de dezembro": "19 de dezembro"}}
class Mk(list):
    def __add__(self, o): return Mk(["s", self[1], self[2], self[3] + o]) if isinstance(o, (int, float)) else list(self) + o
    __radd__ = __add__
def S(p, s, off=0.0): return Mk(["s", p, s, off])
class MkW(list):
    def __add__(self, o): return MkW(["w", self[1], self[2], self[3], self[4] + o]) if isinstance(o, (int, float)) else list(self) + o
    __radd__ = __add__
def W(p, s, palavra, off=0.0): return MkW(["w", p, s, palavra, off])
def L(img, x=CX, y=CY, z=1.0, scale=1.0, **kw): d = {"img": R + img + ".png", "x": x, "y": y, "z": z, "scale": scale}; d.update(kw); return d
def T(text, x, y, size=96, color=GELO, z=1.0, font="mont", weight="ExtraBold", **kw):
    d = {"text": text, "x": x, "y": y, "size": size, "color": color, "z": z, "font": font, "weight": weight, "shadow": False}; d.update(kw); return d
def Lb(text, x, y, size=44, color=GELO, z=1.0, **kw): return T(text, x, y, size, color, z, "dmsans", "Bold", **kw)
def M(text, x, y, size=70, color=AMB, z=1.0, **kw): return T(text, x, y, size, color, z, "mono", "Bold", **kw)
def C(fmt, to, t0, t1, x, y, size=170, color=AMB, frm=0.0, z=1.0, **kw):
    d = {"counter": {"fmt": fmt, "to": to, "from": frm, "t": [t0, t1], "size": size, "color": color, "font": "mono", "weight": "Bold"}, "x": x, "y": y, "z": z}; d.update(kw); return d
def num(dec, pre="", suf=""):
    return f"lambda v: '{pre}' + ('{{:,.{dec}f}}'.format(v)).replace(',', 'X').replace('.', ',').replace('X', '.') + '{suf}'"
def fin(t0, d=.3): return {"fade": [t0, t0 + d], "slide": [t0, t0 + d + .1, 0, 40]}
def popin(t0): return {"pop": [t0, t0 + .35], "fade": [t0, t0 + .15]}
def wipe(t0, d=.5): return {"reveal": [t0, t0 + d, "right"], "fade": [t0, t0 + .05]}
def up(t0, d=.5): return {"reveal": [t0, t0 + d, "up"], "fade": [t0, t0 + .05]}
def BOARD(): return L("board_v", CX, CY, 3, 1.25, full=True)
POST = {"vignette": .3, "grain_amt": .025}
def vline(stations, x=CX):
    """linha de metrô vertical; stations = [(y, rótulo, instante)]"""
    out = [L("line_v_dim", x, 960, 1, .8), L("line_v", x, 960, 1, .8, anims=up(stations[0][2], 3.0))]
    for y, lab, t in stations:
        out += [L("station", x, y, 1, .8), L("station_on", x, y, 1, .8, anims=popin(t)), Lb(lab, x + 90 + len(lab) * 14, y, 52, GELO, anims=fin(t))]
    return out
def endcard(p, s=0, off=0.0):
    t0 = S(p, s, off)
    return [T("POR TRÁS", CX, 330, 96, GELO, z=1e9, _end=1, anims=wipe(t0, .4)), T("DE TUDO", CX, 440, 96, CIA, z=1e9, _end=1, anims=wipe(t0 + .2, .4)),
            L("underline", CX, 510, 1e9, .6, _end=1, anims=wipe(t0 + .4, .3)), Lb("vídeo completo no canal", CX, 1100, 50, AMB, z=1e9, _end=1, anims=fin(t0 + .5))]
def sc(id_, start, layers, cam=None, sfx=None, why=""):
    return {"safe": SAFE, "id": id_, "start": start, "trans": "cut", "bg": FUNDO, "layers": [BOARD()] + layers,
            "camera": cam or [[0, CX, 960, 1.04, 0], [6, CX, 960, 1.0, 0]], "post": POST, "sfx_at": sfx or [], "why": why}

def finalize(scenes):
    """ícones 40% maiores; na cena final, o conteúdo some antes do cartão final (sem sobreposição)"""
    for s in scenes:
        for l in s["layers"]:
            l.pop("anchor_left", None)
            if l.get("z") == 1e9 and not l.get("_end"): l["z"] = 1.0
            if "img" in l and not any(k in l["img"] for k in ("board", "underline", "line_", "bar_frame", "hbar", "gauge", "panel")): l["scale"] = round(l["scale"] * 1.4, 3)
    last = scenes[-1]
    for s in scenes:
        for l in s["layers"]:
            if l.get("_end"): l["z"] = 1e9
    t0 = next((l["anims"]["reveal"][0] for l in last["layers"] if l.get("text") == "POR TRÁS"), None)
    if t0 is not None:
        for l in last["layers"]:
            if l.get("z", 1) < 1e8 and "board" not in l.get("img", "") and not l.get("_end"):
                a = l.setdefault("anims", {}); a["fadeout"] = [t0 + (-.35), t0]
    return scenes
