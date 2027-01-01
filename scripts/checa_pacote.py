"""Confere o PACOTE de um episódio (títulos, descrição, capítulos, tags, legendas) antes de ir para a fila.
Uso: python3 scripts/checa_pacote.py EP004-PIX [EP003-SAF ...]     (sai com 1 se houver ERRO)
Só lê arquivos; não acessa a internet nem altera nada. O vídeo em si continua com validate_video.py e revisao_completa.py.
Ideia das regras de título/capítulo: pedrambuilds/youtube-agent-skill (MIT), reescritas para pt-BR e para os arquivos desta fábrica.
ERRO = o YouTube recusa ou o texto está claramente errado. AVISO = olhar antes de aprovar. Limites de leitura são critério nosso."""
import glob, os, re, sys
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CEL = 60          # perto daqui o celular corta o título
CPS = 21          # letras por segundo: acima disso a legenda fica difícil de ler
INTERNO = re.compile(r"cole aqui|(?-i:\bTODO\b)|PREENCHER|\bxxx\b|lorem|\b[\w-]+\.md\b|preencha", re.I)

def seg(t):
    v = 0
    for p in t.split(":"): v = v * 60 + int(p)
    return v
def ler(p): return open(p, encoding="utf-8-sig").read()
def secao(t, nome):
    m = re.search(rf"^##[^\n]*{nome}[^\n]*\n(.*?)(?=^## |\Z)", t, re.S | re.M | re.I)
    return m.group(1).strip() if m else ""

def titulo(t, erros, avisos, onde):
    limpo = re.sub(r"\s*#shorts\b", "", t, flags=re.I).strip()
    if len(t) > 100: erros.append(f"{onde}: título com {len(t)} letras (máximo 100)")
    if re.search(r"[<>]", t): erros.append(f"{onde}: título com < ou >")
    if len(limpo) > CEL: avisos.append(f"{onde}: {len(limpo)} letras; no celular vira \"{limpo[:CEL-3].rstrip()}...\"")

def legenda(p):
    """Devolve (fim, erros, avisos) de um .srt."""
    e, a, ant, fim, rapidas, curtas = [], [], 0, 0, [], 0
    for b in re.split(r"\n\s*\n", ler(p).strip()):
        m = re.search(r"(\d+):(\d+):(\d+)[,.](\d+)\s*-->\s*(\d+):(\d+):(\d+)[,.](\d+)\s*\n(.*)", b, re.S)
        if not m: e.append("bloco ilegível: " + b[:40].replace("\n", " ")); continue
        g = [int(x) for x in m.groups()[:8]]; tx = " ".join(m.group(9).split())
        i = g[0]*3600 + g[1]*60 + g[2] + g[3]/1000; f = g[4]*3600 + g[5]*60 + g[6] + g[7]/1000
        if f <= i: e.append(f"tempo invertido em {i:.1f}s")
        if i < ant - 0.02: e.append(f"legendas sobrepostas em {i:.1f}s")
        if not tx: e.append(f"legenda vazia em {i:.1f}s")
        d = max(f - i, .01)
        if len(tx) / d > CPS and len(tx) > 12: rapidas.append((len(tx) / d, i, tx))
        curtas += d < 0.5
        ant = fim = f
    if rapidas:
        v, i, tx = max(rapidas); a.append(f"{len(rapidas)} legenda(s) rápida(s) demais; pior em {i:.1f}s ({v:.0f} letras/s): \"{tx[:45]}\"")
    if curtas: a.append(f"{curtas} legenda(s) com menos de 0,5 s")
    return fim, e, a

def confere(ep):
    base = os.path.join(RAIZ, ep if os.path.isdir(os.path.join(RAIZ, ep, "08_FINAL")) else os.path.join("episodes", ep), "08_FINAL"); erros, avisos = [], []
    meta = os.path.join(base, "metadados-youtube.md"); srts = sorted(glob.glob(os.path.join(base, "*.srt")))
    fim = 0
    if not srts: avisos.append("longo: nenhum .srt em 08_FINAL")
    for s in srts:
        fim, e, a = legenda(s); erros += [f"longo: {x}" for x in e]; avisos += [f"longo: {x}" for x in a]
    if not os.path.exists(meta): erros.append("falta metadados-youtube.md")
    else:
        t = ler(meta); m = re.search(r"\*\*(.+?)\*\*", secao(t, "t[ií]tulo"))
        if m: titulo(m.group(1), erros, avisos, "longo")
        else: avisos.append("longo: título principal não encontrado")
        d = secao(t, "Descri"); tags = re.sub(r"\s+", " ", secao(t, "Tags"))
        if not d: erros.append("longo: sem descrição")
        if len(d) > 5000: erros.append(f"longo: descrição com {len(d)} letras (máximo 5000)")
        if len(tags) > 500: erros.append(f"longo: tags com {len(tags)} letras (máximo 500)")
        for l in d.splitlines():
            if INTERNO.search(l): erros.append(f"longo: recado interno na descrição: \"{l.strip()[:80]}\"")
        if not re.search(r"\bFontes?\b", d): avisos.append("longo: descrição sem fontes")
        if not re.search(r"voz (sint|do criador)|clonad|por IA", d, re.I): avisos.append("longo: descrição não diz que a voz usa IA")
        cap = [(seg(x), n) for x, n in re.findall(r"^((?:\d+:)?\d{1,2}:\d{2})\s+(.+)$", d, re.M)]
        if len(cap) < 3: avisos.append("longo: menos de 3 capítulos (o YouTube não mostra)")
        elif cap[0][0] != 0: erros.append("longo: o 1º capítulo precisa ser 0:00")
        for (x, n), (y, _) in zip(cap, cap[1:]):
            if y - x < 10: erros.append(f"longo: capítulo \"{n}\" com menos de 10 s ou fora de ordem")
        if cap and fim and cap[-1][0] > fim - 10: erros.append(f"longo: último capítulo passa do fim do vídeo ({fim:.0f}s)")
    ms = os.path.join(base, "shorts", "metadados-shorts.md"); vistos = {}
    linhas = re.findall(r"^\|\s*(\d+)\s*\|\s*(\S+\.mp4)\s*\|\s*(.+?)\s*\|", ler(ms), re.M) if os.path.exists(ms) else []
    if not linhas: avisos.append("shorts: metadados-shorts.md ausente ou sem tabela")
    for n, arq, tt in linhas:
        titulo(tt, erros, avisos, f"short {n}")
        if tt.lower() in vistos: erros.append(f"short {n}: mesmo título do short {vistos[tt.lower()]}")
        vistos[tt.lower()] = n; s = os.path.join(base, "shorts", arq[:-4] + ".srt")
        if not os.path.exists(s): avisos.append(f"short {n}: falta {os.path.basename(s)}"); continue
        _, e, a = legenda(s); erros += [f"short {n}: {x}" for x in e]; avisos += [f"short {n}: {x}" for x in a]
    return erros, avisos

if __name__ == "__main__":
    if len(sys.argv) < 2: print(__doc__); sys.exit(2)
    ruim = 0
    for ep in sys.argv[1:]:
        e, a = confere(ep); ruim += len(e); print(f"\n== {ep}: {len(e)} erro(s), {len(a)} aviso(s)")
        for x in e: print("  ERRO  ", x)
        for x in a: print("  AVISO ", x)
    sys.exit(1 if ruim else 0)
