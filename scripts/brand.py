"""Gera branding, thumbnails, gráficos e modelos do canal Por Trás de Tudo (SVG -> PNG/PDF via rsvg-convert)."""
import os, subprocess, math

ROOT = "/home/claude/POR-TRAS-DE-TUDO"
NAVY, GOLD, IVORY, SLATE, DEEP, RED = "#101827", "#D6A84B", "#F4F1EA", "#64748B", "#1B2638", "#C2473A"
H = "font-family:Montserrat;font-weight:800"
B = "font-family:Inter"

def save(path, w, h, body, defs="", png=True, bg=None):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    bgrect = f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ""
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
           f'<defs>{COMMON_DEFS}{defs}</defs>{bgrect}{body}</svg>')
    with open(full, "w", encoding="utf-8") as f:
        f.write(svg)
    if png:
        subprocess.run(["rsvg-convert", "-w", str(w), "-h", str(h), full, "-o", full[:-4] + ".png"], check=True)
    return full

COMMON_DEFS = f"""
<radialGradient id="vignette" cx="50%" cy="45%" r="75%"><stop offset="0" stop-color="#1E2B42"/><stop offset="0.6" stop-color="{NAVY}"/><stop offset="1" stop-color="#070B14"/></radialGradient>
<radialGradient id="goldglow" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="{GOLD}" stop-opacity="0.55"/><stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></radialGradient>
<linearGradient id="goldgrad" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F0CF83"/><stop offset="0.5" stop-color="{GOLD}"/><stop offset="1" stop-color="#9C7428"/></linearGradient>
<radialGradient id="iris" cx="40%" cy="38%" r="70%"><stop offset="0" stop-color="#2A3A55"/><stop offset="1" stop-color="{NAVY}"/></radialGradient>
"""

def symbol(cx, cy, s, sw=None):
    """Símbolo: olho/lente com arco de luz dourado. s = meia-largura."""
    sw = sw or max(2, s * 0.06)
    return f"""<g transform="translate({cx},{cy}) scale({s})">
<path d="M-1,0 Q0,-0.66 1,0 Q0,0.66 -1,0 Z" fill="none" stroke="url(#goldgrad)" stroke-width="{sw/s}" stroke-linejoin="round"/>
<circle r="0.36" fill="url(#iris)" stroke="{GOLD}" stroke-width="{sw*0.7/s}"/>
<circle r="0.25" fill="none" stroke="{SLATE}" stroke-width="{sw*0.35/s}" stroke-dasharray="{0.04} {0.035}"/>
<circle r="0.13" fill="{NAVY}" stroke="{IVORY}" stroke-opacity="0.35" stroke-width="{sw*0.25/s}"/>
<path d="M-0.30,-0.18 A0.35,0.35 0 0 1 0.12,-0.33" fill="none" stroke="{GOLD}" stroke-width="{sw*0.9/s}" stroke-linecap="round"/>
<circle cx="-0.05" cy="-0.06" r="0.035" fill="{IVORY}"/>
</g>"""

def wordmark(x, y, size, anchor="start"):
    return (f'<text x="{x}" y="{y}" style="{H};font-size:{size}px;letter-spacing:{size*0.04}px" fill="{IVORY}" text-anchor="{anchor}">POR TRÁS</text>'
            f'<text x="{x}" y="{y+size*1.02}" style="{H};font-size:{size}px;letter-spacing:{size*0.04}px" fill="{GOLD}" text-anchor="{anchor}">DE TUDO</text>')

