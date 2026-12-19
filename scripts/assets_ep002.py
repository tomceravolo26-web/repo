"""Camadas do EP002 (café) — direção "a viagem do grão": ilustração chapada sobre papel kraft, luz da manhã.
Todas originais (SVG + texturas procedurais). Nenhuma marca real."""
import os, sys, subprocess, random, math
import numpy as np, cv2

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT = os.path.join(ROOT, "episodes/EP002-CAFE/04_VISUALS/cafe")
os.makedirs(OUT, exist_ok=True)
CREAM, ESP, TERRA, LEAF, ROAST, SUN = "#F3E7D3", "#2B1A12", "#C8643B", "#6E8B4E", "#8A5A3B", "#E9B35F"
R = random.Random(11)
DEFS = f"""
<filter id="soft"><feGaussianBlur stdDeviation="14"/></filter>
<linearGradient id="skym" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9DB7C4"/><stop offset=".55" stop-color="#F1D3A2"/><stop offset="1" stop-color="#F6E2BE"/></linearGradient>
<linearGradient id="sack" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#D9C29A"/><stop offset="1" stop-color="#B39668"/></linearGradient>
<linearGradient id="pack" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#5A3424"/><stop offset=".5" stop-color="#7A4A33"/><stop offset="1" stop-color="#4A2A1C"/></linearGradient>
<linearGradient id="cupg" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#EFE6D8"/><stop offset=".6" stop-color="#FFFFFF"/><stop offset="1" stop-color="#D9CDBB"/></linearGradient>
<radialGradient id="cof" cx=".45" cy=".4" r=".6"><stop offset="0" stop-color="#6B3A20"/><stop offset="1" stop-color="#2B1408"/></radialGradient>
"""
FONT = "Bitter"; SANS = "DM Sans"

