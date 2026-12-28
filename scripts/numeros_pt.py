"""Converte números por extenso em português para algarismos (para conferir o que a voz falou contra o roteiro)."""
import re
U = {"zero":0,"um":1,"uma":1,"dois":2,"duas":2,"três":3,"tres":3,"quatro":4,"cinco":5,"seis":6,"sete":7,"oito":8,"nove":9,"dez":10,"onze":11,"doze":12,
     "treze":13,"catorze":14,"quatorze":14,"quinze":15,"dezesseis":16,"dezessete":17,"dezoito":18,"dezenove":19,"vinte":20,"trinta":30,"quarenta":40,
     "cinquenta":50,"sessenta":60,"setenta":70,"oitenta":80,"noventa":90,"cem":100,"cento":100,"duzentos":200,"duzentas":200,"trezentos":300,
     "quatrocentos":400,"quinhentos":500,"seiscentos":600,"setecentos":700,"oitocentos":800,"novecentos":900}
M = {"mil":1000, "milhão":10**6, "milhões":10**6, "bilhão":10**9, "bilhões":10**9}
def para_algarismos(t):
    t = re.sub(r"\bpor cento\b", "%", t.lower())
    toks = re.findall(r"[\wÀ-ÿ%$,.]+|\S", t.lower()); out = []; i = 0
    while i < len(toks):
        w = toks[i].strip(",.")
        if w in U or (w == "mil" and i + 1 < len(toks)):
            tot = 0; cur = 0; j = i; dec = bool(out) and out[-1] == 'vírgula'   # parte decimal: o multiplicador fica para depois
            while j < len(toks):
                x = toks[j].strip(",."); 
                if x in U: cur += U[x]
                elif x in M and not dec: tot += max(cur, 1) * M[x]; cur = 0
                elif x == "e" and j + 1 < len(toks) and (toks[j + 1].strip(",.") in U): pass
                else: break
                j += 1
                if toks[j - 1].endswith(","): break
            out.append(str(tot + cur)); i = j
        else: out.append(toks[i]); i += 1
    s = " ".join(out)
    s = re.sub(r"(\d) vírgula (\d)", r"\1,\2", s); s = s.replace(" por cento", "%")
    return s
def so_numeros(t):
    t = re.sub(r"(?<=\d)\.(?=\d{3})", "", t)
    _m = lambda m: str(round(float(m.group(1).replace(",", ".")) * M[m.group(2)]))
    t = re.sub(r"(\d+(?:,\d+)?) (mil|milhão|milhões|bilhão|bilhões)\b", _m, t)   # "12 mil" já em algarismos (Whisper) antes de converter o resto
    t = para_algarismos(t); t = re.sub(r"(?<=\d)\.(?=\d{3})", "", t)
    t = re.sub(r"(\d+(?:,\d+)?) (mil|milhão|milhões|bilhão|bilhões)\b", lambda m: str(round(float(m.group(1).replace(",", ".")) * M[m.group(2)])), t)
    return re.findall(r"\d+(?:,\d+)?", t)