# ---------------- 01-BRANDING ----------------
def branding():
    # Logo principal (fundo transparente e fundo escuro)
    body = symbol(260, 300, 200) + wordmark(520, 280, 120)
    save("01-BRANDING/logo/logo-principal-transparente.svg", 1600, 600, body)
    save("01-BRANDING/logo/logo-principal-fundo-escuro.svg", 1600, 600, body, bg=NAVY)
    # Logo vertical
    save("01-BRANDING/logo/logo-vertical.svg", 1000, 1000, symbol(500, 330, 260) + wordmark(500, 680, 110, "middle"), bg=NAVY)
    # Reduzido
    red = symbol(180, 200, 140) + f'<text x="360" y="245" style="{H};font-size:130px;letter-spacing:10px" fill="{IVORY}">PT<tspan fill="{GOLD}">DT</tspan></text>'
    save("01-BRANDING/logo/logo-reduzido.svg", 900, 400, red)
    save("01-BRANDING/logo/simbolo.svg", 600, 600, symbol(300, 300, 260))
    # Marca d'água para vídeo
    save("01-BRANDING/logo/marca-dagua-video.svg", 360, 140,
         f'<g opacity="0.75">{symbol(70,70,55)}<text x="140" y="92" style="{H};font-size:58px;letter-spacing:4px" fill="{IVORY}">PT<tspan fill="{GOLD}">DT</tspan></text></g>')
    # Avatar 800x800
    av = (f'<rect width="800" height="800" fill="url(#vignette)"/>'
          f'<circle cx="400" cy="400" r="330" fill="url(#goldglow)" opacity="0.35"/>' + symbol(400, 400, 270, 15))
    save("01-BRANDING/avatar-youtube-800x800.svg", 800, 800, av)
    # Banner 2560x1440 (área segura 1546x423 centralizada: x 507..2053, y 508..931)
    lines = "".join(f'<line x1="{x}" y1="0" x2="{x-500}" y2="1440" stroke="{GOLD}" stroke-opacity="0.06" stroke-width="2"/>' for x in range(0, 3200, 120))
    ban = (f'<rect width="2560" height="1440" fill="url(#vignette)"/>{lines}'
           f'<ellipse cx="1280" cy="720" rx="900" ry="260" fill="url(#goldglow)" opacity="0.25"/>'
           + symbol(800, 710, 210, 14) + wordmark(1080, 690, 124) +
           f'<text x="1083" y="880" style="{B};font-weight:500;font-size:34px;letter-spacing:4px" fill="{SLATE}">O QUE EXISTE POR TRÁS DAS COISAS</text>')
    save("01-BRANDING/banner-youtube-2560x1440.svg", 2560, 1440, ban)
    guide = ban + (f'<rect x="507" y="508" width="1546" height="423" fill="none" stroke="#ff3b3b" stroke-width="4" stroke-dasharray="20 12"/>'
                   f'<text x="517" y="498" style="{B};font-size:30px" fill="#ff3b3b">área segura (todos os dispositivos) 1546×423</text>'
                   f'<rect x="0" y="508" width="2560" height="423" fill="none" stroke="#ffb03b" stroke-width="3" stroke-dasharray="8 10"/>'
                   f'<text x="20" y="955" style="{B};font-size:28px" fill="#ffb03b">área visível em desktop 2560×423</text>')
    save("01-BRANDING/banner-youtube-guia-area-segura.svg", 2560, 1440, guide)

# ---------------- Ilustrações originais ----------------
def burger(cx, cy, s, dim=1.0):
    """Hambúrguer genérico em formas simples (ilustração própria). s ~ meia-largura."""
    g = f'<g transform="translate({cx},{cy}) scale({s/100})" opacity="{dim}">'
    g += '<ellipse cx="0" cy="96" rx="120" ry="18" fill="#000" opacity="0.45"/>'
    g += '<path d="M-100,55 Q-100,88 -70,88 L70,88 Q100,88 100,55 Z" fill="#B87A35"/>'           # pão de baixo
    g += '<rect x="-104" y="18" width="208" height="38" rx="18" fill="#4A2A18"/>'              # carne
    g += '<path d="M-104,22 L-70,22 L-55,44 L-40,22 L104,22 L104,14 L-104,14 Z" fill="#F2B632"/>'  # queijo
    wave = "M-112,10 " + " ".join(f"Q{-112+14*i+7},{-4 if i%2 else 22} {-112+14*(i+1)},10" for i in range(16))
    g += f'<path d="{wave} L112,2 L-112,2 Z" fill="#5E9B3A"/>'                                  # alface
    g += '<path d="M-106,4 Q-106,-92 0,-92 Q106,-92 106,4 Z" fill="url(#bun)"/>'                # pão de cima
    for x, y in [(-50,-55),(-15,-72),(25,-60),(60,-40),(-70,-30),(5,-40),(40,-78),(-35,-25)]:
        g += f'<ellipse cx="{x}" cy="{y}" rx="7" ry="4" fill="#F7E7C4" transform="rotate({(x*7)%40-20} {x} {y})"/>'
    g += '<path d="M-80,-40 Q-60,-80 -10,-84" stroke="#FFF2D6" stroke-opacity="0.45" stroke-width="7" fill="none" stroke-linecap="round"/>'
    return g + "</g>"

BUN_DEF = '<radialGradient id="bun" cx="35%" cy="30%" r="80%"><stop offset="0" stop-color="#E9A95A"/><stop offset="1" stop-color="#9A5A22"/></radialGradient>'

def coins(cx, cy, n, r=60):
    g = ""
    for i in range(n):
        y = cy - i * r * 0.28
        g += (f'<ellipse cx="{cx}" cy="{y+r*0.12}" rx="{r}" ry="{r*0.32}" fill="#8A6420"/>'
              f'<ellipse cx="{cx}" cy="{y}" rx="{r}" ry="{r*0.32}" fill="url(#goldgrad)" stroke="#7A5A1C" stroke-width="2"/>')
    top = cy - (n - 1) * r * 0.28
    g += f'<text x="{cx}" y="{top+r*0.13}" text-anchor="middle" style="{H};font-size:{r*0.42}px" fill="#7A5A1C">$</text>'
    return g

