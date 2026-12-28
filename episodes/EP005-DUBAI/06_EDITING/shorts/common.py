"""Base dos Shorts verticais (1080x1920) do EP005, direção "a linha do horizonte" (crepúsculo, dunas, silhueta que cresce), gancho no 1º quadro.
Zona segura de Shorts/Reels/TikTok: y 288–1248, x 120–888. SAFE encolhe o layout para a zona; a legenda tem base em y ~1240."""
SAFE = [0.84, 540, 690, 504, 715]
R = "04_VISUALS/dubai/"
AREIA, SOL, ROSA, LILAS, SILH, NOITE = "#F4E3C3", "#FF8A3D", "#E8577D", "#A99BD0", "#140C22", "#1E1433"
CX, CY = 540, 960
def subs(n):
    return {"font": "DM Sans", "size": 64, "bold": 1, "primary": "&H00C3E3F4", "accent": "&H003D8AFF", "outline": "&H0033141E",
            "back": "&H00000000", "border_style": 1, "outline_w": 5, "shadow": 0, "spacing": 0.2, "margin_v": 680, "margin_lr": 150,
            "max_chars": 20, "karaoke": True, "smart_pos": False, "active": "&H003D8AFF", "music_db": -16, "tail": 1.2, "audio_dir": f"03_AUDIO/short0{n}", "tag": f"_ep5s{n}",
            "keywords": r"((?:\b(?:Dubai|petróleo|pérolas?|Creek|Jebel Ali|zona franca|porto|aeroporto|Abu Dhabi|comércio|PIB|Emirates)\b)|(?:US\$ ?[\d.,]+)|(?:\d+(?:,\d+)?%)|(?:\b\d+(?:[.,]\d+)?\b))",
            "spell": {"mil oitocentos e oitenta e um": "1881", "mil novecentos e noventa e um": "1991", "mil novecentos e setenta e nove": "1979",
                      "mil novecentos e oitenta e cinco": "1985", "dois mil e vinte e cinco": "2025", "dois mil e vinte e quatro": "2024",
                      "dois mil e catorze": "2014", "dois mil e nove": "2009", "dois mil e trinta e três": "2033", "doze mil": "12 mil",
                      "noventa e cinco por cento": "95%", "quatro por cento": "4%", "trinta e seis por cento": "36%", "sete vírgula cinco por cento": "7,5%",
                      "quatrocentos e dez mil": "410 mil", "Dezenove empresas": "19 empresas", "onze mil": "11 mil", "cento e cinquenta e sete": "157",
                      "dez milhões de dólares": "US$ 10 milhões", "duzentos e setenta": "270", "noventa e dois vírgula três milhões": "92,3 milhões",
                      "vinte e seis bilhões de dólares": "US$ 26 bilhões", "dez bilhões de dólares": "US$ 10 bilhões", "Quatro vírgula um bilhões": "4,1 bilhões",
                      "quatro vírgula cinquenta e oito milhões": "4,58 milhões", "trezentos e trinta e dois mil": "332 mil",
                      "Dois aviões": "2 aviões", "anos vinte e os anos trinta": "anos 20 e os anos 30", "anos cinquenta": "anos 50"}}
class Mk(list):
    def __add__(self, o): return Mk(["s", self[1], self[2], self[3] + o]) if isinstance(o, (int, float)) else list(self) + o
    __radd__ = __add__
def S(p, s, off=0.0): return Mk(["s", p, s, off])
class MkW(list):
    def __add__(self, o): return MkW(["w", self[1], self[2], self[3], self[4] + o]) if isinstance(o, (int, float)) else list(self) + o
    __radd__ = __add__
def W(p, s, palavra, off=0.0): return MkW(["w", p, s, palavra, off])
def L(img, x=CX, y=CY, z=1.0, scale=1.0, **kw): d = {"img": R + img + ".png", "x": x, "y": y, "z": z, "scale": scale}; d.update(kw); return d
def T(text, x, y, size=96, color=AREIA, z=1.0, font="mont", weight="ExtraBold", **kw):
    d = {"text": text, "x": x, "y": y, "size": size, "color": color, "z": z, "font": font, "weight": weight, "shadow": False}; d.update(kw); return d
