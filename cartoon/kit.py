"""Kit de cartoon em nanquim: tudo é polígono preenchido em SVG (nunca stroke).
Python escreve SVG -> rsvg-convert -> numpy/OpenCV compõe -> ffmpeg."""
import math, os, subprocess, hashlib
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

INK, FINE = "#170b08", "#4d140a"
CACHE = os.environ.get("CARTOON_CACHE", "/tmp/cartoon_cache")


# ---------- geometria ----------
def spline(pts, closed=False, step=7.0):
    """Catmull-Rom amostrada em passo quase constante."""
    P = np.asarray(pts, float)
    n = len(P)
    if n < 3 and not closed:
        m = max(2, int(np.hypot(*(P[-1] - P[0])) / step))
        return P[0] + (P[-1] - P[0]) * np.linspace(0, 1, m + 1)[:, None]
    out = []
    for i in range(n if closed else n - 1):
        if closed:
            a, b, c, d = P[(i - 1) % n], P[i], P[(i + 1) % n], P[(i + 2) % n]
        else:
            a, b, c, d = P[max(i - 1, 0)], P[i], P[i + 1], P[min(i + 2, n - 1)]
        m = max(2, int(np.hypot(*(c - b)) / step))
        t = np.linspace(0, 1, m, endpoint=False)[:, None]
        out.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t**2 + (3 * b - a - 3 * c + d) * t**3))
    if not closed:
        out.append(P[-1:])
    return np.vstack(out)


def poly(pts, closed=True, step=14):
    """Polilinha de cantos vivos, subdividida para poder tremer."""
    P = [np.asarray(p, float) for p in pts]
    out = []
    for i in range(len(P) if closed else len(P) - 1):
        a, b = P[i], P[(i + 1) % len(P)]
        m = max(1, int(np.hypot(*(b - a)) / step))
        out += [a + (b - a) * k / m for k in range(m)]
    if not closed:
        out.append(P[-1])
    return np.array(out)


