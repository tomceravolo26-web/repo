"""Montador do longo (16:9) e dos Shorts 2 a 7 (9:16). Cada plano é preso a uma frase da narração (planos.py).
Uso: python3 serie.py ID still saida.jpg [t...] | ID seg [blocos] | ID som | ID junta | ID lista"""
import sys, re, json, subprocess
ID = sys.argv[1] if len(sys.argv) > 1 else "longo"; HOR = ID == "longo"
import teste, filme as F, kit
from filme import *
from pecas import *
import pecas
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + "/../canal/branding")
from marca import jura
F.cab = pecas.cab; F.FUNDOS |= {museu}; _M = {}
VER = str(max(os.path.getmtime(HERE + "/" + f) for f in ("pecas.py", "arte.py", "elenco2.py", "cenarios.py", "teste.py")))


def L(fn, *a):
    """Peça renderizada, guardada em disco e lida por mmap: os 4 processos dividem a mesma memória."""
    k = (fn.__name__,) + a
    if k not in _M:
        import hashlib; sc = .5 if fn is raios else 1.25 if fn in F.FUNDOS else F.S; p = kit.CACHE + "/m_" + hashlib.md5(repr((k, sc, VER)).encode()).hexdigest() + ".npy"
        if not os.path.exists(p): tmp = f"{p}.{os.getpid()}.tmp.npy"; np.save(tmp, np.ascontiguousarray(fn(*a).render(sc), np.float32)); os.replace(tmp, p)
        _M[k] = (np.load(p, mmap_mode="r"), sc)
    return _M[k]


F.L = L
W, H = (1920, 1080) if HOR else (1080, 1920); F.W, F.H = W, H
OUT = HERE + "/filme/" + ID; OY_ = 780 if HOR else 700


def Cm(c, d=1.0):
    x, y = 540 + (c[0] - 540) * d, 960 + (c[1] - 960) * d; z = 1 + (c[2] - 1) * (.45 + .55 * d); return np.array([[z, 0, W / 2 - x * z], [0, z, H / 2 - y * z], [0, 0, 1.]])
teste.Cm = Cm


class Plano(F.Cena):
    def __init__(s, c, u, d): s.c, s.u, s.dur, s.t, s.i, s.hor, s.nome = c, u, d, u, 0, HOR, "CACARECO"; s.cv = np.zeros((H, W, 3), np.float32); s.bl = max(0, (c[2] - 1.2) * 9)
    def A(s, m, fn, *a, **k): math.hypot(m[0, 0], m[1, 0]) > .02 and F.Cena.A(s, m, fn, *((s.nome,) if fn is cedula else a), **k)
    def fundo(s, fn, *a, d=.8, dx=0, dy=0): s.A(M(OX + dx, OY + dy), fn, *a, d=d, blur=s.bl, border=HOR or fn in (ceu, muro, fachada, cabine, parede, tribunal, museu))
    def gente(s, y, k, passo=170, n=8, amp=24, boca="riso", inv=False, d=1.12, seed=0, x0=-200, v=5.2):
        if HOR and y > 1000: y -= 330
        if HOR: n += 4; x0 -= 2 * passo
        F.Cena.gente(s, y, k, passo, n, amp, boca, inv, d, seed, x0, v)
    def P(s, x, y, k, rot, fn, *a, d=1.0, alpha=1.0):  # objeto centrado
        im, sc = L(fn, *a); h, w = im.shape[0] / sc, im.shape[1] / sc; s.A(M(x - w / 2, y - h / 2, rot, k, None, w / 2, h / 2), fn, *a, d=d, alpha=alpha)
    def raio(s, c1="cob", c2="cobS", povo=True):
        s.A(M(540 - 1500, 800 - 1500, s.u * 7, 1, None, 1500, 1500), raios, c1, c2, d=.7, border=True)
        if povo and not HOR: s.gente(1400, 1.0, 200, 8, 26, d=1.1, seed=int(s.dur * 7) % 6)
    def papeis(s, n=10, v=.5, k=.4, y1=1500):
        for j in range(n): q = (s.u * v + j / n) % 1; s.A(M(-300 + (j * 397) % 1700 + 50 * math.sin(q * 8 + j), y1 * q - 60, 300 * q + j * 40, k, None, 100, 80), sheet_paper, d=1.08)


def ap(u, t0=0, f=2.1, d=8): return spring(u - t0, f, d)


# ---------- PLANOS ----------
def velho(s, fn, t0, i=0, r=1.0, u=None): s.t = t0 + s.u * r; s.i = i; s.u = (s.u % 2.45 if fn is F.c10 else s.u) if u is None else u + s.u; fn(s)


def pes(s, x, y, k, who, seq, roupa, cor, w=1.0, pose="mesa", obj=None, ent=0, mesa=True):
    y += 900 * (1 - ap(s.u, ent, 1.9, 8)) if ent is not None else 0; X = ciclo(s.u + x * .001, seq, .45); fr = [arm_(B_mesa(cor, -1), 2 * math.sin(s.u * 4 + x))]; alto = pose in ("alto", "acena")
    an = (10 * math.sin(s.u * 10) if pose == "acena" else 3 * math.sin(s.u * 7))
    if who == "anacleto":
        cor = "cream"; b0 = M(x, y) @ np.diag([k, k, 1.]); bm = b0 @ M(-650, -190); s.A(bm, body); s.A(bm, arm, -1, "mesa"); hm = b0 @ M(-500, -870, 2.5 * math.sin(s.u * 5), 1, None, *HP); s.A(hm, head, dict(pisca="piscando").get(X, X)); s.A(hm @ M(0, -30, -4, px=500, py=400), visor)
        if not alto: s.A(bm, arm, 1, "mesa")
    else: bm = s.pessoa(x, y, k, who, X, roupa, cor, w, 3 * math.sin(s.u * 5.5 + x), 0, frente=fr if alto else fr + [arm_(B_mesa(cor, 1), 2 * math.sin(s.u * 3.6))])
    if alto:
        b = B_ergue(cor, 1, "grip" if pose == "alto" else "rest"); m = bm @ M(0, 0, an, px=940, py=330)
        if obj: im, sc = L(*obj); ww = im.shape[1] / sc; q = 470 / ww; s.A(m @ M(915, -190 - (0 if ww > 600 else 0), 5, q), *obj)
        s.A(m, bra, *b[0])


