"""Legenda com o texto do roteiro e os tempos reais da fala.
Uso: python3 legenda_roteiro.py <timing.json> [--trocas trocas.json]
Quando o locutor leu o roteiro e só o reconhecimento de fala errou palavras (nomes, termos), a legenda usa a grafia do
roteiro. As palavras que casam com a fala herdam o tempo real; as outras são distribuídas pelas sílabas no intervalo entre
elas. trocas.json: {"p.s": "texto realmente falado"} para frases em que o locutor falou diferente do roteiro."""
import json, sys, re, difflib
sys.path.insert(0, __file__.rsplit("/", 1)[0]); from voz import norm, silabas

def refaz(frase, texto):
    falado = frase.get("words", []); alvo = texto.split()
    if not falado: return frase
    a = [norm(w["w"]) for w in falado]; b = [norm(w) for w in alvo]
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False); out = [None] * len(alvo)
    for i, j, n in sm.get_matching_blocks():
        for k in range(n): out[j + k] = (falado[i + k]["start"], falado[i + k]["end"])
    t_ini, t_fim = frase["start"], frase["end"]; j = 0
    while j < len(alvo):
        if out[j]: j += 1; continue
        k = j
        while k < len(alvo) and not out[k]: k += 1
        t0 = out[j - 1][1] if j > 0 else t_ini; t1 = out[k][0] if k < len(alvo) else t_fim
        if t1 - t0 < 0.08 * (k - j): t1 = t0 + 0.08 * (k - j)
        pesos = [silabas(w) for w in alvo[j:k]]; tot = sum(pesos); acc = t0
        for m, p in zip(range(j, k), pesos):
            d = (t1 - t0) * p / tot; out[m] = (round(acc, 3), round(acc + d, 3)); acc += d
        j = k
    frase["words"] = [{"w": w, "start": s, "end": e} for w, (s, e) in zip(alvo, out)]; frase["text"] = texto
    return frase

if __name__ == "__main__":
    p = sys.argv[1]; T = json.load(open(p))
    trocas = json.load(open(sys.argv[sys.argv.index("--trocas") + 1])) if "--trocas" in sys.argv else {}
    for f in T["sentences"]:
        k = f"{f['para']}.{f['sent']}"
        refaz(f, trocas.get(k, f.get("roteiro") or f["text"]))
    T["legenda"] = "texto do roteiro com tempos reais" + (f"; {len(trocas)} frases com o texto falado" if trocas else "")
    json.dump(T, open(p, "w"), ensure_ascii=False, indent=1); print("ok", len(T["sentences"]), "frases")
