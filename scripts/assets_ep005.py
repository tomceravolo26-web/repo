"""Camadas do EP005 (Dubai) — direção "a linha do horizonte": céu de crepúsculo, dunas em camadas, régua de anos no horizonte,
silhueta que cresce peça por peça. Tudo original (SVG + degradês procedurais). Nenhum logotipo nem prédio reconhecível: só formas genéricas."""
import os, subprocess
import numpy as np, cv2
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT = os.path.join(ROOT, "episodes/EP005-DUBAI/04_VISUALS/dubai"); os.makedirs(OUT, exist_ok=True)
AREIA, SOL, ROSA, LILAS, SILH, NOITE = "#F4E3C3", "#FF8A3D", "#E8577D", "#A99BD0", "#140C22", "#1E1433"
GLOW = '<filter id="g" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'

def sv(name, w, h, body, glow=True):
    p = os.path.join(OUT, name + ".svg"); png = p[:-4] + ".png"
    g = 'filter="url(#g)"' if glow else ""
    open(p, "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><defs>{GLOW}</defs><g {g}>{body}</g></svg>')
    subprocess.run(["rsvg-convert", "-w", str(w), "-h", str(h), p, "-o", png], check=True); os.remove(p)

def st(c=AREIA, w=8, fill="none"): return f'fill="{fill}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"'
def hx(c): c = c.lstrip("#"); return np.array([int(c[4:6], 16), int(c[2:4], 16), int(c[0:2], 16)], np.float32)   # BGR

def sky(name, w, h, horizon=.70, seed=1, sun=(.72, .66)):
    """céu em degradê (roxo-noite → vinho → laranja), sol baixo e dunas em 3 camadas"""
    rng = np.random.default_rng(seed); yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); t = yy / (h * horizon)
    stops = [(0, hx(NOITE)), (.55, hx("#3B1C45")), (.85, hx("#8A2F45")), (1.0, hx("#D2643A"))]
    img = np.zeros((h, w, 3), np.float32)
    for (a, ca), (b, cb) in zip(stops, stops[1:]):
        m = ((t >= a) & (t <= b))[..., None]; k = ((t - a) / (b - a))[..., None]; img = np.where(m, ca + (cb - ca) * k, img)
    img = np.where((t > 1)[..., None], hx("#D2643A"), img)
    sx, sy = sun[0] * w, sun[1] * h; d = np.sqrt((xx - sx) ** 2 + (yy - sy) ** 2)
    img += (np.clip(1 - d / (w * .35), 0, 1) ** 2.2 * 70)[..., None] * np.array([.35, .7, 1.0], np.float32)
    cv2.circle(img, (int(sx), int(sy)), int(w * .055), tuple(float(v) for v in hx("#FFB070")), -1, cv2.LINE_AA)
    k = min(1.0, w / h) ** 1.5
    for i, (y0, amp, col) in enumerate([(horizon, .018, "#5A2440"), (horizon + .06, .03, "#3A1834"), (horizon + .16, .04, "#241128")]):
        ph = rng.uniform(0, 6.28); xs = np.arange(w)
        ys = (y0 + k * amp * np.sin(xs / w * (3 + i * 1.7) * 3.14 + ph) + k * amp * .5 * np.sin(xs / w * 11 * 3.14 + ph * 2)) * h
        mask = yy >= ys[None, :]; img[mask] = hx(col)
    img += rng.normal(0, 1.4, (h, w, 1)).astype(np.float32)
    cv2.imwrite(os.path.join(OUT, name + ".png"), np.clip(img, 0, 255).astype(np.uint8))

def bldg(x, w, h, base, col=SILH):
    """prédio genérico: retângulo com topo variado e janelas acesas"""
    top = base - h
    s = f'<rect x="{x}" y="{top}" width="{w}" height="{h}" fill="{col}"/>'
    if w > 50: s += f'<rect x="{x + w * .4}" y="{top - h * .12}" width="{w * .2}" height="{h * .12}" fill="{col}"/>'
    for yy in range(int(top + 20), int(base - 20), 34):
        for xx in range(int(x + 10), int(x + w - 14), 22):
            if (xx * 7 + yy * 3) % 5 == 0: s += f'<rect x="{xx}" y="{yy}" width="8" height="12" fill="{SOL}" fill-opacity=".75"/>'
    return s

