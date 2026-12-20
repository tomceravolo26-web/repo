"""Base dos Shorts verticais (1080x1920) do EP003, direção "o quadro tático" (giz na lousa), gancho no 1º quadro.
Zona segura de Shorts/Reels/TikTok: y 288–1248, x 120–888. SAFE encolhe o layout para a zona; a legenda tem base em y ~1240."""
SAFE = [0.84, 540, 690, 504, 715]
R = "04_VISUALS/saf/"
GIZ, AMA, VERM, VERDE, QUADRO, SOMBRA, CINZA = "#F2EFE6", "#F2C94C", "#E06A5A", "#7FC8A0", "#284634", "#13261B", "#B9C4B8"
CX, CY = 540, 960
def subs(n):
    return {"font": "DM Sans", "size": 66, "bold": -1, "primary": "&H00E6EFF2", "accent": "&H004CC9F2", "outline": "&H301B2613",
            "back": "&H00000000", "border_style": 3, "outline_w": 14, "shadow": 0, "spacing": 0.2, "margin_v": 680, "margin_lr": 150,
            "max_chars": 20, "karaoke": True, "active": "&H0080E8FF", "music_db": -15, "tail": 1.2, "audio_dir": f"03_AUDIO/short0{n}", "tag": f"_ep3s{n}",
            "keywords": r"((?:\b(?:SAF|SAFs|dívidas?|dono|empresa|ações|associação|associações|investidor|liminar|fila|recorde)\b)|(?:R\$ ?[\d.,]+)|(?:\d+(?:,\d+)?%))",
            "spell": {"dois mil e vinte e um": "2021", "dois mil e vinte e dois": "2022", "dois mil e vinte e três": "2023", "dois mil e vinte e quatro": "2024",
                      "dois mil e vinte e seis": "2026", "quatrocentos milhões": "400 milhões", "seiscentos milhões": "600 milhões", "setecentos milhões": "700 milhões",
                      "novecentos e treze milhões": "913 milhões", "um vírgula quatro bilhão": "1,4 bilhão", "um bilhão": "1 bilhão",
                      "noventa por cento": "90%", "setenta por cento": "70%", "setenta e cinco por cento": "75%", "vinte por cento": "20%", "sessenta por cento": "60%",
                      "quarenta segundos": "40 segundos", "cem SAFs": "100 SAFs", "doze dos vinte": "12 dos 20", "cem anos": "100 anos",
                      "seis anos": "6 anos", "Cinco anos": "5 anos", "dois anos e meio": "2 anos e meio", "três anos": "3 anos"}}
class Mk(list):
    def __add__(self, o): return Mk(["s", self[1], self[2], self[3] + o]) if isinstance(o, (int, float)) else list(self) + o
    __radd__ = __add__
def S(p, s, off=0.0): return Mk(["s", p, s, off])
class MkW(list):
    def __add__(self, o): return MkW(["w", self[1], self[2], self[3], self[4] + o]) if isinstance(o, (int, float)) else list(self) + o
    __radd__ = __add__
def W(p, s, palavra, off=0.0): return MkW(["w", p, s, palavra, off])
def L(img, x=CX, y=CY, z=1.0, scale=1.0, **kw): d = {"img": R + img + ".png", "x": x, "y": y, "z": z, "scale": scale}; d.update(kw); return d
def T(text, x, y, size=96, color=GIZ, z=1.0, font="mont", weight="ExtraBold", **kw):
    d = {"text": text, "x": x, "y": y, "size": size, "color": color, "z": z, "font": font, "weight": weight, "shadow": False}; d.update(kw); return d
def Lb(text, x, y, size=42, color=GIZ, z=1.0, **kw): return T(text, x, y, size, color, z, "dmsans", "Bold", **kw)
def C(fmt, to, t0, t1, x, y, size=170, color=AMA, frm=0.0, z=1.0, **kw):
    d = {"counter": {"fmt": fmt, "to": to, "from": frm, "t": [t0, t1], "size": size, "color": color, "font": "mont", "weight": "Black"}, "x": x, "y": y, "z": z}; d.update(kw); return d
def num(dec, pre="", suf=""):
    return f"lambda v: '{pre}' + ('{{:,.{dec}f}}'.format(v)).replace(',', 'X').replace('.', ',').replace('X', '.') + '{suf}'"
def fin(t0, d=.3): return {"fade": [t0, t0 + d], "slide": [t0, t0 + d + .1, 0, 40]}
def popin(t0): return {"pop": [t0, t0 + .35], "fade": [t0, t0 + .15]}
def draw(t0, d=.5): return {"reveal": [t0, t0 + d, "right"], "fade": [t0, t0 + .05]}
def up(t0, d=.5): return {"reveal": [t0, t0 + d, "up"], "fade": [t0, t0 + .05]}
def BOARD(): return L("board_v", CX, CY, 3, 1.3, full=True)
POST = {"vignette": .28, "grain_amt": .05}
def endcard(p, s=0, off=0.0):
    t0 = S(p, s, off)
    return [T("POR TRÁS", CX, 330, 96, GIZ, z=1e9, anims=draw(t0, .4)), T("DE TUDO", CX, 440, 96, AMA, z=1e9, anims=draw(t0 + .2, .4)),
            L("underline", CX, 510, 1e9, .7, anims=draw(t0 + .4, .3)), Lb("vídeo completo no canal", CX, 1100, 48, AMA, z=1e9, anims=fin(t0 + .5))]
def sc(id_, start, layers, cam=None, sfx=None, why=""):
    return {"safe": SAFE, "id": id_, "start": start, "trans": "cut", "bg": QUADRO, "layers": [BOARD()] + layers,
            "camera": cam or [[0, CX, 960, 1.04, 0], [6, CX, 960, 1.0, 0]], "post": POST, "sfx_at": sfx or [], "why": why}

def finalize(scenes):
    """ícones 40% maiores; na cena final, o conteúdo some antes do cartão final (sem sobreposição)"""
    for s in scenes:
        for l in s["layers"]:
            if "img" in l and not any(k in l["img"] for k in ("board", "underline", "timeline", "bar_frame", "debt_curve")): l["scale"] = round(l["scale"] * 1.4, 3)
    last = scenes[-1]
    t0 = next((l["anims"]["reveal"][0] for l in last["layers"] if l.get("text") == "POR TRÁS"), None)
    if t0 is not None:
        for l in last["layers"]:
            if l.get("z", 1) < 1e8 and "board" not in l.get("img", ""):
                a = l.setdefault("anims", {}); a["fadeout"] = [t0 - .35 if not isinstance(t0, list) else t0 + (-.35), t0]
    return scenes