def Lb(text, x, y, size=44, color=AREIA, z=1.0, **kw): return T(text, x, y, size, color, z, "dmsans", "Bold", **kw)
def num(dec, pre="", suf=""):
    return f"lambda v: '{pre}' + ('{{:,.{dec}f}}'.format(v)).replace(',', 'X').replace('.', ',').replace('X', '.') + '{suf}'"
def fin(t0, d=.3): return {"fade": [t0, t0 + d], "slide": [t0, t0 + d + .1, 0, 40]}
def popin(t0): return {"pop": [t0, t0 + .35], "fade": [t0, t0 + .15]}
def C(fmt, to, t0, t1, x, y, size=170, color=SOL, frm=0.0, z=1.0, **kw):
    """número FIXO que entra com pop no instante t0 (contador animado mostrava valores intermediários enganosos, ex.: "< 6.319")"""
    return T(eval(fmt)(to), x, y, size, color, z, "mont", "ExtraBold", anims=popin(t0), **kw)
def wipe(t0, d=.5): return {"reveal": [t0, t0 + d, "right"], "fade": [t0, t0 + .05]}
def up(t0, d=.5): return {"reveal": [t0, t0 + d, "up"], "fade": [t0, t0 + .05]}
def travel(t0, t1, dx, dy=0): return {"slide": [t0, t1, dx, dy], "fade": [t0 + (-.1), t0]}
def SKY(): return L("sky_v", CX, CY, 3, 1.2, full=True)
def SRC(text): return Lb(text, CX, 225, 30, LILAS, anims={"fade": [.6, 1.1]})
POST = {"vignette": .3, "grain_amt": .02}
def skyline(*names, t=None):
    """silhuetas da cidade apoiadas no horizonte do céu vertical (y ~1190 no quadro)"""
    out = []
    for i, n in enumerate(names):
        a = up(t, .9) if (t is not None and i == len(names) - 1) else None
        out.append(L(n, CX, 1070, 1.0, .85, full=True, **({"anims": a} if a else {})))
    return out
def endcard(p, s=0, off=0.0):
    t0 = S(p, s, off)
    return [T("POR TRÁS", CX, 330, 96, AREIA, z=1e9, _end=1, anims=wipe(t0, .4)), T("DE TUDO", CX, 440, 96, SOL, z=1e9, _end=1, anims=wipe(t0 + .2, .4)),
            L("underline", CX, 510, 1e9, .6, _end=1, anims=wipe(t0 + .4, .3)), Lb("vídeo completo no canal", CX, 960, 50, SOL, z=1e9, _end=1, anims=fin(t0 + .5))]
def sc(id_, start, layers, cam=None, sfx=None, why=""):
    sk = [l for l in layers if "/sk_" in l.get("img", "")]; rest = [l for l in layers if l not in sk]   # silhueta atrás do texto
    return {"safe": SAFE, "id": id_, "start": start, "trans": "cut", "bg": NOITE, "layers": [SKY()] + sk + rest,
            "camera": cam or [[0, CX, 960, 1.04, 0], [6, CX, 960, 1.0, 0]], "post": POST, "sfx_at": sfx or [], "why": why}

def finalize(scenes):
    """ícones 40% maiores; na cena final, o conteúdo some antes do cartão final (sem sobreposição)"""
    for s in scenes:
        for l in s["layers"]:
            if l.get("z") == 1e9 and not l.get("_end"): l["z"] = 1.0
            if "img" in l and not l.get("full") and not any(k in l["img"] for k in ("sky", "underline", "ruler", "bar_frame", "hbar", "vbar", "stack", "panel", "dots", "sk_")): l["scale"] = round(l["scale"] * 1.4, 3)
    last = scenes[-1]
    for s in scenes:
        for l in s["layers"]:
            if l.get("_end"): l["z"] = 1e9
    t0 = next((l["anims"]["reveal"][0] for l in last["layers"] if l.get("text") == "POR TRÁS"), None)
    if t0 is not None:
        for l in last["layers"]:
            if l.get("z", 1) < 1e8 and "sky" not in l.get("img", "") and not l.get("_end"):
                a = l.setdefault("anims", {}); a["fadeout"] = [t0 + (-.35), t0]
    return scenes