def building(cx, cy, s):
    g = f'<g transform="translate({cx},{cy}) scale({s/100})">'
    g += '<ellipse cx="0" cy="102" rx="130" ry="16" fill="#000" opacity="0.45"/>'
    g += f'<rect x="-90" y="-60" width="180" height="160" fill="{DEEP}" stroke="{GOLD}" stroke-width="5"/>'
    g += f'<path d="M-110,-58 L0,-130 L110,-58 Z" fill="{DEEP}" stroke="{GOLD}" stroke-width="5" stroke-linejoin="round"/>'
    for x in (-60, -10, 40):
        for y in (-35, 15):
            g += f'<rect x="{x}" y="{y}" width="22" height="28" fill="{GOLD}" opacity="0.85"/>'
    g += f'<rect x="-18" y="55" width="36" height="45" fill="{GOLD}"/>'
    return g + "</g>"

def key(cx, cy, s, rot=-30):
    return (f'<g transform="translate({cx},{cy}) rotate({rot}) scale({s/100})">'
            f'<circle r="38" fill="none" stroke="url(#goldgrad)" stroke-width="16"/>'
            f'<rect x="34" y="-8" width="120" height="16" rx="6" fill="url(#goldgrad)"/>'
            f'<rect x="120" y="0" width="14" height="34" fill="url(#goldgrad)"/><rect x="96" y="0" width="12" height="24" fill="url(#goldgrad)"/></g>')

def series_tag(x, y, text):
    w = len(text) * 17 + 40
    return (f'<rect x="{x}" y="{y}" width="{w}" height="46" rx="6" fill="{GOLD}"/>'
            f'<text x="{x+20}" y="{y+32}" style="{H};font-size:24px;letter-spacing:2px" fill="{NAVY}">{text}</text>')

def wm_small(x, y):
    return f'<g opacity="0.9">{symbol(x, y, 34, 4)}</g>'

# ---------------- 04-THUMBNAILS ----------------
def thumbs():
    d = BUN_DEF
    # Modelo genérico
    tpl = (f'<rect width="1280" height="720" fill="url(#vignette)"/>'
           f'<circle cx="930" cy="380" r="330" fill="url(#goldglow)" opacity="0.6"/>'
           f'<rect x="700" y="130" width="460" height="460" fill="none" stroke="{SLATE}" stroke-width="3" stroke-dasharray="14 10"/>'
           f'<text x="930" y="370" text-anchor="middle" style="{B};font-size:30px" fill="{SLATE}">OBJETO-HERÓI</text>'
           f'<text x="930" y="410" text-anchor="middle" style="{B};font-size:22px" fill="{SLATE}">(foto recortada ou ilustração, luz lateral)</text>'
           + series_tag(60, 60, "O NEGÓCIO POR TRÁS") +
           f'<text x="60" y="330" style="{H};font-size:118px" fill="{IVORY}">ATÉ 4</text>'
           f'<text x="60" y="455" style="{H};font-size:118px" fill="{GOLD}">PALAVRAS</text>'
           f'<rect x="1080" y="640" width="180" height="62" fill="none" stroke="#ff3b3b" stroke-width="2" stroke-dasharray="8 6"/>'
           f'<text x="1170" y="680" text-anchor="middle" style="{B};font-size:18px" fill="#ff3b3b">livre (duração)</text>'
           + wm_small(1200, 70))
    save("04-THUMBNAILS/modelo-thumbnail-1280x720.svg", 1280, 720, tpl, d)

    # A — Clássico: texto à esquerda, hambúrguer sobre pilha de moedas à direita
    a = (f'<rect width="1280" height="720" fill="url(#vignette)"/>'
         f'<circle cx="920" cy="400" r="380" fill="url(#goldglow)" opacity="0.75"/>'
         + coins(820, 640, 6, 62) + coins(1185, 650, 8, 58) + burger(1010, 380, 175) +
         f'<text x="60" y="260" style="{H};font-size:100px" fill="{IVORY}">O SEGREDO</text>'
         f'<text x="60" y="370" style="{H};font-size:100px" fill="{IVORY}">DO</text>'
         f'<text x="60" y="500" style="{H};font-size:92px" fill="{GOLD}">McDONALD’S</text>'
         + wm_small(1215, 65))
    save("04-THUMBNAILS/video01-conceito-A-segredo.svg", 1280, 720, a, d)

    # B — Contraste: hambúrguer apagado x imóvel iluminado
    b = (f'<rect width="1280" height="720" fill="url(#vignette)"/>'
         f'<rect x="0" y="0" width="560" height="720" fill="#05080F" opacity="0.55"/>'
         f'<circle cx="930" cy="360" r="360" fill="url(#goldglow)" opacity="0.8"/>'
         + burger(280, 300, 170, 0.55) +
         f'<line x1="150" y1="170" x2="410" y2="430" stroke="{RED}" stroke-width="22" stroke-linecap="round"/>'
         f'<path d="M490,320 L640,320" stroke="{GOLD}" stroke-width="16" stroke-linecap="round"/><path d="M620,290 L660,320 L620,350" fill="none" stroke="{GOLD}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/>'
         + building(930, 310, 190) + key(1120, 470, 70) +
         f'<text x="640" y="640" text-anchor="middle" style="{H};font-size:92px" fill="{IVORY}">NÃO É O <tspan fill="{GOLD}">LANCHE</tspan></text>'
         + wm_small(1215, 65))
    save("04-THUMBNAILS/video01-conceito-B-nao-e-o-lanche.svg", 1280, 720, b, d)

    # C — Dado: número gigante + barra
    c = (f'<rect width="1280" height="720" fill="url(#vignette)"/>'
         f'<circle cx="380" cy="360" r="380" fill="url(#goldglow)" opacity="0.55"/>'
         f'<text x="70" y="400" style="{H};font-size:300px;letter-spacing:-6px" fill="url(#goldgrad)">63%</text>'
         f'<text x="80" y="510" style="{H};font-size:88px" fill="{IVORY}">É ALUGUEL</text>'
         f'<text x="82" y="575" style="{B};font-weight:600;font-size:32px" fill="{SLATE}">receita das franquias · 2025</text>'
         + burger(1000, 330, 165) +
         f'<g transform="translate(1000,520) rotate(-8)"><rect x="-150" y="-40" width="300" height="80" rx="10" fill="{IVORY}"/>'
         f'<circle cx="-118" cy="0" r="11" fill="{NAVY}"/><text x="18" y="18" text-anchor="middle" style="{H};font-size:46px" fill="{NAVY}">ALUGUEL</text></g>'
         + wm_small(1215, 65))
    save("04-THUMBNAILS/video01-conceito-C-63-porcento.svg", 1280, 720, c, d)