def smooth_noise(rng, n, scale=6):
    k = max(2, n // scale + 2)
    return np.interp(np.linspace(0, k - 1, n), np.arange(k), rng.uniform(-1, 1, k))


def path(P):
    return "M" + "L".join(f"{x:.1f},{y:.1f}" for x, y in P) + "Z"


def ell(cx, cy, rx, ry, n=14, rot=0):
    a = np.linspace(0, 2 * np.pi, n, endpoint=False)
    x, y = rx * np.cos(a), ry * np.sin(a)
    c, s = math.cos(rot), math.sin(rot)
    return np.stack([cx + x * c - y * s, cy + x * s + y * c], 1)


class Art:
    """Uma camada SVG. seed() reinicia o tremido no começo de cada parte."""

    def __init__(self, w, h, seed=1):
        self.w, self.h, self.b, self.n = w, h, [], 0
        self.seed(seed)

    def seed(self, s):
        self.r = np.random.default_rng(s)

    def raw(self, s):
        self.b.append(s)

    def ink(self, pts, w=4, color=INK, op=1, sp=True, taper=.55, wob=1.0):
        P = spline(pts) if sp else poly(pts, False)
        n = len(P)
        if n < 2:
            return
        P = P + np.stack([smooth_noise(self.r, n), smooth_noise(self.r, n)], 1) * wob
        T = np.gradient(P, axis=0)
        T /= np.maximum(np.hypot(T[:, 0], T[:, 1]), 1e-6)[:, None]
        N = np.stack([-T[:, 1], T[:, 0]], 1)
        u = np.linspace(0, 1, n)
        pr = np.sin(np.pi * np.clip(u, .015, .985)) ** taper * (1 + .28 * smooth_noise(self.r, n, 9))
        hw = (w * pr / 2)[:, None]
        self.b.append(f'<path d="{path(np.vstack([P + N * hw, (P - N * hw)[::-1]]))}" fill="{color}" fill-opacity="{op}"/>')

    def fill(self, pts, color, op=1, sp=True, wob=1.2, clip=None):
        P = spline(pts, True) if sp else poly(pts)
        P = P + np.stack([smooth_noise(self.r, len(P)), smooth_noise(self.r, len(P))], 1) * wob
        c = f' clip-path="url(#{clip})"' if clip else ""
        self.b.append(f'<path d="{path(P)}" fill="{color}" fill-opacity="{op}"{c}/>')
        return P

    def clip(self, P):
        self.n += 1
        i = f"c{self.n}"
        self.b.append(f'<clipPath id="{i}"><path d="{path(P)}"/></clipPath>')
        return i

    def group(self, clip):
        self.b.append(f'<g clip-path="url(#{clip})">')

    def end(self):
        self.b.append("</g>")

    def outline(self, P, w=4.5, segs=5, color=INK):
        """Contorno fechado em vários gestos de pena que se sobrepõem."""
        n = len(P)
        cuts = np.sort((np.arange(segs) / segs + self.r.uniform(-.05, .05, segs)) * n).astype(int)
        for i in range(segs):
            a, b = cuts[i], cuts[(i + 1) % segs]
            if b <= a:
                b += n
            idx = np.arange(a - 4, b + 5) % n
            self.ink(P[idx][::3], w * self.r.uniform(.8, 1.2), color, taper=.38, wob=.7)

    def shape(self, pts, color, w=4.5, sp=True, segs=5, shades=(), wob=1.4):
        """Forma chapada + sombras/luzes recortadas dentro dela + contorno."""
        P = self.fill(pts, color, sp=sp, wob=wob)
        if shades:
            self.group(self.clip(P))
            for s in shades:
                s[0](*s[1:]) if callable(s[0]) else self.fill(s[0], s[1], s[2] if len(s) > 2 else 1)
            self.end()
        if w and sp:
            self.outline(P, w, segs)
        elif w:  # cantos vivos: um gesto por aresta, passando um pouco do canto
            Q = [np.asarray(p, float) for p in pts]
            for i, p in enumerate(Q):
                q = Q[(i + 1) % len(Q)]
                d = (q - p) / max(np.hypot(*(q - p)), 1) * 3
                self.ink([p - d, (p + q) / 2 + self.r.normal(0, 1, 2), q + d], w * self.r.uniform(.9, 1.2), taper=.3)
        return P

    def ticks(self, line, n, L=12, ang=90, w=2.4, color=FINE, op=.8, spread=0):
        """Fileira de tracinhos ao longo de uma linha."""
        Q = spline(line)
        for i in np.linspace(0, len(Q) - 1, n).astype(int):
            p = Q[i] + self.r.normal(0, spread + .8, 2)
            t = Q[min(i + 1, len(Q) - 1)] - Q[max(i - 1, 0)]
            a = math.atan2(t[1], t[0]) + math.radians(ang + self.r.uniform(-14, 14))
            l = L * self.r.uniform(.6, 1.25)
            d = np.array([math.cos(a), math.sin(a)]) * l
            self.ink([p, p + d * .5 + self.r.normal(0, .8, 2), p + d], w, color, op, wob=.2)

    def dots(self, cx, cy, rx, ry, n, r=2.2, color=FINE, op=.7):
        for _ in range(n):
            a, q = self.r.uniform(0, 6.28), math.sqrt(self.r.uniform())
            self.fill(ell(cx + rx * q * math.cos(a), cy + ry * q * math.sin(a), r * self.r.uniform(.5, 1.2), r * self.r.uniform(.5, 1), 5), color, op, wob=0)

    def grain(self, x0, y0, x1, y1, n, vert=False, color=INK, op=.45, w=2.6):
        """Veios de madeira curtos."""
        for _ in range(n):
            x, y = self.r.uniform(x0, x1), self.r.uniform(y0, y1)
            l = self.r.uniform(25, 95)
            d = (self.r.uniform(-4, 4), l) if vert else (l, self.r.uniform(-4, 4))
            self.ink([(x, y), (x + d[0] * .5 + self.r.uniform(-3, 3), y + d[1] * .5 + self.r.uniform(-3, 3)), (x + d[0], y + d[1])], w, color, op)

    def render(self, scale=2.0):
        svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w*scale:.0f}" height="{self.h*scale:.0f}">' + "".join(self.b) + "</svg>"
        os.makedirs(CACHE, exist_ok=True)
        f = f"{CACHE}/{hashlib.md5(svg.encode()).hexdigest()}"
        if not os.path.exists(f + ".png"):
            q = f"{f}.{os.getpid()}"  # grava à parte e renomeia: seguro com vários processos
            with open(q + ".svg", "w") as h:
                h.write(svg)
            subprocess.run(["rsvg-convert", "--unlimited", "-o", q + ".png", q + ".svg"], check=True)
            os.replace(q + ".png", f + ".png"); os.remove(q + ".svg")
        a = np.asarray(Image.open(f + ".png").convert("RGBA")).astype(np.float32) / 255
        a = np.ascontiguousarray(a)
        a[..., :3] *= a[..., 3:]
        return a


# ---------- transformações 3x3 ----------
def M(tx=0, ty=0, rot=0, sx=1, sy=None, px=0, py=0):
    """Gira/escala em torno do pivô (px,py) e depois translada."""
    sy = sx if sy is None else sy
    c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    A = np.array([[c * sx, -s * sy, 0], [s * sx, c * sy, 0], [0, 0, 1.]])
    return np.array([[1, 0, tx + px], [0, 1, ty + py], [0, 0, 1.]]) @ A @ np.array([[1, 0, -px], [0, 1, -py], [0, 0, 1.]])


