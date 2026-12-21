"""CINE — motor de cena 2.5D da fábrica (OpenCV).
Cada cena = camadas RGBA com profundidade (z) + câmera virtual com keyframes + animações por camada + pós (grade, vinheta, grão, letterbox).
Parallax: camadas longe (z>1) se movem menos; camadas perto (z<1) se movem mais e podem ter desfoque de profundidade."""
import os, math, subprocess, functools
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = int(os.environ.get("CINE_W", 1920)), int(os.environ.get("CINE_H", 1080)), 30   # vertical: CINE_W=1080 CINE_H=1920
CX, CY = W / 2, H / 2
FONTS = os.path.join(os.path.dirname(__file__), "..", "assets", "fonts")

# ---------- utilidades ----------
def ease(x, kind="inout"):
    x = min(1.0, max(0.0, x))
    if kind == "out": return 1 - (1 - x) ** 3
    if kind == "in": return x ** 3
    if kind == "back":
        c1 = 1.70158; c3 = c1 + 1; return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2
    if kind == "lin": return x
    return 0.5 - 0.5 * math.cos(math.pi * x)

def prog(t, t0, t1, kind="inout"):
    return 1.0 if t >= t1 else (0.0 if t <= t0 else ease((t - t0) / max(1e-6, t1 - t0), kind))

@functools.lru_cache(maxsize=512)
def load_rgba(path, blur=0, scale=1.0):
    im = cv2.imread(path, cv2.IMREAD_UNCHANGED)
    if im is None: raise FileNotFoundError(path)
    if im.shape[2] == 3: im = np.dstack([im, np.full(im.shape[:2], 255, np.uint8)])
    if scale != 1.0: im = cv2.resize(im, None, fx=scale, fy=scale, interpolation=cv2.INTER_AREA)
    a = im[:, :, 3:4].astype(np.float32) / 255.0
    prem = (im[:, :, :3].astype(np.float32) * a).astype(np.uint8)
    alpha = im[:, :, 3].copy()
    if blur > 0:
        k = int(blur) * 2 + 1
        prem = cv2.GaussianBlur(prem, (k, k), 0); alpha = cv2.GaussianBlur(alpha, (k, k), 0)
    return prem, alpha