# ---------------- 06-SHORTS modelo de legenda + capas ----------------
def shorts():
    zone = (f'<rect x="90" y="300" width="900" height="1200" fill="none" stroke="#ff3b3b" stroke-width="3" stroke-dasharray="16 10"/>'
            f'<text x="100" y="290" style="{B};font-size:28px" fill="#ff3b3b">zona segura de texto</text>'
            f'<rect x="960" y="900" width="120" height="700" fill="#ff3b3b" opacity="0.12"/>'
            f'<text x="1020" y="1650" text-anchor="middle" style="{B};font-size:22px" fill="#ff3b3b">botões</text>')
    cap = (f'<rect width="1080" height="1920" fill="url(#vignette)"/>'
           f'<rect x="90" y="560" width="900" height="560" rx="24" fill="{DEEP}" stroke="{SLATE}" stroke-width="2" stroke-dasharray="12 10"/>'
           f'<text x="540" y="850" text-anchor="middle" style="{B};font-size:36px" fill="{SLATE}">IMAGEM / VÍDEO</text>'
           f'<text x="540" y="1290" text-anchor="middle" style="{H};font-size:96px;paint-order:stroke;stroke:{NAVY};stroke-width:14px" fill="{IVORY}">QUASE <tspan fill="{GOLD}">2/3</tspan></text>'
           f'<text x="540" y="1400" text-anchor="middle" style="{H};font-size:96px;paint-order:stroke;stroke:{NAVY};stroke-width:14px" fill="{IVORY}">É ALUGUEL</text>'
           f'<text x="540" y="420" text-anchor="middle" style="{H};font-size:40px;letter-spacing:4px" fill="{GOLD}">POR TRÁS DE TUDO</text>'
           + symbol(540, 1700, 70, 6))
    save("06-SHORTS/modelo-legenda-shorts-1080x1920.svg", 1080, 1920, cap + zone, BUN_DEF)
    save("06-SHORTS/modelo-legenda-shorts-limpo-1080x1920.svg", 1080, 1920, cap, BUN_DEF)
    covers = [("short01", "O McDONALD’S", "NÃO VIVE DE", "LANCHE", burger(540, 900, 260)),
              ("short02", "1961:", "US$ 2,7 MI", "PELO NOME", key(470, 900, 230, -20)),
              ("short03", "QUEM MANDA", "NO McDONALD’S", "DO BRASIL?", building(540, 920, 250))]
    for name, l1, l2, l3, art in covers:
        body = (f'<rect width="1080" height="1920" fill="url(#vignette)"/><circle cx="540" cy="900" r="460" fill="url(#goldglow)" opacity="0.6"/>{art}'
                f'<text x="540" y="380" text-anchor="middle" style="{H};font-size:100px" fill="{IVORY}">{l1}</text>'
                f'<text x="540" y="1380" text-anchor="middle" style="{H};font-size:92px" fill="{IVORY}">{l2}</text>'
                f'<text x="540" y="1490" text-anchor="middle" style="{H};font-size:110px" fill="{GOLD}">{l3}</text>'
                + symbol(540, 1700, 60, 5))
        save(f"06-SHORTS/{name}/capa-{name}-1080x1920.svg", 1080, 1920, body, BUN_DEF)
        clean = (f'<rect width="1080" height="1920" fill="url(#vignette)"/><circle cx="540" cy="900" r="460" fill="url(#goldglow)" opacity="0.6"/>{art}'
                 + symbol(540, 300, 60, 5) + f'<text x="540" y="420" text-anchor="middle" style="{H};font-size:40px;letter-spacing:4px" fill="{GOLD}">POR TRÁS DE TUDO</text>')
        save(f"06-SHORTS/{name}/_capa-limpa-{name}.svg", 1080, 1920, clean, BUN_DEF, png=False)