CAST = dict(dona=("avental", "cobL", 1.1), velha=("camisa", "cobL", .72), jovem=("camisa", "gold", .82), candidato=("terno", "cob", .86), juiz=("toga", "hair", 1.12), jornalista=("suspensorio", "cream", .92), medico=("camisa", "cream", 1.0), anacleto=("camisa", "red", 1))


def turma(s, bg, nomes, seq, pose="mesa", obj=None, papel=0, mesa="goldS"):
    obj = obj and (globals()[obj[0]], *obj[1:])
    if bg == "neve": s.fundo(ceu, d=.4); s.nuvens(); s.fundo(neve, d=.7)
    elif bg == "rua": s.fundo(ceu, d=.4); s.nuvens(); s.fundo(predios, d=.7)
    elif bg == "tribunal": s.fundo(tribunal, d=.8)
    elif bg == "fachada": s.fundo(fachada, d=.8)
    else: s.fundo(parede, bg, d=.8)
    N = nomes.split(); N = N if HOR else N[:2]
    xs = {1: [(500, 900, .8)], 2: [(130, 900, .74), (900, 910, .74)] if HOR else [(210, 830, .62), (820, 900, .68)], 3: [(-80, 900, .68), (540, 910, .74), (1130, 900, .68)]}[len(N)]
    for j, (q, (x, y, k)) in enumerate(zip(N, xs)): r, c, w = CAST[q]; pes(s, x, y, k, q, seq, r, c, w, pose if j == len(N) - 1 else "mesa", obj, .02 + j * .09)
    if papel: s.papeis(papel)
    s.A(M(OX, 1330), mesa2, mesa)
    if not HOR: s.A(M(-440, 1520), heap, d=1.15, blur=1)


def objeto(s, fundo_, k, peca, papel=0, giro=False, treme=0):
    fn, *a = peca; fn = globals()[fn]
    s.raio(*fundo_.split("/")); e = ap(s.u, .02); R = (1 - ease(s.u / .5)) * -540 if giro else 6 * (1 - e)
    s.P(540, OY_ + 14 * math.sin(s.u * 2.4), k * max(.05, ease(s.u / .45) if giro else e) * (.9 if HOR else 1), R + 1.8 * math.sin(s.u * 2.1) + treme * math.sin(s.u * 40), fn, *a)
    if papel: s.papeis(papel)


def cal(s, topo, *nums): i = min(int(s.u / .16), len(nums) - 1); objeto(s, "red/redS" if len(nums) > 1 else "cob/cobS", 1.05, ("calendario", topo, str(nums[i]))) if i == 0 or len(nums) == 1 else (s.raio("red", "redS"), s.P(540, OY_ - 16 * math.exp(-9 * (s.u - i * .16)), 1.05 * (.9 if HOR else 1), 2 * math.sin(s.u * 2.1), calendario, topo, str(nums[i])))


def ced(s, tx, t0=.25, cor="cobS"):
    s.fundo(cabine, d=.7); n = int(np.clip((s.u - t0) / max(.05, min(.11, (s.dur - t0 - .5) / max(len(tx), 1))), 0, len(tx))); y = OY_ + 60 + 900 * (1 - ap(s.u)); k = .98; sz = 150 if len(tx) < 10 else 84
    s.P(540, y, k, 1.2 * math.sin(s.u * 2), cedula2, tx, n, cor, "PARA PREFEITO" if s.nome == "TIÃO" else "PARA VEREADOR"); x = 540 + k * (-len(tx) * sz * .33 + n * sz * .66); wr = n < len(tx)
    s.A(M(x - 14 + 4 * math.sin(s.u * 30) * wr, y + (60 if wr else 130) - 130 + 14 * abs(math.sin(s.u * 27)) * wr + 6 * math.sin(s.u * 3), -52, .9, None, 20, 130), lapis)
    if not HOR: s.gente(1420, 1.0, 200, 8, 8, "fechada", d=1.1, seed=3, v=2.4)


def cidade(s, topo=None, num=None, tema="dia"):
    s.fundo(ceu, tema, d=.4); s.nuvens(); s.passaros(); s.fundo(predios, d=.7); s.A(M(OX, 1240), trilho); x = 1500 - s.u * 330; m = M(x, 640 + 5 * math.sin(s.t * 13)) @ np.diag([.68, .68, 1.])
    if topo is None:
        s.A(m, bonde, "tras"); [s.A(m @ M(110 + k * 250, 130 - 20 * abs(math.sin(s.t * 5 + k)), 0, .8, None, 210, 640), tipo, k, "fechada") for k in range(0)]; s.A(m, bonde, "frente"); [s.A(M(x + wx * .68 - 130, 640 + 470, -s.t * 300, .62, None, 130, 130), roda) for wx in (300, 1330)]
    else: s.P(540, OY_ + (30 if HOR else -20) - 900 * (1 - ap(s.u, .25)), .68 if HOR else .82, 3 * math.sin(s.u * 3), calendario, topo, num)
    s.gente(1370, .95, 200, 8, 9, "fechada", d=1.2, seed=1, v=3)


