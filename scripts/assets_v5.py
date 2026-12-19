"""Camadas para o EP001 v5 (todas originais): cenários em profundidade, objetos com luz e sombra, texturas procedurais, mapa de pontos real."""
import os, sys, subprocess, random
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(__file__))
import brand as b
from brand import NAVY, GOLD, IVORY, SLATE, DEEP, RED, H, B, burger, coins, building, key, BUN_DEF

OUT = os.path.join(b.ROOT, "FACTORY/episodes/EP001-MCDONALDS/04_VISUALS/v5")
os.makedirs(OUT, exist_ok=True)
DEFS = BUN_DEF + b.COMMON_DEFS + """
<filter id="soft" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="18"/></filter>
<filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="10" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<linearGradient id="metal" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#5E6B7E"/><stop offset=".35" stop-color="#C9D2DE"/><stop offset=".55" stop-color="#8A97A8"/><stop offset="1" stop-color="#3B4656"/></linearGradient>
<linearGradient id="paper" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FBF8F1"/><stop offset="1" stop-color="#E7E1D3"/></linearGradient>
<linearGradient id="glass" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F7D27E"/><stop offset="1" stop-color="#B9772B"/></linearGradient>
<linearGradient id="skyn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#050913"/><stop offset=".6" stop-color="#121D33"/><stop offset="1" stop-color="#2A2A3A"/></linearGradient>
<linearGradient id="skyd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3B5A7A"/><stop offset=".55" stop-color="#E9B97A"/><stop offset="1" stop-color="#F4D9A8"/></linearGradient>
<linearGradient id="bp" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1F4E8C"/><stop offset="1" stop-color="#163A6B"/></linearGradient>
"""