def sv(name, w, h, body):
    p = os.path.join(OUT, name + ".svg")
    open(p, "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><defs>{DEFS}</defs>{body}</svg>')
    subprocess.run(["rsvg-convert", "-w", str(w), "-h", str(h), p, "-o", p[:-4] + ".png"], check=True); os.remove(p)

def kraft(name, w, h, base=(211, 231, 243), amt=3.5, fibers=1400):
    """papel kraft: ruído de baixa frequência + fibras curtas (BGR)."""
    rng = np.random.default_rng(len(name))
    img = np.empty((h, w, 3), np.float32); img[:] = base
    low = cv2.resize(rng.normal(0, 1, (h // 60 + 2, w // 60 + 2)).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC)
    img += (low * amt)[:, :, None]
    img += rng.normal(0, 2.0, (h, w, 1)).astype(np.float32)
    img = np.clip(img, 0, 255).astype(np.uint8)
    for _ in range(fibers):
        x, y = rng.integers(0, w), rng.integers(0, h); a = rng.uniform(0, math.pi); l = rng.integers(6, 22)
        c = int(rng.integers(-12, 8)); col = tuple(int(np.clip(v + c, 0, 255)) for v in base)
        cv2.line(img, (int(x), int(y)), (int(x + l * math.cos(a)), int(y + l * math.sin(a))), col, 1, cv2.LINE_AA)
    cv2.imwrite(os.path.join(OUT, name + ".png"), img)

def glow(name, size, color_bgr, sigma):
    img = np.zeros((size, size, 4), np.uint8); c = size // 2
    yy, xx = np.mgrid[0:size, 0:size]; g = np.exp(-((xx - c) ** 2 + (yy - c) ** 2) / (2 * sigma ** 2))
    for i in range(3): img[:, :, i] = (g * color_bgr[i]).astype(np.uint8)
    img[:, :, 3] = (g * 255).astype(np.uint8); cv2.imwrite(os.path.join(OUT, name + ".png"), img)

def dust(name, w, h, n, col=(150, 205, 240)):
    img = np.zeros((h, w, 4), np.uint8); rng = np.random.default_rng(3)
    for _ in range(n):
        x, y, r = int(rng.integers(0, w)), int(rng.integers(0, h)), float(rng.uniform(1, 3.2)); a = int(rng.uniform(60, 220))
        cv2.circle(img, (x, y), int(r), (*col, a), -1, cv2.LINE_AA)
    img = cv2.GaussianBlur(img, (0, 0), 1.2); cv2.imwrite(os.path.join(OUT, name + ".png"), img)

def bean(cx, cy, s=1.0, rot=0, col=ROAST):
    return (f'<g transform="translate({cx},{cy}) rotate({rot}) scale({s})"><ellipse rx="26" ry="36" fill="{col}"/>'
            f'<path d="M-3,-30 C10,-12 -12,10 3,30" stroke="#3A2015" stroke-width="5" fill="none" stroke-linecap="round"/>'
            f'<ellipse rx="26" ry="36" fill="none" stroke="#3A2015" stroke-width="2" opacity=".4"/></g>')

def shrub(cx, base, s=1.0, cherries=True, flowers=False):
    g = f'<g transform="translate({cx},{base}) scale({s})">'
    g += '<path d="M-4,0 L-2,-70 L3,-70 L5,0 Z" fill="#5A3D2A"/>'
    for i in range(14):
        a = -math.pi / 2 + R.uniform(-1.3, 1.3); rr = R.uniform(40, 95); x, y = rr * math.cos(a), -70 + rr * math.sin(a) * .9
        g += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{R.uniform(26,40):.0f}" ry="{R.uniform(16,26):.0f}" fill="{R.choice(["#4F6B37", "#5C7A41", "#6E8B4E", "#45602F"])}" transform="rotate({R.uniform(-30,30):.0f} {x:.0f} {y:.0f})"/>'
    if cherries:
        for i in range(16):
            x, y = R.uniform(-70, 70), R.uniform(-150, -40)
            g += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{R.uniform(4,6.5):.1f}" fill="{R.choice(["#B8322A", "#C8643B", "#9E2A22", "#D98A3A"])}"/>'
    if flowers:
        for i in range(22):
            x, y = R.uniform(-75, 75), R.uniform(-155, -40)
            g += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{R.uniform(3.5,6):.1f}" fill="#FFFDF6"/>'
    return g + '</g>'

def run():
    kraft("kraft", 1920, 1080)
    kraft("kraft_dark", 1920, 1080, base=(22, 30, 46), amt=6, fibers=1500)
    kraft("kraft_wide", 3200, 1080)
    glow("sun_glow", 900, (120, 200, 245), 170)
    glow("warm_glow", 700, (90, 150, 220), 140)
    glow("green_glow", 700, (90, 160, 110), 140)
    dust("dust", 2400, 1200, 160)
    # ---------- CAMPO (travelling lateral, 3200 px de largura) ----------
    sv("sky_morning", 3200, 760, '<rect width="3200" height="760" fill="url(#skym)"/>' +
       ''.join(f'<ellipse cx="{R.randint(0,3200)}" cy="{R.randint(80,300)}" rx="{R.randint(120,260)}" ry="{R.randint(18,34)}" fill="#FFF6E6" opacity=".55"/>' for _ in range(9)))
    def hills(w, h, y0, amp, col, rows=None, seed=1):
        rr = random.Random(seed); pts = []; x = 0
        while x <= w + 200:
            pts.append((x, y0 + amp * math.sin(x / 520 + seed) + amp * .5 * math.sin(x / 210 + seed * 2) + rr.uniform(-6, 6))); x += 40
        d = "M0," + str(h) + " " + " ".join(f"L{x:.0f},{y:.0f}" for x, y in pts) + f" L{w},{h} Z"
        s = f'<path d="{d}" fill="{col}"/>'
        if rows:
            for k in range(rows[0]):
                yy = y0 + 40 + k * rows[1]
                s += f'<path d="M0,{yy} ' + " ".join(f"Q{x+100},{yy - 14 + 6 * math.sin(x / 300 + k)} {x+200},{yy}" for x in range(0, w, 200)) + f'" stroke="{rows[2]}" stroke-width="{rows[3]}" fill="none" stroke-dasharray="14 9" stroke-linecap="round" opacity=".9"/>'
        return s
    sv("hills_far", 3200, 700, hills(3200, 700, 300, 60, "#A9B58A", seed=2))
    sv("hills_mid", 3200, 700, hills(3200, 700, 260, 70, "#7E9A5A", rows=(7, 52, "#4E6B36", 18), seed=4))
    front = ''.join(shrub(x + R.randint(-20, 20), 520 + R.randint(-10, 10), R.uniform(1.0, 1.25)) for x in range(80, 3200, 230))
    sv("field_front", 3200, 560, f'<path d="M0,470 Q800,440 1600,470 T3200,470 L3200,560 L0,560 Z" fill="#7A5236"/>' + front)
    # ---------- OBJETOS ----------
    sv("bean", 120, 140, bean(60, 70, 1.4))
    sv("bean_marker", 120, 140, bean(60, 70, 1.4, col=TERRA))
    sv("branch_flower", 700, 420, '<path d="M20,300 C200,240 420,260 680,140" stroke="#5A3D2A" stroke-width="12" fill="none" stroke-linecap="round"/>' +
       ''.join(f'<ellipse cx="{x}" cy="{y}" rx="70" ry="28" fill="{c}" transform="rotate({r} {x} {y})"/>' for x, y, c, r in [(150, 220, "#5C7A41", -30), (300, 300, "#4F6B37", 25), (430, 200, "#6E8B4E", -20), (560, 230, "#5C7A41", 30)]) +
       ''.join(f'<g transform="translate({x},{y})">' + ''.join(f'<ellipse cx="{8*math.cos(k*1.256):.1f}" cy="{8*math.sin(k*1.256):.1f}" rx="9" ry="5" fill="#FFFDF6" transform="rotate({k*72} {8*math.cos(k*1.256):.1f} {8*math.sin(k*1.256):.1f})"/>' for k in range(5)) + '<circle r="4" fill="#E9B35F"/></g>'
               for x, y in [(110, 268), (180, 255), (250, 247), (330, 252), (380, 236), (470, 215), (520, 200), (600, 178), (640, 160)]))
    sv("branch_cherry", 700, 420, '<path d="M20,300 C200,240 420,260 680,140" stroke="#5A3D2A" stroke-width="12" fill="none" stroke-linecap="round"/>' +
       ''.join(f'<ellipse cx="{x}" cy="{y}" rx="70" ry="28" fill="{c}" transform="rotate({r} {x} {y})"/>' for x, y, c, r in [(150, 220, "#5C7A41", -30), (300, 300, "#4F6B37", 25), (430, 200, "#6E8B4E", -20), (560, 230, "#5C7A41", 30)]) +
       ''.join(f'<circle cx="{x+dx}" cy="{y+dy}" r="13" fill="{c}"/><circle cx="{x+dx-4}" cy="{y+dy-4}" r="4" fill="#fff" opacity=".35"/>'
               for x, y in [(110, 268), (250, 247), (380, 236), (520, 200), (640, 160)] for dx, dy, c in [(-10, 14, "#B8322A"), (12, 16, "#9E2A22"), (0, 30, "#C8643B")]))
    sv("sack", 360, 420, '<path d="M60,70 Q40,40 80,30 L280,30 Q320,40 300,70 Q340,220 310,380 Q180,410 50,380 Q20,220 60,70 Z" fill="url(#sack)" stroke="#7A6040" stroke-width="4"/>'
       '<path d="M80,30 Q180,70 280,30" stroke="#7A6040" stroke-width="5" fill="none"/>'
       '<rect x="95" y="170" width="170" height="110" rx="8" fill="none" stroke="#5A3D2A" stroke-width="5"/>'
       f'<text x="180" y="225" font-family="{FONT}" font-weight="900" font-size="54" fill="#5A3D2A" text-anchor="middle">60 kg</text>'
       f'<text x="180" y="262" font-family="{SANS}" font-weight="700" font-size="17" fill="#5A3D2A" text-anchor="middle" letter-spacing="1">CAFÉ ARÁBICA</text>')
    sv("sack_small", 180, 210, '<path d="M30,35 Q20,20 40,15 L140,15 Q160,20 150,35 Q170,110 155,190 Q90,205 25,190 Q10,110 30,35 Z" fill="url(#sack)" stroke="#7A6040" stroke-width="3"/>'
       '<path d="M40,15 Q90,35 140,15" stroke="#7A6040" stroke-width="3" fill="none"/>')
    sv("package", 320, 460, '<path d="M30,60 L290,60 L300,440 L20,440 Z" fill="url(#pack)"/><path d="M30,60 L60,20 L260,20 L290,60 Z" fill="#3E2318"/>'
       '<rect x="45" y="150" width="230" height="170" rx="10" fill="#F3E7D3"/>'
       f'<text x="160" y="215" font-family="{FONT}" font-weight="900" font-size="58" fill="{ESP}" text-anchor="middle">CAFÉ</text>'
       f'<text x="160" y="255" font-family="{SANS}" font-weight="700" font-size="20" fill="{ESP}" text-anchor="middle" letter-spacing="2">TORRADO E MOÍDO</text>'
       f'<text x="160" y="300" font-family="{SANS}" font-weight="700" font-size="30" fill="{TERRA}" text-anchor="middle">500 g</text>' + bean(160, 380, .8, 20, "#C9A27E"))
    sv("cup", 520, 420, '<ellipse cx="260" cy="380" rx="230" ry="34" fill="#E2D4BE"/><ellipse cx="260" cy="372" rx="200" ry="26" fill="#F7F1E6"/>'
       '<path d="M90,120 L430,120 Q420,330 260,350 Q100,330 90,120 Z" fill="url(#cupg)"/>'
       '<path d="M428,160 Q510,170 490,240 Q470,300 400,290" stroke="#E5DACA" stroke-width="22" fill="none"/>'
       '<ellipse cx="260" cy="122" rx="170" ry="30" fill="url(#cof)"/><ellipse cx="225" cy="115" rx="50" ry="8" fill="#B07A50" opacity=".5"/>')
    sv("steam", 300, 360, ''.join(f'<path d="M{x},350 C{x-40},270 {x+40},220 {x},150 S{x-30},60 {x+10},10" stroke="#FFFFFF" stroke-width="14" fill="none" stroke-linecap="round" opacity=".55" filter="url(#soft)"/>' for x in (90, 150, 210)))
    sv("thermo", 220, 640, '<rect x="80" y="20" width="60" height="520" rx="30" fill="#FFF8EC" stroke="#2B1A12" stroke-width="6"/><circle cx="110" cy="560" r="62" fill="#C8643B" stroke="#2B1A12" stroke-width="6"/>'
       + ''.join(f'<line x1="140" y1="{y}" x2="165" y2="{y}" stroke="#2B1A12" stroke-width="4"/>' for y in range(70, 520, 50)))
    sv("thermo_fill", 220, 640, '<rect x="94" y="40" width="32" height="520" rx="16" fill="#C8643B"/>')
    sv("sun_icon", 360, 360, '<circle cx="180" cy="180" r="80" fill="#E9B35F"/>' + ''.join(f'<rect x="172" y="20" width="16" height="56" rx="8" fill="#E9B35F" transform="rotate({k*30} 180 180)"/>' for k in range(12)))
    sv("crack", 1920, 420, '<rect width="1920" height="420" fill="#C79D6A"/>' + ''.join(
        f'<path d="M{R.randint(0,1920)},{R.randint(0,420)} l{R.randint(-90,90)},{R.randint(-50,50)} l{R.randint(-90,90)},{R.randint(-50,50)} l{R.randint(-90,90)},{R.randint(-50,50)}" stroke="#7A5236" stroke-width="{R.randint(2,5)}" fill="none"/>' for _ in range(90)))
    sv("cloud_rain", 640, 420, '<g fill="#8EA0A8"><ellipse cx="320" cy="140" rx="200" ry="90"/><ellipse cx="190" cy="170" rx="130" ry="70"/><ellipse cx="460" cy="175" rx="140" ry="70"/></g>' +
       ''.join(f'<line x1="{x}" y1="{y}" x2="{x-14}" y2="{y+46}" stroke="#7C93A6" stroke-width="7" stroke-linecap="round"/>' for x in range(150, 520, 46) for y in (250, 330)))
    sv("ship", 1200, 420, '<path d="M60,250 L1140,250 L1060,380 L150,380 Z" fill="#3D4F5C"/><rect x="60" y="238" width="1080" height="16" fill="#C8643B"/>' +
       ''.join(f'<rect x="{x}" y="{y}" width="96" height="52" fill="{c}" stroke="#2B1A12" stroke-width="2"/>' for i, (x, y, c) in enumerate(
           [(150 + 100 * k, 186 - 54 * j, ["#C8643B", "#6E8B4E", "#8A5A3B", "#E9B35F", "#7C93A6"][(k + j) % 5]) for k in range(8) for j in range(3) if not (j == 2 and k in (0, 7))])) +
       '<rect x="960" y="120" width="110" height="120" fill="#F3E7D3" stroke="#2B1A12" stroke-width="3"/><rect x="980" y="140" width="70" height="20" fill="#7C93A6"/>')
    sv("waves", 2400, 200, ''.join(f'<path d="M0,{y} ' + ' '.join(f'Q{x+40},{y-14} {x+80},{y} T{x+160},{y}' for x in range(0, 2400, 160)) + f'" stroke="#9DB7C4" stroke-width="6" fill="none" opacity=".8"/>' for y in (40, 100, 160)))
    # bolsa: painel de cotações (fictício, só setas e nomes genéricos)
    rows = [("ARÁBICA", "▲", TERRA), ("CONILON", "▲", TERRA), ("AÇÚCAR", "▼", LEAF), ("CACAU", "▲", TERRA), ("MILHO", "▼", LEAF), ("SOJA", "▲", TERRA)]
    sv("board", 1300, 760, '<rect width="1300" height="760" rx="24" fill="#1E2328"/><rect x="20" y="20" width="1260" height="90" rx="10" fill="#2B3238"/>'
       f'<text x="50" y="82" font-family="{SANS}" font-weight="700" font-size="44" fill="#F3E7D3" letter-spacing="6">MERCADO FUTURO · NOVA YORK</text>' +
       ''.join(f'<rect x="20" y="{130+k*104}" width="1260" height="92" rx="8" fill="#252B31"/>'
               f'<text x="60" y="{190+k*104}" font-family="{SANS}" font-weight="700" font-size="46" fill="#E8DCC8">{n}</text>'
               f'<text x="1080" y="{194+k*104}" font-family="{SANS}" font-weight="700" font-size="56" fill="{c}">{a}</text>'
               f'<rect x="520" y="{158+k*104}" width="{R.randint(260,480)}" height="34" rx="6" fill="{c}" opacity=".35"/>' for k, (n, a, c) in enumerate(rows)))
    sv("ny_line", 2600, 420, ''.join(f'<rect x="{x}" y="{420-h}" width="{w}" height="{h}" fill="#B9A487" opacity=".55"/>' for x, w, h in
       [(x, R.randint(60, 150), R.randint(90, 330)) for x in range(0, 2600, 120)]) + '<path d="M1300,420 L1300,90 L1318,40 L1336,90 L1336,420 Z" fill="#A8927A" opacity=".7"/>')
    sv("contract", 640, 820, '<rect x="20" y="20" width="600" height="780" rx="6" fill="#FBF6EC" stroke="#BFAE92" stroke-width="3"/>'
       f'<text x="320" y="110" font-family="{FONT}" font-weight="900" font-size="46" fill="{ESP}" text-anchor="middle">CONTRATO</text>'
       f'<text x="320" y="160" font-family="{SANS}" font-weight="700" font-size="26" fill="{TERRA}" text-anchor="middle" letter-spacing="4">ENTREGA FUTURA</text>' +
       ''.join(f'<rect x="70" y="{220+k*46}" width="{R.randint(300,500)}" height="12" rx="6" fill="#D9CDB8"/>' for k in range(10)) +
       '<path d="M90,720 C150,680 200,750 260,700 S360,690 400,720" stroke="#2B1A12" stroke-width="4" fill="none"/>')
    def coin(sym, c1, c2):
        return (f'<circle cx="150" cy="150" r="140" fill="{c1}"/><circle cx="150" cy="150" r="118" fill="none" stroke="{c2}" stroke-width="6"/>'
                f'<text x="150" y="182" font-family="{FONT}" font-weight="900" font-size="92" fill="{c2}" text-anchor="middle">{sym}</text>')
    sv("coin_usd", 300, 300, coin("US$", "#7E9A5A", "#F3E7D3"))
    sv("coin_brl", 300, 300, coin("R$", "#E9B35F", "#2B1A12"))
    # caminho até o supermercado: ícones
    icons = {
        "ic_plant": '<path d="M100,180 L100,90" stroke="#5A3D2A" stroke-width="10"/><ellipse cx="70" cy="90" rx="34" ry="18" fill="#6E8B4E" transform="rotate(-30 70 90)"/><ellipse cx="130" cy="80" rx="34" ry="18" fill="#5C7A41" transform="rotate(30 130 80)"/><circle cx="96" cy="60" r="10" fill="#B8322A"/><circle cx="110" cy="66" r="10" fill="#C8643B"/>',
        "ic_ship": '<path d="M25,120 L175,120 L155,160 L45,160 Z" fill="#3D4F5C"/><rect x="45" y="86" width="40" height="30" fill="#C8643B"/><rect x="90" y="86" width="40" height="30" fill="#6E8B4E"/><rect x="135" y="70" width="22" height="46" fill="#F3E7D3" stroke="#2B1A12" stroke-width="3"/>',
        "ic_board": '<rect x="25" y="40" width="150" height="120" rx="10" fill="#1E2328"/><polyline points="40,135 80,105 110,118 160,62" stroke="#C8643B" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
        "ic_roast": '<rect x="40" y="70" width="120" height="80" rx="40" fill="#8A5A3B"/><rect x="88" y="30" width="24" height="44" fill="#5A3D2A"/><path d="M50,160 L150,160 L140,180 L60,180 Z" fill="#2B1A12"/><path d="M90,30 C80,15 100,10 92,0" stroke="#BFAE92" stroke-width="5" fill="none"/>',
        "ic_shelf": '<rect x="25" y="40" width="150" height="130" fill="none" stroke="#5A3D2A" stroke-width="8"/><line x1="25" y1="105" x2="175" y2="105" stroke="#5A3D2A" stroke-width="8"/>' + ''.join(f'<rect x="{x}" y="{y}" width="26" height="40" fill="url(#pack)"/>' for x in (38, 72, 106, 140) for y in (58, 123)),
        "ic_cup": '<path d="M45,70 L145,70 Q140,150 95,155 Q50,150 45,70 Z" fill="#FFFDF6" stroke="#2B1A12" stroke-width="6"/><path d="M143,90 Q180,95 170,125 Q160,145 135,140" stroke="#2B1A12" stroke-width="7" fill="none"/><path d="M80,55 C70,40 90,30 80,15 M110,55 C100,40 120,30 110,15" stroke="#BFAE92" stroke-width="6" fill="none"/>',
        "ic_storage": '<path d="M20,90 L100,40 L180,90 L180,170 L20,170 Z" fill="#B39668" stroke="#5A3D2A" stroke-width="6"/><rect x="70" y="110" width="60" height="60" fill="#5A3D2A"/>',
        "ic_contract": '<rect x="45" y="25" width="110" height="150" rx="6" fill="#FBF6EC" stroke="#5A3D2A" stroke-width="6"/>' + ''.join(f'<line x1="65" y1="{y}" x2="135" y2="{y}" stroke="#BFAE92" stroke-width="7"/>' for y in (60, 85, 110)) + '<path d="M65,145 Q85,128 100,148 T135,140" stroke="#C8643B" stroke-width="5" fill="none"/>',
    }
    for k, v in icons.items():
        sv(k, 200, 200, f'<circle cx="100" cy="100" r="96" fill="#FFF8EC" stroke="#2B1A12" stroke-width="5"/>{v}')
    # faixa de rota (vinheta de capítulo): linha pontilhada com 6 paradas
    xs = [160 + i * 320 for i in range(6)]
    sv("route_line", 1920, 200, f'<path d="M{xs[0]},100 L{xs[-1]},100" stroke="{ESP}" stroke-width="6" stroke-dasharray="4 18" stroke-linecap="round"/>' +
       ''.join(f'<circle cx="{x}" cy="100" r="14" fill="{CREAM}" stroke="{ESP}" stroke-width="5"/>' for x in xs))
    # gráficos
    sv("bar_terra", 200, 600, f'<rect x="0" y="0" width="200" height="600" rx="14" fill="{TERRA}"/>')
    sv("bar_leaf", 200, 600, f'<rect x="0" y="0" width="200" height="600" rx="14" fill="{LEAF}"/>')
    sv("bar_roast", 200, 600, f'<rect x="0" y="0" width="200" height="600" rx="14" fill="{ROAST}"/>')
    sv("axis", 1500, 20, f'<rect width="1500" height="6" y="7" fill="{ESP}"/>')
    # elevador e escada: subida reta, descida em degraus
    up = "M120,760 L700,160"; st = "M700,160 " + " ".join(f"h{90} v{55}" for _ in range(8)) + " h90"
    sv("chart_up", 1700, 860, f'<path d="{up}" stroke="{TERRA}" stroke-width="18" fill="none" stroke-linecap="round"/>')
    sv("chart_down", 1700, 860, f'<path d="{st}" stroke="{LEAF}" stroke-width="18" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    sv("chart_axes", 1700, 860, f'<path d="M80,80 L80,800 L1640,800" stroke="{ESP}" stroke-width="6" fill="none" opacity=".7"/>')
    sv("elevator", 220, 300, f'<rect x="10" y="10" width="200" height="280" rx="10" fill="#FFF8EC" stroke="{ESP}" stroke-width="6"/><line x1="110" y1="10" x2="110" y2="290" stroke="{ESP}" stroke-width="5"/><path d="M110,40 L140,80 L80,80 Z" fill="{TERRA}"/>')
    sv("stairs", 300, 260, f'<path d="M10,40 h70 v50 h70 v50 h70 v50 h70 v50" stroke="{LEAF}" stroke-width="14" fill="none" stroke-linejoin="round"/><circle cx="40" cy="20" r="16" fill="{ESP}"/>')
    # atraso: bolsa reage antes, prateleira depois (mesma curva deslocada)
    def scurve(x0, col):
        return f'<path d="M80,700 L{x0},700 C{x0+180},700 {x0+220},180 {x0+420},180 L1620,180" stroke="{col}" stroke-width="14" fill="none" stroke-linecap="round"/>'
    sv("lag_bolsa", 1700, 860, scurve(220, TERRA)); sv("lag_shelf", 1700, 860, scurve(760, ROAST))
    rows2 = [("ARÁBICA", "▼", LEAF), ("CONILON", "▼", LEAF), ("AÇÚCAR", "▲", TERRA), ("CACAU", "▼", LEAF), ("MILHO", "▲", TERRA), ("SOJA", "▼", LEAF)]
    sv("board_down", 1300, 760, '<rect width="1300" height="760" rx="24" fill="#1E2328"/><rect x="20" y="20" width="1260" height="90" rx="10" fill="#2B3238"/>'
       f'<text x="50" y="82" font-family="{SANS}" font-weight="700" font-size="44" fill="#F3E7D3" letter-spacing="6">MERCADO FUTURO · NOVA YORK</text>' +
       ''.join(f'<rect x="20" y="{130+k*104}" width="1260" height="92" rx="8" fill="#252B31"/>'
               f'<text x="60" y="{190+k*104}" font-family="{SANS}" font-weight="700" font-size="46" fill="#E8DCC8">{n}</text>'
               f'<text x="1080" y="{194+k*104}" font-family="{SANS}" font-weight="700" font-size="56" fill="{c}">{a}</text>'
               f'<rect x="520" y="{158+k*104}" width="{R.randint(200,420)}" height="34" rx="6" fill="{c}" opacity=".35"/>' for k, (n, a, c) in enumerate(rows2)))
    sv("news", 900, 120, f'<rect width="900" height="120" rx="14" fill="{TERRA}"/><rect x="20" y="22" width="150" height="76" rx="8" fill="#FFF8EC"/>'
       f'<text x="95" y="72" font-family="{SANS}" font-weight="700" font-size="30" fill="{TERRA}" text-anchor="middle">NOTÍCIA</text>'
       f'<text x="200" y="76" font-family="{SANS}" font-weight="700" font-size="44" fill="#FFF8EC">Seca atinge lavouras no Brasil</text>')
    # barras do IPCA em escala real (1 p.p. = 10 px): 2024 +39,6%, 2025 +35,65%
    sv("bar24", 170, 396, f'<rect width="170" height="396" rx="10" fill="{TERRA}"/>')
    sv("bar25", 170, 357, f'<rect width="170" height="357" rx="10" fill="{TERRA}"/>')
    sv("warehouse_empty", 1100, 620, '<path d="M40,240 L550,40 L1060,240 L1060,600 L40,600 Z" fill="#B39668" stroke="#5A3D2A" stroke-width="8"/>'
       '<rect x="380" y="300" width="340" height="300" fill="#3A2A1E"/>' + ''.join(f'<path d="M{470+60*k},580 q25,-14 50,0 q8,20 0,36 q-25,8 -50,0 q-8,-18 0,-36 z" fill="#D9C29A" stroke="#7A6040" stroke-width="2"/>' for k in range(3)))
    sv("sea", 2800, 420, '<rect width="2800" height="420" fill="#9DB7C4"/>' + ''.join(f'<rect x="{R.randint(0,2800)}" y="{R.randint(10,400)}" width="{R.randint(40,160)}" height="4" rx="2" fill="#F3E7D3" opacity=".5"/>' for _ in range(60)))
    icons["ic_grind"] = '<rect x="60" y="80" width="80" height="90" rx="8" fill="#8A5A3B"/><path d="M55,80 L145,80 L130,55 L70,55 Z" fill="#5A3D2A"/><line x1="100" y1="55" x2="100" y2="30" stroke="#2B1A12" stroke-width="6"/><line x1="100" y1="30" x2="150" y2="30" stroke="#2B1A12" stroke-width="6"/><circle cx="150" cy="30" r="9" fill="#C8643B"/><rect x="80" y="130" width="40" height="25" fill="#3E2318"/>'
    sv("ic_grind", 200, 200, f'<circle cx="100" cy="100" r="96" fill="#FFF8EC" stroke="#2B1A12" stroke-width="5"/>{icons["ic_grind"]}')
    sv("panel_dark", 760, 290, '<rect width="760" height="290" rx="36" fill="#2B1A12"/>')
    sv("panel_cream", 820, 380, '<rect x="5" y="5" width="810" height="370" rx="28" fill="#FFF8EC" stroke="#2B1A12" stroke-width="4" opacity=".96"/>')
    # balança (blend arábica x conilon)
    sv("scale", 900, 640, f'<rect x="440" y="120" width="20" height="440" fill="{ESP}"/><path d="M320,600 L580,600 L540,560 L360,560 Z" fill="{ESP}"/>'
       f'<rect x="120" y="110" width="660" height="16" rx="8" fill="{ESP}"/><circle cx="450" cy="118" r="22" fill="{TERRA}"/>'
       f'<line x1="170" y1="126" x2="130" y2="300" stroke="{ESP}" stroke-width="4"/><line x1="170" y1="126" x2="290" y2="300" stroke="{ESP}" stroke-width="4"/>'
       f'<line x1="730" y1="126" x2="610" y2="300" stroke="{ESP}" stroke-width="4"/><line x1="730" y1="126" x2="770" y2="300" stroke="{ESP}" stroke-width="4"/>'
       f'<path d="M100,300 L320,300 Q300,360 210,360 Q120,360 100,300 Z" fill="#BFAE92"/><path d="M580,300 L800,300 Q780,360 690,360 Q600,360 580,300 Z" fill="#BFAE92"/>' +
       ''.join(bean(150 + 34 * k, 284, .55, R.randint(-30, 30), "#8A5A3B") for k in range(5)) + ''.join(bean(630 + 34 * k, 284, .55, R.randint(-30, 30), "#4A2A1C") for k in range(5)))
    sv("warehouse", 1100, 620, '<path d="M40,240 L550,40 L1060,240 L1060,600 L40,600 Z" fill="#B39668" stroke="#5A3D2A" stroke-width="8"/>'
       '<rect x="380" y="300" width="340" height="300" fill="#3A2A1E"/>' + ''.join(f'<path d="M{410+60*k},{580-38*j} q25,-14 50,0 q8,20 0,36 q-25,8 -50,0 q-8,-18 0,-36 z" fill="#D9C29A" stroke="#7A6040" stroke-width="2"/>' for j in range(6) for k in range(5)))
    sv("price_tag", 700, 300, f'<path d="M80,20 L680,20 L680,280 L80,280 L10,150 Z" fill="#FFF8EC" stroke="{ESP}" stroke-width="6"/><circle cx="70" cy="150" r="18" fill="none" stroke="{ESP}" stroke-width="5"/>')
    sv("arrow_curve", 900, 300, f'<path d="M40,250 C250,20 600,20 820,200" stroke="{TERRA}" stroke-width="14" fill="none" stroke-linecap="round"/><path d="M790,150 L860,230 L760,240 Z" fill="{TERRA}"/>')
    sv("arrow_curve_leaf", 900, 300, f'<path d="M40,250 C250,20 600,20 820,200" stroke="{LEAF}" stroke-width="14" fill="none" stroke-linecap="round"/><path d="M790,150 L860,230 L760,240 Z" fill="{LEAF}"/>')
    sv("underline", 700, 40, f'<path d="M10,25 C200,5 450,35 690,15" stroke="{TERRA}" stroke-width="12" fill="none" stroke-linecap="round"/>')
    sv("pill", 640, 110, f'<rect width="640" height="110" rx="55" fill="{ESP}"/>')
    sv("pill_terra", 640, 110, f'<rect width="640" height="110" rx="55" fill="{TERRA}"/>')
    sv("pill_leaf", 640, 110, f'<rect width="640" height="110" rx="55" fill="{LEAF}"/>')
    # mapas de pontos (terra real, global-land-mask)
    from global_land_mask import globe
    def dotmap(name, lon0, lon1, lat0, lat1, w, h, step, hi):
        img = np.zeros((h, w, 4), np.uint8)
        for la in np.arange(lat1, lat0, -step):
            for lo in np.arange(lon0, lon1, step):
                if globe.is_land(la, min(lo, 179.9)):
                    x = int((lo - lon0) / (lon1 - lon0) * w); y = int((lat1 - la) / (lat1 - lat0) * h)
                    col = (59, 100, 200, 255) if any(a <= lo <= b and c <= la <= d for a, b, c, d in hi) else (110, 150, 175, 255)
                    cv2.circle(img, (x, y), max(2, int(w / ((lon1 - lon0) / step) * .36)), col, -1, cv2.LINE_AA)
        cv2.imwrite(os.path.join(OUT, name + ".png"), img)
    # destaque: cinturão do café no Sudeste do Brasil e planalto central do Vietnã (aprox.)
    dotmap("world_coffee", -100, 135, -45, 45, 2000, 770, 1.6, [(-52, -39, -24, -14), (105, 110, 10, 16)])
    dotmap("brazil", -75, -33, -35, 6, 1000, 980, .7, [(-44.3, -43.6, -20.2, -19.6)])

if __name__ == "__main__":
    run(); print(len(os.listdir(OUT)), "camadas em", OUT)
