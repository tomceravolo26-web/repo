"""EP001 v5 — decupagem cinematográfica. Cada cena tem uma função narrativa, câmera própria e eventos presos às frases da narração.
Marcadores de tempo: S(p, s, off) = início da frase (parágrafo p, frase s) + off segundos, relativo ao início da cena."""
R = "04_VISUALS/v5/"
GOLD, IVORY, SLATE, NAVY = "#D6A84B", "#F4F1EA", "#8C9AB0", "#101827"
class Mk(list):
    def __add__(self, o): return Mk(["s", self[1], self[2], self[3] + o]) if isinstance(o, (int, float)) else list(self) + o
    __radd__ = __add__
def S(p, s, off=0.0): return Mk(["s", p, s, off])
def L(img, x=960, y=540, z=1.0, scale=1.0, **kw): d = {"img": R + img + ".png", "x": x, "y": y, "z": z, "scale": scale}; d.update(kw); return d
def T(text, x, y, size=80, color=IVORY, z=1.0, **kw): d = {"text": text, "x": x, "y": y, "size": size, "color": color, "z": z}; d.update(kw); return d
def C(fmt, to, t0, t1, x, y, size=150, color=GOLD, frm=0.0, z=1.0, **kw):
    d = {"counter": {"fmt": fmt, "to": to, "from": frm, "t": [t0, t1], "size": size, "color": color}, "x": x, "y": y, "z": z}; d.update(kw); return d
def br(dec): return f"lambda v: ('{{:,.{dec}f}}'.format(v)).replace(',', 'X').replace('.', ',').replace('X', '.')"
def lower(title, sub, t0, y=900):
    return [L("lower_third", 560, y, z=1e9, anims={"slide": [t0, t0 + .5, -600, 0], "fade": [t0, t0 + .4]}),
            T(title, 560, y - 28, 46, GOLD, z=1e9, anims={"slide": [t0 + .15, t0 + .65, -600, 0], "fade": [t0 + .15, t0 + .55]}),
            T(sub, 560, y + 32, 30, IVORY, z=1e9, font="inter", weight="SemiBold", shadow=False, anims={"slide": [t0 + .25, t0 + .75, -600, 0], "fade": [t0 + .25, t0 + .65]})]
NIGHT = [L("sky_night", 960, 420, 6, .9), L("city_far", 960, 560, 4, .8, blur=3), L("city_mid", 960, 690, 2.5, .85, blur=2),
         L("street", 960, 1060, 1.3, .9), L("restaurant", 1010, 760, 1.2, .75), L("streak", 400, 985, 1.1, 1, blend="add", anims={"drift": [380, 0]}),
         L("people", 960, 1000, .6, .9, blur=5, anims={"drift": [-25, 0]}), L("bokeh", 960, 540, .5, 1, blend="add", blur=4, opacity=.75, anims={"drift": [10, -4]})]
DESK = [L("desk", 960, 540, 1.4, .85), L("lamp", 900, 420, 1.4, 1, blend="add", opacity=.85), L("doc10k", 960, 560, 1, .8, rot=-1.5),
        L("pen", 1450, 880, .8, .8, rot=-20, blur=2)]
FIFTIES = [L("desert_sky", 960, 420, 6, .9), L("mountains", 960, 600, 4, .9, blur=2), L("ground50", 960, 990, 1.5, .9),
           L("drivein", 760, 650, 1.3, .7), L("palm", 1500, 630, 1.1, .9)]
def flashes(*ts): return list(ts)