def sv(name, w, h, body):
    p = os.path.join(OUT, name + ".svg")
    open(p, "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><defs>{DEFS}</defs>{body}</svg>')
    subprocess.run(["rsvg-convert", "-w", str(w), "-h", str(h), p, "-o", p[:-4] + ".png"], check=True); os.remove(p)

def save_np(name, img): cv2.imwrite(os.path.join(OUT, name + ".png"), img)

R = random.Random(5)

def skyline(w, h, n, hmin, hmax, col, win_p, win_col="#F2C46B"):
    s = ""; x = 0
    while x < w:
        bw = R.randint(70, 190); bh = R.randint(hmin, hmax)
        s += f'<rect x="{x}" y="{h-bh}" width="{bw}" height="{bh}" fill="{col}"/>'
        if R.random() < .3: s += f'<rect x="{x+bw/2-4}" y="{h-bh-40}" width="8" height="40" fill="{col}"/>'
        for wy in range(h - bh + 18, h - 10, 26):
            for wx in range(x + 10, x + bw - 14, 22):
                if R.random() < win_p: s += f'<rect x="{wx}" y="{wy}" width="10" height="13" fill="{win_col}" opacity="{R.uniform(.35,.95):.2f}"/>'
        x += bw + R.randint(0, 12)
    return s

def run():
    # ---------- NOITE NA CIDADE ----------
    sv("sky_night", 2600, 1500, '<rect width="2600" height="1500" fill="url(#skyn)"/>' +
       "".join(f'<circle cx="{R.randint(0,2600)}" cy="{R.randint(0,800)}" r="{R.choice([1,1,1.5,2])}" fill="#F4F1EA" opacity="{R.uniform(.2,.8):.2f}"/>' for _ in range(260)))
    sv("city_far", 2800, 900, skyline(2800, 900, 0, 260, 700, "#111A2C", .18))
    sv("city_mid", 2800, 1000, skyline(2800, 1000, 0, 380, 900, "#0A0F1B", .12, "#E8A84A"))
    street = (f'<rect width="2600" height="520" fill="#0B0F18"/><rect y="0" width="2600" height="90" fill="#1A2233"/>'
              + "".join(f'<rect x="{x}" y="300" width="140" height="14" fill="#D6A84B" opacity=".55"/>' for x in range(0, 2600, 280))
              + '<ellipse cx="1300" cy="140" rx="900" ry="60" fill="#D6A84B" opacity=".18" filter="url(#soft)"/>')
    sv("street", 2600, 520, street)
    rest = (f'<ellipse cx="450" cy="690" rx="430" ry="30" fill="#000" opacity=".6" filter="url(#soft)"/>'
            f'<rect x="60" y="170" width="780" height="510" rx="10" fill="#151C2B"/>'
            f'<rect x="40" y="130" width="820" height="90" rx="12" fill="{NAVY}" stroke="{GOLD}" stroke-width="6"/>'
            f'<text x="450" y="196" text-anchor="middle" style="{H};font-size:62px;letter-spacing:10px" fill="{GOLD}" filter="url(#glow)">LANCHES</text>'
            f'<rect x="110" y="270" width="680" height="330" fill="url(#glass)"/>'
            + "".join(f'<rect x="{110+i*170}" y="270" width="8" height="330" fill="#151C2B"/>' for i in range(1, 4))
            + "".join(f'<g transform="translate({170+i*150},520)"><circle cy="-60" r="22" fill="#3B2A1A" opacity=".55"/><path d="M-34,40 Q0,-40 34,40 Z" fill="#3B2A1A" opacity=".55"/></g>' for i in range(4))
            + f'<rect x="60" y="600" width="780" height="80" fill="#0F1521"/><rect x="400" y="470" width="100" height="210" fill="#2B2116" opacity=".8"/>'
            + '<rect x="110" y="270" width="680" height="40" fill="#FFF3D6" opacity=".25"/>')
    sv("restaurant", 900, 720, rest)
    people = "".join(f'<g transform="translate({x},{600-R.randint(0,40)}) scale({R.uniform(1.6,2.3):.2f})"><circle cy="-150" r="26" fill="#03060C"/><path d="M-42,30 L-34,-115 Q0,-140 34,-115 L42,30 Z" fill="#03060C"/><rect x="-30" y="25" width="22" height="120" fill="#03060C"/><rect x="8" y="25" width="22" height="120" fill="#03060C"/></g>'
                     for x in range(120, 2600, R.randint(380, 520)))
    sv("people", 2600, 900, people)
    bok = "".join(f'<circle cx="{R.randint(0,2600)}" cy="{R.randint(0,1500)}" r="{R.randint(20,90)}" fill="{R.choice([GOLD,"#F2C46B","#F4F1EA"])}" opacity="{R.uniform(.08,.3):.2f}"/>' for _ in range(60))
    sv("bokeh", 2600, 1500, f'<g filter="url(#soft)">{bok}</g>')
    sv("streak", 1800, 80, '<rect x="0" y="30" width="1800" height="10" rx="5" fill="#F2C46B" filter="url(#soft)"/><rect x="0" y="34" width="1800" height="3" fill="#FFF3D6"/>')
    # ---------- MESA DE INVESTIGAÇÃO ----------
    yy, xx = np.mgrid[0:1500, 0:2600].astype(np.float32)
    rng = np.random.default_rng(2); noise = cv2.GaussianBlur(rng.normal(0, 1, (1500, 2600)).astype(np.float32), (0, 0), 6)
    grain = np.sin(yy * 0.045 + 4 * noise + 0.6 * np.sin(xx * 0.004)) * 0.5 + 0.5
    base = np.stack([22 + 18 * grain, 34 + 24 * grain, 52 + 34 * grain], -1)       # BGR madeira escura
    light = np.exp(-(((xx - 1300) / 900) ** 2 + ((yy - 700) / 600) ** 2))
    desk = np.clip(base * (0.35 + 0.9 * light[..., None]), 0, 255).astype(np.uint8); save_np("desk", desk)
    doc = (f'<rect x="40" y="50" width="820" height="1060" fill="#000" opacity=".55" filter="url(#soft)"/>'
           f'<rect x="20" y="20" width="820" height="1060" fill="url(#paper)"/>'
           f'<text x="90" y="140" style="{H};font-size:64px" fill="#1B2233">FORM 10-K</text>'
           f'<text x="92" y="190" style="{B};font-size:28px" fill="#6B7280">Annual report · fiscal year 2025</text>'
           + "".join(f'<rect x="90" y="{250+i*44}" width="{680-(i*37)%260}" height="12" rx="6" fill="#C9CED6"/>' for i in range(10))
           + f'<text x="90" y="740" style="{B};font-weight:700;font-size:32px" fill="#1B2233">Revenues from franchised restaurants</text>'
           + f'<text x="90" y="800" style="{B};font-size:30px" fill="#1B2233">Rents</text><text x="760" y="800" text-anchor="end" style="{B};font-size:30px" fill="#1B2233">10,442</text>'
           + f'<text x="90" y="850" style="{B};font-size:30px" fill="#1B2233">Royalties</text><text x="760" y="850" text-anchor="end" style="{B};font-size:30px" fill="#1B2233">6,018</text>'
           + f'<text x="90" y="900" style="{B};font-size:30px" fill="#1B2233">Initial fees</text><text x="760" y="900" text-anchor="end" style="{B};font-size:30px" fill="#1B2233">88</text>'
           + f'<line x1="90" y1="925" x2="760" y2="925" stroke="#1B2233" stroke-width="2"/><text x="90" y="970" style="{B};font-weight:700;font-size:30px" fill="#1B2233">Total</text><text x="760" y="970" text-anchor="end" style="{B};font-weight:700;font-size:30px" fill="#1B2233">16,548</text>'
           + f'<text x="90" y="1050" style="{B};font-size:22px" fill="#6B7280">em US$ milhões · página da nota "Franchise Arrangements"</text>')
    sv("doc10k", 880, 1120, doc)
    sv("marker", 760, 70, f'<rect x="10" y="10" width="740" height="50" rx="8" fill="{GOLD}" opacity=".45"/>')
    sv("lamp", 1800, 1800, f'<circle cx="900" cy="900" r="700" fill="#F2C46B" opacity=".22" filter="url(#soft)"/><circle cx="900" cy="900" r="380" fill="#FFE2A6" opacity=".18" filter="url(#soft)"/>')
    sv("pen", 700, 80, f'<rect x="20" y="25" width="600" height="30" rx="15" fill="#151C2B"/><rect x="560" y="25" width="70" height="30" fill="{GOLD}"/><path d="M630,25 L690,40 L630,55 Z" fill="#B9BEC8"/>')
    # ---------- ANOS 1950 ----------
    sv("desert_sky", 2600, 1500, '<rect width="2600" height="1500" fill="url(#skyd)"/><circle cx="1650" cy="820" r="170" fill="#FFF1C9" opacity=".9" filter="url(#soft)"/><circle cx="1650" cy="820" r="110" fill="#FFF6DD"/>')
    m = "M0,500 " + " ".join(f"L{x},{R.randint(170,360)}" for x in range(0, 2700, 140)) + " L2600,500 Z"
    sv("mountains", 2600, 500, f'<path d="{m}" fill="#8A5E4A" opacity=".75"/>')
    sv("ground50", 2600, 700, f'<rect width="2600" height="700" fill="#C98F5A"/><rect y="0" width="2600" height="40" fill="#D9A673"/><path d="M1100,0 L1500,0 L2300,700 L300,700 Z" fill="#6E655E"/>'
       + "".join(f'<rect x="{1290-i*0}" y="{60+i*120}" width="{20+i*8}" height="{40+i*12}" fill="#F4E3B8" transform="translate({-i*4},0)"/>' for i in range(5)))
    stand = (f'<ellipse cx="500" cy="770" rx="470" ry="30" fill="#000" opacity=".45" filter="url(#soft)"/>'
             f'<rect x="140" y="420" width="720" height="340" fill="#F3E7D0"/><rect x="140" y="400" width="720" height="50" fill="#C2473A"/>'
             + "".join(f'<rect x="{140+i*90}" y="400" width="45" height="50" fill="#F3E7D0"/>' for i in range(8))
             + f'<rect x="200" y="500" width="600" height="190" fill="#7FA8B8" opacity=".85"/>'
             + "".join(f'<rect x="{200+i*150}" y="500" width="6" height="190" fill="#F3E7D0"/>' for i in range(1, 4))
             + f'<rect x="460" y="60" width="16" height="340" fill="#5B5B5B"/><rect x="250" y="60" width="440" height="170" rx="18" fill="{NAVY}" stroke="{GOLD}" stroke-width="8"/>'
             + "".join(f'<circle cx="{272+i*36}" cy="76" r="7" fill="#FFE2A6"/><circle cx="{272+i*36}" cy="214" r="7" fill="#FFE2A6"/>' for i in range(12))
             + f'<text x="470" y="175" text-anchor="middle" style="{H};font-size:76px;letter-spacing:6px" fill="#FFE2A6">DRIVE-IN</text>')
    sv("drivein", 1000, 800, stand)
    palm = ('<path d="M190,880 Q205,500 215,200" stroke="#3A2A20" stroke-width="26" fill="none"/>'
            + "".join(f'<path d="M215,200 Q{215+dx*0.6},{200-60} {215+dx},{200+dy}" stroke="#3E5A33" stroke-width="22" fill="none" stroke-linecap="round"/>' for dx, dy in [(-180, 60), (-130, 130), (170, 70), (120, 140), (-60, 160), (40, 170)]))
    sv("palm", 420, 900, palm)
    mixer = (f'<ellipse cx="250" cy="880" rx="200" ry="22" fill="#000" opacity=".5" filter="url(#soft)"/>'
             f'<rect x="90" y="820" width="320" height="50" rx="14" fill="url(#metal)"/><rect x="215" y="260" width="70" height="570" rx="20" fill="url(#metal)"/>'
             f'<rect x="120" y="110" width="260" height="190" rx="60" fill="url(#metal)"/>'
             + "".join(f'<rect x="{150+i*70}" y="300" width="14" height="{230}" fill="#9AA5B4"/>' for i in range(3))
             + "".join(f'<g transform="translate({150+i*70},640)"><path d="M-36,-110 L36,-110 L28,60 L-28,60 Z" fill="url(#metal)" opacity=".95"/></g>' for i in range(3)))
    sv("mixer", 500, 920, mixer)
    sv("cup", 200, 340, f'<g transform="translate(100,220)">' + b.symbol(0, 0, 0.001) + f'<path d="M-50,-110 L50,-110 L38,90 L-38,90 Z" fill="{IVORY}"/><path d="M-54,-122 Q0,-185 54,-122 Z" fill="#F3D9E4"/><rect x="-56" y="-128" width="112" height="16" rx="7" fill="{GOLD}"/><rect x="10" y="-230" width="12" height="125" fill="{RED}" transform="rotate(12 16 -170)"/><path d="M-30,-100 L-24,80" stroke="#FFF" stroke-width="8" opacity=".5"/></g>')
    # ---------- OBJETOS ----------
    sv("burger", 760, 620, burger(380, 330, 320))
    sv("coins", 700, 700, coins(350, 560, 9, 160))
    sv("coins_few", 700, 300, coins(240, 220, 1, 120) + coins(470, 230, 2, 120))
    sv("key", 700, 400, key(200, 200, 260, -20))
    sv("building", 600, 560, building(300, 330, 230))
    sv("vault", 520, 520, f'<rect x="40" y="40" width="440" height="420" rx="34" fill="{DEEP}" stroke="{GOLD}" stroke-width="12"/><circle cx="260" cy="250" r="110" fill="none" stroke="{GOLD}" stroke-width="16"/><circle cx="260" cy="250" r="18" fill="{GOLD}"/>'
       + "".join(f'<line x1="260" y1="250" x2="{260+95*np.cos(a):.0f}" y2="{250+95*np.sin(a):.0f}" stroke="{GOLD}" stroke-width="10"/>' for a in np.linspace(0, 2*np.pi, 7)[:-1]))
    sv("register", 900, 760, f'<ellipse cx="450" cy="720" rx="420" ry="28" fill="#000" opacity=".5" filter="url(#soft)"/><rect x="80" y="330" width="740" height="380" rx="30" fill="#1B2638" stroke="{GOLD}" stroke-width="7"/>'
       f'<rect x="160" y="80" width="420" height="230" rx="20" fill="#0B1120" stroke="{SLATE}" stroke-width="6"/><text x="370" y="230" text-anchor="middle" style="{H};font-size:96px" fill="{GOLD}" filter="url(#glow)">R$ 0,00</text>'
       + "".join(f'<rect x="{600+(i%3)*66}" y="{100+(i//3)*62}" width="54" height="48" rx="8" fill="{SLATE}"/>' for i in range(9)) + f'<rect x="120" y="610" width="660" height="70" rx="10" fill="#0B1120"/><rect x="300" y="630" width="300" height="14" rx="7" fill="{GOLD}"/>')
    sv("receipt", 520, 900, f'<rect x="30" y="20" width="460" height="860" fill="url(#paper)"/>' + "".join(f'<rect x="80" y="{90+i*52}" width="{320-(i*53)%140}" height="14" rx="7" fill="#C9CED6"/>' for i in range(9))
       + f'<line x1="70" y1="620" x2="450" y2="620" stroke="#1B2233" stroke-width="3" stroke-dasharray="10 8"/><text x="80" y="700" style="{H};font-size:40px" fill="#1B2233">TOTAL DO DIA</text>'
       + "".join(f'<path d="M{30+i*46},880 l23,24 l23,-24" fill="url(#paper)"/>' for i in range(10)))
    sv("contract", 900, 1150, f'<rect x="40" y="50" width="800" height="1040" fill="#000" opacity=".5" filter="url(#soft)"/><rect x="20" y="20" width="800" height="1040" fill="url(#paper)"/>'
       f'<text x="420" y="140" text-anchor="middle" style="{H};font-size:70px" fill="#1B2233">CONTRATO</text>' + "".join(f'<rect x="90" y="{230+i*50}" width="{640-(i*41)%240}" height="13" rx="6" fill="#C9CED6"/>' for i in range(12))
       + f'<path d="M100,960 q60,-60 120,0 t120,0" stroke="#1B2233" stroke-width="5" fill="none"/>')
    sv("seal", 360, 360, f'<circle cx="180" cy="180" r="160" fill="{GOLD}"/><circle cx="180" cy="180" r="138" fill="none" stroke="{NAVY}" stroke-width="5" stroke-dasharray="10 8"/><text x="180" y="200" text-anchor="middle" style="{H};font-size:110px" fill="{NAVY}">20</text><text x="180" y="262" text-anchor="middle" style="{H};font-size:40px;letter-spacing:6px" fill="{NAVY}">ANOS</text>')
    sv("flask", 520, 640, f'<path d="M190,40 L330,40 L330,190 L470,520 Q490,600 420,600 L100,600 Q30,600 50,520 L190,190 Z" fill="#1B2638" stroke="{GOLD}" stroke-width="14" stroke-linejoin="round"/><path d="M92,430 L428,430 L462,560 Q470,585 440,585 L80,585 Q52,585 60,560 Z" fill="{GOLD}" opacity=".75"/>')
    sv("bubble", 60, 60, f'<circle cx="30" cy="30" r="20" fill="none" stroke="#FFE2A6" stroke-width="5"/>')
    sv("blueprint", 1400, 950, f'<rect width="1400" height="950" fill="url(#bp)"/>' + "".join(f'<line x1="{x}" y1="0" x2="{x}" y2="950" stroke="#FFFFFF" stroke-opacity=".08"/>' for x in range(0, 1400, 50)) + "".join(f'<line x1="0" y1="{y}" x2="1400" y2="{y}" stroke="#FFFFFF" stroke-opacity=".08"/>' for y in range(0, 950, 50))
       + '<path d="M250,700 L700,450 L1150,700 L700,920 Z" fill="none" stroke="#FFFFFF" stroke-width="6" stroke-dasharray="20 12"/><rect x="560" y="500" width="280" height="200" fill="none" stroke="#FFFFFF" stroke-width="6"/>'
       + f'<text x="700" y="200" text-anchor="middle" style="{H};font-size:56px" fill="#FFFFFF">TERRENO · LOTE 01</text><text x="700" y="260" text-anchor="middle" style="{B};font-size:30px" fill="#FFFFFF" opacity=".7">planta de implantação</text>')
    # asfalto (vista aérea)
    rng = np.random.default_rng(9); a = rng.normal(48, 9, (1500, 2600)).astype(np.float32); a = cv2.GaussianBlur(a, (0, 0), 1.2)
    asp = np.clip(np.stack([a + 6, a + 3, a], -1), 0, 255).astype(np.uint8)
    for x in range(200, 2400, 150): cv2.line(asp, (x, 250), (x, 520), (215, 230, 240), 6, cv2.LINE_AA); cv2.line(asp, (x, 980), (x, 1250), (215, 230, 240), 6, cv2.LINE_AA)
    cv2.rectangle(asp, (900, 560), (1700, 940), (80, 120, 140), -1); cv2.rectangle(asp, (900, 560), (1700, 940), (75, 168, 214), 10, cv2.LINE_AA)
    save_np("asphalt", asp)
    sv("shop_glow", 900, 900, f'<rect x="200" y="200" width="500" height="500" fill="#F2C46B" opacity=".5" filter="url(#soft)"/>')
    # corredor de shopping (perspectiva de um ponto)
    vp = (1300, 640)
    def quad(pts, fill, op=1): return f'<path d="M{pts[0][0]},{pts[0][1]} ' + " ".join(f"L{x},{y}" for x, y in pts[1:]) + f' Z" fill="{fill}" opacity="{op}"/>'
    cor = f'<rect width="2600" height="1300" fill="#0C1220"/>' + quad([(0, 1300), (2600, 1300), (1500, 760), (1100, 760)], "#1A2233") + quad([(0, 0), (2600, 0), (1500, 520), (1100, 520)], "#0A0F1A")
    for i in range(7):
        t0 = i / 7; t1 = (i + .8) / 7
        def lerp(p, q, t): return (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)
        L0, L1 = lerp((0, 120), (1100, 540), t0 ** 1.6), lerp((0, 120), (1100, 540), t1 ** 1.6); B0, B1 = lerp((0, 1180), (1100, 740), t0 ** 1.6), lerp((0, 1180), (1100, 740), t1 ** 1.6)
        cor += quad([L0, L1, B1, B0], "#F2C46B", .55 - i * .05) + quad([(L0[0], L0[1]), (L1[0], L1[1]), (L1[0], L1[1] + (B1[1] - L1[1]) * .18), (L0[0], L0[1] + (B0[1] - L0[1]) * .18)], NAVY)
        R0, R1 = (2600 - L0[0], L0[1]), (2600 - L1[0], L1[1]); RB0, RB1 = (2600 - B0[0], B0[1]), (2600 - B1[0], B1[1])
        cor += quad([R0, R1, RB1, RB0], "#F2C46B", .55 - i * .05) + quad([R0, R1, (R1[0], R1[1] + (RB1[1] - R1[1]) * .18), (R0[0], R0[1] + (RB0[1] - R0[1]) * .18)], NAVY)
    cor += "".join(f'<ellipse cx="1300" cy="{80+i*70}" rx="{600-i*80}" ry="10" fill="#FFF3D6" opacity=".35"/>' for i in range(6))
    sv("corridor", 2600, 1300, cor)
    # mapas de pontos reais (máscara de terra embutida no pacote global-land-mask)
    from global_land_mask import globe
    def dotmap(name, lat0, lat1, lon0, lon1, w, h, step, hl=None):
        lats = np.arange(lat1, lat0, -step); lons = np.arange(lon0, lon1, step)
        img = np.zeros((h, w, 4), np.uint8)
        for i, la in enumerate(lats):
            for j, lo in enumerate(lons):
                if globe.is_land(la, lo):
                    x = int((lo - lon0) / (lon1 - lon0) * w); y = int((lat1 - la) / (lat1 - lat0) * h)
                    on = hl(la, lo) if hl else True
                    col = (75, 168, 214, 255) if on else (139, 116, 100, 150)
                    cv2.circle(img, (x, y), max(2, int(step / (lon1 - lon0) * w * .32)), col, -1, cv2.LINE_AA)
        cv2.imwrite(os.path.join(OUT, name + ".png"), img)
    dotmap("world_dots", -58, 78, -170, 179.9, 2600, 1150, 1.6)
    latam = lambda la, lo: (la < 23 and lo < -33 and lo > -118) or (17 < la < 24 and -100 < lo < -60)
    dotmap("latam_dots", -56, 33, -120, -30, 1500, 1500, 1.0, latam)
    # gráficos (barras separadas para animar)
    for nm, col, w in [("bar_gold", GOLD, 1000), ("bar_slate", SLATE, 1000), ("bar_light", "#E9C77F", 1000), ("bar_ivory", IVORY, 1000)]:
        sv(nm, w, 90, f'<rect x="0" y="5" width="{w}" height="80" rx="8" fill="{col}"/>')
    for nm, col in [("vbar_gold", GOLD), ("vbar_light", "#E9C77F")]:
        sv(nm, 300, 1000, f'<rect x="0" y="0" width="300" height="1000" rx="12" fill="{col}"/>')
    sv("square_gold", 52, 52, f'<rect width="52" height="52" rx="8" fill="{GOLD}"/>'); sv("square_slate", 52, 52, f'<rect width="52" height="52" rx="8" fill="{SLATE}"/>')
    sv("line_gold", 1500, 12, f'<rect width="1500" height="12" rx="6" fill="{GOLD}"/>'); sv("line_slate", 1500, 8, f'<rect width="1500" height="8" rx="4" fill="{SLATE}"/>')
    sv("dot_gold", 60, 60, f'<circle cx="30" cy="30" r="26" fill="{GOLD}"/>')
    sv("arrow_r", 760, 90, f'<rect x="0" y="36" width="680" height="18" rx="9" fill="{GOLD}"/><path d="M660,5 L750,45 L660,85 Z" fill="{GOLD}"/>')
    sv("arrow_r_light", 760, 90, f'<rect x="0" y="36" width="680" height="18" rx="9" fill="#E9C77F"/><path d="M660,5 L750,45 L660,85 Z" fill="#E9C77F"/>')
    sv("strike", 760, 60, f'<rect x="0" y="20" width="760" height="20" rx="10" fill="{RED}" transform="rotate(-6 380 30)"/>')
    sv("panel", 1700, 260, f'<rect width="1700" height="260" rx="24" fill="{NAVY}" opacity=".86" stroke="{GOLD}" stroke-opacity=".5" stroke-width="3"/>')
    sv("card", 460, 520, f'<rect x="4" y="4" width="452" height="512" rx="24" fill="#1B2638" stroke="{GOLD}" stroke-opacity=".7" stroke-width="4"/>')
    sv("lower_third", 1000, 150, f'<rect width="1000" height="150" fill="{NAVY}" opacity=".9"/><rect width="12" height="150" fill="{GOLD}"/>')
    sv("glowdisc", 1400, 1400, f'<circle cx="700" cy="700" r="560" fill="{GOLD}" opacity=".35" filter="url(#soft)"/>')
    sv("eye", 900, 600, b.symbol(450, 300, 380, 22))
    sv("sweep", 600, 1400, f'<rect x="200" y="0" width="200" height="1400" fill="#FFF3D6" opacity=".35" filter="url(#soft)" transform="rotate(18 300 700)"/>')
    for i, (ic, lab) in enumerate([("menu", "cardápio curto"), ("line", "linha de montagem"), ("clock", "pronto em minutos")]): pass
    sv("ic_menu", 300, 300, f'<rect x="80" y="30" width="140" height="240" rx="14" fill="{IVORY}"/>' + "".join(f'<rect x="105" y="{70+i*45}" width="90" height="16" rx="8" fill="#C9CED6"/>' for i in range(4)))
    sv("ic_line", 300, 300, "".join(f'<rect x="{30+i*85}" y="110" width="70" height="70" rx="12" fill="{GOLD}"/>' for i in range(3)) + f'<rect x="20" y="200" width="260" height="12" rx="6" fill="{IVORY}"/>')
    sv("ic_clock", 300, 300, f'<circle cx="150" cy="150" r="110" fill="none" stroke="{GOLD}" stroke-width="16"/><line x1="150" y1="150" x2="150" y2="75" stroke="{IVORY}" stroke-width="14" stroke-linecap="round"/><line x1="150" y1="150" x2="205" y2="170" stroke="{IVORY}" stroke-width="14" stroke-linecap="round"/>')
    sv("ic_person", 300, 300, f'<circle cx="150" cy="95" r="55" fill="{GOLD}"/><path d="M60,270 Q150,120 240,270 Z" fill="{GOLD}"/>')
    sv("ic_bill", 300, 300, f'<rect x="70" y="30" width="160" height="240" rx="12" fill="{IVORY}"/>' + "".join(f'<rect x="95" y="{70+i*44}" width="110" height="14" rx="7" fill="#C9CED6"/>' for i in range(4)))
    sv("ic_tool", 300, 300, f'<g transform="rotate(35 150 150)"><rect x="132" y="90" width="36" height="190" rx="8" fill="{SLATE}"/><rect x="80" y="50" width="140" height="70" rx="12" fill="{GOLD}"/></g>')
    print("assets v5 ok")

if __name__ == "__main__":
    run()