def draw(canvas, img, mat, scale, alpha=1.0, blur=0, border=False):
    """Desenha a camada (renderizada em `scale`x) direto no tamanho final."""
    H, W = canvas.shape[:2]
    A = mat @ np.diag([1 / scale, 1 / scale, 1.])
    z = math.hypot(A[0, 0], A[1, 0])
    if z < .55:  # reduz antes para não serrilhar
        k = z * 1.25
        img = cv2.resize(img, None, fx=k, fy=k, interpolation=cv2.INTER_AREA)
        A = A @ np.diag([1 / k, 1 / k, 1.])
    lay = cv2.warpAffine(img, A[:2], (W, H), flags=cv2.INTER_LINEAR,
                         borderMode=cv2.BORDER_REPLICATE if border else cv2.BORDER_CONSTANT)
    if blur:
        lay = cv2.GaussianBlur(lay, (0, 0), blur)
    if alpha != 1:
        lay = lay * alpha
    canvas *= 1 - lay[..., 3:]
    canvas += lay[..., :3]


# ---------- acabamento de desenho antigo ----------
_v = {}


def finish(rgb, i):
    H, W = rgb.shape[:2]
    if not _v:
        y, x = np.mgrid[0:H, 0:W].astype(np.float32)
        d = np.hypot((x - W / 2) / (W * .78), (y - H / 2) / (H * .72))
        _v["vig"] = (1 - .26 * np.clip(d - .35, 0, 1) ** 1.6)[..., None]
        r = np.random.default_rng(5)
        _v["mot"] = [cv2.resize(r.normal(0, 1, (34, 20)).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC) for _ in range(5)]
    f = np.clip(rgb, 0, 1).astype(np.float32)
    f = cv2.GaussianBlur(f, (0, 0), .8)
    f = np.clip(f + .6 * (f - cv2.GaussianBlur(f, (0, 0), 5)), 0, 1)  # borda clarinha no traço
    k = i / 24  # manchado lento
    a, b = int(k) % 5, (int(k) + 1) % 5
    f *= (1 + .016 * (_v["mot"][a] * (1 - k % 1) + _v["mot"][b] * (k % 1)))[..., None]
    yc = cv2.cvtColor(np.clip(f, 0, 1), cv2.COLOR_RGB2YCrCb)
    for c, dx in ((1, 2), (2, -2)):  # cor borrada e fora do registro
        yc[..., c] = cv2.warpAffine(cv2.GaussianBlur(yc[..., c], (0, 0), 2.6), np.float32([[1, 0, dx], [0, 1, 0]]), (W, H), borderMode=cv2.BORDER_REPLICATE)
    f = cv2.cvtColor(yc, cv2.COLOR_YCrCb2RGB)
    s = cv2.resize(np.clip(f - .62, 0, 1), (W // 4, H // 4), interpolation=cv2.INTER_AREA)
    f += .32 * cv2.resize(cv2.GaussianBlur(s, (0, 0), 9), (W, H))
    f = f * np.array([1.02, .985, .92], np.float32)
    f = np.array([.075, .043, .035], np.float32) + f * np.array([.925, .945, .945], np.float32)
    f *= _v["vig"]
    g = np.random.default_rng(1000 + i).normal(0, .014, (H, W, 1)).astype(np.float32)
    return np.clip(f + g, 0, 1)


def zoom_blur(f, amt):
    """Chicote de zoom."""
    H, W = f.shape[:2]
    out = np.zeros_like(f)
    for k in range(9):
        out += cv2.warpAffine(f, cv2.getRotationMatrix2D((W / 2, H * .42), 0, 1 + amt * k / 8), (W, H), borderMode=cv2.BORDER_REPLICATE)
    return out / 9


_f = {}


def caption(rgb8, text, on, y=1190, font=None, size=104):
    """Legenda amarela gravada depois do acabamento, para ficar nítida."""
    if size not in _f:
        ft = ImageFont.truetype(font, size)
        ft.set_variation_by_axes([700, 100])
        _f[size] = ft
    ft, w = _f[size], ImageDraw.Draw(Image.new("L", (1, 1))).textlength(text, _f[size])
    im = Image.fromarray(rgb8).convert("RGBA")
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(lay).text((540 - w / 2, y), text, font=ft, anchor="ls", fill="#ffe21a" if on else "#a08d2a",
                             stroke_width=11, stroke_fill="#170b08")
    if not on:
        lay.putalpha(lay.getchannel("A").point(lambda v: int(v * .72)))
    return np.asarray(Image.alpha_composite(im, lay).convert("RGB"))


def spring(t, f=2.6, d=9):
    """0 -> 1 com passada do ponto."""
    return 0. if t <= 0 else 1 - math.exp(-d * t) * math.cos(2 * math.pi * f * t)


def ease(t):
    t = min(max(t, 0), 1)
    return t * t * (3 - 2 * t)
