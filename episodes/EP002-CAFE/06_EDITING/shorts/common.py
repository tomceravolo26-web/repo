"""Base dos Shorts verticais (1080x1920) do EP002 — mesma direção de arte do longo, gancho visível no 1º quadro.
Zona segura comum a Shorts, Reels e TikTok: y 288–1248 e x 120–888. O layout é desenhado na grade antiga (conteúdo y 200–1180, x 80–1000)
e SAFE o encolhe para dentro da zona; a legenda fica com a base em y ~1240 (margin_v 680). Fundos marcados full=True não encolhem."""
SAFE = [0.84, 540, 690, 504, 715]
R = "04_VISUALS/cafe/"
CREAM, ESP, TERRA, LEAF, ROAST, SUN = "#F3E7D3", "#2B1A12", "#C8643B", "#6E8B4E", "#8A5A3B", "#E9B35F"
CX, CY = 540, 960
def subs(n):
    return {"font": "DM Sans", "size": 66, "bold": -1, "primary": "&H00D3E7F3", "accent": "&H006FA9F0", "outline": "&H28121A2B",
            "back": "&H00000000", "border_style": 3, "outline_w": 14, "shadow": 0, "spacing": 0.2, "margin_v": 680, "margin_lr": 150,
            "max_chars": 20, "karaoke": True, "active": "&H0080D8FF", "music_db": -14, "tail": 1.2, "audio_dir": f"03_AUDIO/clone_tom/short0{n}", "tag": f"_tomshort0{n}",
            "keywords": r"((?:\b(?:dobrou|sobe|subiu|caro|recorde|bolsa|dólar|queda|caiu|elevador|escada|seca|BH)\b)|(?:R\$ ?[\d.]+)|(?:\d+(?:,\d+)?%))",
            "spell": {"Nova Iórque": "Nova York", "bê agá": "BH", "dois mil setecentos e sessenta e nove reais": "2.769 reais",
                      "dois mil e vinte e quatro": "2024", "dois mil e vinte e cinco": "2025", "dois mil e vinte e seis": "2026",
                      "quase cem por cento": "quase 100%", "vinte e três por cento": "23%", "dezessete por cento": "17%",
                      "sessenta e seis milhões": "66 milhões", "doze meses": "12 meses", "sessenta e três milhões": "63 milhões", "quarenta e quatro milhões": "44 milhões", "vinte e dois milhões": "22 milhões", "quase trinta e sete milhões": "quase 37 milhões", "Três de cada quatro": "3 de cada 4", "dois mil e vinte": "2020"}}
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
def L(img, x=CX, y=CY, z=1.0, scale=1.0, **kw): d = {"img": R + img + ".png", "x": x, "y": y, "z": z, "scale": scale}; d.update(kw); return d
def T(text, x, y, size=96, color=ESP, z=1.0, font="bitter", weight="Black", **kw):
    d = {"text": text, "x": x, "y": y, "size": size, "color": color, "z": z, "font": font, "weight": weight, "shadow": False}; d.update(kw); return d
def Lb(text, x, y, size=40, color=ESP, z=1.0, **kw): return T(text, x, y, size, color, z, "dmsans", "Bold", **kw)
def C(fmt, to, t0, t1, x, y, size=170, color=TERRA, frm=0.0, z=1.0, **kw):
    d = {"counter": {"fmt": fmt, "to": to, "from": frm, "t": [t0, t1], "size": size, "color": color, "font": "bitter", "weight": "Black"}, "x": x, "y": y, "z": z}; d.update(kw); return d
def num(dec, pre="", suf=""):
    return f"lambda v: '{pre}' + ('{{:,.{dec}f}}'.format(v)).replace(',', 'X').replace('.', ',').replace('X', '.') + '{suf}'"
def fin(t0, d=.3): return {"fade": [t0, t0 + d], "slide": [t0, t0 + d + .1, 0, 40]}
def popin(t0): return {"pop": [t0, t0 + .35], "fade": [t0, t0 + .15]}
def chip(text, x, y, t0, kind="pill", col=CREAM, w=1.0, size=44):
    return [L(kind, x, y, z=1e9, scale=w, anims=fin(t0)), Lb(text, x, y - 2, size, col, z=1e9, anims=fin(t0 + .03))]
def KR(): return L("kraft", CX, CY, 3, 1.95, full=True)
HOOK = {"vignette": .14, "grain_amt": .04}
WARM = {"tint": "softwarm", "vignette": .16, "grain_amt": .04}
COLD = {"tint": "cold", "vignette": .3, "grain_amt": .06}
def FIELD():
    return [L("sky_morning", CX, 450, 8, 2.0, full=True), L("sun_glow", 800, 420, 7, 1.4, opacity=.9, full=True), L("hills_far", CX, 1000, 4, 1.6, full=True),
            L("hills_mid", CX, 1230, 2.4, 1.6, full=True), L("field_front", CX, 1560, 1.15, 1.8, full=True), L("dust", CX, CY, .8, 1.0, opacity=.6, full=True, anims={"drift": [-14, -6]})]
def endcard(t0, text="vídeo completo no canal"):
    return [L("panel_dark", CX, 330, 1e9, 1.1, anims=fin(t0)), L("logo", CX, 330, 1e9, .5, anims=fin(t0)), *chip(text, CX, 1100, t0 + .3, "pill_terra", CREAM, 1.1, 42)]