def bebe(s):
    s.fundo(ceu, d=.4); s.nuvens(); s.passaros(); s.fundo(morros, d=.55); s.A(M(-160, 430, 2 * math.sin(s.t), .9, None, 350, 980), palmeira, d=.75); s.fundo(recinto); j = -46 * abs(math.sin(s.u * 5.2)); b = M(330, 1010 + j) @ np.diag([.36, .36, 1.])
    s.A(b, rcorpo); s.A(M(330 + .36 * 1080 - 262, 1010 + j + .36 * 430 - 490, 5 * math.sin(s.u * 5.2), .62, None, 250, 480), rcabeca, "pisca" if 1.2 < s.u < 1.45 or 3 < s.u < 3.2 else "normal")
    s.P(180 if HOR else 300, 730 if HOR else 480, .5, 3 * math.sin(s.u * 2.3), calendario, "ANO", "1954"); s.A(M(OX, 1430), grade, d=1.2, blur=1)


def visita(s, vazio=False, tema="dia", placa_=None):
    s.fundo(ceu, tema, d=.4); s.nuvens() if tema == "dia" else None; s.fundo(morros, tema, d=.55); s.A(M(700, 400, 2 * math.sin(s.t), .95, None, 350, 980), palmeira, d=.75); s.fundo(recinto, tema)
    if not vazio: s.rino(-10, 590, .72, ciclo(s.u, ["normal", "normal", "pisca", "normal"], .6), 3 * math.sin(s.u * 3))
    else: s.papeis(5, .35, .4, 1500); s.P(560, 900, .5 + .03 * math.sin(s.u * 3), 6 * math.sin(s.u * 2), interroga) if vazio == 2 else None; x = 1300 - s.u * 420; s.A(M(x, 1230 - 60 * abs(math.sin(s.u * 4)), -s.u * 260, .9, None, 130, 90), chapeu)
    s.A(M(OX, 1330 if vazio else 1370), grade, d=1.1)
    if not vazio: s.gente(1400, .95, 200, 8, 26, d=1.25, seed=2)
    if placa_: s.P(540, OY_ - 330, .62 * ap(s.u, .1), 2 * math.sin(s.u * 2.4), cartaz, "red", "ZOOLÓGICO|150|cream", placa_ + "|190|gold")


def portaovazio(s):
    s.fundo(ceu, d=.4); s.nuvens(); s.fundo(portao, d=.85); s.A(M(OX, 420 + 8 * math.sin(s.t * 2)), bandeirinhas, d=.9); s.A(M(135, 1060, 0, .62), pedestal); s.P(540, 860 + 12 * math.sin(s.u * 3), .55 * ap(s.u, .1), 7 * math.sin(s.u * 2.4), interroga); s.gente(1150, .74, 165, 9, 6, "fechada", d=1.05, seed=2, v=2); s.gente(1350, 1.0, 200, 8, 8, "fechada", d=1.2, seed=1, v=2.4)


def pedido(s): s.raio("gold", "goldS"); e = ap(s.u); s.P(540, OY_, .86 * e, 2 * math.sin(s.u * 2), oficio); q = s.u - s.dur * .55; q > 0 and s.P(560, OY_ + 150, .72 * (1 + 1.6 * math.exp(-22 * q)), -12, carimbo2, "APROVADO", "cob", alpha=min(1, q * 14))


def festa(s):
    s.fundo(ceu, d=.4); s.fundo(predios, d=.7); s.A(M(OX, 330 + 14 * math.sin(s.t * 6)), bandeirinhas, 3, d=.85); s.A(M(135, 1080, 0, .62), pedestal); s.rino(165, 588 - 30 * abs(math.sin(s.u * 6.3)), .5, ciclo(s.u, ["normal", "pisca"], .5), 7 * math.sin(s.u * 6.3))
    for k in range(9): q = (s.u * .5 + k / 9) % 1; s.A(M(-240 + k * 190 + 40 * math.sin(q * 9 + k), 1150 - 900 * q, 18 * math.sin(s.u * 5 + k), .55), nota, k % 3, d=1.05, alpha=min(1, 4 * (1 - q)))
    s.gente(1150, .74, 165, 9, 40, d=1.05, seed=2, v=6.3); s.gente(1350, 1.0, 200, 8, 50, d=1.2, seed=1, v=6.3)


def grafica(s):
    s.fundo(parede, "gold", d=.8); y = 380; tr = 4 * math.sin(s.u * 40); s.A(M(-110, y + tr), prensa)
    for k in range(3): s.A(M(160, y + 150 + k * 80 + tr, 0, 1, .62 + .16 * abs(math.sin(s.u * 14 + k)), 380, 130), rolo)
    for k in range(9): q = (s.u * 1.5 + k / 9) % 1; s.A(M(300 + (k % 3 - 1) * 130 * q, y + 560 + 560 * q ** 1.5, (k % 3 - 1) * 40 * q, .34 + .34 * q), cedula, d=1 + .1 * q)
    s.A(M(-440, 1360), heap, d=1.15); 
    if HOR: [s.A(M(x, 760, 0, .8, None, 170, 676), pile, 880 + q, 15) for q, x in ((0, -330), (1, 1070))]


def telefone(s):
    s.raio("skin", "skinS"); s.P(540, OY_, .84 * ap(s.u), 3 * math.sin(s.u * 2.2), celular)
    for k in range(12): q = (s.u * .7 + k / 12) % 1; s.P(150 + (k * 263) % 800, 1200 - 1000 * q, .34, 20 * math.sin(s.u * 4 + k), carimbo2 if k % 4 == 9 else medalha, d=1.1, alpha=.0) if 0 else s.A(M(60 + (k * 263) % 960, 1250 - 1100 * q, 16 * math.sin(s.u * 4 + k), .8), coracao, d=1.1, alpha=min(1, 4 * (1 - q)))


def coracao(): a = Art(160, 150, 1770); a.shape([(80, 130), (20, 70), (24, 26), (56, 18), (80, 44), (104, 18), (138, 26), (142, 70)], C["red"], 6); return a


