"""Camadas do EP004 (Pix) — direção "a sala de controle": linha de metrô num painel escuro, cronômetro, traço geométrico com brilho.
Tudo original (SVG + texturas procedurais). Nenhum logotipo (Pix, Banco Central, bancos): só ícones genéricos e texto."""
import os, subprocess
import numpy as np, cv2
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT = os.path.join(ROOT, "episodes/EP004-PIX/04_VISUALS/pix"); os.makedirs(OUT, exist_ok=True)
CIA, AMB, GELO, VERM, CINZA, FUNDO = "#2FD5C0", "#FFB547", "#EAF2F5", "#FF5D5D", "#7F93A3", "#0B1620"
GLOW = '<filter id="g" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'

def sv(name, w, h, body, glow=True):
    p = os.path.join(OUT, name + ".svg"); png = p[:-4] + ".png"
    g = 'filter="url(#g)"' if glow else ""
    open(p, "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><defs>{GLOW}</defs><g {g}>{body}</g></svg>')
    subprocess.run(["rsvg-convert", "-w", str(w), "-h", str(h), p, "-o", png], check=True); os.remove(p)

def st(c=GELO, w=7, fill="none"): return f'fill="{fill}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"'

def board(name, w, h, seed=1):
    """painel escuro com grade de pontos e brilho central"""
    rng = np.random.default_rng(seed); img = np.empty((h, w, 3), np.float32); img[:] = (32, 22, 11)          # BGR ~ #0B1620
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    r = np.sqrt(((xx - w / 2) / w) ** 2 + ((yy - h / 2) / h) ** 2)
    img += (np.clip(1 - r * 1.6, 0, 1) ** 2 * 22)[:, :, None] * np.array([1.0, .9, .55], np.float32)
    step = 48
    for y in range(step // 2, h, step):
        for x in range(step // 2, w, step): cv2.circle(img, (x, y), 2, (78, 62, 44), -1, cv2.LINE_AA)
    img += rng.normal(0, 1.6, (h, w, 1)).astype(np.float32)
    cv2.imwrite(os.path.join(OUT, name + ".png"), np.clip(img, 0, 255).astype(np.uint8))

def icons():
    sv("ic_phone", 220, 380, f'<rect x="30" y="20" width="160" height="340" rx="26" {st(w=9)}/><path d="M90 50 h40" {st(w=7)}/><rect x="52" y="90" width="116" height="200" rx="6" {st(CIA, 6)}/><circle cx="110" cy="320" r="12" {st(w=6)}/>')
    sv("ic_bank", 360, 320, f'<path d="M30 110 L180 30 L330 110 Z" {st(w=9)}/><path d="M70 120 V250 M140 120 V250 M220 120 V250 M290 120 V250 M30 280 H330" {st(w=9)}/>')
    sv("ic_bank_c", 360, 320, f'<path d="M30 110 L180 30 L330 110 Z" {st(CIA, 9)}/><path d="M70 120 V250 M140 120 V250 M220 120 V250 M290 120 V250 M30 280 H330" {st(CIA, 9)}/>')
    sv("ic_central", 420, 360, f'<path d="M110 120 a100 80 0 0 1 200 0" {st(AMB, 9)}/><path d="M210 40 V20" {st(AMB, 8)}/><path d="M50 130 H370" {st(w=9)}/><path d="M80 140 V290 M150 140 V290 M210 140 V290 M270 140 V290 M340 140 V290 M40 320 H380" {st(w=9)}/>')
    sv("ic_key", 380, 200, f'<circle cx="90" cy="100" r="60" {st(AMB, 10)}/><circle cx="90" cy="100" r="18" {st(AMB, 8)}/><path d="M150 100 H350 M300 100 V150 M260 100 V140" {st(AMB, 10)}/>')
    sv("ic_dir", 400, 380, ''.join(f'<rect x="{40 + i * 22}" y="{40 + i * 22}" width="260" height="280" rx="14" {st(CIA if i == 2 else GELO, 7, FUNDO)}/>' for i in range(3)) + f'<path d="M110 160 H260 M110 210 H260 M110 260 H210" {st(w=7)}/>')
    sv("ic_lock", 260, 320, f'<rect x="40" y="140" width="180" height="150" rx="14" {st(w=9)}/><path d="M75 140 V95 a55 55 0 0 1 110 0 V140" {st(w=9)}/><circle cx="130" cy="210" r="18" {st(AMB, 7)}/>')
    sv("ic_msg", 380, 280, f'<rect x="30" y="40" width="320" height="200" rx="16" {st(w=9)}/><path d="M30 60 L190 160 L350 60" {st(CIA, 8)}/>')
    sv("ic_server", 300, 380, ''.join(f'<rect x="40" y="{30 + i * 110}" width="220" height="90" rx="12" {st(w=8)}/><circle cx="80" cy="{75 + i * 110}" r="10" fill="{CIA}" stroke="{CIA}"/><path d="M130 {75 + i * 110} H220" {st(w=6)}/>' for i in range(3)))
    sv("ic_vault", 340, 340, f'<rect x="30" y="30" width="280" height="280" rx="24" {st(w=9)}/><circle cx="170" cy="170" r="80" {st(AMB, 9)}/><path d="M170 100 V240 M100 170 H240" {st(AMB, 7)}/><path d="M60 320 V300 M280 320 V300" {st(w=8)}/>')
    sv("ic_receipt", 280, 380, f'<path d="M30 20 H250 V350 l-30 -20 -30 20 -30 -20 -30 20 -30 -20 -30 20 -40 -20 Z" {st(w=8)}/><path d="M70 90 H210 M70 140 H210 M70 190 H170" {st(w=6)}/><path d="M80 260 l35 35 75 -80" {st(CIA, 10)}/>')
    sv("ic_clock", 340, 380, f'<circle cx="170" cy="210" r="140" {st(AMB, 10)}/><path d="M140 40 H200 M170 40 V70 M280 90 L305 65" {st(AMB, 9)}/><path d="M170 210 V120" {st(GELO, 10)}/>')
    sv("ic_shield", 300, 340, f'<path d="M150 20 L270 62 V150 C270 240 210 296 150 320 C90 296 30 240 30 150 V62 Z" {st(w=10)}/><path d="M100 170 l35 35 70 -80" {st(CIA, 10)}/>')
    sv("ic_alert", 360, 320, f'<path d="M180 30 L340 290 H20 Z" {st(VERM, 10)}/><path d="M180 120 V200" {st(VERM, 12)}/><circle cx="180" cy="245" r="9" fill="{VERM}" stroke="{VERM}" stroke-width="6"/>')
    sv("ic_coin", 280, 280, f'<circle cx="140" cy="140" r="110" {st(AMB, 10)}/><text x="140" y="172" font-family="DejaVu Sans Mono" font-weight="700" font-size="92" text-anchor="middle" fill="{AMB}">R$</text>')
    sv("ic_people", 420, 300, ''.join(f'<circle cx="{80 + i * 130}" cy="100" r="40" {st(w=8)}/><path d="M{20 + i * 130} 260 c0 -80 120 -80 120 0" {st(w=8)}/>' for i in range(3)))
    sv("ic_cell_new", 300, 380, f'<rect x="60" y="20" width="160" height="340" rx="26" {st(w=9)}/><rect x="82" y="90" width="116" height="200" rx="6" {st(w=6)}/><circle cx="235" cy="70" r="50" {st(AMB, 8, FUNDO)}/><text x="235" y="92" font-family="DejaVu Sans Mono" font-weight="700" font-size="60" text-anchor="middle" fill="{AMB}">?</text>')
    sv("check", 300, 240, f'<path d="M40 130 L120 200 L270 40" {st(CIA, 16)}/>')
    sv("cross", 300, 300, f'<path d="M50 50 L250 250 M250 50 L50 250" {st(VERM, 16)}/>')
    sv("ring", 240, 240, f'<circle cx="120" cy="120" r="96" {st(CIA, 10)}/>')
    sv("ring_a", 520, 220, f'<rect x="20" y="20" width="480" height="180" rx="90" {st(AMB, 8)}/>')
    sv("underline", 700, 40, f'<path d="M20 20 H680" {st(CIA, 8)}/>')
    sv("arrow_r", 420, 120, f'<path d="M20 60 H380 M330 20 L392 60 L330 100" {st(w=9)}/>')
    sv("arrow_r_c", 420, 120, f'<path d="M20 60 H380 M330 20 L392 60 L330 100" {st(CIA, 9)}/>')
    sv("arrow_d", 120, 300, f'<path d="M60 20 V260 M20 210 L60 272 L100 210" {st(w=9)}/>')
    sv("pulse", 120, 120, f'<circle cx="60" cy="60" r="26" fill="{CIA}" stroke="{GELO}" stroke-width="6"/>')
    sv("pulse_a", 120, 120, f'<circle cx="60" cy="60" r="26" fill="{AMB}" stroke="{GELO}" stroke-width="6"/>')
    # linha de metrô: trilho horizontal largo + estação
    sv("line_h", 1700, 60, f'<path d="M20 30 H1680" {st(CIA, 14)}/>')
    sv("line_h_dim", 1700, 60, f'<path d="M20 30 H1680" {st("#2A4250", 14)}/>', glow=False)
    sv("line_v", 60, 1300, f'<path d="M30 20 V1280" {st(CIA, 14)}/>')
    sv("line_v_dim", 60, 1300, f'<path d="M30 20 V1280" {st("#2A4250", 14)}/>', glow=False)
    sv("station", 120, 120, f'<circle cx="60" cy="60" r="34" fill="{FUNDO}" stroke="{GELO}" stroke-width="12"/>')
    sv("station_on", 120, 120, f'<circle cx="60" cy="60" r="34" fill="{CIA}" stroke="{GELO}" stroke-width="12"/>')
    # rede fechada (túnel) e livros-razão
    sv("tunnel", 1400, 260, f'<rect x="20" y="30" width="1360" height="200" rx="100" {st(CINZA, 6)}/><path d="M120 130 H1280" {st(CIA, 10)} stroke-dasharray="40 30"/>')
    for n, sign, col in [("ledger_minus", "−", VERM), ("ledger_plus", "+", CIA)]:
        sv(n, 520, 440, f'<rect x="20" y="20" width="480" height="400" rx="18" {st(w=8)}/><path d="M20 100 H500" {st(w=6)}/>' +
           ''.join(f'<path d="M60 {170 + i * 70} H{340 - (i * 53) % 120}" {st(CINZA, 6)}/>' for i in range(3)) +
           f'<text x="440" y="380" font-family="DejaVu Sans Mono" font-weight="700" font-size="110" text-anchor="middle" fill="{col}">{sign}</text>')
    # barras horizontais e moldura
    sv("bar_frame", 1300, 420, f'<path d="M40 20 V400 H1280" {st(CINZA, 6)}/>', glow=False)
    for n, wd, col in [("hbar_c", 1100, CIA), ("hbar_a", 1100, AMB), ("hbar_g", 1100, CINZA), ("hbar_r", 1100, VERM)]:
        sv(n, wd + 40, 110, f'<rect x="20" y="20" width="{wd}" height="70" rx="10" fill="{col}" fill-opacity=".85" stroke="none"/>', glow=False)
    sv("gauge", 700, 140, f'<rect x="20" y="30" width="660" height="80" rx="40" {st(CINZA, 6)}/>', glow=False)
    sv("gauge_fill", 700, 140, f'<rect x="28" y="38" width="644" height="64" rx="32" fill="{CIA}" stroke="none"/>')
    sv("gauge_red", 700, 140, f'<rect x="28" y="38" width="644" height="64" rx="32" fill="{VERM}" stroke="none"/>')
    sv("panel", 900, 520, f'<rect x="20" y="20" width="860" height="480" rx="26" fill-opacity=".9" {st("#2A4250", 5, "#10212D")}/>', glow=False)
    sv("panel_v", 900, 1100, f'<rect x="20" y="20" width="860" height="1060" rx="30" fill-opacity=".9" {st("#2A4250", 5, "#10212D")}/>', glow=False)
    sv("dots_people", 1000, 140, ''.join(f'<circle cx="{40 + i * 92}" cy="70" r="30" fill="{CIA if i < 9 else "#2A4250"}" stroke="none"/>' for i in range(10)), glow=False)

if __name__ == "__main__":
    board("board", 1920, 1080); board("board_v", 1080, 1920, 2)
    icons(); print("ok", len(os.listdir(OUT)))