# ---------------- 05-VIDEOS gráficos (1920x1080) ----------------
def chart_frame(title, sub, src):
    return (f'<rect width="1920" height="1080" fill="url(#vignette)"/>'
            f'<text x="120" y="150" style="{H};font-size:64px" fill="{IVORY}">{title}</text>'
            f'<text x="122" y="210" style="{B};font-size:34px" fill="{SLATE}">{sub}</text>'
            f'<text x="120" y="1030" style="{B};font-size:24px" fill="{SLATE}">Fonte: {src}</text>'
            + symbol(1790, 1010, 40, 4))

def hbar(y, label, val, vmax, color, valtxt, x0=660, wmax=880):
    w = max(6, wmax * val / vmax)
    return (f'<text x="{x0-30}" y="{y+52}" text-anchor="end" style="{B};font-weight:600;font-size:38px" fill="{IVORY}">{label}</text>'
            f'<rect x="{x0}" y="{y}" width="{w}" height="80" rx="6" fill="{color}"/>'
            f'<text x="{x0+w+24}" y="{y+54}" style="{H};font-size:44px" fill="{color}">{valtxt}</text>')

def charts():
    src10k = "McDonald's Corporation, Form 10-K, ano fiscal 2025 (US$ bilhões)"
    # 1 Sistema x receita
    b = chart_frame("Vendas nas lojas ≠ receita da empresa", "Ano de 2025", src10k)
    b += hbar(380, "Vendas de todas as lojas", 139.4, 139.4, SLATE, "US$ 139,4 bi")
    b += hbar(560, "Receita do McDonald's", 26.9, 139.4, GOLD, "US$ 26,9 bi")
    b += hbar(740, "Lucro líquido", 8.6, 139.4, IVORY, "US$ 8,6 bi")
    save("05-VIDEOS/video01-mcdonalds/graficos/g1-vendas-vs-receita.svg", 1920, 1080, b)
    # 2 Composição da receita (barra empilhada)
    parts = [("Aluguel", 10.442, GOLD), ("Royalties", 6.018, "#E9C77F"), ("Taxas iniciais", 0.088, "#F0DDB0"),
             ("Vendas lojas próprias", 9.690, SLATE), ("Outras", 0.647, "#3A4A63")]
    tot = 26.885; x = 120; W = 1680
    b = chart_frame("De onde vem a receita do McDonald's", "Receita total de US$ 26,9 bilhões em 2025", src10k)
    for lab, v, col in parts:
        w = W * v / tot
        b += f'<rect x="{x}" y="420" width="{w}" height="170" fill="{col}"/>'
        if w > 160:
            b += f'<text x="{x+w/2}" y="520" text-anchor="middle" style="{H};font-size:46px" fill="{NAVY}">{v/tot*100:.0f}%</text>'
        x += w
    legend = [("Aluguel pago pelos franqueados", "US$ 10,4 bi", GOLD), ("Royalties sobre as vendas", "US$ 6,0 bi", "#E9C77F"),
              ("Vendas dos restaurantes próprios", "US$ 9,7 bi", SLATE), ("Taxas iniciais + outras", "US$ 0,7 bi", "#3A4A63")]
    for i, (lab, v, col) in enumerate(legend):
        yy = 700 + i * 70
        b += (f'<rect x="120" y="{yy-32}" width="40" height="40" fill="{col}"/>'
              f'<text x="185" y="{yy}" style="{B};font-size:36px" fill="{IVORY}">{lab}</text>'
              f'<text x="1000" y="{yy}" style="{H};font-size:36px" fill="{col}">{v}</text>')
    b += f'<path d="M120,395 L{120+W*16.548/tot},395" stroke="{GOLD}" stroke-width="4"/><text x="120" y="375" style="{B};font-weight:600;font-size:30px" fill="{GOLD}">Vem dos franqueados: 62% da receita</text>'
    save("05-VIDEOS/video01-mcdonalds/graficos/g2-composicao-receita.svg", 1920, 1080, b)
    # 3 Margem de restaurantes
    b = chart_frame("Onde o lucro de verdade aparece", "Margem dos restaurantes em 2025 (US$ bilhões)", src10k)
    b += hbar(420, "Restaurantes franqueados", 13.93, 13.93, GOLD, "US$ 13,9 bi")
    b += hbar(620, "Restaurantes próprios", 1.42, 13.93, SLATE, "US$ 1,4 bi")
    b += f'<text x="520" y="860" style="{B};font-size:34px" fill="{IVORY}">≈ 9 de cada 10 dólares de margem vêm das franquias (cálculo nosso)</text>'
    save("05-VIDEOS/video01-mcdonalds/graficos/g3-margem-restaurantes.svg", 1920, 1080, b)
    # 4 95% franqueados (grade de 100 quadrados)
    b = chart_frame("Quase todas as lojas têm outro dono", "45.356 restaurantes no fim de 2025", "McDonald's, Form 10-K 2025 (≈95% franqueados)")
    for i in range(100):
        r, cidx = divmod(i, 20)
        col = SLATE if i >= 95 else GOLD
        b += f'<rect x="{180+cidx*62}" y="{330+r*62}" width="52" height="52" rx="6" fill="{col}"/>'
    b += (f'<text x="1500" y="470" style="{H};font-size:120px" fill="{GOLD}">95%</text><text x="1500" y="530" style="{B};font-size:34px" fill="{IVORY}">franqueados</text>'
          f'<text x="1500" y="680" style="{H};font-size:80px" fill="{SLATE}">5%</text><text x="1500" y="730" style="{B};font-size:34px" fill="{IVORY}">da própria empresa</text>')
    save("05-VIDEOS/video01-mcdonalds/graficos/g4-95-porcento-franqueados.svg", 1920, 1080, b)
    # 5 Funil
    b = chart_frame("Para cada US$ 100 vendidos num franqueado", "Quanto vira receita do McDonald's (2025)", "McDonald's, Form 10-K 2025 — cálculo nosso: US$ 16,5 bi ÷ US$ 129,7 bi")
    b += f'<rect x="200" y="330" width="1000" height="560" rx="12" fill="{DEEP}" stroke="{SLATE}" stroke-width="3"/>'
    b += f'<rect x="200" y="{330+560*(1-0.128)}" width="1000" height="{560*0.128}" fill="{GOLD}"/>'
    b += (f'<text x="700" y="560" text-anchor="middle" style="{H};font-size:80px" fill="{IVORY}">US$ 87</text>'
          f'<text x="700" y="625" text-anchor="middle" style="{B};font-size:34px" fill="{SLATE}">ficam com o franqueado</text>'
          f'<text x="1260" y="860" style="{H};font-size:110px" fill="{GOLD}">≈ US$ 13</text>'
          f'<text x="1262" y="920" style="{B};font-size:34px" fill="{IVORY}">aluguel + royalties + taxas</text>')
    save("05-VIDEOS/video01-mcdonalds/graficos/g5-de-cada-100-dolares.svg", 1920, 1080, b)
    # 6 Linha do tempo
    ev = [("1940", "Irmãos McDonald\nabrem restaurante\nna Califórnia"), ("1948", "Cardápio curto,\npreparo em\nlinha de montagem"),
          ("1955", "Ray Kroc abre\na loja de\nDes Plaines"), ("1961", "Kroc compra\nos direitos por\nUS$ 2,7 milhões"), ("2025", "45.356\nrestaurantes,\n~95% franqueados")]
    b = chart_frame("Do balcão ao império", "Linha do tempo", "McDonald's (história corporativa e Form 10-K 2025)")
    b += f'<line x1="260" y1="560" x2="1660" y2="560" stroke="{SLATE}" stroke-width="4"/>'
    for i, (yr, txt) in enumerate(ev):
        x = 260 + i * 350
        b += f'<circle cx="{x}" cy="560" r="20" fill="{GOLD}"/><text x="{x}" y="500" text-anchor="middle" style="{H};font-size:56px" fill="{GOLD}">{yr}</text>'
        for j, ln in enumerate(txt.split("\n")):
            b += f'<text x="{x}" y="{640+j*44}" text-anchor="middle" style="{B};font-size:30px" fill="{IVORY}">{ln}</text>'
    b += f'<text x="960" y="900" text-anchor="middle" style="{B};font-size:28px" fill="{SLATE}">O franqueado ainda paga comida, salários e contas com a sua parte.</text>' if False else ""
    save("05-VIDEOS/video01-mcdonalds/graficos/g6-linha-do-tempo.svg", 1920, 1080, b)
    # Título de capítulo (modelo)
    for n, t in [("1", "O MILK-SHAKE"), ("2", "O DONO DO TERRENO"), ("3", "OS NÚMEROS"), ("4", "O OUTRO LADO")]:
        b = (f'<rect width="1920" height="1080" fill="url(#vignette)"/>'
             f'<text x="960" y="520" text-anchor="middle" style="{H};font-size:260px" fill="url(#goldgrad)">{n}</text>'
             f'<text x="960" y="660" text-anchor="middle" style="{H};font-size:90px;letter-spacing:8px" fill="{IVORY}">{t}</text>')
        save(f"05-VIDEOS/video01-mcdonalds/graficos/capitulo-{n}.svg", 1920, 1080, b)