def eletronica(s, tela="VEREADOR"):
    s.fundo(parede, "cobL", d=.8); s.P(540, OY_ + 60 + 900 * (1 - ap(s.u)), .82, 0, urna_e, tela); q = s.u - .35; k = int(max(q, 0) / .5) % 9
    if q > 0: X = 540 + (796 + (k % 3) * 104 - 600) * .82; Y = OY_ + 60 + (252 + (k // 3) * 92 - 430) * .82; s.A(M(X - 650, Y - 270 + 26 * abs(math.sin(q * 6.3)), 0, 1, None, 650, 300), bra, "red", ((980, 1300), (860, 900), (700, 480)), 680, 400, -math.pi / 2 - .3, "rest", 1, False)
    s.A(M(OX, 1240), mesa2); (not HOR) and s.A(M(-440, 1500), heap, d=1.15)


def barras(s, fase=0):
    s.raio("cobL", "cob", False); base = 1230; u = s.u + fase * 9; h1 = (560 if HOR else 780) * ease((u - .25) / 1.0); h2 = (470 if HOR else 660) * ease((u - .1) / .8)
    for x, h, c, t in ((330 if not HOR else 260, h2, "red", "PARTIDO MAIS VOTADO"), (760 if not HOR else 830, h1, "gold", "CACARECO")): s.A(M(x - 150, base - max(h, 4), 0, 1, max(h, 4) / 800), barra, c)
    s.A(M((760 if not HOR else 830) - 370, base - h1 - 470, 3 * math.sin(s.u * 4), .72, None, 250, 480), rcabeca, ciclo(s.u, ["normal", "normal", "pisca"], .6)); s.A(M((330 if not HOR else 260) - 210, base - h2 - 640 + 60, 3 * math.sin(s.u * 5), 1.0, None, 210, 640), tipo, 1, "fechada") if 0 else None
    s.P(330 if not HOR else 260, base - h2 - 110, .5, 2 * math.sin(s.u * 3), cartaz, "red", "PARTIDO|150|cream", "MENOS DE|100|gold", "95 MIL|190|cream"); s.P(760 if not HOR else 830, base - h1 * .45, .42, 0, cartaz, "cream", "~100|250|red", "MIL|220|cobS", alpha=ease((u - 1) * 3)); s.A(M(OX, base - 10), trilho); (not HOR) and s.gente(1420, 1.0, 200, 8, 16, d=1.1, seed=2)


def nulos(s):
    s.fundo(tribunal, d=.8); s.A(M(OX, 1100), mesa2); n = int(s.u / .42); q = s.u % .42
    for k in range(min(n + 1, 9)):
        r = np.random.default_rng(k + 40); x, y = 540 + (-230, 210, -60, 260, -270, 40, -180, 190, 0)[k], OY_ + (-150, -40, 110, 210, 60, -170, 230, -190, 20)[k]; an = r.uniform(-22, 22); s.P(x, y, .9, an, cedula)
        if k < n or q > .16: g = 9 if k < n else q - .16; s.P(x, y, .5 * (1 + 1.4 * math.exp(-24 * g)), an - 10, carimbo2, "NULO")
    s.papeis(5, .5); (not HOR) and s.A(M(-440, 1420), heap, d=1.15)


def burros(s, so=False):
    if so: s.raio("red", "redS"); s.P(540, OY_ + (60 if HOR else 120) + 1000 * (1 - ap(s.u)), .8 if HOR else .98, 3 * math.sin(s.u * 6), burro); return
    s.raio("red", "redS"); s.A(M(-200 if HOR else -110, OY_ - 330, 3 * math.sin(s.u * 4), .95 if HOR else .78, None, 250, 480), rcabeca, ciclo(s.u, ["normal", "pisca"], .7)); s.P(970 if HOR else 830, OY_ + 90, .8 if HOR else .62, -3 * math.sin(s.u * 4), burro)


def programa_(s, n): s.raio("cob", "cobS"); s.P(540, OY_ + 8 * math.sin(s.u * 2), (.8 if HOR else .92) * ap(s.u) if n == 1 else (.8 if HOR else .92), 1.5 * math.sin(s.u * 2), programa, n); s.papeis(6, .4)


def gravidade(s):
    s.fundo(ceu, d=.4); s.nuvens(); s.fundo(neve, d=.7); u = s.u; f = 420 * ease(u / 2.4); s.rino(120, 850 - f + 16 * math.sin(u * 2), .5, ciclo(u, ["normal", "pisca"], .6), -14 * ease(u / 1.5)); 
    for k in range(12): x = -330 + k * 160; y = 1180 - (200 + 90 * (k % 4)) * u * .9; s.A(M(x, y, u * 60 * (1 if k % 2 else -1), .8), [chapeu, sheet_paper, chapeu][k % 3])
    for k in range(9 if HOR else 6): s.A(M(-420 + k * 215, (920 if HOR else 1100) - 170 * ease(u / 2) - 50 * (k % 3) + 18 * math.sin(u * 2 + k), 16 * math.sin(u * 1.4 + k), .62, None, 210, 600), voador, k % 6, d=1.1)


def mapa_(s, volta=False):
    s.raio("cobL", "sky", False); k = .68 if HOR else .82; e = ap(s.u); X, Y = 540, OY_ + (-30 if HOR else -20); s.P(X, Y, k * e, 0, mapa); q = ease((s.u - .5) / max(.8, s.dur - 1.2)); q = 1 - q if volta else q; A_, B_ = (850, 1130), (640, 380)
    pt = lambda t: ((A_[0] + (B_[0] - A_[0]) * t + 260 * math.sin(math.pi * t) - 650) * k + X, (A_[1] + (B_[1] - A_[1]) * t - 750) * k + Y)
    for j in range(15): t = j / 14; (t <= q) and s.P(*pt(t), .42, 0, ponto)
    x, y = pt(q); s.A(M(x - 330, y - 490 - 10 * abs(math.sin(s.u * 9)), 4 * math.sin(s.u * 9), .42, None, 250, 480), rcabeca, "normal"); (not HOR) and s.gente(1420, 1.0, 200, 8, 16, d=1.1, seed=2)


def macaco(s, *seq):
    s.fundo(ceu, d=.4); s.nuvens(); s.passaros(); s.fundo(morros, d=.55); s.A(M(-240, 380, 2 * math.sin(s.t), .95, None, 350, 980), palmeira, d=.75); s.A(M(820, 400, 2 * math.cos(s.t), .9, None, 350, 980), palmeira, d=.75); s.fundo(recinto)
    y = (370 if HOR else 330) + 1000 * (1 - ap(s.u)) - 20 * abs(math.sin(s.u * 5)); s.A(M(90, y, 4 * math.sin(s.u * 3.4), .9, None, 500, 1100), tiao, ciclo(s.u, seq, .5)); s.A(M(OX, 1340 if HOR else 1230), grade2, d=1.1); s.gente(1400 if HOR else 1500, .95, 200, 8, 28, d=1.25, seed=4)


def grade2():
    a = Art(W0, 900, 1780)
    for x in range(10, W0, 150): a.shape([(x, 40), (x + 17, 6), (x + 34, 40), (x + 34, 900), (x, 900)], C["goldS"], 5, sp=False, shades=[([(x, 0), (x + 12, 0), (x + 12, 900), (x, 900)], "#6b3626")])
    for y in (150, 420): a.shape(R4(-20, y, W0 + 20, y + 40), C["gold"], 5, sp=False)
    a.shape([(690, 180), (1110, 174), (1114, 390), (686, 396)], C["cream"], 6, sp=False, shades=[([(670, 160), (800, 160), (770, 400), (670, 400)], C["creamS"])]); txt(a, "TIÃO", 900, 330, 130, C["red"]); return a


def podium(s):
    s.raio("cob", "cobS", False); y = 760; k = .82; X = 540 - 750 * k
    for px, py, w, q in ((300, 300, "candidato", .1), (750, 160, "jovem", .3)): r, c, l = CAST[w]; s.pessoa(X + px * k, y + py * k - 140 + 700 * (1 - ap(s.u, q)), .46, w, ciclo(s.u + q, ["convencido", "raiva"], .7), r, c, l, 3 * math.sin(s.u * 4 + q))
    s.A(M(X, y) @ np.diag([k, k, 1.]), podio); s.A(M(X + 1200 * k - 500, y + 400 * k - 1160 + 800 * (1 - ap(s.u, .55)) - 18 * abs(math.sin(s.u * 6)), 4 * math.sin(s.u * 5), .44, None, 500, 1150), tiao, ciclo(s.u, ["riso", "grito"], .5))
    s.papeis(8); s.A(M(OX, 1360), trilho); (not HOR) and s.gente(1420, 1.0, 200, 8, 30, d=1.1, seed=2)


def museu_(s):
    s.fundo(museu, d=.8); y = 660 if HOR else 720; k = .72; s.A(M(-70, y) @ np.diag([k, k, 1.]), esqueleto); s.A(M(OX, 1430 if not HOR else 1330), cordao, d=1.1); s.gente(1420, .95, 200, 8, 8, "fechada", d=1.25, seed=3, v=2.4)


def duvida(s): s.raio("red", "redS"); s.A(M(-190 if HOR else 20, OY_ - 260, 4 * math.sin(s.u * 3), .9 if HOR else .8, None, 250, 480), rcabeca, ciclo(s.u, ["normal", "pisca", "normal"], .55)); s.P(930 if HOR else 800, OY_ - (0 if HOR else 170), (1.1 if HOR else .85) * ap(s.u, .15), 9 * math.sin(s.u * 3), interroga)


def mao(s): s.raio("cob", "cobS"); s.A(M(140, (OY_ - 420) + 1100 * (1 - ap(s.u, 0, 1.8, 7)), 5 * math.sin(s.u * 5), 1.0 if HOR else 1.12, None, 400, 850), jura)


def nulos_nao(s): s.raio("red", "redS"); q = s.u - .1; s.P(540, OY_, 1.0 * (1 + 1.5 * math.exp(-20 * max(q, 0))), -8 + 1.5 * math.sin(s.u * 30) * math.exp(-4 * s.u), carimbo2, "NÃO!", alpha=min(1, max(q, 0) * 14))


def chuva(s):
    s.raio("gold", "goldS", False)
    for k in range(9): q = (s.u * .75 + k / 9) % 1; s.A(M(-420 + (k * 431) % 1500, -420 + 1900 * q, 26 * math.sin(q * 7 + k), .5 + .1 * (k % 3)), cedula, d=1 + .05 * (k % 3))
    for q, x in enumerate((-330, 200, 760)): s.A(M(x, 700 if HOR else 1010, 0, .9 if HOR else .75, None, 170, 676), pile, 890 + q, 11)


def festa_tiao(s): macaco(s, "grito", "riso", "grito"); [s.A(M(-240 + k * 190 + 40 * math.sin(k + s.u * 4), 1150 - 900 * ((s.u * .5 + k / 9) % 1), 18 * math.sin(s.u * 5 + k), .55), nota, k % 3, d=1.05) for k in range(9)]


def portaovazio2(s): s.fundo(ceu, d=.4); s.nuvens(); s.fundo(predios, d=.6); s.A(M(540 - 750 * .74, 640, 0, .74), palco, "CÂMARA", "MUNICIPAL"); s.A(M(440, 900, 0, .8), palanque); s.papeis(5, .4); s.gente(1140, .74, 165, 9, 6, "fechada", d=1.05, seed=2, v=2); s.gente(1340, 1.0, 205, 8, 8, "fechada", d=1.2, seed=5, v=2.4)


def dicionario2():
    a = Art(1200, 860, 1800); a.shape([(40, 40), (1160, 30), (1170, 820), (30, 830)], C["cream"], 7, sp=False, shades=[(R4(0, 0, 240, 860), C["creamS"])]); txt(a, "REGISTRO", 600, 190, 130, C["red"]); a.ink([(200, 236), (600, 230), (1000, 236)], 7); txt(a, "1º RINOCERONTE", 600, 380, 116, C["cobS"], 0, 0); txt(a, "NASCIDO EM CATIVEIRO", 600, 490, 84, INK, 0, 0); txt(a, "NA AMÉRICA DO SUL", 600, 590, 84, INK, 0, 0); a.ink([(700, 740), (760, 680), (790, 750), (850, 690), (890, 740), (1000, 700)], 9, C["cobS"]); return a


def caixote(): 
    a = Art(1200, 760, 1810); a.shape(R4(40, 60, 1160, 720), C["gold"], 8, sp=False, shades=[(R4(40, 60, 380, 720), C["goldS"])])
    for y in (225, 390, 555): a.ink([(44, y), (600, y + 4), (1156, y)], 6)
    for x in (40, 1090): a.shape(R4(x, 40, x + 70, 740), C["goldS"], 7, sp=False)
    a.shape(R4(240, 84, 960, 404), C["cream"], 6, sp=False); txt(a, "FRÁGIL", 600, 226, 130, C["red"]); txt(a, "RIO → SÃO PAULO", 600, 340, 78, C["cobS"], 0, 0); return a


def caixa(s):
    s.fundo(ceu, "tarde", d=.4); s.fundo(morros, "tarde", d=.55, dx=-(s.u * 40) + 40); s.fundo(estrada, "tarde", d=.9); [s.A(M((k * 560 - s.u * 420) % 2240 - 760, 420, 0, .85), palmeira, d=.85) for k in range(4)]
    j = 7 * abs(math.sin(s.u * 13)); s.P(540, 1010 - j, .84, .8 * math.sin(s.u * 9), caixote); [s.A(M(x - 130, 1200, s.u * 420, .85, None, 130, 130), roda) for x in (200, 880)]


# câmera base: (vertical), (horizontal)
B = dict(aberto=((540, 1000, .88), (540, 940, 1.1)), rosto=((770, 820, 1.36), (640, 830, 1.42)), carga=((540, 1000, .86), (540, 940, 1.12)), cargap=((580, 800, 1.36), (580, 820, 1.4)), cargav=((640, 800, 1.36), (560, 820, 1.4)), zoo=((540, 1040, .86), (540, 930, 1.1)), pess=((540, 950, .98), (540, 790, 1.12)), pessp=((540, 880, 1.24), (540, 740, 1.4)), cart=((540, 900, 1.0), (540, 800, 1.1)),
         maq=((540, 1000, 1.0), (540, 1010, 1.1)), bond=((540, 1000, .86), (540, 930, 1.1)), urna=((540, 960, .98), (540, 850, 1.1)), dact=((540, 1000, 1.0), (540, 1150, 1.1)), bebe=((640, 1000, 1.34), (650, 1000, 1.5)), pilha=((540, 1000, .88), (540, 720, 1.12)), placa=((540, 1500, 1.35), (540, 1490, 1.4)), palco=((540, 1000, .86), (540, 870, 1.1)), palcop=((540, 860, 1.24), (540, 720, 1.4)), fim=((500, 1000, .86), (560, 960, 1.1)), fimp=((760, 830, 1.36), (690, 850, 1.42)), mus=((520, 1060, .86), (540, 1020, 1.1)))


def timing():
    T = json.load(open(OUT + "/audio/timing.json"))["sentences"]; txt_, tm = "", []
    for q in T:
        s_ = q["text"] + " "; n = len(s_)
        for j in range(n): tm.append(q["start"] + (q["end"] - q["start"]) * min(j / max(n - 2, 1), 1))
        txt_ += s_
    return T, txt_.lower(), tm


import planos
T_, TXT, TM = timing(); DUR = T_[-1]["end"] + 1.0
def monta():
    out, p = [], 0
    for q in planos.V[ID]:
        a = TXT.find(q[0].lower(), p); assert a >= 0, ("frase não achada", q[0]); p = a + 1; out.append((max(0, TM[a] - .06) if out else 0., q[1], q[2], q[2:]))
    return out
SH = monta(); TS = [q[0] for q in SH]; assert all(b - a > .55 for a, b in zip(TS, TS[1:])), [(round(a, 2), round(b - a, 2), SH[i + 1][2]) for i, (a, b) in enumerate(zip(TS, TS[1:])) if b - a <= .55]
def fim(k): return TS[k + 1] if k + 1 < len(TS) else DUR


def nome(t):
    """Nome escrito nas cédulas: muda quando a história é de outro bicho."""
    q = lambda f: TM[TXT.find(f)] - .1
    if ID == "short05": return "TIÃO" if t < q("quase trinta") else "CACARECO"
    if ID == "short04": return "CORNÉLIO" if t > q("e o programa") else "CACARECO"
    return "TIÃO" if ID == "longo" and q("em 1988") < t < q("e cacareco?") else "CACARECO"


def camera(k, u):
    b = B[SH[k][1]][int(HOR)]; d = fim(k) - TS[k]; q = u / d; mv = "in out e in d out c".split()[k % 7]; dx = 22 if HOR else 46; amp = .055 + .012 * min(d, 5)
    x, y, z = b; z0 = {"in": 1 + amp * q, "out": 1 + amp * (1 - q)}.get(mv, 1.03 + .03 * q); x += {"e": dx * (1 - 2 * q), "d": -dx * (1 - 2 * q)}.get(mv, 0); y += {"c": 40 * (1 - 2 * q)}.get(mv, 0)
    z *= z0 * (1 - (.02 if HOR else .045) * (1 - spring(u, 2.0, 9))); return x, y + 3 * math.sin(u * 1.9), max(z, 1.075) if HOR else z


def legendas():
    lim = 19 if HOR else 13; out = []; fraca = set("a o e é de da do das dos no na nos nas um uma que com em por para se mais ao à os as não nem foi".split())
    for q in T_:
        w = q["text"].rstrip(",").replace("São Paulo", "São\u00a0Paulo").split(" "); P_ = [[]]
        for x in w:
            if P_[-1] and (len(" ".join(P_[-1] + [x])) > lim or P_[-1][-1][-1] in ",:." and len(" ".join(P_[-1])) > 6):
                nova = [x]
                while len(P_[-1]) > 1 and P_[-1][-1].lower() in fraca: nova.insert(0, P_[-1].pop())
                P_.append(nova)
            else: P_[-1].append(x)
        L_ = [" ".join(z) for z in P_ if z]; g = [len(z) + (3 if z[-1] in ",:." else 0) for z in L_]; a, b, ac = q["start"], q["end"], 0
        for z, n in zip(L_, g): out.append((z.upper(), a + (b - a) * ac / sum(g), a + (b - a) * (ac + n) / sum(g) + (.1 if ac + n == sum(g) else 0))); ac += n
    return out
CAPS = legendas()


def legenda(g, x, on):
    size = 78 if HOR else (104 if len(x) < 14 else 88 if len(x) < 17 else 74); ft = ImageFont.truetype(HERE + "/../fonts/Fredoka.ttf", size); ft.set_variation_by_axes([700, 100]); y = 1010 if HOR else 1232; h = size + 40; im = Image.fromarray(g[y - size - 10:y - size - 10 + h + 20]).convert("RGBA"); lay = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(lay).text((W / 2, size + 10), x, font=ft, anchor="ms", fill="#ffe21a" if on else "#a08d2a", stroke_width=9 if HOR else 11, stroke_fill="#170b08")
    if not on: lay.putalpha(lay.getchannel("A").point(lambda v: int(v * .72)))
    g = g.copy(); g[y - size - 10:y - size - 10 + h + 20] = np.asarray(Image.alpha_composite(im, lay).convert("RGB")); return g


def out(i):
    t = i / FPS; k = max(j for j, a in enumerate(TS) if t >= a - 1e-6); u = t - TS[k]; s = Plano(camera(k, u), u, fim(k) - TS[k]); s.nome = nome(t); fn, *a = SH[k][3]; kw = a.pop() if a and isinstance(a[-1], dict) else {}
    (velho(s, getattr(F, fn), *a, **kw) if fn in F.__dict__ and re.fullmatch(r"c\d+", fn) else globals()[fn](s, *a, **kw)); f = np.clip(s.cv, 0, 1); g_ = .55 if HOR else 1
    for c in TS[1:]:
        d = i - math.ceil(c * FPS - 1e-6)
        if -2 <= d <= 2: f = zoom_blur(f, g_ * {-2: .16, -1: .42, 0: .46, 1: .22, 2: .08}[d])
    g = (finish(f, i) * 255 + .5).astype(np.uint8)
    for x, a, b in CAPS:
        if a <= t < b: g = legenda(g, x, (t - a) * FPS >= min(3, (b - a) * FPS * .3)); break
    return g


NF = int(DUR * FPS); NB = max(4, round(NF / 85)); BL = [int(x) for x in np.linspace(0, NF, NB + 1)]


def seg(k):
    f = f"{OUT}/p{k:03d}.mp4"; p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-threads", "1", "-f", "mp4", f + ".tmp"], stdin=subprocess.PIPE)
    for i in range(BL[k], BL[k + 1]): p.stdin.write(out(i).tobytes())
    p.stdin.close(); assert p.wait() == 0; os.replace(f + ".tmp", f); print(ID, "bloco", k, "de", NB, flush=True)


def miudo(i): f = out(i); return cv2.resize(f, (480, 270) if HOR else (270, 480), interpolation=cv2.INTER_AREA)


def som():
    import soundfile as sf; from scipy.signal import resample_poly; sys.path.insert(0, HERE + "/../../scripts"); import music; from sons import whoosh, thud, paper, bell, sting, boing, tecla, buzina, motor, povo, bumbo, tamborim, vento, lp, sr
    n = int(DUR * sr); x = np.zeros(n)
    def put(z, t, g): i = int(t * sr); z = z[max(0, -i):]; i = max(i, 0); z = z[:max(0, n - i)]; x[i:i + len(z)] += g * z
    for k, (t, b, _, (fn, *a)) in enumerate([(q[0], q[1], q[2], q[3]) for q in SH]):
        d = fim(k) - t; k and put(whoosh(), t - .17, .13); E = []
        if fn in ("c3", "c9"): E = [(0, motor(d), .06), (.7, buzina(), .045 if fn == "c3" else .025)]
        elif fn in ("c4", "visita", "macaco") and not (fn == "visita" and a and a[0]): E = [(0, povo(d), .08), (.3, bell(1760), .05)]
        elif fn in ("festa", "c8"): E = [(0, povo(d), .08)] + [(j * .5, bumbo(), .18) for j in range(int(d / .5))] + [(j * .125, tamborim(), .06) for j in range(int(d / .125)) if j % 8 not in (1, 4)]
        elif fn == "c5": E = [(max(.1, 20.75 - a[0]), boing(200), .10)]
        elif fn == "c6": E = [(24.45 - a[0], paper(), .34), (24.45 - a[0], thud(120), .1)]
        elif fn == "c7": E = [(j * .112, tecla(), .11) for j in range(int(min(d, 3) / .112))] if a[0] < 27.4 else [(max(.1, 28.7 - a[0]), paper(), .14)]
        elif fn == "c10": E = [(j * .82 + q, z, g) for j in range(int(d / .82) + 1) for q, z, g in ((.3, paper(), .14), (.52, thud(130), .18)) if j * .82 + q < d]
        elif fn == "c11": E = [(.08 + j * .28, thud(100 + 20 * j), .18) for j in range(3)] if a[1] == 17 else [(0, paper(), .16), (0, bell(1318 * 1.122 ** (2 * (a[1] - 18))), .08)]
        elif fn == "c12": E = [(.1 + j * .1, paper(), .07) for j in range(int(min(d, 1.6) / .1))]
        elif fn == "c13": E = [(F.GOLPE - a[0], thud(75), .4), (F.SELO - a[0], thud(60), .32)]
        elif fn in ("c14", "gravidade"): E = [(0, vento(d), .05), (0, povo(d), .05)] + ([(.2, boing(180), .1)] if fn == "gravidade" else [])
        elif fn == "c15": E = [(.4 + j * .6, tecla(), .08) for j in range(int(d / .6))]
        elif fn == "ced": E = [(.25 + j * .11, tecla(), .06) for j in range(len(a[0]))] + [(0, paper(), .1)]
        elif fn == "cal": E = [(j * .16, tecla(), .2) for j in range(len(a) - 1)] + [((len(a) - 2) * .16, bell(1568), .07)]
        elif fn == "grafica": E = [(j * .22, thud(90 + 20 * (j % 2)), .1) for j in range(int(d / .22))] + [(j * .44, paper(), .08) for j in range(int(d / .44))]
        elif fn == "nulos": E = [(j * .42 + .16, thud(85), .22) for j in range(int(d / .42))]
        elif fn == "pedido": E = [(0, paper(), .16), (d * .55, thud(75), .32)]
        elif fn == "eletronica": E = [(.7 + j * .5, bell(1046), .05) for j in range(int(max(d - .7, 0) / .5) + 1)]
        elif fn == "telefone": E = [(.1 + j * .35, bell(2093), .04) for j in range(int(d / .35))]
        elif fn == "duvida": E = [(.15, boing(260), .11)]
        elif fn == "burros": E = [(.05, boing(150), .13)]
        elif fn == "turma": E = [(.05, boing(230), .06)] + ([(.02, sting(), .09)] if "choque" in a[2] else [])
        elif fn == "mapa_": E = [(.5 + j * .16, tecla(), .07) for j in range(int(max(d - 1.2, .4) / .16))] + [(max(d - .7, .5), bell(), .09)]
        elif fn == "podium": E = [(.1, thud(110), .14), (.3, thud(130), .14), (.55, thud(90), .2), (.75, bell(), .09), (0, povo(d), .06)]
        elif fn == "barras": E = [(.2, boing(180), .07), (1.2, bell(1760), .08)] if not a else []
        elif fn == "mao": E = [(.12, thud(80), .2), (.3, bell(1318), .11), (.42, bell(1760), .08)]
        elif fn == "objeto": E = [(.02, paper(), .16), (.18, thud(110), .14)]
        elif fn == "nulos_nao": E = [(.1, thud(65), .4)]
        elif fn == "chuva": E = [(j * .25, paper(), .09) for j in range(int(d / .25))]
        elif fn == "caixa": E = [(0, motor(d), .06)]
        elif fn == "festa_tiao": E = [(0, povo(d), .08)] + [(j * .5, bumbo(), .18) for j in range(int(d / .5))]
        else: E = [(.05, bell(1760), .05)]
        for q, z, g in E: put(z, t + max(q, 0), g)
    v, sv = sf.read(OUT + "/audio/narracao.wav"); v = v.mean(1); assert sv == sr; voz = np.zeros(n); voz[:min(n, len(v))] = v[:n]
    tr = music.score(DUR + 1, 11 + len(ID) + ord(ID[-1]), "terroso"); tr = resample_poly(tr, sr, music.SR) if music.SR != sr else tr; tr = tr[:n]; env = np.sqrt(np.maximum(lp(voz ** 2, 8821), 0)); duck = 1 - .55 * np.clip(env / .05, 0, 1)
    sf.write(OUT + "/audio/mix.wav", np.tanh(np.stack([voz + x] * 2, 1) + tr * (.19 * duck)[:, None]), sr); db = lambda a: 20 * np.log10(np.sqrt(np.mean(a ** 2)) + 1e-9); fala = env > .03; print(ID, "voz %.1f | efeitos %.1f | trilha %.1f dB" % (db(voz[fala]), db(x[fala]), db((tr[:, 0] * .19 * duck)[fala])))


if __name__ == "__main__":
    c = sys.argv[2]
    if c == "lista": print(ID, "%.1fs" % DUR, len(SH), "planos, média %.1fs, maior %.1fs" % (DUR / len(SH), max(fim(k) - TS[k] for k in range(len(TS))))); [print(k, round(TS[k], 2), round(fim(k) - TS[k], 2), SH[k][3]) for k in range(len(TS)) if fim(k) - TS[k] > 4.5]
    elif c == "still":
        ts = [float(x) for x in sys.argv[4:]] or [TS[k] + (fim(k) - TS[k]) * .7 for k in range(len(TS))]
        with Pool(4) as P: fr = P.map(miudo, [int(x * FPS) for x in ts], 1)
        n = 5 if HOR else 8; fr += [np.zeros_like(fr[0])] * (-len(fr) % n); Image.fromarray(np.vstack([np.hstack(fr[i:i + n]) for i in range(0, len(fr), n)])).save(sys.argv[3], quality=88)
    elif c == "seg":
        ks = [int(x) for x in sys.argv[3:]] or [k for k in range(NB) if not os.path.exists(f"{OUT}/p{k:03d}.mp4")]
        with Pool(4, maxtasksperchild=2) as P: P.map(seg, ks, 1)
    elif c == "som": som()
    elif c == "junta":
        open(OUT + "/lista.txt", "w").write("".join(f"file '{OUT}/p{k:03d}.mp4'\n" for k in range(NB)))
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", OUT + "/lista.txt", "-i", OUT + "/audio/mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", "loudnorm=I=-14:TP=-3:LRA=11,aresample=192000,alimiter=limit=0.74:level=disabled,aresample=48000", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", f"{OUT}/{ID}.mp4"], check=True)
