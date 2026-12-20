"""Camadas do EP003 (SAF) — direção "o quadro tático": giz sobre quadro-negro verde de vestiário.
Tudo original (SVG + texturas procedurais). Nenhum escudo, logo ou marca de clube: clubes aparecem só pelo nome."""
import os, subprocess, math
import numpy as np, cv2
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT = os.path.join(ROOT, "episodes/EP003-SAF/04_VISUALS/saf"); os.makedirs(OUT, exist_ok=True)
GIZ, AMA, VERM, VERDE, AZUL = "#F2EFE6", "#F2C94C", "#E06A5A", "#7FC8A0", "#8FB8DE"
ROUGH = '<filter id="r" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="4"/><feDisplacementMap in="SourceGraphic" scale="4"/></filter>'

def giz(img_bgra, seed=0, keep=0.78):
    """textura de giz: falhas e granulação no alfa"""
    h, w = img_bgra.shape[:2]; rng = np.random.default_rng(seed)
    n = rng.random((h, w)).astype(np.float32)
    low = cv2.resize(rng.random((h // 6 + 1, w // 6 + 1)).astype(np.float32), (w, h), interpolation=cv2.INTER_LINEAR)
    m = np.clip((n * .55 + low * .45 - (1 - keep)) / keep + .25, 0, 1)
    img_bgra[:, :, 3] = (img_bgra[:, :, 3].astype(np.float32) * m).astype(np.uint8); return img_bgra

def sv(name, w, h, body, chalk=True, seed=0):
    p = os.path.join(OUT, name + ".svg"); png = p[:-4] + ".png"
    open(p, "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><defs>{ROUGH}</defs><g filter="url(#r)">{body}</g></svg>')
    subprocess.run(["rsvg-convert", "-w", str(w), "-h", str(h), p, "-o", png], check=True); os.remove(p)
    if chalk:
        im = cv2.imread(png, cv2.IMREAD_UNCHANGED); cv2.imwrite(png, giz(im, seed))

def st(c=GIZ, w=7, fill="none"): return f'fill="{fill}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"'

def board(name, w, h, seed=1):
    """quadro-negro verde com manchas de giz apagado"""
    rng = np.random.default_rng(seed); img = np.empty((h, w, 3), np.float32); img[:] = (52, 70, 40)   # BGR ~ #284634
    low = cv2.resize(rng.normal(0, 1, (h // 90 + 2, w // 90 + 2)).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC)
    img += (low * 6)[:, :, None]; img += rng.normal(0, 2.2, (h, w, 1)).astype(np.float32)
    smear = np.zeros((h, w), np.float32)
    for _ in range(26):                                   # restos de giz apagado
        x, y = rng.integers(0, w), rng.integers(0, h); ax, ay = rng.integers(120, 420), rng.integers(20, 70)
        cv2.ellipse(smear, (int(x), int(y)), (int(ax), int(ay)), float(rng.uniform(-25, 25)), 0, 360, float(rng.uniform(.25, .6)), -1)
    smear = cv2.GaussianBlur(smear, (0, 0), 28)
    img += (smear * 26)[:, :, None]
    cv2.imwrite(os.path.join(OUT, name + ".png"), np.clip(img, 0, 255).astype(np.uint8))

def frame(name, w, h, t=46):
    """moldura de madeira do quadro"""
    img = np.zeros((h, w, 4), np.uint8); rng = np.random.default_rng(5)
    wood = np.empty((h, w, 3), np.float32); wood[:] = (48, 86, 132)
    stripes = cv2.resize(rng.normal(0, 1, (1, w // 4)).astype(np.float32), (w, h)); wood += (stripes * 10)[:, :, None]
    mask = np.zeros((h, w), np.uint8); mask[:t] = mask[-t:] = 255; mask[:, :t] = mask[:, -t:] = 255
    img[:, :, :3] = np.clip(wood, 0, 255).astype(np.uint8); img[:, :, 3] = mask
    cv2.rectangle(img, (t - 4, t - 4), (w - t + 3, h - t + 3), (30, 52, 80, 255), 6)
    cv2.rectangle(img, (0, h - t - 22), (w, h - t), (40, 70, 110, 255), -1)            # calha do giz
    cv2.imwrite(os.path.join(OUT, name + ".png"), img)

def icons():
    sv("ic_ball", 300, 300, f'<circle cx="150" cy="150" r="118" {st(w=9)}/><path d="M150 92 l52 38 -20 62 h-64 l-20 -62 z" {st(w=8)}/><path d="M150 92 V32 M202 130 L262 112 M182 192 L218 246 M118 192 L82 246 M98 130 L38 112" {st(w=7)}/>')
    sv("ic_shield", 300, 340, f'<path d="M150 20 L270 62 V150 C270 240 210 296 150 320 C90 296 30 240 30 150 V62 Z" {st(w=10)}/><path d="M150 80 V260 M70 150 H230" {st(w=6)}/>')
    sv("ic_assoc", 420, 320, f'<path d="M30 110 L210 30 L390 110 Z" {st(w=9)}/><path d="M60 110 V270 M140 110 V270 M280 110 V270 M360 110 V270 M30 290 H390" {st(w=9)}/>', seed=2)
    sv("ic_company", 360, 360, f'<rect x="60" y="70" width="240" height="260" {st(w=9)}/><path d="M60 330 H300 M110 120 h40 M210 120 h40 M110 180 h40 M210 180 h40 M110 240 h40 M210 240 h40" {st(w=8)}/><rect x="155" y="260" width="50" height="70" {st(w=7)}/><text x="180" y="52" font-family="Bitter" font-weight="800" font-size="46" text-anchor="middle" fill="{AMA}">S.A.</text>', seed=3)
    sv("ic_contract", 300, 380, f'<path d="M40 20 H210 L260 70 V360 H40 Z M210 20 V70 H260" {st(w=8)}/><path d="M80 120 H220 M80 170 H220 M80 220 H220 M80 270 H170" {st(w=6)}/><path d="M150 320 c20 -30 40 10 60 -10 s30 -20 40 0" {st(AMA, 6)}/>', seed=4)
    sv("ic_coins", 340, 300, ''.join(f'<ellipse cx="{95 + (i % 2) * 150}" cy="{250 - (i // 2) * 40}" rx="62" ry="20" {st(AMA, 8)}/>' for i in range(8)) + f'<text x="175" y="70" font-family="Bitter" font-weight="900" font-size="64" text-anchor="middle" fill="{AMA}">R$</text>', seed=5)
    sv("ic_gavel", 340, 320, f'<rect x="120" y="40" width="160" height="70" rx="12" transform="rotate(-30 200 75)" {st(w=9)}/><path d="M175 120 L70 250" {st(w=12)}/><path d="M40 290 H300" {st(w=10)}/><rect x="150" y="250" width="120" height="30" {st(w=8)}/>', seed=6)
    sv("ic_people", 420, 300, ''.join(f'<circle cx="{80 + i * 130}" cy="100" r="40" {st(w=8)}/><path d="M{20 + i * 130} 260 c0 -80 120 -80 120 0" {st(w=8)}/>' for i in range(3)), seed=7)
    sv("ic_ballot", 320, 320, f'<rect x="50" y="130" width="220" height="160" {st(w=9)}/><path d="M110 130 H210" {st(w=9)}/><rect x="120" y="30" width="80" height="110" {st(w=8)}/><path d="M138 70 l18 18 34 -40" {st(AMA, 8)}/>', seed=8)
    sv("ic_crown", 360, 260, f'<path d="M40 210 L60 70 L130 150 L180 40 L230 150 L300 70 L320 210 Z" {st(AMA, 10)}/><path d="M40 240 H320" {st(AMA, 10)}/>', seed=9)
    sv("ic_queue", 640, 260, ''.join(f'<circle cx="{70 + i * 120}" cy="80" r="32" {st(w=7)}/><path d="M{30 + i * 120} 220 c0 -70 80 -70 80 0" {st(w=7)}/>' for i in range(5)) + f'<path d="M20 245 H620" {st(w=6)}/>', seed=10)
    sv("ic_stadium", 520, 300, f'<ellipse cx="260" cy="170" rx="230" ry="110" {st(w=9)}/><ellipse cx="260" cy="175" rx="150" ry="62" {st(VERDE, 8)}/><path d="M260 113 V237 M110 175 H410" {st(VERDE, 5)}/><path d="M60 90 V40 M460 90 V40" {st(w=7)}/>', seed=11)
    sv("ic_scale", 380, 320, f'<path d="M190 40 V280 M110 290 H270 M60 90 H320" {st(w=9)}/><path d="M60 90 L20 180 H100 Z M320 90 L280 180 H360 Z" {st(w=7)}/>', seed=12)
    sv("ic_bag", 300, 340, f'<path d="M110 60 h80 l-20 40 h-40 z" {st(AMA, 8)}/><path d="M120 100 C20 140 20 320 150 320 C280 320 280 140 180 100 Z" {st(AMA, 9)}/><text x="150" y="250" font-family="Bitter" font-weight="900" font-size="70" text-anchor="middle" fill="{AMA}">$</text>', seed=13)
    sv("ic_chain", 420, 200, ''.join(f'<rect x="{20 + i * 95}" y="{60 if i % 2 else 50}" width="130" height="{80 if i % 2 else 100}" rx="40" {st(w=9)}/>' for i in range(4)), seed=14)
    sv("ic_lock", 260, 320, f'<rect x="40" y="140" width="180" height="150" rx="14" {st(w=9)}/><path d="M75 140 V95 a55 55 0 0 1 110 0 V140" {st(w=9)}/><circle cx="130" cy="210" r="18" {st(AMA, 7)}/>', seed=15)
    sv("ic_percent", 260, 260, f'<circle cx="70" cy="70" r="40" {st(AMA, 9)}/><circle cx="190" cy="190" r="40" {st(AMA, 9)}/><path d="M210 40 L50 220" {st(AMA, 10)}/>', seed=16)
    sv("ic_question", 220, 320, f'<path d="M50 100 a60 60 0 1 1 90 52 c-25 15 -30 30 -30 60" {st(AMA, 12)}/><circle cx="110" cy="275" r="10" fill="{AMA}" stroke="{AMA}" stroke-width="8"/>', seed=17)
    sv("ic_trophy", 300, 340, f'<path d="M80 40 H220 V120 a70 70 0 0 1 -140 0 Z" {st(AMA, 9)}/><path d="M80 70 H30 c0 60 30 80 60 80 M220 70 H270 c0 60 -30 80 -60 80 M150 190 V260 M90 300 H210 V260 H90 Z" {st(AMA, 8)}/>', seed=18)
    sv("arrow_r", 420, 120, f'<path d="M20 60 C140 40 260 80 380 58 M330 20 L392 58 L330 100" {st(w=9)}/>', seed=19)
    sv("arrow_r_y", 420, 120, f'<path d="M20 60 C140 40 260 80 380 58 M330 20 L392 58 L330 100" {st(AMA, 9)}/>', seed=20)
    sv("arrow_d", 120, 300, f'<path d="M60 20 C40 110 80 190 58 260 M20 210 L58 272 L100 210" {st(w=9)}/>', seed=21)
    sv("circle_mark", 520, 220, f'<ellipse cx="260" cy="110" rx="235" ry="88" {st(AMA, 8)}/>', seed=22)
    sv("underline", 700, 60, f'<path d="M20 35 C200 20 460 48 680 26" {st(AMA, 9)}/>', seed=23)
    sv("cross", 300, 300, f'<path d="M50 50 L250 250 M250 50 L50 250" {st(VERM, 14)}/>', seed=24)
    sv("check", 300, 240, f'<path d="M40 130 L120 200 L270 40" {st(VERDE, 14)}/>', seed=25)
    sv("xis_o", 900, 420, ''.join(f'<circle cx="{100 + i * 180}" cy="120" r="44" {st(w=7)}/>' for i in range(5)) + ''.join(f'<path d="M{70 + i * 180} 270 l60 60 M{130 + i * 180} 270 l-60 60" {st(AMA, 7)}/>' for i in range(5)) + f'<path d="M100 165 C200 230 400 200 640 290" {st(w=5)} stroke-dasharray="14 14"/>', seed=26)
    # balanço/ledger
    sv("ledger", 760, 520, f'<rect x="20" y="20" width="720" height="480" {st(w=8)}/><path d="M380 20 V500 M20 100 H740" {st(w=6)}/><text x="200" y="78" font-family="Bitter" font-weight="800" font-size="44" text-anchor="middle" fill="{GIZ}">TEM</text><text x="560" y="78" font-family="Bitter" font-weight="800" font-size="44" text-anchor="middle" fill="{VERM}">DEVE</text>' + ''.join(f'<path d="M60 {170 + i * 70} H{300 - (i * 37) % 90}" {st(w=6)}/><path d="M420 {170 + i * 70} H{700 - (i * 23) % 60}" {st(VERM, 6)}/>' for i in range(4)), seed=27)
    # pizzas de participação
    for big, col in [(90, AMA), (75, AMA), (70, AMA), (31, AMA)]:
        a = 2 * math.pi * big / 100; x1, y1 = 200 + 170 * math.sin(a), 200 - 170 * math.cos(a)
        large = 1 if big > 50 else 0
        sv(f"pie_{big}", 400, 400, f'<circle cx="200" cy="200" r="170" {st(w=9)}/><path d="M200 200 L200 30 A170 170 0 {large} 1 {x1:.1f} {y1:.1f} Z" fill="{col}" fill-opacity=".55" stroke="{col}" stroke-width="9"/>', seed=big)
    # linha da dívida (sobe) e régua do tempo
    sv("debt_curve", 900, 420, f'<path d="M30 390 H880 M30 390 V20" {st(w=7)}/><path d="M60 300 C250 290 380 250 520 200 S760 70 860 50" {st(VERM, 10)}/>', seed=31)
    sv("timeline", 1500, 160, f'<path d="M40 80 H1460" {st(w=8)}/>' + ''.join(f'<path d="M{140 + i * 300} 50 V110" {st(w=8)}/>' for i in range(5)), seed=32)
    sv("bar_frame", 1100, 520, f'<path d="M40 480 H1060 M40 480 V20" {st(w=7)}/>', seed=33)
    for n, hgt in [("bar_a", 400), ("bar_b", 280), ("bar_s", 120)]:
        sv(n, 160, 440, f'<rect x="20" y="{430 - hgt}" width="120" height="{hgt}" fill-opacity=".35" {st(w=8, fill=GIZ)}/>', seed=hgt)
    sv("bar_y", 160, 440, f'<rect x="20" y="40" width="120" height="390" fill-opacity=".45" {st(AMA, 8, fill=AMA)}/>', seed=41)
    sv("eraser_smudge", 900, 300, f'<rect x="20" y="40" width="860" height="220" rx="80" fill="{GIZ}" fill-opacity=".18" stroke="none"/>', seed=42)

if __name__ == "__main__":
    board("board", 1920, 1080); board("board_v", 1080, 1920, 2); frame("frame", 1920, 1080); frame("frame_v", 1080, 1920, 40)
    icons(); print("ok", len(os.listdir(OUT)))
