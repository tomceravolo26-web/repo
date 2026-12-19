"""Cartões verticais nativos (1080x1920) para os Shorts do EP001 — composição pensada para tela de celular."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import brand as b
from brand import NAVY, GOLD, IVORY, SLATE, DEEP, RED, H, B, symbol, burger, coins, building, key, BUN_DEF
from scenes import t, glow, card, arrow, cup

EP = "FACTORY/episodes/EP001-MCDONALDS/04_VISUALS/vertical/"
BG = '<rect width="1080" height="1920" fill="url(#vignette)"/>'
TOP = symbol(540, 250, 55, 5) + f'<text x="540" y="360" text-anchor="middle" style="{H};font-size:36px;letter-spacing:4px" fill="{GOLD}">POR TRÁS DE TUDO</text>'
def sv(name, body): return b.save(EP + name + ".svg", 1080, 1920, BG + TOP + body, BUN_DEF, png=False)

def run():
    sv("v01-hamburguer", glow(540, 900, 520, .85) + burger(540, 880, 330))
    sv("v02-dois-tercos", glow(540, 860, 520, .9) + t(540, 900, 300, "2/3", "url(#goldgrad)") + t(540, 1060, 70, "É ALUGUEL"))
    grid = "".join(f'<rect x="{150+(i%10)*80}" y="{560+(i//10)*80}" width="64" height="64" rx="8" fill="{SLATE if i>=95 else GOLD}"/>' for i in range(100))
    sv("v03-95", grid + t(540, 1500, 150, "95%", GOLD) + t(540, 1580, 44, "das lojas são de franqueados", IVORY, f=B))
    sv("v04-predio-chave", glow(540, 900, 520, .7) + building(460, 880, 250) + key(760, 1000, 150, -25) + t(540, 1250, 64, "O PONTO É DELE", GOLD))
    sv("v05-duas-contas", building(540, 700, 180) + arrow(330, 900, 330, 1150) + arrow(750, 900, 750, 1150, "#E9C77F") +
       t(330, 1230, 56, "ALUGUEL", GOLD) + t(750, 1230, 56, "ROYALTY", "#E9C77F") + t(540, 1360, 40, "% das vendas", IVORY, f=B))
    bar = lambda x, h, col, lab, val: (f'<rect x="{x-150}" y="{1450-h}" width="300" height="{h}" rx="12" fill="{col}"/>' + t(x, 1420 - h, 64, val, col) + t(x, 1530, 48, lab, IVORY, f=B))
    sv("v06-barras", bar(360, 760, GOLD, "Aluguel", "10,4") + bar(720, 437, "#E9C77F", "Royalties", "6,0") + t(540, 560, 44, "US$ bilhões · 2025", SLATE, f=B))
    sv("v07-chave", glow(540, 900, 520, .8) + key(470, 900, 260, -20) + t(540, 1250, 76, "VIVE DE ALUGUEL", GOLD))
    sv("v08-irmaos", "".join(cup(240 + i * 150, 1000, .9) for i in range(5)) + t(540, 760, 70, "DOIS IRMÃOS") + t(540, 830, 44, "Califórnia · anos 1940-50", SLATE, f=B) + t(540, 1260, 56, "comida rápida,", IVORY) + t(540, 1340, 56, "cardápio curto", IVORY))
    sv("v16-milkshakes", "".join(cup(250 + (i % 4) * 193, 860 + (i // 4) * 330, .95) for i in range(8)) + t(540, 1330, 120, "8", GOLD) + t(540, 1420, 52, "MÁQUINAS AO MESMO TEMPO"))
    sv("v17-vendedor", glow(540, 900, 480, .5) + f'<g transform="translate(380,950)"><rect x="-170" y="-110" width="340" height="230" rx="20" fill="#6B4A2B" stroke="#3E2A17" stroke-width="6"/><rect x="-60" y="-150" width="120" height="50" rx="14" fill="none" stroke="#3E2A17" stroke-width="14"/><rect x="-170" y="-20" width="340" height="12" fill="#3E2A17"/></g>' + cup(800, 960, 1.0) + t(540, 1300, 90, "1954", GOLD) + t(540, 1390, 46, "um vendedor de batedeiras", IVORY, f=B))
    sv("v09-1961", glow(540, 900, 520, .7) + t(540, 820, 210, "1961", "url(#goldgrad)") + t(540, 990, 90, "US$ 2,7 MI") + t(540, 1080, 44, "pelos direitos dos irmãos", SLATE, f=B))
    dots = "".join(f'<circle cx="{200+(i%6)*136}" cy="{600+(i//6)*136}" r="44" fill="{GOLD}" opacity="{0.55+(i%3)*0.15}"/>' for i in range(24))
    sv("v10-45mil", dots + t(540, 1330, 130, "45.356", GOLD) + t(540, 1410, 44, "restaurantes (fim de 2025)", IVORY, f=B))
    sv("v11-arcos", glow(540, 860, 520, .6) + building(540, 820, 230) + t(540, 1150, 72, "ARCOS DORADOS", GOLD) + t(540, 1230, 40, "maior franqueada independente do mundo", IVORY, f=B))
    d21 = "".join(f'<circle cx="{230+(i%7)*104}" cy="{620+(i//7)*120}" r="38" fill="{GOLD}"/>' for i in range(21))
    sv("v12-21", d21 + t(540, 1150, 130, "21", GOLD) + t(540, 1230, 44, "países e territórios", IVORY, f=B) + t(540, 1400, 96, "2.520 LOJAS"))
    sv("v13-273", coins(540, 1080, 7, 150) + t(540, 650, 150, "US$ 273 MI", "url(#goldgrad)") + t(540, 740, 44, "em royalties em 2025", IVORY, f=B))
    sv("v14-marca-operacao", t(540, 760, 80, "A MARCA") + t(540, 860, 60, "é de lá", SLATE, f=B) + f'<line x1="240" y1="960" x2="840" y2="960" stroke="{GOLD}" stroke-width="6"/>' + t(540, 1100, 80, "A OPERAÇÃO", GOLD) + t(540, 1200, 60, "é daqui", SLATE, f=B))
    sv("v15-canal", glow(540, 900, 480, .6) + symbol(540, 900, 260, 14) + t(540, 1250, 60, "VÍDEO COMPLETO") + t(540, 1330, 60, "NO CANAL", GOLD))

if __name__ == "__main__":
    run(); print("verticais ok")