# ---------------- Manual de identidade (PDF multipágina) ----------------
def datauri(p):
    import base64
    return 'data:image/png;base64,' + base64.b64encode(open(p,'rb').read()).decode()

def manual():
    pages = []
    def page(n, title, content):
        body = (f'<rect width="1920" height="1080" fill="{NAVY}"/>'
                f'<text x="100" y="130" style="{H};font-size:58px" fill="{IVORY}">{title}</text>'
                f'<line x1="100" y1="160" x2="260" y2="160" stroke="{GOLD}" stroke-width="6"/>'
                f'<text x="1820" y="1030" text-anchor="end" style="{B};font-size:22px" fill="{SLATE}">Manual de identidade · Por Trás de Tudo · {n:02d}</text>' + content)
        p = save(f"01-BRANDING/manual/pagina-{n:02d}.svg", 1920, 1080, body, BUN_DEF, png=False)
        pages.append(p)
    def para(x, y, lines, size=32, color=IVORY, lh=1.5):
        return "".join(f'<text x="{x}" y="{y+i*size*lh}" style="{B};font-size:{size}px" fill="{color}">{l}</text>' for i, l in enumerate(lines))
    # capa
    body = f'<rect width="1920" height="1080" fill="url(#vignette)"/>' + symbol(960, 400, 230, 14) + wordmark(960, 720, 100, "middle") + \
        f'<text x="960" y="940" text-anchor="middle" style="{B};font-size:34px;letter-spacing:6px" fill="{SLATE}">MANUAL DE IDENTIDADE VISUAL · v1 · DEZ 2026</text>'
    pages.append(save("01-BRANDING/manual/pagina-00.svg", 1920, 1080, body, png=False))
    page(1, "Conceito", symbol(1450, 560, 300, 16) + para(100, 280, [
        "O canal revela o que existe por trás das coisas do dia a dia.",
        "O símbolo é um olho que também é lente: o olhar que atravessa",
        "a superfície. O arco dourado é a luz da descoberta.", "",
        "Personalidade: curioso · claro · cinematográfico · confiável.",
        "Nunca: sensacionalista, gritado, caricato.", "",
        "Estética: documentário moderno. Fundo escuro, um único",
        "objeto iluminado, dourado só no que importa."]))
    page(2, "Logotipo", f'<rect x="100" y="220" width="1100" height="420" fill="{DEEP}"/>' + symbol(290, 430, 140) + wordmark(470, 410, 86) +
         f'<rect x="1260" y="220" width="560" height="420" fill="{IVORY}"/>' + symbol(1400, 430, 90) +
         f'<text x="1520" y="460" style="{H};font-size:84px;letter-spacing:6px" fill="{NAVY}">PT<tspan fill="#A67C2A">DT</tspan></text>' +
         para(100, 740, ["Principal: símbolo + nome em duas linhas (“POR TRÁS” marfim, “DE TUDO” dourado).",
                         "Reduzido: símbolo + PTDT, para marca d’água, cantos de vídeo e espaços pequenos.",
                         "Respiro mínimo: a altura da letra P em toda a volta. Tamanho mínimo do símbolo: 32 px."], 30))
    sw = ""
    for i, (nm, hx, use) in enumerate([("Azul-noite", NAVY, "Fundo · 60–70%"), ("Dourado", GOLD, "Destaque · ≤10%"), ("Marfim", IVORY, "Texto · 20–30%"),
                                         ("Cinza-ardósia", SLATE, "Texto secundário"), ("Azul-profundo", DEEP, "Cartões (apoio)"), ("Vermelho-alerta", RED, "Só negativo (raro)")]):
        x = 100 + i * 290
        sw += (f'<rect x="{x}" y="240" width="250" height="330" rx="10" fill="{hx}" stroke="{SLATE}" stroke-width="2"/>'
               f'<text x="{x}" y="620" style="{H};font-size:30px" fill="{IVORY}">{nm}</text>'
               f'<text x="{x}" y="665" style="{B};font-size:28px" fill="{GOLD}">{hx}</text>'
               f'<text x="{x}" y="705" style="{B};font-size:24px" fill="{SLATE}">{use}</text>')
    page(3, "Paleta de cores", sw + para(100, 820, ["Regra 60-30-10: fundo azul-noite, texto marfim, dourado só no que deve ser lido primeiro."], 30))
    page(4, "Tipografia", f'<text x="100" y="330" style="{H};font-size:120px" fill="{IVORY}">Montserrat ExtraBold</text>'
         f'<text x="100" y="420" style="{H};font-size:56px;letter-spacing:4px" fill="{GOLD}">ABCDEFGHIJKLMNOPQRSTUVWXYZ 0123456789</text>'
         f'<text x="100" y="600" style="{B};font-weight:700;font-size:80px" fill="{IVORY}">Inter</text>'
         f'<text x="100" y="680" style="{B};font-size:44px" fill="{IVORY}">Regular 400 · <tspan font-weight="600">SemiBold 600</tspan> · <tspan font-weight="700">Bold 700</tspan></text>' +
         para(100, 800, ["Montserrat 800: títulos, thumbnails, capítulos — caixa alta, entreletra +2% a +6%.",
                         "Inter: legendas, gráficos, descrições. Ambas gratuitas (Google Fonts, licença OFL), uso comercial liberado."], 30))
    tA = os.path.join(ROOT, "04-THUMBNAILS/video01-conceito-A-segredo.png")
    page(5, "Thumbnails", f'<image href="{datauri(tA)}" x="100" y="220" width="960" height="540"/>' + para(1120, 260, [
        "1 objeto-herói com luz lateral", "Fundo escuro com vinheta", "Até 4 palavras, Montserrat 800",
        "Letra ≥ 110 px em 1280×720", "1 palavra em dourado", "Canto inferior direito livre",
        "Etiqueta da série (opcional)", "Teste: legível em 168×94 px", "Promete só o que o vídeo entrega"], 32, IVORY, 1.7))
    sh = os.path.join(ROOT, "06-SHORTS/modelo-legenda-shorts-1080x1920.png")
    page(6, "Legendas de Shorts", f'<image href="{datauri(sh)}" x="100" y="200" width="450" height="800"/>' + para(640, 280, [
        "Montserrat 800, 80–110 px, 2 a 4 palavras por vez.", "Marfim com contorno azul-noite de 12–16 px.",
        "Palavra-chave em dourado (número, nome, virada).", "Texto entre 300 px e 1.500 px de altura.",
        "Margem lateral ≥ 90 px; evitar coluna de botões à direita.", "Símbolo pequeno no rodapé, nunca o logo inteiro."], 32, IVORY, 1.8))
    page(7, "Estilo de imagens e vídeo", para(100, 260, [
        "IMAGENS: fotos reais com licença comercial (Pexels, Pixabay, Wikimedia Commons), tratadas",
        "com sombra azulada e realce quente no objeto principal. Sem marca d’água de banco de imagens.",
        "GRÁFICOS: fundo azul-noite, barras marfim/cinza, destaque dourado, fonte e ano no rodapé.",
        "MOVIMENTO: zoom lento 105–110%, parallax leve, corte a cada 3–6 s.",
        "CAPÍTULOS: número dourado gigante + nome em marfim, 1,5 s.",
        "SOM: trilha ambiente baixa, whoosh discreto nas trocas, voz sempre em primeiro plano.",
        "IA: imagens geradas só para ilustrar ideias (nunca fingir foto real de pessoa ou evento);",
        "se forem realistas, marcar “conteúdo alterado ou sintético” no upload."], 32, IVORY, 1.75))
    page(8, "Não faça", para(100, 260, [
        "✕  Esticar, girar ou mudar as cores do logotipo.",
        "✕  Usar dourado em mais de uma ou duas palavras por tela.",
        "✕  Fundo claro sem película escura por baixo do texto.",
        "✕  Desenhar, recriar ou deformar logotipos de outras empresas.",
        "✕  Emojis, setas vermelhas gigantes e rostos de “choque” falsos.",
        "✕  Mais de 4 palavras na thumbnail.",
        "✕  Fontes diferentes de Montserrat e Inter."], 34, IVORY, 1.8))
    subprocess.run(["rsvg-convert", "-f", "pdf", "-o", os.path.join(ROOT, "01-BRANDING/manual-identidade-visual.pdf")] + pages, check=True)

if __name__ == "__main__":
    branding(); thumbs(); shorts(); charts(); manual()
    print("ok")