@functools.lru_cache(maxsize=2048)
def text_rgba(text, size, color="#F4F1EA", font="mont", weight="ExtraBold", tracking=0, shadow=True):
    """Renderiza texto em RGBA (PIL) com sombra suave. Retorna caminho de cache PNG."""
    VAR = {"mont": "Montserrat[wght].ttf", "bitter": "Bitter[wght].ttf", "dmsans": "DMSans[opsz,wght].ttf"}   # fontes variáveis por episódio
    if font in VAR:
        f = ImageFont.truetype(os.path.join(FONTS, VAR[font]), size); f.set_variation_by_name(weight)
    elif font == "mono":                                   # EP004: cronômetro e valores (DejaVu Sans Mono, livre)
        f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf", size)
    else:
        f = ImageFont.truetype(os.path.join(FONTS, {"Regular": "Inter-Regular.otf", "SemiBold": "Inter-SemiBold.otf", "Bold": "Inter-Bold.otf"}[weight]), size)
    widths = [f.getlength(ch) + tracking for ch in text]
    tw = int(sum(widths)) + 40; pad = int(size * .3); th = int(size * 1.45) + 40 + pad   # pad: acentos sobre maiúsculas (Ã, É)
    img = Image.new("RGBA", (tw, th), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    def draw(dx, dy, fill):
        x = 20 + dx
        for ch, w in zip(text, widths): d.text((x, 20 + pad + dy), ch, font=f, fill=fill); x += w
    if shadow:
        sh = Image.new("RGBA", img.size, (0, 0, 0, 0)); ds = ImageDraw.Draw(sh); x = 20
        for ch, w in zip(text, widths): ds.text((x, 26 + pad), ch, font=f, fill=(0, 0, 0, 170)); x += w
        sh = np.array(sh); sh = cv2.GaussianBlur(sh, (0, 0), 6); img = Image.alpha_composite(Image.fromarray(sh), img); d = ImageDraw.Draw(img)
    c = color.lstrip("#"); draw(0, 0, (int(c[0:2], 16), int(c[2:4], 16), int(c[4:6], 16), 255))
    out = f"/tmp/cine_txt/p{abs(hash((text, size, color, font, weight, tracking, shadow)))}.png"
    os.makedirs("/tmp/cine_txt", exist_ok=True); img.save(out); return out

# ---------- composição ----------
def composite(out, prem, alpha, M, blend="normal", opacity=1.0):
    """Deforma só a região ocupada pela camada (ROI) — muito mais rápido para elementos pequenos."""
    h, w = alpha.shape
    pts = np.float32([[0, 0, 1], [w, 0, 1], [0, h, 1], [w, h, 1]]) @ M.T
    x0, y0 = max(0, int(pts[:, 0].min()) - 2), max(0, int(pts[:, 1].min()) - 2)
    x1, y1 = min(W, int(pts[:, 0].max()) + 3), min(H, int(pts[:, 1].max()) + 3)
    if x1 <= x0 or y1 <= y0: return out
    M2 = M.copy(); M2[0, 2] -= x0; M2[1, 2] -= y0; size = (x1 - x0, y1 - y0)
    wp = cv2.warpAffine(prem, M2, size, flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0)
    roi = out[y0:y1, x0:x1]
    if blend == "add":
        if opacity < 1: wp = cv2.convertScaleAbs(wp, alpha=opacity)
        out[y0:y1, x0:x1] = cv2.add(roi, wp); return out
    wa = cv2.warpAffine(alpha, M2, size, flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0)
    if opacity < 1:
        wa = cv2.convertScaleAbs(wa, alpha=opacity); wp = cv2.convertScaleAbs(wp, alpha=opacity)
    inv = cv2.merge([255 - wa] * 3)
    out[y0:y1, x0:x1] = cv2.add(cv2.multiply(roi, inv, scale=1 / 255.0), wp)
    return out

def affine(cx, cy, w, h, s, rot_deg, sx=1.0):
    r = math.radians(rot_deg); c, si = math.cos(r), math.sin(r)
    m00, m01, m10, m11 = s * sx * c, -s * si, s * sx * si, s * c
    return np.float32([[m00, m01, cx - (m00 * w / 2 + m01 * h / 2)], [m10, m11, cy - (m10 * w / 2 + m11 * h / 2)]])

class Scene:
    """layers: dicts com img|text|counter, x, y (centro, coordenadas do quadro 1920x1080), z, scale, blur, blend, anims.
    camera: lista [t, x, y, zoom, rot, (cut)] — x,y = ponto do mundo no centro da tela."""
    def __init__(self, spec, root):
        self.s = spec; self.root = root
        self.dur = spec["dur"]; self.layers = spec["layers"]; self.cam = spec.get("camera", [[0, CX, CY, 1.0, 0]])
        self.post = spec.get("post", {})
        self.vig = None; self.grain = None

    def camera(self, t):
        k = self.cam
        if t <= k[0][0]: return k[0][1:5]
        for a, b in zip(k, k[1:]):
            if t < b[0]:
                if len(b) > 5 and b[5] == "cut": return a[1:5]
                e = ease((t - a[0]) / (b[0] - a[0]), b[6] if len(b) > 6 else "inout")
                return [a[i] + (b[i] - a[i]) * e for i in range(1, 5)]
        return k[-1][1:5]

    def _post_init(self):
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        d = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
        v = np.clip(1.0 - self.post.get("vignette", 0.35) * np.clip(d - 0.35, 0, None) ** 1.6, 0, 1)
        self.vig = cv2.merge([(v * 255).astype(np.uint8)] * 3)
        rng = np.random.default_rng(3); g = self.post.get("grain", 7)
        self.grain = [cv2.merge([np.clip(rng.normal(128, g, (H // 2, W // 2)), 0, 255).astype(np.uint8)] * 3) for _ in range(6)]
        self.grain = [cv2.resize(x, (W, H), interpolation=cv2.INTER_LINEAR) for x in self.grain]
        tint = self.post.get("tint")
        self.tintM = None
        if tint == "sepia":
            m = np.float32([[0.272, 0.534, 0.131], [0.349, 0.686, 0.168], [0.393, 0.769, 0.189]])  # BGR
            self.tintM = 0.55 * m + 0.45 * np.eye(3, dtype=np.float32)
        elif tint == "warm":
            self.tintM = np.diag([0.90, 1.0, 1.10]).astype(np.float32)
        elif tint == "softwarm":
            self.tintM = np.diag([0.95, 1.0, 1.04]).astype(np.float32)
        elif tint == "cold":
            self.tintM = np.diag([1.10, 1.0, 0.92]).astype(np.float32)

    def frame(self, t, fi):
        if self.vig is None: self._post_init()
        bg = self.s.get("bg", "#0B1120").lstrip("#")
        out = np.empty((H, W, 3), np.uint8); out[:] = (int(bg[4:6], 16), int(bg[2:4], 16), int(bg[0:2], 16))
        cx, cy, zoom, rot = self.camera(t)
        for L in self.layers:
            A = L.get("anims", {}); op = L.get("opacity", 1.0)
            if "show" in A and not (A["show"][0] <= t < A["show"][1]): continue
            if "fade" in A: op *= prog(t, *A["fade"])
            if "fadeout" in A: op *= 1 - prog(t, *A["fadeout"])
            if op <= 0.003: continue
            if "counter" in L and t < L["counter"]["t"][0] - 0.05: continue
            if "pop" in A and "fade" not in A: op *= prog(t, A["pop"][0], A["pop"][0] + 0.12, "lin")
            if op <= 0.003: continue
            if "counter" in L:
                c = L["counter"]; v = c["from"] + (c["to"] - c["from"]) * prog(t, c["t"][0], c["t"][1], "out")
                path = text_rgba(c["fmt"](v), c.get("size", 150), c.get("color", "#D6A84B"), c.get("font", "mont"), c.get("weight", "ExtraBold"))
                prem, alpha = load_rgba(path)
            elif "text" in L:
                prem, alpha = load_rgba(text_rgba(L["text"], L.get("size", 80), L.get("color", "#F4F1EA"), L.get("font", "mont"), L.get("weight", "ExtraBold"), L.get("tracking", 0), L.get("shadow", True)))
            else:
                prem, alpha = load_rgba(os.path.join(self.root, L["img"]), L.get("blur", 0), L.get("prescale", 1.0))
            h, w = alpha.shape
            if "reveal" in A:   # revela da esquerda para a direita (ou de baixo para cima)
                r = prog(t, A["reveal"][0], A["reveal"][1], A["reveal"][3] if len(A["reveal"]) > 3 else "out")
                if r <= 0.001: continue
                if A["reveal"][2] == "right":
                    cw = max(1, int(w * r)); prem = prem[:, :cw]; alpha = alpha[:, :cw]; shift_x = -(w - cw) / 2; shift_y = 0
                else:
                    ch = max(1, int(h * r)); prem = prem[h - ch:, :]; alpha = alpha[h - ch:, :]; shift_x = 0; shift_y = (h - ch) / 2
                h, w = alpha.shape
            else: shift_x = shift_y = 0
            z = L.get("z", 1.0); p = 1.0 / z
            sc = L.get("scale", 1.0); x, y = L["x"], L["y"]; lrot = L.get("rot", 0)
            if "slide" in A:
                e = prog(t, A["slide"][0], A["slide"][1], "out"); x += A["slide"][2] * (1 - e); y += A["slide"][3] * (1 - e)
            if "pop" in A:
                e = prog(t, A["pop"][0], A["pop"][1], "back"); sc *= 0.55 + 0.45 * e
            if "grow" in A:
                e = prog(t, A["grow"][0], A["grow"][1], "out"); sc *= A["grow"][2] + (1 - A["grow"][2]) * e
            if "drift" in A: x += A["drift"][0] * t; y += A["drift"][1] * t
            if "float" in A: y += A["float"] * math.sin(t * 1.3 + x * 0.01)
            if "spin" in A: lrot += A["spin"] * t
            if "pulse" in A:
                e = prog(t, A["pulse"][0], A["pulse"][1], "lin"); sc *= 1 + 0.07 * math.sin(math.pi * e)
            zl = 1 + (zoom - 1) * p
            camx = CX + (cx - CX) * p; camy = CY + (cy - CY) * p
            sx_ = L.get("sx", 1.0)
            sx = (x + shift_x * sc * sx_ - camx) * zl + CX; sy = (y + shift_y * sc - camy) * zl + CY
            if rot:
                r = math.radians(rot * p); dx, dy = sx - CX, sy - CY
                sx, sy = CX + dx * math.cos(r) - dy * math.sin(r), CY + dx * math.sin(r) + dy * math.cos(r)
            ks = 1.0
            sf = self.s.get("safe")   # Shorts: encolhe e reposiciona o conteúdo para a zona segura das 3 redes (fundos com "full" ficam de fora)
            if sf and not L.get("full"):
                ks, wx, wy, tx, ty = sf; sx = tx + (sx - wx) * ks; sy = ty + (sy - wy) * ks
            M = affine(sx, sy, w, h, sc * zl * ks, lrot + rot * p, sx_)
            out = composite(out, prem, alpha, M, L.get("blend", "normal"), op)
        # pós-produção
        if self.tintM is not None: out = cv2.transform(out, self.tintM)
        lift = self.post.get("lift", 0)
        if lift: out = cv2.addWeighted(out, 1.0, out, 0, lift)
        out = cv2.multiply(out, self.vig, scale=1 / 255.0)
        out = cv2.addWeighted(out, 1.0, self.grain[fi % 6], self.post.get("grain_amt", 0.10), -128 * self.post.get("grain_amt", 0.10))
        lb = self.post.get("letterbox", 0)
        if lb:
            hh = int(lb * prog(t, 0, 0.6)); out[:hh] = 0; out[H - hh:] = 0
        fl = self.s.get("flash")
        if fl:
            for tf in fl:
                k = max(0.0, 1 - abs(t - tf) / 0.18)
                if k > 0: out = cv2.addWeighted(out, 1 - 0.6 * k, np.full_like(out, (190, 225, 245)), 0.6 * k, 0)
        return out

def render_scene(spec, root, out_path, extra=1.0, preset="veryfast"):
    sc = Scene(spec, root); n = int(round((spec["dur"] + extra) * FPS))
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", preset, "-crf", "17", "-pix_fmt", "yuv420p", out_path], stdin=subprocess.PIPE)
    for i in range(n):
        p.stdin.write(sc.frame(i / FPS, i).tobytes())
    p.stdin.close(); p.wait()
    return out_path