scenes = [
 # ---------------- ABERTURA ----------------
 {"id": "01-cidade", "start": [0, 0], "trans": "fadeblack", "bg": "#050913", "layers": NIGHT,
  "camera": [[0, 960, 600, 1.0, 0], [S(0, 1), 1010, 640, 1.18, 0]], "post": {"vignette": .5}, "why": "abre na experiência comum: a loja iluminada à noite"},
 {"id": "02-caixa", "start": [0, 1], "trans": "hblur", "sfx": "whoosh", "bg": "#0B1120",
  "layers": [L("glowdisc", 960, 470, 1.5, 1, blend="add", opacity=.8), L("register", 960, 520, 1, .9),
             T("o dinheiro do lanche fica aqui", 960, 960, 52, IVORY, anims={"fade": [S(0, 1, 1.2), S(0, 1, 1.7)], "slide": [S(0, 1, 1.2), S(0, 1, 1.8), 0, 40]})],
  "camera": [[0, 960, 540, 1.0, 1.5], [S(1, 0), 900, 420, 1.35, -1]], "why": "aproxima no visor: o dinheiro do lanche"},
 {"id": "03-grafico-vendas", "start": [1, 0], "trans": "smoothleft", "sfx": "whoosh", "bg": "#0B1120",
  "layers": [T("2025", 1560, 230, 230, "#1E2A40", shadow=False),
             T("Vendas de todas as lojas da marca", 700, 330, 40, SLATE, font="inter", weight="SemiBold", shadow=False, anims={"fade": [.3, .8]}),
             L("bar_slate", 760, 420, 1, 1.0, anims={"reveal": [.5, 3.0, "right"]}),
             C(br(1), 139.4, .5, 3.0, 1420, 420, 110, IVORY),
             T("Receita do McDonald's", 700, 600, 40, SLATE, font="inter", weight="SemiBold", shadow=False, anims={"fade": [S(1, 1, 0), S(1, 1, .4)]}),
             L("bar_gold", 356, 690, 1, 1.0, sx=.193, anims={"reveal": [S(1, 1, .1), S(1, 1, 1.4), "right"]}),
             C(br(1), 26.9, S(1, 1, .1), S(1, 1, 1.4), 640, 690, 110, GOLD),
             T("menos de 1/5", 960, 900, 64, GOLD, anims={"pop": [S(1, 1, 1.6), S(1, 1, 2.1)], "fade": [S(1, 1, 1.6), S(1, 1, 1.9)]})],
  "camera": [[0, 900, 540, 1.0, 0], [S(2, 0), 1000, 560, 1.06, 0]], "why": "o paradoxo em dado: barras crescem enquanto o número é dito"},
 {"id": "04-lucro", "start": [2, 0], "trans": "cut", "bg": "#0B1120", "flash": [S(2, 1)],
  "layers": [L("glowdisc", 960, 620, 1.4, 1, blend="add", opacity=.7), L("coins", 960, 640, .9, 1.0, anims={"slide": [0, 1.2, 0, 380], "show": [0, S(2, 1)]}),
             C(br(2), 8.56, .2, 2.0, 960, 250, 150, GOLD, anims={"show": [0, S(2, 1)]}),
             T("lucro líquido em 2025", 960, 360, 40, IVORY, font="inter", weight="SemiBold", anims={"fade": [.6, 1.0], "show": [0, S(2, 1)]}),
             T("?", 960, 520, 520, GOLD, anims={"show": [S(2, 1), 99], "pop": [S(2, 1), S(2, 1, .5)]})],
  "camera": [[0, 960, 540, 1.0, 0], [S(2, 1), 960, 520, 1.05, 0, "cut"], [S(3, 0), 960, 520, 1.12, 0]], "sfx_at": [["hit", S(2, 1)]],
  "why": "contador do lucro e a pergunta como golpe"},
 {"id": "05-relatorio", "start": [3, 0], "trans": "fadeblack", "bg": "#0B0806",
  "layers": DESK + [L("marker", 940, 702, 1, .73, rot=-1.5, blend="add", anims={"reveal": [S(3, 0, 2.6), S(3, 0, 3.6), "right"]}),
                    T("o relatório que a empresa entrega ao governo americano", 960, 1010, 34, IVORY, font="inter", weight="SemiBold", anims={"fade": [.8, 1.3], "fadeout": [S(3, 0, 4.5), S(3, 0, 5)]})],
  "camera": [[0, 960, 380, 1.0, 0], [S(3, 0, 2.2), 960, 650, 1.35, -1.5], [S(3, 1), 960, 690, 1.55, -1.5]], "post": {"vignette": .6, "tint": "warm"},
  "why": "investigação: a câmera desce do título até a linha do aluguel"},
 {"id": "06-batata-chao", "start": [3, 1], "trans": "dissolve", "bg": "#0B1120",
  "layers": [L("glowdisc", 960, 560, 1.4, 1, blend="add", anims={"show": [0, S(3, 2)]}), L("burger", 960, 560, 1, 1.0, anims={"show": [0, S(3, 2)], "float": 6}),
             L("asphalt", 960, 540, 1, .85, anims={"show": [S(3, 2), 99], "fade": [S(3, 2), S(3, 2, .4)]}),
             T("QUEM É O DONO DO CHÃO?", 960, 180, 72, IVORY, z=.9, anims={"show": [S(3, 2), 99], "fade": [S(3, 2, .6), S(3, 2, 1.1)], "slide": [S(3, 2, .6), S(3, 2, 1.2), 0, -30]})],
  "camera": [[0, 960, 540, 1.1, 0], [S(3, 2), 1300, 750, 1.9, 0, "cut"], [S(3, 2, 3.4), 1300, 750, 1.15, 0]], "why": "corte do produto para o chão; câmera aérea recua"},
 {"id": "cap1", "insert": 2.4, "trans": "fadeblack", "sfx": "whoosh", "bg": "#070B14",
  "layers": [T("CAPÍTULO 1", 960, 430, 40, GOLD, tracking=10, anims={"fade": [.1, .5]}), T("O MILK-SHAKE", 960, 540, 120, IVORY, tracking=6, anims={"fade": [.3, .8], "slide": [.3, 1.0, 0, 30]}),
             L("sweep", 300, 540, 1, 1, blend="add", anims={"drift": [700, 0]})],
  "camera": [[0, 960, 540, 1.0, 0], [2.4, 960, 540, 1.04, 0]], "post": {"letterbox": 120}},
 # ---------------- CAPÍTULO 1 ----------------
 {"id": "07-california", "start": [4, 0], "trans": "dissolve", "bg": "#E9B97A", "layers": FIFTIES + lower("CALIFÓRNIA · 1954", "um vendedor de batedeiras de milk-shake", .8, 920),
  "camera": [[0, 1150, 560, 1.12, 0], [S(4, 1), 820, 600, 1.22, 0]], "post": {"tint": "sepia", "vignette": .5}, "why": "pan pelo deserto até o drive-in"},
 {"id": "08-milkshakes", "start": [4, 1], "trans": "cut", "bg": "#1A120C",
  "layers": [L("glowdisc", 1250, 560, 1.4, 1, blend="add", opacity=.6), L("mixer", 420, 600, .9, .95)] +
            [L("cup", 820 + (i % 4) * 170, 430 + (i // 4) * 300, 1, .85, anims={"pop": [.4 + i * .3, .8 + i * .3], "fade": [.4 + i * .3, .6 + i * .3]}) for i in range(8)] +
            [T("8 MÁQUINAS AO MESMO TEMPO", 1260, 980, 54, GOLD, anims={"fade": [2.9, 3.3]})],
  "camera": [[0, 960, 540, 1.0, 0], [S(5, 0), 1100, 520, 1.1, 0]], "post": {"tint": "warm", "vignette": .5}, "sfx_at": [["tick", .4 + i * .3] for i in range(8)],
  "why": "os copos surgem um a um, no ritmo da fala"},
 {"id": "09-sistema", "start": [5, 0], "trans": "cut", "bg": "#E9B97A",
  "layers": FIFTIES + [L("panel", 960, 840, 1, 1.0, opacity=.0)] +
            [x for i, (ic, lab) in enumerate([("ic_menu", "cardápio curto"), ("ic_line", "linha de montagem"), ("ic_clock", "pronto em minutos")]) for x in
             (L("card", 560 + i * 400, 640, .95, .62, anims={"slide": [S(5, 1, .2 + i * .9), S(5, 1, .7 + i * .9), 0, 400], "fade": [S(5, 1, .2 + i * .9), S(5, 1, .5 + i * .9)]}),
              L(ic, 560 + i * 400, 600, .95, .6, anims={"slide": [S(5, 1, .25 + i * .9), S(5, 1, .75 + i * .9), 0, 400], "fade": [S(5, 1, .25 + i * .9), S(5, 1, .55 + i * .9)]}),
              T(lab, 560 + i * 400, 740, 32, IVORY, z=.95, font="inter", weight="SemiBold", anims={"fade": [S(5, 1, .5 + i * .9), S(5, 1, .9 + i * .9)]}))],
  "camera": [[0, 760, 600, 1.55, 0], [S(5, 1), 900, 560, 1.15, 0]], "post": {"tint": "sepia", "vignette": .55}, "why": "do detalhe do restaurante ao sistema, em 3 cartões"},
 {"id": "10-des-plaines", "start": [6, 0], "trans": "fadeblack", "bg": "#050913",
  "layers": [L("sky_night", 960, 420, 6, .9), L("city_far", 960, 640, 4, .8, blur=4, opacity=.6), L("street", 960, 1060, 1.3, .9),
             L("glowdisc", 760, 430, 1.3, .7, blend="add", opacity=.8), L("drivein", 760, 690, 1.3, .7), L("bokeh", 960, 540, .5, 1, blend="add", blur=4, opacity=.6)] +
            lower("15 DE ABRIL DE 1955", "Des Plaines, Illinois · a loja de Ray Kroc", S(6, 2, .3), 920),
  "camera": [[0, 1100, 520, 1.25, 0], [S(6, 2), 760, 600, 1.05, 0]], "post": {"tint": "cold", "vignette": .55}, "why": "a primeira loja de Kroc, à noite"},
 {"id": "11-recibo", "start": [6, 3], "trans": "hblur", "sfx": "whoosh", "bg": "#0B1120",
  "layers": [L("glowdisc", 960, 540, 1.4, 1, blend="add", opacity=.5), L("receipt", 700, 560, 1, .9, rot=-4),
             C(br(2), 366.12, .4, 2.4, 1330, 520, 130, GOLD), T("vendas do 1º dia", 1330, 640, 40, IVORY, font="inter", weight="SemiBold", anims={"fade": [.6, 1.0]})],
  "camera": [[0, 960, 540, 1.0, 0], [S(7, 0), 1050, 540, 1.08, 0]], "why": "o número concreto: US$ 366,12"},
 {"id": "12-linha-tempo", "start": [7, 0], "trans": "smoothleft", "sfx": "whoosh", "bg": "#0B1120",
  "layers": [L("line_gold", 960, 560, 1, 1.0, anims={"reveal": [.1, 2.4, "right", "inout"]})] +
            [x for i, (yr, lab) in enumerate([("1948", "irmãos criam\no sistema"), ("1955", "Kroc abre\nDes Plaines"), ("1961", "compra os\ndireitos")]) for x in
             (L("dot_gold", 420 + i * 540, 560, 1, 1, anims={"pop": [.4 + i * .8, .8 + i * .8]}), T(yr, 420 + i * 540, 470, 76, GOLD if yr == "1961" else IVORY, anims={"fade": [.5 + i * .8, .9 + i * .8]}),
              T(lab.split("\n")[0], 420 + i * 540, 650, 32, SLATE, font="inter", weight="SemiBold", shadow=False, anims={"fade": [.6 + i * .8, 1.0 + i * .8]}),
              T(lab.split("\n")[1], 420 + i * 540, 695, 32, SLATE, font="inter", weight="SemiBold", shadow=False, anims={"fade": [.6 + i * .8, 1.0 + i * .8]}))] +
            [C("lambda v: 'US$ ' + ('{:.1f}'.format(v)).replace('.', ',') + ' milhões'", 2.7, 3.0, 4.6, 1500, 850, 70, GOLD)],
  "camera": [[0, 620, 560, 1.15, 0], [2.6, 1300, 600, 1.2, 0], [5.5, 1250, 640, 1.05, 0]], "why": "a câmera percorre a linha do tempo até 1961"},
 {"id": "13-pouco-ideia", "start": [8, 0], "trans": "dissolve", "bg": "#0B1120",
  "layers": [L("coins_few", 960, 620, 1, 1, anims={"slide": [0, 2.0, 0, -500], "show": [0, S(8, 2)]}),
             T("VENDER FRANQUIAS RENDIA POUCO", 960, 300, 62, IVORY, anims={"fade": [.3, .8], "show": [0, S(8, 2)]}),
             T("taxa pequena · dinheiro lento", 960, 380, 40, SLATE, font="inter", weight="SemiBold", anims={"fade": [S(8, 1), S(8, 1, .5)], "show": [0, S(8, 2)]}),
             L("glowdisc", 960, 540, 1.4, 1.1, blend="add", anims={"show": [S(8, 2), 99], "fade": [S(8, 2), S(8, 2, 1.2)]}),
             L("key", 960, 540, 1, 1.0, anims={"show": [S(8, 2), 99], "pop": [S(8, 2, .2), S(8, 2, .9)], "fade": [S(8, 2), S(8, 2, .4)]})],
  "camera": [[0, 960, 540, 1.0, 0], [S(8, 2), 960, 540, 1.0, 0, "cut"], [S(8, 2, 3), 960, 540, 1.15, 0]], "sfx_at": [["riser", S(8, 2, -.6)]], "why": "pouco dinheiro → a chave da ideia"},
 {"id": "cap2", "insert": 2.4, "trans": "fadeblack", "sfx": "whoosh", "bg": "#070B14",
  "layers": [T("CAPÍTULO 2", 960, 430, 40, GOLD, tracking=10, anims={"fade": [.1, .5]}), T("O DONO DO TERRENO", 960, 540, 110, IVORY, tracking=5, anims={"fade": [.3, .8], "slide": [.3, 1.0, 0, 30]}),
             L("sweep", 300, 540, 1, 1, blend="add", anims={"drift": [700, 0]})], "camera": [[0, 960, 540, 1.0, 0], [2.4, 960, 540, 1.04, 0]], "post": {"letterbox": 120}},
 # ---------------- CAPÍTULO 2 ----------------
 {"id": "14-sonneborn", "start": [9, 0], "trans": "dissolve", "bg": "#0B0806", "flash": [S(9, 2)],
  "layers": [L("desk", 960, 540, 1.4, .85), L("lamp", 1000, 420, 1.4, 1, blend="add", opacity=.8), L("blueprint", 960, 540, 1, .85, rot=3), L("pen", 1500, 900, .8, .8, rot=-25, blur=2)] +
            lower("HARRY SONNEBORN", "o homem das finanças · estratégia atribuída a ele", .6, 930) +
            [L("panel", 960, 540, .9, .8, anims={"show": [S(9, 2), 99], "fade": [S(9, 2), S(9, 2, .3)]}),
             T("O FRANQUEADO VIRA INQUILINO", 960, 540, 78, GOLD, z=.9, anims={"show": [S(9, 2), 99], "pop": [S(9, 2), S(9, 2, .5)]})],
  "camera": [[0, 760, 460, 1.25, 2], [S(9, 1), 1150, 620, 1.3, 0], [S(9, 2), 960, 560, 1.1, 0]], "post": {"tint": "warm", "vignette": .55}, "sfx_at": [["hit", S(9, 2)]],
  "why": "a planta do terreno: a ideia vira frase de impacto"},
 {"id": "15-lote", "start": [10, 0], "trans": "zoomin", "bg": "#20242C",
  "layers": [L("asphalt", 960, 540, 1, .85), L("glowdisc", 1300, 700, 1, .7, blend="add", anims={"fade": [S(10, 1, 1.6), S(10, 1, 2.4)]}),
             L("building", 1300, 700, .95, .8, anims={"grow": [S(10, 1, 1.4), S(10, 1, 2.4), .0], "fade": [S(10, 1, 1.4), S(10, 1, 1.8)]}),
             T("SEU NEGÓCIO", 1300, 430, 46, GOLD, z=.95, anims={"pop": [S(10, 1, 3.6), S(10, 1, 4.1)], "fade": [S(10, 1, 3.6), S(10, 1, 3.8)]})] +
            [T(t_, 420 + i * 540, 840, 36, IVORY, z=1e9, font="inter", weight="SemiBold", anims={"fade": [S(10, 1, .2 + i * 1.6), S(10, 1, .6 + i * 1.6)]}) for i, t_ in enumerate(["1. escolhe o ponto", "2. compra ou aluga", "3. entrega ao franqueado"])],
  "camera": [[0, 960, 540, 1.0, 0], [S(10, 1), 1300, 720, 1.25, 0]], "why": "vista aérea: o prédio nasce no terreno"},
 {"id": "16-aluguel-royalty", "start": [11, 0], "trans": "smoothleft", "sfx": "whoosh", "bg": "#0B1120",
  "layers": [L("building", 330, 560, 1, .7), T("loja do franqueado", 330, 820, 32, IVORY, font="inter", weight="SemiBold"),
             L("vault", 1590, 560, 1, .65), T("McDonald's", 1590, 820, 34, GOLD, font="inter", weight="SemiBold"),
             L("arrow_r", 960, 470, 1, 1.05, anims={"reveal": [S(11, 0, 2.2), S(11, 0, 3.0), "right"]}), T("ALUGUEL", 960, 410, 50, GOLD, anims={"fade": [S(11, 0, 2.6), S(11, 0, 3.0)]}),
             L("arrow_r_light", 960, 660, 1, 1.05, anims={"reveal": [S(11, 0, 3.4), S(11, 0, 4.2), "right"]}), T("ROYALTY", 960, 600, 50, "#E9C77F", anims={"fade": [S(11, 0, 3.8), S(11, 0, 4.2)]}),
             T("os dois = % das vendas", 960, 950, 44, IVORY, anims={"fade": [S(11, 1), S(11, 1, .4)], "slide": [S(11, 1), S(11, 1, .5), 0, 30]}),
             T("+ aluguel mínimo", 960, 1015, 36, GOLD, font="inter", weight="SemiBold", anims={"fade": [S(11, 2), S(11, 2, .4)]})],
  "camera": [[0, 960, 560, 1.12, 0], [S(11, 1), 960, 640, 1.0, 0]], "why": "o mecanismo em diagrama, seta a seta"},
 {"id": "17-contrato", "start": [12, 0], "trans": "dissolve", "bg": "#0B0806",
  "layers": [L("desk", 960, 540, 1.4, .85), L("lamp", 900, 420, 1.4, 1, blend="add", opacity=.8), L("contract", 860, 560, 1, .75, rot=-3, anims={"show": [0, S(12, 1, .4)]}),
             L("seal", 1130, 820, .95, .8, anims={"pop": [.6, 1.0], "fade": [.6, .7], "show": [0, S(12, 1, .4)]}),
             L("panel", 960, 560, .9, 1.0, anims={"show": [S(12, 1), 99], "fade": [S(12, 1), S(12, 1, .4)]}),
             C("lambda v: str(int(round(v))) + '%'", 56, S(12, 1, .5), S(12, 1, 2.2), 650, 530, 140, GOLD, anims={"show": [S(12, 1), 99]}),
             T("dos terrenos", 650, 640, 36, IVORY, font="inter", weight="SemiBold", anims={"show": [S(12, 1), 99], "fade": [S(12, 1, .6), S(12, 1, 1)]}),
             C("lambda v: str(int(round(v))) + '%'", 80, S(12, 1, 3.0), S(12, 1, 4.6), 1270, 530, 140, GOLD, anims={"show": [S(12, 1), 99]}),
             T("dos prédios", 1270, 640, 36, IVORY, font="inter", weight="SemiBold", anims={"show": [S(12, 1), 99], "fade": [S(12, 1, 3.1), S(12, 1, 3.5)]}),
             T("Fonte: Form 10-K 2025 · mercados consolidados", 960, 760, 24, SLATE, font="inter", weight="Regular", shadow=False, anims={"show": [S(12, 1), 99], "fade": [S(12, 1, 1), S(12, 1, 1.5)]})],
  "camera": [[0, 900, 520, 1.15, 0], [S(12, 1), 960, 560, 1.0, 0, "cut"], [S(13, 0), 960, 560, 1.06, 0]], "post": {"tint": "warm"}, "sfx_at": [["hit", .62]],
  "why": "o carimbo dos 20 anos; depois a posse dos imóveis em números"},
 {"id": "18-shopping", "start": [13, 0], "trans": "fadewhite", "bg": "#0C1220",
  "layers": [L("corridor", 960, 540, 1, .85), L("bokeh", 960, 540, .6, 1, blend="add", blur=5, opacity=.5),
             T("PENSE NUM SHOPPING", 960, 200, 70, IVORY, z=.8, anims={"fade": [.2, .7], "fadeout": [S(13, 1, 1), S(13, 1, 1.5)]}),
             T("cada loja paga aluguel", 960, 930, 44, GOLD, z=.8, anims={"fade": [S(13, 1, 2), S(13, 1, 2.5)]})],
  "camera": [[0, 960, 560, 1.0, 0], [S(13, 2), 960, 560, 1.6, 0, "lin"]], "post": {"vignette": .5}, "why": "dolly pelo corredor: a analogia ganha espaço"},
 {"id": "19-mundo", "start": [13, 2], "trans": "zoomin", "bg": "#070B14",
  "layers": [L("world_dots", 960, 540, 1, .75), L("panel", 960, 940, .9, .5),
             C("lambda v: '{:,.0f}'.format(v).replace(',', '.') + ' restaurantes'", 45356, .3, 3.0, 960, 935, 64, GOLD, z=.9)],
  "camera": [[0, 960, 560, 1.25, 0], [6.5, 960, 540, 1.0, 0]], "why": "o 'shopping' espalhado pelo mundo"},
 {"id": "cap3", "insert": 2.4, "trans": "fadeblack", "sfx": "whoosh", "bg": "#070B14",
  "layers": [T("CAPÍTULO 3", 960, 430, 40, GOLD, tracking=10, anims={"fade": [.1, .5]}), T("OS NÚMEROS", 960, 540, 120, IVORY, tracking=6, anims={"fade": [.3, .8], "slide": [.3, 1.0, 0, 30]}),
             L("sweep", 300, 540, 1, 1, blend="add", anims={"drift": [700, 0]})], "camera": [[0, 960, 540, 1.0, 0], [2.4, 960, 540, 1.04, 0]], "post": {"letterbox": 120}},
 # ---------------- CAPÍTULO 3 ----------------
 {"id": "20-venda-receita", "start": [14, 0], "trans": "dissolve", "bg": "#0B1120",
  "layers": [T("2025", 960, 540, 420, "#16203A", shadow=False, anims={"fade": [0, .6]}),
             T("VENDA DA LOJA", 960, 400, 96, IVORY, anims={"slide": [S(14, 1), S(14, 1, .6), -900, 0], "fade": [S(14, 1), S(14, 1, .4)]}),
             T("≠", 960, 545, 140, GOLD, anims={"pop": [S(14, 1, 1.2), S(14, 1, 1.6)], "fade": [S(14, 1, 1.2), S(14, 1, 1.3)]}),
             T("RECEITA DA EMPRESA", 960, 690, 96, IVORY, anims={"slide": [S(14, 1, 1.8), S(14, 1, 2.4), 900, 0], "fade": [S(14, 1, 1.8), S(14, 1, 2.2)]})],
  "camera": [[0, 960, 540, 1.1, 0], [S(15, 0), 960, 540, 1.0, 0]], "sfx_at": [["hit", S(14, 1, 1.2)]], "why": "a distinção que organiza o capítulo, em tipografia"},
 {"id": "21-95", "start": [15, 0], "trans": "wiperight", "bg": "#0B1120",
  "layers": [T("restaurantes no fim de 2025", 560, 200, 36, SLATE, font="inter", weight="SemiBold", shadow=False)] +
            [L("square_gold" if i < 95 else "square_slate", 170 + (i % 20) * 62, 330 + (i // 20) * 62, 1, 1, anims={"pop": [S(15, 1, -0.2) + [0] if False else ["s", 15, 1, -0.4 + i * 0.022], ["s", 15, 1, -0.1 + i * 0.022]]}) for i in range(100)] +
            [C("lambda v: str(int(round(v))) + '%'", 95, S(15, 1), S(15, 1, 2.3), 1640, 430, 160, GOLD), T("franqueados", 1640, 540, 40, IVORY, font="inter", weight="SemiBold", anims={"fade": [S(15, 1, .5), S(15, 1, .9)]}),
             T("esse dinheiro do lanche é deles", 960, 900, 50, GOLD, anims={"fade": [S(15, 2), S(15, 2, .4)], "slide": [S(15, 2), S(15, 2, .5), 0, 30]})],
  "camera": [[0, 960, 520, 1.0, 0], [S(15, 2), 900, 520, 1.06, 0]], "why": "95 de 100 quadrados acendem"},
 {"id": "22-composicao", "start": [16, 0], "trans": "smoothup", "sfx": "whoosh", "bg": "#0B1120",
  "layers": [T("De onde vem a receita: US$ 26,9 bi (2025)", 960, 220, 50, IVORY, anims={"fade": [.2, .6]})] +
            [L(img, x, 460, 1, 1, prescale=1.0, anims={"reveal": [S(16, 1, k * .9), S(16, 1, .8 + k * .9), "right"]}, scale=sc) for k, (img, x, sc) in
             enumerate([("bar_gold", 180 + 664 * .39 / 2 * 1, .0)][:0])] +
            [L("bar_gold", 478, 460, 1, 1, sx=.616, anims={"reveal": [S(16, 0, 1.0), S(16, 0, 1.8), "right"]}),
             L("bar_light", 960, 460, 1, 1, sx=.348, anims={"reveal": [S(16, 0, 1.8), S(16, 0, 2.5), "right"]}),
             L("bar_slate", 1418, 460, 1, 1, sx=.569, anims={"reveal": [S(16, 0, 2.5), S(16, 0, 3.3), "right"]}),
             L("bar_ivory", 1722, 460, 1, 1, sx=.038, opacity=.5, anims={"reveal": [S(16, 0, 3.3), S(16, 0, 3.5), "right"]})] +
            [T(lab, x, 600, 34, col, font="inter", weight="SemiBold", anims={"fade": [S(16, 0, t0 + 1.0), S(16, 0, t0 + 1.4)]}) for lab, x, col, t0 in
             [("Aluguel · US$ 10,4 bi", 478, GOLD, .5), ("Royalties · US$ 6,0 bi", 960, "#E9C77F", 1.2), ("Lojas próprias · US$ 9,7 bi", 1418, SLATE, 2.0)]] +
            [T("62% vêm dos franqueados", 830, 360, 40, GOLD, anims={"fade": [S(16, 1, .2), S(16, 1, .6)]})],
  "camera": [[0, 960, 520, 1.0, 0], [S(17, 0), 1000, 520, 1.05, 0]], "why": "a receita se monta pedaço por pedaço"},
 {"id": "23-lojas-proprias", "start": [17, 0], "trans": "dissolve", "bg": "#050913",
  "layers": NIGHT[:5] + [L("panel", 1340, 300, .9, .55, anims={"fade": [S(17, 1), S(17, 1, .4)]}),
                         C(br(1), 9.7, S(17, 1, .1), S(17, 1, 1.8), 1340, 270, 96, GOLD, z=.9), T("US$ bi em vendas · lojas da própria empresa", 1340, 345, 28, IVORY, z=.9, font="inter", weight="SemiBold", shadow=False, anims={"fade": [S(17, 1, .3), S(17, 1, .7)]})] +
            [x for i, (ic, lab) in enumerate([("ic_menu", "comida"), ("ic_person", "salários"), ("ic_bill", "energia")]) for x in
             (L("card", 640 + i * 320, 690, .9, .5, anims={"pop": [S(17, 3, i * .35), S(17, 3, .4 + i * .35)], "fade": [S(17, 3, i * .35), S(17, 3, .2 + i * .35)]}),
              L(ic, 640 + i * 320, 650, .9, .5, anims={"pop": [S(17, 3, i * .35), S(17, 3, .4 + i * .35)], "fade": [S(17, 3, i * .35), S(17, 3, .2 + i * .35)]}),
              T(lab, 640 + i * 320, 900, 30, IVORY, z=.9, font="inter", weight="SemiBold", anims={"fade": [S(17, 3, .2 + i * .35), S(17, 3, .5 + i * .35)]}))],
  "camera": [[0, 1010, 700, 1.7, 0], [S(17, 2), 1010, 660, 1.35, 0], [S(17, 3), 960, 600, 1.0, 0]], "post": {"vignette": .5}, "why": "dentro da loja própria: receita direta e seus custos"},
 {"id": "24-virada", "start": [18, 0], "trans": "hblur", "sfx": "whoosh", "bg": "#0B1120", "flash": [S(18, 1)],
  "layers": [L("glowdisc", 960, 540, 1.4, 1.1, blend="add", anims={"show": [0, S(18, 1)]}), C(br(1), 16.5, .2, 2.4, 960, 500, 210, GOLD, anims={"show": [0, S(18, 1)]}),
             T("US$ bilhões pagos pelos franqueados em 2025", 960, 650, 40, IVORY, font="inter", weight="SemiBold", anims={"fade": [.5, 1.0], "show": [0, S(18, 1)]})] +
            [dict(l, anims={**l.get("anims", {}), "show": [S(18, 1), 99]}) for l in DESK] +
            [L("marker", 940, 702, 1, .73, rot=-1.5, blend="add", anims={"show": [S(18, 1), 99], "reveal": [S(18, 1, .2), S(18, 1, .9), "right"]})],
  "camera": [[0, 960, 540, 1.0, 0], [S(18, 1), 960, 700, 1.6, -1.5, "cut"], [S(19, 0), 960, 720, 1.7, -1.5]], "sfx_at": [["riser", 1.0], ["hit", S(18, 1)]],
  "why": "o número grande; a virada volta ao documento"},
 {"id": "25-aluguel-royalties", "start": [19, 0], "trans": "cut", "bg": "#0B1120", "flash": [S(20, 1)],
  "layers": [L("vbar_gold", 700, 540, 1, .6, anims={"reveal": [.1, 1.6, "up"]}), C(br(1), 10.4, .1, 1.6, 700, 200, 110, GOLD), T("Aluguel", 700, 875, 44, IVORY, font="inter", weight="SemiBold"),
             L("vbar_light_s", 1220, 667, 1, .6, anims={"reveal": [S(19, 1), S(19, 1, 1.2), "up"]}),
             C(br(1), 6.0, S(19, 1), S(19, 1, 1.2), 1220, 440, 110, "#E9C77F"), T("Royalties", 1220, 875, 44, IVORY, font="inter", weight="SemiBold"),
             T("US$ bilhões · 2025", 960, 960, 30, SLATE, font="inter", weight="SemiBold", shadow=False),
             L("panel", 960, 540, .9, 1.0, anims={"show": [S(20, 1), 99], "fade": [S(20, 1), S(20, 1, .2)]}),
             T("≈ 2/3 É ALUGUEL", 960, 540, 120, GOLD, z=.9, anims={"show": [S(20, 1), 99], "pop": [S(20, 1), S(20, 1, .45)]})],
  "camera": [[0, 960, 540, 1.0, 0], [S(20, 0), 760, 500, 1.15, 0], [S(20, 1), 960, 540, 1.05, 0, "cut"], [S(21, 0), 960, 540, 1.1, 0]], "sfx_at": [["hit", S(20, 1)]],
  "why": "barras verticais e a revelação central"},
 {"id": "26-de-cada-100", "start": [21, 0], "trans": "wiperight", "bg": "#0B1120",
  "layers": [T("A cada US$ 100 vendidos por um franqueado", 960, 300, 52, IVORY, anims={"fade": [.1, .5]}),
             L("bar_ivory", 960, 540, 1, 1.5, opacity=.85, anims={"reveal": [.4, 1.6, "right"]}),
             L("bar_gold", 1612, 540, 1, 1.5, sx=.13, anims={"reveal": [2.2, 2.8, "right"]}),
             T("US$ 87 ficam com a loja", 760, 680, 40, IVORY, font="inter", weight="SemiBold", anims={"fade": [1.4, 1.8]}),
             T("≈ US$ 13 voltam para a empresa", 1430, 420, 40, GOLD, font="inter", weight="Bold", anims={"fade": [2.6, 3.0]}),
             T("cálculo nosso: US$ 16,5 bi ÷ US$ 129,7 bi (Form 10-K 2025)", 960, 960, 26, SLATE, font="inter", weight="Regular", shadow=False, anims={"fade": [3, 3.5]})],
  "camera": [[0, 900, 540, 1.0, 0], [2.4, 1450, 540, 1.3, 0], [6.5, 1300, 540, 1.15, 0]], "sfx_at": [["tick", 2.3]], "why": "a fatia de 13% revelada na ponta da barra"},
 {"id": "27-margens", "start": [22, 0], "trans": "smoothleft", "sfx": "whoosh", "bg": "#0B1120",
  "layers": [T("Margem dos restaurantes · 2025", 960, 220, 50, IVORY, anims={"fade": [.1, .5]}),
             T("franqueados", 380, 430, 40, IVORY, font="inter", weight="SemiBold"), L("bar_gold", 620 + 450, 430, 1, .9, anims={"reveal": [S(22, 1), S(22, 1, 1.5), "right"]}),
             C(br(1), 13.9, S(22, 1), S(22, 1, 1.5), 1640, 430, 70, GOLD),
             T("próprios", 410, 600, 40, IVORY, font="inter", weight="SemiBold"), L("bar_slate", 665, 600, 1, .9, sx=.10, anims={"reveal": [S(22, 2), S(22, 2, .7), "right"]}),
             C(br(1), 1.4, S(22, 2), S(22, 2, .7), 880, 600, 70, SLATE),
             T("≈ 10x", 960, 840, 140, GOLD, anims={"pop": [S(22, 3), S(22, 3, .45)], "fade": [S(22, 3), S(22, 3, .2)]})],
  "camera": [[0, 960, 500, 1.1, 0], [S(22, 3), 960, 600, 1.0, 0]], "sfx_at": [["hit", S(22, 3)]], "why": "onde o lucro de verdade aparece"},
 {"id": "28-lucro-final", "start": [23, 0], "trans": "dissolve", "bg": "#0B1120",
  "layers": [L("glowdisc", 960, 640, 1.4, 1.1, blend="add"), L("coins", 960, 700, .9, 1.0, anims={"slide": [0, 1.4, 0, 400]}),
             C(br(2), 8.56, .2, 2.4, 960, 250, 170, GOLD), T("US$ bilhões de lucro líquido em 2025", 960, 370, 40, IVORY, font="inter", weight="SemiBold", anims={"fade": [.6, 1.0]})],
  "camera": [[0, 960, 600, 1.12, 0], [4.5, 960, 520, 1.0, 0]], "why": "fecha os números com o lucro"},
 {"id": "cap4", "insert": 2.4, "trans": "fadeblack", "sfx": "whoosh", "bg": "#070B14",
  "layers": [T("CAPÍTULO 4", 960, 430, 40, GOLD, tracking=10, anims={"fade": [.1, .5]}), T("O OUTRO LADO", 960, 540, 120, IVORY, tracking=6, anims={"fade": [.3, .8], "slide": [.3, 1.0, 0, 30]}),
             L("sweep", 300, 540, 1, 1, blend="add", anims={"drift": [700, 0]})], "camera": [[0, 960, 540, 1.0, 0], [2.4, 960, 540, 1.04, 0]], "post": {"letterbox": 120}},
 # ---------------- CAPÍTULO 4 ----------------
 {"id": "29-franqueado", "start": [24, 0], "trans": "dissolve", "bg": "#050913",
  "layers": NIGHT + [x for i, (ic, lab) in enumerate([("ic_menu", "comida"), ("ic_person", "funcionários"), ("ic_bill", "contas"), ("ic_tool", "reformas")]) for x in
                     (L("card", 480 + i * 320, 690, .8, .5, anims={"slide": [S(24, 1, .3 + i * .5), S(24, 1, .8 + i * .5), 0, 300], "fade": [S(24, 1, .3 + i * .5), S(24, 1, .6 + i * .5)]}),
                      L(ic, 480 + i * 320, 650, .8, .5, anims={"slide": [S(24, 1, .35 + i * .5), S(24, 1, .85 + i * .5), 0, 300], "fade": [S(24, 1, .35 + i * .5), S(24, 1, .65 + i * .5)]}),
                      T(lab, 480 + i * 320, 900, 30, IVORY, z=.8, font="inter", weight="SemiBold", anims={"fade": [S(24, 1, .6 + i * .5), S(24, 1, .9 + i * .5)]}))],
  "camera": [[0, 1010, 700, 1.5, 0], [S(24, 1), 960, 620, 1.05, 0]], "post": {"vignette": .55}, "why": "quem banca a operação: o dono da loja"},
 {"id": "30-vendas-lucro", "start": [25, 0], "trans": "cut", "bg": "#0B1120",
  "layers": [T("cobrados sobre as", 960, 300, 46, SLATE, font="inter", weight="SemiBold", anims={"fade": [.2, .6]}),
             T("VENDAS", 960, 450, 170, GOLD, anims={"pop": [.8, 1.3], "fade": [.8, 1.0]}),
             T("LUCRO", 960, 680, 130, "#5B6680", anims={"fade": [2.0, 2.4]}), L("strike", 960, 685, 1, .75, anims={"reveal": [2.8, 3.3, "right"]}),
             T("custo subiu? quem sente primeiro é o dono da loja", 960, 900, 40, IVORY, font="inter", weight="SemiBold", anims={"fade": [4.6, 5.1]})],
  "camera": [[0, 960, 540, 1.08, 0], [8, 960, 540, 1.0, 0]], "sfx_at": [["tick", 2.8]], "why": "tipografia: a regra que pesa no franqueado"},
 {"id": "31-arcos-dorados", "start": [26, 0], "trans": "zoomin", "bg": "#070B14",
  "layers": [L("latam_dots", 980, 560, 1, .75)] + lower("ARCOS DORADOS", "maior franqueada independente do McDonald's no mundo", 1.4, 940) +
            [L("panel", 1520, 330, 1e9, .42, anims={"fade": [S(26, 1), S(26, 1, .4)]}),
             C("lambda v: '{:,.0f}'.format(v).replace(',', '.') + ' lojas'", 2520, S(26, 1, .2), S(26, 1, 2), 1520, 300, 70, GOLD, z=1e9),
             T("21 países e territórios", 1520, 370, 32, IVORY, z=1e9, font="inter", weight="SemiBold", anims={"fade": [S(26, 1, .6), S(26, 1, 1)]}),
             L("panel", 1520, 560, 1e9, .42, anims={"fade": [S(26, 2), S(26, 2, .4)]}),
             C("lambda v: 'US$ ' + str(int(round(v))) + ' mi'", 273, S(26, 2, .2), S(26, 2, 2.2), 1520, 530, 70, GOLD, z=1e9),
             T("em royalties em 2025", 1520, 600, 32, IVORY, z=1e9, font="inter", weight="SemiBold", anims={"fade": [S(26, 2, .6), S(26, 2, 1)]})],
  "camera": [[0, 980, 560, 1.0, 0], [S(26, 1), 1150, 640, 1.25, 0], [S(27, 0), 1250, 720, 1.42, 0]], "why": "o mapa real da América Latina: a operação no Brasil"},
 {"id": "32-laboratorio", "start": [27, 0], "trans": "dissolve", "bg": "#0B1120",
  "layers": [L("glowdisc", 640, 560, 1.4, 1, blend="add", opacity=.7), L("flask", 640, 560, 1, .8)] +
            [L("bubble", 600 + (i % 3) * 40, 700, 1, .8, anims={"drift": [0, -90 - i * 8], "fade": [i * .6, i * .6 + .3], "show": [i * .6, 99]}) for i in range(6)] +
            [T("LOJAS PRÓPRIAS", 1300, 500, 80, IVORY, anims={"slide": [S(27, 1), S(27, 1, .5), 200, 0], "fade": [S(27, 1), S(27, 1, .4)]}),
             T("= LABORATÓRIO", 1300, 610, 80, GOLD, anims={"slide": [S(27, 1, .4), S(27, 1, .9), 200, 0], "fade": [S(27, 1, .4), S(27, 1, .8)]})],
  "camera": [[0, 760, 560, 1.2, 0], [S(28, 0), 960, 560, 1.0, 0]], "why": "teste antes da rede"},
 {"id": "33-entao", "start": [28, 0], "trans": "fadeblack", "bg": "#050913", "layers": NIGHT + [T("Então…", 960, 300, 90, IVORY, z=.7, anims={"fade": [.2, .6]})],
  "camera": [[0, 1010, 640, 1.18, 0], [5, 960, 600, 1.0, 0]], "post": {"vignette": .55}, "why": "volta à cena de abertura: a pergunta retorna"},
 {"id": "34-pilares", "start": [29, 0], "trans": "dissolve", "bg": "#0B1120",
  "layers": [L("glowdisc", 960, 540, 1.4, 1, blend="add", anims={"show": [0, S(29, 1)]}), L("burger", 960, 540, 1, 1.0, anims={"show": [0, S(29, 1)], "float": 6})] +
            [x for i, lab in enumerate(["O PONTO", "A MARCA", "A FATIA"]) for x in
             (L("card", 520 + i * 440, 560, 1, .8, anims={"show": [S(29, 1), 99], "pop": [S(29, 1, 1.2 + i * 1.4), S(29, 1, 1.7 + i * 1.4)], "fade": [S(29, 1, 1.2 + i * 1.4), S(29, 1, 1.4 + i * 1.4)]}),
              T(str(i + 1), 520 + i * 440, 470, 120, GOLD, anims={"show": [S(29, 1), 99], "fade": [S(29, 1, 1.4 + i * 1.4), S(29, 1, 1.8 + i * 1.4)]}),
              T(lab, 520 + i * 440, 640, 52, IVORY, anims={"show": [S(29, 1), 99], "fade": [S(29, 1, 1.5 + i * 1.4), S(29, 1, 1.9 + i * 1.4)]}))],
  "camera": [[0, 960, 540, 1.15, 0], [S(29, 1), 960, 560, 1.0, 0, "cut"], [S(30, 0), 960, 560, 1.06, 0]], "why": "a resposta em três pilares, no ritmo da fala"},
 {"id": "35-chave", "start": [30, 0], "trans": "fadewhite", "bg": "#0B1120",
  "layers": [L("glowdisc", 960, 540, 1.4, 1.1, blend="add"), L("burger", 960, 540, 1, 1.0, anims={"fadeout": [S(30, 1), S(30, 1, 1.2)]}),
             L("key", 960, 540, 1, 1.1, anims={"fade": [S(30, 1, .2), S(30, 1, 1.4)], "spin": 0}),
             T("…COMO ALUGUEL.", 960, 880, 90, GOLD, anims={"pop": [S(30, 2), S(30, 2, .45)], "fade": [S(30, 2), S(30, 2, .2)]})],
  "camera": [[0, 960, 540, 1.0, 0], [S(31, 0), 960, 560, 1.18, 0]], "sfx_at": [["hit", S(30, 2)]], "why": "o hambúrguer vira chave"},
 {"id": "36-fim", "start": [31, 0], "trans": "circleopen", "bg": "#070B14",
  "layers": [L("glowdisc", 960, 420, 1.4, 1, blend="add", opacity=.4), L("eye", 960, 400, 1, .8, anims={"fade": [0, .8]}), L("sweep", 300, 400, 1, 1, blend="add", anims={"drift": [500, 0]}),
             T("INSCREVA-SE", 960, 680, 90, IVORY, anims={"fade": [.6, 1.1], "slide": [.6, 1.2, 0, 30]}), T("@portrasdetudo", 960, 770, 44, GOLD, font="inter", weight="SemiBold", anims={"fade": [1, 1.4]}),
             T("Qual empresa a gente investiga no próximo vídeo?", 960, 845, 40, IVORY, font="inter", weight="SemiBold", anims={"fade": [S(31, 2), S(31, 2, .5)]})],
  "camera": [[0, 960, 520, 1.08, 0], [12, 960, 540, 1.0, 0]], "why": "encerramento com a marca e a pergunta para comentários"},
]

# texto nunca na faixa da legenda (y > 850): sobe 130 px
for _s in scenes:
    for _L in _s.get("layers", []):
        if ("text" in _L or "counter" in _L or _L.get("img", "").endswith(("lower_third.png", "panel.png"))) and _L["y"] > 850 and not (_L.get("text", "").startswith(("Aluguel", "Royalties"))):
            _L["y"] -= 130
