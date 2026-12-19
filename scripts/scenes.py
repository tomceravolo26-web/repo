"""Cenas ilustradas originais do Vídeo 01 (1920x1080) e dos Shorts (1080x1920), no padrão visual do canal."""
import os, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
import brand as b
from brand import NAVY, GOLD, IVORY, SLATE, DEEP, RED, H, B, symbol, burger, coins, building, key, BUN_DEF

OUT = "05-VIDEOS/video01-mcdonalds/cenas/"
BG = '<rect width="1920" height="1080" fill="url(#vignette)"/>'

def sv(name, body, w=1920, h=1080):
    p = b.save(OUT + name + ".svg", w, h, body, BUN_DEF, png=False)
    subprocess.run(["rsvg-convert", "-w", str(w * 2), "-h", str(h * 2), p, "-o", p[:-4] + ".png"], check=True)

def t(x, y, s, txt, col=IVORY, a="middle", f=H):
    return f'<text x="{x}" y="{y}" text-anchor="{a}" style="{f};font-size:{s}px" fill="{col}">{txt}</text>'

def glow(cx, cy, r, o=0.6):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#goldglow)" opacity="{o}"/>'

def card(x, y, w, h, col=DEEP, st=SLATE):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="{col}" stroke="{st}" stroke-width="3"/>'

def arrow(x1, y1, x2, y2, col=GOLD, w=12):
    import math
    a = math.atan2(y2 - y1, x2 - x1); L = 34
    p1 = (x2 - L * math.cos(a - 0.5), y2 - L * math.sin(a - 0.5)); p2 = (x2 - L * math.cos(a + 0.5), y2 - L * math.sin(a + 0.5))
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
            f'<path d="M{p1[0]},{p1[1]} L{x2},{y2} L{p2[0]},{p2[1]}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')

def cup(x, y, s=1):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-40,-90 L40,-90 L30,60 L-30,60 Z" fill="{IVORY}"/>'
            f'<path d="M-44,-100 Q0,-150 44,-100 Z" fill="#F3D9E4"/><rect x="-46" y="-104" width="92" height="14" rx="6" fill="{GOLD}"/>'
            f'<rect x="8" y="-190" width="10" height="100" fill="{RED}" transform="rotate(12 13 -140)"/></g>')

def icon_card(x, y, label, art):
    return card(x - 230, y - 230, 460, 470) + art + t(x, y + 190, 40, label)

