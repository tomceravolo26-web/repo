"""Visuais extras do EP001: novas ilustrações, camadas de parallax, contadores animados e fundo vertical."""
import os, sys, shutil, subprocess
sys.path.insert(0, os.path.dirname(__file__))
import brand as b
from brand import NAVY, GOLD, IVORY, SLATE, DEEP, RED, H, B, symbol, burger, coins, building, key, BUN_DEF
from scenes import t, glow, card, arrow, cup

EP = "FACTORY/episodes/EP001-MCDONALDS/04_VISUALS/"
BG = '<rect width="1920" height="1080" fill="url(#vignette)"/>'
def sv(name, body, w=1920, h=1080, png=False): return b.save(EP + name + ".svg", w, h, body, BUN_DEF, png=png)

def person(x, y, s=1, col=IVORY, o=1):
    return f'<g transform="translate({x},{y}) scale({s})" opacity="{o}"><circle cy="-38" r="16" fill="{col}"/><path d="M-26,22 Q0,-26 26,22 Z" fill="{col}"/></g>'

def extras():
    crowd = "".join(person(140 + c * 92, 330 + r * 92, 1, GOLD if (r * 19 + c) % 7 == 0 else IVORY, .35 + ((r + c) % 3) * .2) for r in range(7) for c in range(19))
    sv("cenas/x01-milhoes-de-pessoas", BG + crowd + f'<rect x="0" y="0" width="1920" height="260" fill="{NAVY}" opacity=".85"/>' + t(960, 180, 76, "MILHÕES DE PEDIDOS POR DIA"))
    reg = (f'<g transform="translate(960,600)"><rect x="-300" y="-60" width="600" height="260" rx="24" fill="{DEEP}" stroke="{GOLD}" stroke-width="6"/>'
           f'<rect x="-240" y="-230" width="320" height="150" rx="14" fill="{NAVY}" stroke="{SLATE}" stroke-width="5"/>'
           + t(-80, -135, 64, "$ 0,00", GOLD) +
           "".join(f'<rect x="{120+ (i%3)*55}" y="{-200+(i//3)*45}" width="42" height="34" rx="6" fill="{SLATE}"/>' for i in range(9)) +
           f'<rect x="-260" y="140" width="520" height="40" rx="8" fill="{NAVY}"/></g>')
    sv("cenas/x02-caixa", BG + glow(960, 560, 520, .6) + reg + t(960, 980, 46, "o dinheiro do lanche fica no caixa da loja", IVORY, f=B))
    case = (f'<g transform="translate(700,640)"><rect x="-170" y="-110" width="340" height="230" rx="20" fill="#6B4A2B" stroke="#3E2A17" stroke-width="6"/>'
            f'<rect x="-60" y="-150" width="120" height="50" rx="14" fill="none" stroke="#3E2A17" stroke-width="14"/><rect x="-170" y="-20" width="340" height="12" fill="#3E2A17"/></g>')
    mixer = (f'<g transform="translate(1180,600)"><rect x="-90" y="-260" width="180" height="70" rx="20" fill="{SLATE}"/><rect x="-20" y="-195" width="40" height="190" fill="{SLATE}"/>'
             f'<rect x="-120" y="150" width="240" height="40" rx="10" fill="{SLATE}"/><rect x="-20" y="-10" width="40" height="160" fill="{SLATE}"/></g>' + cup(1260, 640, .9))
    sv("cenas/x03-vendedor", BG + glow(960, 560, 560, .5) + case + mixer + t(960, 200, 66, "1954 · UM VENDEDOR DE MÁQUINAS") + t(960, 990, 40, "Ray Kroc vendia batedeiras de milk-shake", SLATE, f=B))
    doc = (f'<g transform="translate(960,560) rotate(3)">{card(-300,-380,600,760,IVORY,IVORY)}' + t(0, -280, 60, "CONTRATO", NAVY) +
           "".join(f'<rect x="-230" y="{-200+i*48}" width="{460-(i%4)*70}" height="14" rx="7" fill="#C9CED6"/>' for i in range(8)) +
           f'<circle cx="150" cy="250" r="110" fill="{GOLD}"/><circle cx="150" cy="250" r="92" fill="none" stroke="{NAVY}" stroke-width="4" stroke-dasharray="8 6"/>'
           + t(150, 248, 60, "20", NAVY) + t(150, 292, 28, "ANOS", NAVY) + "</g>")
    sv("cenas/x04-contrato", BG + glow(960, 540, 560, .5) + doc)
    import random; random.seed(4)
    dots = "".join(f'<circle cx="{random.randint(120,1800)}" cy="{random.randint(260,960)}" r="{random.choice([3,4,5,6])}" fill="{GOLD}" opacity="{random.uniform(.35,1):.2f}"/>' for _ in range(900))
    sv("cenas/x05-escala", BG + dots + f'<rect x="560" y="440" width="800" height="230" rx="20" fill="{NAVY}" opacity=".9"/>' + t(960, 590, 150, "45.356", GOLD) + t(960, 660, 38, "restaurantes no fim de 2025", IVORY, f=B))
    bubbles = (card(330, 330, 620, 150, DEEP, GOLD) + t(640, 420, 40, "Coca-Cola?", IVORY, f=B) + card(980, 520, 620, 150, DEEP, SLATE) + t(1290, 610, 40, "Visa?", IVORY, f=B)
               + card(450, 720, 620, 150, DEEP, SLATE) + t(760, 810, 40, "Netflix?", IVORY, f=B))
    sv("cenas/x06-comentarios", BG + t(960, 210, 64, "QUAL EMPRESA É A PRÓXIMA?") + bubbles + t(960, 1010, 30, "comente a sua sugestão", SLATE, f=B))
    # camadas de parallax: fundo (só luz) e frente (objeto, fundo transparente)
    sv("cenas/px-fundo", BG + glow(960, 560, 560, .85))
    sv("cenas/px-hamburguer", burger(960, 520, 300))
    sv("cenas/px-predio-chave", building(860, 560, 230) + key(1240, 640, 140, -25))
    sv("cenas/px-hamburguer-chave", burger(620, 520, 230) + arrow(900, 520, 1080, 520) + key(1330, 540, 170, -20))
    # contadores (quadros numerados para animação do número)
    def counter(name, body_fn, to, fmt, n=26):
        d = os.path.join(b.ROOT, EP, "frames", name); os.makedirs(d, exist_ok=True)
        for i in range(n):
            p = i / (n - 1); e = 1 - (1 - p) ** 3
            pth = b.save(EP + f"frames/{name}/_f.svg", 1920, 1080, body_fn(fmt(to * e)), BUN_DEF, png=False)
            subprocess.run(["rsvg-convert", "-w", "1920", "-h", "1080", pth, "-o", os.path.join(d, f"{i+1:03d}.png")], check=True)
        os.remove(pth)
    br = lambda v: f"{v:,.1f}".replace(",", "X").replace(".", ",").replace("X", ".")
    counter("cnt-16-5", lambda s: BG + glow(960, 560, 540, .7) + t(960, 400, 54, "Os franqueados pagaram à empresa", SLATE, f=B) + t(960, 590, 190, f"US$ {s} BI", "url(#goldgrad)") + t(960, 720, 44, "em 2025", IVORY, f=B), 16.5, br)
    counter("cnt-139", lambda s: BG + glow(960, 540, 600, .6) + t(960, 380, 50, "Vendas de todas as lojas da marca em 2025", SLATE, f=B) + t(960, 600, 210, f"US$ {s} BI", IVORY) + t(960, 720, 40, "(isso NÃO é receita da empresa)", GOLD, f=B), 139.4, br)
    counter("cnt-8-56", lambda s: BG + glow(960, 540, 560, .8) + coins(960, 820, 8, 110) + t(960, 280, 150, f"US$ {s} BI", "url(#goldgrad)") + t(960, 370, 44, "lucro líquido em 2025", IVORY, f=B), 8.563,
            lambda v: f"{v:.2f}".replace(".", ","))
    # fundo para Shorts
    bgv = b.save("FACTORY/assets/backgrounds/vertical-fundo.svg", 1080, 1920, '<rect width="1080" height="1920" fill="url(#vignette)"/>' + symbol(540, 300, 60, 5) +
                 f'<text x="540" y="420" text-anchor="middle" style="{H};font-size:40px;letter-spacing:4px" fill="{GOLD}">POR TRÁS DE TUDO</text>', png=True)

if __name__ == "__main__":
    src = os.path.join(b.ROOT, "05-VIDEOS/video01-mcdonalds")
    for sub in ("cenas", "graficos"):
        for f in os.listdir(os.path.join(src, sub)):
            if f.endswith(".svg"): shutil.copy(os.path.join(src, sub, f), os.path.join(b.ROOT, EP, sub, f))
    extras(); print("visuais ok")