def icons():
    # barco de pérola (dhow genérico), pérola, mergulhador (silhueta simples)
    sv("ic_dhow", 520, 380, f'<path d="M40 260 Q260 330 480 240 L440 300 Q260 350 80 300 Z" {st(AREIA, 6, SILH)}/><path d="M250 250 V40" {st(AREIA, 7)}/><path d="M250 50 Q370 120 410 230 L250 230 Z" {st(AREIA, 6, "#2A1A3A")}/><path d="M80 300 Q270 345 440 300" {st(SOL, 5)}/>')
    sv("ic_pearl", 240, 240, f'<circle cx="120" cy="120" r="80" fill="#F7EEE0" stroke="{AREIA}" stroke-width="6"/><circle cx="95" cy="92" r="22" fill="#FFFFFF" fill-opacity=".8"/>')
    sv("ic_shell", 360, 260, f'<path d="M30 200 Q180 -40 330 200 Z" {st(AREIA, 8, "#2A1A3A")}/><path d="M180 200 V60 M110 200 L140 80 M250 200 L220 80" {st(LILAS, 5)}/><circle cx="180" cy="200" r="34" fill="#F7EEE0"/>')
    sv("ic_drop", 220, 300, f'<path d="M110 20 C150 100 190 150 190 200 a80 80 0 0 1 -160 0 C30 150 70 100 110 20 Z" {st(SOL, 8, SILH)}/>')
    sv("ic_rig", 340, 420, f'<path d="M170 30 L90 380 M170 30 L250 380 M110 290 H230 M130 200 H210 M150 110 H190 M60 380 H280" {st(AREIA, 8)}/><path d="M170 30 V10" {st(SOL, 8)}/>')
    sv("ic_ship", 620, 300, f'<path d="M30 180 H590 L540 270 H80 Z" {st(AREIA, 6, SILH)}/>' +
       ''.join(f'<rect x="{90 + i * 62}" y="{110 - (i % 2) * 40}" width="56" height="{70 + (i % 2) * 40}" {st(SOL if i % 3 == 0 else (ROSA if i % 3 == 1 else LILAS), 4, "#2A1A3A")}/>' for i in range(7)) +
       f'<rect x="520" y="70" width="44" height="110" {st(AREIA, 5, "#2A1A3A")}/>')
    sv("ic_crane", 420, 480, f'<path d="M100 460 V60 M60 460 H180 M100 80 H400 M100 60 L40 80 M380 80 V200" {st(AREIA, 9)}/><rect x="345" y="200" width="70" height="44" {st(SOL, 6, "#2A1A3A")}/><path d="M100 80 L200 160 L100 240 L200 320 L100 400" {st(LILAS, 5)}/>')
    sv("ic_box", 300, 260, f'<path d="M150 30 L270 80 L150 130 L30 80 Z" {st(AREIA, 7, "#2A1A3A")}/><path d="M30 80 V190 L150 240 V130 M270 80 V190 L150 240" {st(AREIA, 7)}/>')
    sv("ic_plane", 520, 360, f'<path d="M40 190 L460 160 Q500 175 460 200 L40 200 Z" fill="{AREIA}"/><path d="M220 185 L320 60 L360 60 L300 185 Z M220 195 L320 320 L360 320 L300 195 Z M60 190 L40 120 L80 120 L120 190 Z" fill="{AREIA}"/>')
    sv("ic_bag", 260, 300, f'<rect x="30" y="80" width="200" height="190" rx="22" {st(AREIA, 8)}/><path d="M90 80 V40 H170 V80 M30 150 H230" {st(SOL, 7)}/>')
    sv("ic_people", 420, 300, ''.join(f'<circle cx="{80 + i * 130}" cy="100" r="40" {st(AREIA, 8)}/><path d="M{20 + i * 130} 260 c0 -80 120 -80 120 0" {st(AREIA, 8)}/>' for i in range(3)))
    sv("ic_coin", 280, 280, f'<circle cx="140" cy="140" r="110" {st(SOL, 10)}/><text x="140" y="178" font-family="DejaVu Sans" font-weight="700" font-size="110" text-anchor="middle" fill="{SOL}">$</text>')
    sv("ic_vault_crack", 340, 340, f'<rect x="30" y="30" width="280" height="280" rx="24" {st(ROSA, 9)}/><circle cx="170" cy="170" r="80" {st(ROSA, 8)}/><path d="M150 30 L190 120 L150 180 L200 250 L170 310" {st(AREIA, 7)}/>')
    sv("ic_hands", 520, 260, f'<path d="M30 200 Q120 120 230 150 L300 160 M490 200 Q400 120 290 150" {st(AREIA, 10)}/><circle cx="260" cy="110" r="44" {st(SOL, 8)}/><text x="260" y="128" font-family="DejaVu Sans" font-weight="700" font-size="52" text-anchor="middle" fill="{SOL}">$</text>')
    sv("ic_creek", 900, 300, f'<path d="M20 150 C200 60 360 240 520 140 S800 60 880 150" {st("#3FA7B5", 46)} stroke-opacity=".8"/><path d="M20 150 C200 60 360 240 520 140 S800 60 880 150" {st(AREIA, 4)} stroke-dasharray="20 16"/>')
    sv("ic_dredge", 360, 260, f'<path d="M40 200 H260 L230 240 H70 Z" {st(AREIA, 6, SILH)}/><path d="M220 200 L320 80 M320 80 L330 150" {st(SOL, 8)}/><path d="M120 200 V120 H190 V200" {st(AREIA, 6)}/>')
    sv("ic_calendar", 300, 300, f'<rect x="30" y="50" width="240" height="220" rx="18" {st(AREIA, 8)}/><path d="M30 110 H270 M90 30 V70 M210 30 V70" {st(AREIA, 8)}/><path d="M90 190 l40 40 80 -90" {st(SOL, 10)}/>')
    sv("check", 300, 240, f'<path d="M40 130 L120 200 L270 40" {st(SOL, 16)}/>')
    sv("cross", 300, 300, f'<path d="M50 50 L250 250 M250 50 L50 250" {st(ROSA, 16)}/>')
    sv("underline", 700, 40, f'<path d="M20 20 H680" {st(SOL, 8)}/>')
    sv("arrow_r", 420, 120, f'<path d="M20 60 H380 M330 20 L392 60 L330 100" {st(AREIA, 9)}/>')
    sv("arrow_d", 120, 300, f'<path d="M60 20 V260 M20 210 L60 272 L100 210" {st(ROSA, 10)}/>')
    sv("arrow_u", 120, 300, f'<path d="M60 280 V40 M20 90 L60 28 L100 90" {st(SOL, 10)}/>')
    sv("ring", 240, 240, f'<circle cx="120" cy="120" r="96" {st(SOL, 10)}/>')
    # régua do horizonte (longo e vertical) e marcas
    sv("ruler", 1800, 80, f'<path d="M20 40 H1780" {st(AREIA, 5)}/>' + ''.join(f'<path d="M{20 + i * 44.5} {28 if i % 5 else 18} V40" {st(AREIA, 3)}/>' for i in range(41)), glow=False)
    sv("ruler_on", 1800, 80, f'<path d="M20 40 H1780" {st(SOL, 7)}/>')
    sv("tick_on", 60, 60, f'<circle cx="30" cy="30" r="14" fill="{SOL}" stroke="{AREIA}" stroke-width="5"/>')
    sv("ruler_v", 80, 1300, f'<path d="M40 20 V1280" {st(AREIA, 5)}/>' + ''.join(f'<path d="M{52 if i % 5 else 62} {20 + i * 31.5} H40" {st(AREIA, 3)}/>' for i in range(41)), glow=False)
    sv("ruler_v_on", 80, 1300, f'<path d="M40 20 V1280" {st(SOL, 7)}/>')
    # barras empilhadas (PIB) e barras simples
    sv("bar_frame", 1300, 420, f'<path d="M40 20 V400 H1280" {st(LILAS, 5)}/>', glow=False)
    for n, col in [("hbar_s", SOL), ("hbar_r", ROSA), ("hbar_l", LILAS), ("hbar_a", AREIA)]:
        sv(n, 1140, 110, f'<rect x="20" y="20" width="1100" height="70" rx="10" fill="{col}" fill-opacity=".9" stroke="none"/>', glow=False)
    sv("vbar_s", 140, 760, f'<rect x="20" y="20" width="100" height="720" rx="10" fill="{SOL}" fill-opacity=".9"/>', glow=False)
    sv("vbar_l", 140, 760, f'<rect x="20" y="20" width="100" height="720" rx="10" fill="{LILAS}" fill-opacity=".9"/>', glow=False)
    sv("stack", 1200, 160, f'<rect x="20" y="20" width="1100" height="120" rx="14" fill="{SOL}"/><rect x="1080" y="20" width="60" height="120" rx="10" fill="{SILH}" stroke="{AREIA}" stroke-width="4"/>', glow=False)
    sv("panel", 900, 520, f'<rect x="20" y="20" width="860" height="480" rx="26" fill-opacity=".78" {st("#5B3A66", 5, "#1A1030")}/>', glow=False)
    sv("dots", 1000, 140, ''.join(f'<circle cx="{40 + i * 92}" cy="70" r="30" fill="{SOL if i < 10 else LILAS}" stroke="none"/>' for i in range(10)), glow=False)
    # silhuetas da cidade, por fase (cada capítulo acrescenta uma)
    base = 360
    vila = ""
    for i, x in enumerate(range(520, 1420, 70)):
        hh = 34 + (i * 37) % 30; vila += f'<rect x="{x}" y="{base - hh}" width="{56 + (i % 3) * 8}" height="{hh}" fill="{SILH}"/>'
        if i % 3 == 1: vila += f'<rect x="{x + 18}" y="{base - hh - 26}" width="22" height="26" fill="{SILH}"/>'   # torre de vento
    for x in (470, 760, 1180, 1480):   # palmeiras
        vila += f'<path d="M{x} {base} q6 -60 0 -110" stroke="{SILH}" stroke-width="9" fill="none"/><path d="M{x} {base - 110} q-40 -10 -60 20 M{x} {base - 110} q40 -10 60 20 M{x} {base - 110} q-20 -30 -50 -30 M{x} {base - 110} q20 -30 50 -30" stroke="{SILH}" stroke-width="10" fill="none" stroke-linecap="round"/>'
    sv("sk_vila", 1920, 400, vila, glow=False)
    sv("sk_porto", 1920, 400, f'<path d="M1180 {base} V250 M1180 255 H1400 M1380 255 V300" {st(SILH, 14)}/><path d="M1240 {base} V270 M1240 275 H1460" {st(SILH, 12)}/>' +
       ''.join(f'<rect x="{1290 + i * 52}" y="{base - 40 - (i % 2) * 36}" width="48" height="{40 + (i % 2) * 36}" fill="{SILH}"/>' for i in range(6)), glow=False)
    sv("sk_torres", 1920, 400, bldg(280, 90, 210, base) + bldg(390, 70, 150, base) + bldg(1520, 100, 240, base) + bldg(1640, 80, 170, base) + bldg(1740, 110, 200, base), glow=False)
    sv("sk_alta", 1920, 400, f'<path d="M950 {base} L962 40 L966 10 L970 40 L982 {base} Z" fill="{SILH}"/>' + bldg(1010, 80, 280, base) + bldg(860, 70, 250, base) + bldg(500, 90, 300, base) + bldg(160, 90, 260, base), glow=False)
    sv("plane_small", 300, 120, f'<path d="M20 64 L260 52 Q284 60 260 72 L20 72 Z M120 66 L180 18 L200 18 L170 66 Z M120 70 L180 110 L200 110 L170 70 Z" fill="{AREIA}"/>')

if __name__ == "__main__":
    sky("sky", 1920, 1080); sky("sky_v", 1080, 1920, .62, 2, (.7, .56))
    icons(); print("ok", len(os.listdir(OUT)))