def scenes():
    sv("s00-hamburguer", BG + glow(960, 520, 520, .8) + burger(960, 500, 330))
    sv("s01-caixa-de-quem", BG + card(170, 260, 620, 560) + t(480, 360, 52, "LOJA") + t(480, 420, 32, "(empresário franqueado)", SLATE, f=B) +
       building(480, 640, 150) + card(1130, 260, 620, 560) + t(1440, 360, 52, "McDONALD’S", GOLD) + t(1440, 420, 32, "(a empresa)", SLATE, f=B) +
       coins(1440, 700, 2, 70) + coins(330, 760, 5, 50) + arrow(250, 180, 420, 300) + t(480, 170, 38, "o dinheiro do lanche fica aqui", GOLD, f=B))
    sv("s02-pergunta", BG + glow(960, 500, 500, .9) + t(960, 640, 520, "?", "url(#goldgrad)") + t(960, 900, 44, "LUCRO LÍQUIDO EM 2025: MAIS DE US$ 8,5 BI", IVORY, f=B))
    doc = (f'<g transform="translate(960,560) rotate(-4)">{card(-330,-400,660,800,IVORY,IVORY)}'
           + t(0, -300, 72, "FORM 10-K", NAVY) + t(0, -235, 34, "Relatório anual · 2025", SLATE, f=B)
           + "".join(f'<rect x="-260" y="{-170+i*52}" width="{520 - (i%3)*90}" height="16" rx="8" fill="#C9CED6"/>' for i in range(9))
           + f'<rect x="-270" y="250" width="540" height="70" rx="10" fill="{GOLD}"/>' + t(0, 300, 44, "RENTS  ·  ROYALTIES", NAVY) + "</g>")
    sv("s03-relatorio", BG + glow(960, 540, 560, .5) + doc)
    lot = (f'<path d="M260,820 L960,560 L1660,820 L960,1080 Z" fill="{DEEP}" stroke="{GOLD}" stroke-width="5" stroke-dasharray="26 16"/>'
           + t(960, 860, 96, "?", GOLD) + t(960, 300, 70, "QUEM É O DONO DO CHÃO?"))
    sv("s04-terreno", BG + glow(960, 800, 520, .6) + lot)
    sv("s05-milkshakes", BG + glow(960, 560, 600, .5) + "".join(cup(330 + i * 180, 620, 1.05) for i in range(8)) + t(960, 300, 76, "8 MÁQUINAS AO MESMO TEMPO") + t(960, 920, 40, "San Bernardino, Califórnia · 1954", SLATE, f=B))
    menu = f'{card(-110,-150,220,280,IVORY,IVORY)}' + "".join(f'<rect x="-80" y="{-110+i*60}" width="160" height="22" rx="10" fill="#C9CED6"/>' for i in range(4))
    line = "".join(f'<rect x="{-150+i*110}" y="-40" width="80" height="80" rx="12" fill="{GOLD}"/>' for i in range(3)) + f'<line x1="-170" y1="70" x2="170" y2="70" stroke="{IVORY}" stroke-width="10"/>'
    clock = f'<circle r="120" fill="none" stroke="{GOLD}" stroke-width="16"/><line x1="0" y1="0" x2="0" y2="-80" stroke="{IVORY}" stroke-width="14" stroke-linecap="round"/><line x1="0" y1="0" x2="60" y2="20" stroke="{IVORY}" stroke-width="14" stroke-linecap="round"/>'
    sv("s06-sistema", BG + t(960, 230, 64, "O SISTEMA DOS IRMÃOS") +
       icon_card(440, 590, "cardápio curto", f'<g transform="translate(440,560)">{menu}</g>') +
       icon_card(960, 590, "linha de montagem", f'<g transform="translate(960,560)">{line}</g>') +
       icon_card(1480, 590, "pronto em minutos", f'<g transform="translate(1480,560)">{clock}</g>'))
    sv("s07-des-plaines", BG + glow(960, 540, 560, .5) + building(960, 600, 190) + t(960, 200, 80, "15 DE ABRIL DE 1955") +
       t(960, 860, 44, "Des Plaines, Illinois · 1º dia de vendas:", SLATE, f=B) + t(960, 960, 92, "US$ 366,12", GOLD))
    sv("s08-pouco-dinheiro", BG + coins(760, 700, 2, 80) + coins(1160, 720, 1, 80) + t(960, 300, 72, "VENDER FRANQUIAS RENDIA POUCO") +
       t(960, 400, 40, "taxa pequena · dinheiro que demorava a chegar", SLATE, f=B))
    sv("s09-sonneborn", BG + glow(960, 560, 560, .7) + building(860, 560, 230) + key(1240, 640, 140, -25) + t(960, 220, 62, "ESTRATÉGIA ATRIBUÍDA A HARRY SONNEBORN") +
       t(960, 960, 54, "O FRANQUEADO VIRA <tspan fill=\"#D6A84B\">INQUILINO</tspan>"))
    steps = (f'<path d="M150,700 L450,620 L750,700 L450,780 Z" fill="{DEEP}" stroke="{GOLD}" stroke-width="4" stroke-dasharray="18 12"/>' + t(450, 880, 40, "1. escolhe o ponto", IVORY, f=B)
             + arrow(780, 650, 880, 650) + building(1060, 620, 130) + t(1060, 880, 40, "2. compra ou aluga", IVORY, f=B) + arrow(1240, 650, 1340, 650)
             + building(1560, 620, 130) + f'<rect x="1450" y="440" width="220" height="60" rx="8" fill="{GOLD}"/>' + t(1560, 482, 30, "SEU NEGÓCIO", NAVY)
             + t(1560, 880, 40, "3. entrega ao franqueado", IVORY, f=B))
    sv("s10-como-funciona", BG + t(960, 230, 72, "FUNCIONA ASSIM") + steps)
    vault = (f'<rect x="1380" y="420" width="320" height="300" rx="24" fill="{DEEP}" stroke="{GOLD}" stroke-width="8"/>'
             f'<circle cx="1540" cy="570" r="70" fill="none" stroke="{GOLD}" stroke-width="10"/><circle cx="1540" cy="570" r="12" fill="{GOLD}"/>')
    sv("s11-aluguel-royalty", BG + building(430, 600, 200) + t(430, 880, 40, "Loja do franqueado", IVORY, f=B) + vault + t(1540, 800, 40, "McDonald’s", GOLD, f=B) +
       arrow(650, 480, 1340, 480) + t(990, 450, 46, "ALUGUEL", GOLD) + arrow(650, 680, 1340, 680, "#E9C77F") + t(990, 650, 46, "ROYALTY", "#E9C77F") +
       t(960, 1000, 38, "os dois = uma porcentagem das vendas (o aluguel tem valor mínimo)", SLATE, f=B))
    stat = lambda x, big, small: card(x - 260, 360, 520, 420) + t(x, 580, 150, big, GOLD) + t(x, 680, 38, small, IVORY, f=B)
    sv("s12-contratos", BG + t(960, 230, 64, "O CONTROLE DO PONTO") + stat(420, "20", "anos de contrato (em geral)") + stat(960, "56%", "dos terrenos são da empresa") + stat(1500, "80%", "dos prédios são da empresa") +
       t(960, 900, 30, "Fonte: McDonald’s, Form 10-K 2025 (mercados consolidados)", SLATE, f=B))
    shops = "".join(f'<g transform="translate({300+i*330},640)">{card(-130,-160,260,320)}<rect x="-100" y="-120" width="200" height="40" rx="6" fill="{SLATE}"/>'
                    f'<rect x="-40" y="40" width="80" height="120" fill="{GOLD}" opacity=".8"/></g>' + arrow(300 + i * 330, 460, 300 + i * 330, 340) for i in range(5))
    sv("s13-shopping", BG + f'<rect x="120" y="200" width="1680" height="120" rx="14" fill="{GOLD}"/>' + t(960, 285, 70, "O SHOPPING", NAVY) + shops +
       t(960, 1000, 40, "cada loja paga aluguel · o shopping vive disso", SLATE, f=B))
    sv("s14-venda-nao-e-receita", BG + glow(960, 540, 600, .5) + t(960, 470, 110, "VENDA DA LOJA") + t(960, 600, 120, "≠", GOLD) + t(960, 740, 110, "RECEITA DA EMPRESA"))
    sv("s17-lojas-proprias", BG + building(560, 560, 230) + t(1260, 470, 46, "Restaurantes da própria empresa", SLATE, f=B) + t(1260, 600, 120, "US$ 9,7 BI", IVORY) +
       t(1260, 690, 40, "em vendas · com todos os custos", SLATE, f=B) + t(1260, 800, 36, "comida · salários · energia", GOLD, f=B))
    sv("s18-franqueados-pagam", BG + glow(960, 560, 540, .7) + t(960, 400, 54, "Os franqueados pagaram à empresa", SLATE, f=B) + t(960, 590, 190, "US$ 16,5 BI", "url(#goldgrad)") + t(960, 720, 44, "em 2025", IVORY, f=B))
    bar = lambda x, hgt, col, lab, val: (f'<rect x="{x-140}" y="{900-hgt}" width="280" height="{hgt}" rx="10" fill="{col}"/>' + t(x, 880 - hgt, 64, val, col) + t(x, 970, 44, lab, IVORY, f=B))
    sv("s19-aluguel-vs-royalties", BG + t(960, 170, 60, "O QUE OS FRANQUEADOS PAGARAM (2025)") + bar(700, 600, GOLD, "Aluguel", "US$ 10,4 bi") + bar(1220, 346, "#E9C77F", "Royalties", "US$ 6,0 bi"))
    sv("s20-dois-tercos", BG + glow(960, 520, 600, .9) + t(960, 560, 330, "≈ 2/3", "url(#goldgrad)") + t(960, 760, 110, "É ALUGUEL") + t(960, 860, 36, "da receita de franquias em 2025 (63%)", SLATE, f=B))
    sv("s23-lucro-liquido", BG + glow(960, 540, 560, .8) + coins(960, 820, 8, 110) + t(960, 280, 150, "US$ 8,56 BI", "url(#goldgrad)") + t(960, 370, 44, "lucro líquido em 2025", IVORY, f=B))
    ic = lambda x, lab, art: card(x - 180, 330, 360, 440) + f'<g transform="translate({x},520)">{art}</g>' + t(x, 720, 38, lab, IVORY, f=B)
    sv("s24-custos-franqueado", BG + t(960, 200, 64, "QUEM PAGA A CONTA: O FRANQUEADO") +
       ic(390, "comida", f'<g transform="scale(.9)">{burger(0,0,90)}</g>') + ic(770, "funcionários", f'<circle cx="0" cy="-50" r="45" fill="{GOLD}"/><path d="M-80,90 Q0,-20 80,90 Z" fill="{GOLD}"/>') +
       ic(1150, "contas", f'<rect x="-70" y="-100" width="140" height="190" rx="10" fill="{IVORY}"/>' + "".join(f'<rect x="-45" y="{-70+i*40}" width="90" height="14" rx="6" fill="#C9CED6"/>' for i in range(4))) +
       ic(1530, "reformas", f'<rect x="-20" y="-110" width="40" height="150" rx="8" fill="{SLATE}" transform="rotate(35)"/><rect x="-70" y="-130" width="140" height="60" rx="10" fill="{GOLD}" transform="rotate(35)"/>'))
    sv("s25-vendas-nao-lucro", BG + t(960, 360, 60, "ALUGUEL E ROYALTY SÃO COBRADOS SOBRE") + t(960, 560, 170, "VENDAS", GOLD) +
       f'<line x1="640" y1="690" x2="1280" y2="770" stroke="{RED}" stroke-width="18" stroke-linecap="round"/>' + t(960, 760, 120, "LUCRO", SLATE) +
       t(960, 920, 40, "custo subiu? quem sente primeiro é o dono da loja", IVORY, f=B))
    dots = "".join(f'<circle cx="{560+ (i%7)*130}" cy="{450+(i//7)*130}" r="38" fill="{GOLD}" opacity="{0.55 + (i%3)*0.15}"/>' for i in range(21))
    sv("s26-arcos-dorados", BG + t(960, 200, 72, "BRASIL: ARCOS DORADOS") + t(960, 270, 36, "maior franqueada independente do McDonald’s no mundo", SLATE, f=B) + dots +
       t(960, 860, 40, "21 países e territórios da América Latina e Caribe", IVORY, f=B) +
       t(560, 990, 54, "2.520 lojas", GOLD) + t(1360, 990, 54, "US$ 273 mi em royalties", GOLD) + t(960, 1050, 24, "Fonte: Arcos Dorados, Form 20-F 2025", SLATE, f=B))
    flask = f'<path d="M-50,-150 L50,-150 L50,-60 L130,120 Q140,150 110,150 L-110,150 Q-140,150 -130,120 L-50,-60 Z" fill="none" stroke="{GOLD}" stroke-width="14" stroke-linejoin="round"/><path d="M-95,60 L95,60 L125,130 L-125,130 Z" fill="{GOLD}" opacity=".7"/>'
    sv("s27-laboratorio", BG + glow(700, 560, 420, .5) + f'<g transform="translate(700,560)">{flask}</g>' + t(1350, 520, 90, "LOJAS PRÓPRIAS") + t(1350, 640, 90, "= LABORATÓRIO", GOLD) +
       t(1350, 740, 38, "novidades testadas antes dos franqueados", SLATE, f=B))
    sv("s28-entao", BG + glow(960, 500, 500, .9) + t(960, 640, 520, "?", "url(#goldgrad)") + t(960, 900, 54, "ENTÃO, COMO ELE GANHA DINHEIRO?", IVORY))
    pil = lambda x, n, lab: card(x - 240, 330, 480, 440, DEEP, GOLD) + t(x, 520, 140, n, GOLD) + t(x, 660, 58, lab)
    sv("s29-tres-pilares", BG + t(960, 220, 60, "O NEGÓCIO DE VERDADE") + pil(440, "1", "O PONTO") + pil(960, "2", "A MARCA") + pil(1480, "3", "A FATIA") +
       t(960, 900, 40, "dono do imóvel · dono da marca · % das vendas de milhares de empresários", SLATE, f=B))
    sv("s30-hamburguer-chave", BG + glow(960, 540, 560, .8) + burger(620, 520, 230) + arrow(900, 520, 1080, 520) + key(1330, 540, 170, -20) + t(960, 930, 90, "…COMO <tspan fill=\"#D6A84B\">ALUGUEL</tspan>."))
    sv("s31-fim", BG + glow(960, 420, 480, .6) + symbol(960, 400, 230, 14) + t(960, 720, 90, "INSCREVA-SE") +
       t(960, 820, 44, "Qual empresa a gente investiga no próximo vídeo?", SLATE, f=B) + t(960, 930, 40, "@portrasdetudo", GOLD, f=B))

if __name__ == "__main__":
    scenes(); print("cenas ok")
