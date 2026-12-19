"""Narração com a VOZ DO TOM: organiza, trata, transcreve e alinha a gravação ao roteiro.

Uso:
  python3 voz.py <pasta_ep> <roteiro.txt> <arquivo1> [arquivo2 ...] [--saida 03_AUDIO] [--sem-cortar-pausas]

O que faz (sem IA de voz; a gravação original é a narração):
 1. Lê cada arquivo (m4a, mp3, wav, ogg, opus...), mede duração, pico, ruído de fundo, clipping e loudness.
 2. Ordena: pelo número no nome do arquivo; se não houver, pela posição do conteúdo no roteiro (após transcrever).
 3. Trata com leveza: passa-alta 70 Hz, redução de ruído suave (afftdn), corte de embolamento em 250 Hz,
    presença +2 dB em 3,5 kHz, de-esser, compressão 2,5:1, loudness −16 LUFS. Pausas acima de 1,1 s viram 0,75 s
    (respiração e pausas normais ficam).
 4. Transcreve com Whisper small (offline, sherpa-onnx) por trechos entre pausas.
 5. Alinha o que foi FALADO ao roteiro (parágrafo/frase), corrigindo grafia de nomes pelo glossário do roteiro.
    Tempos: início e fim de cada trecho vêm das pausas reais (precisão ~0,05 s); dentro do trecho,
    as palavras são distribuídas pelo tamanho (estimativa, ~0,2 s). O relatório diz isso.
 6. Grava narracao.wav + timing.json (mesmo formato do tts.py, com "words") + revisao-audio.md.
"""
import os, sys, re, json, glob, subprocess, difflib, unicodedata
import numpy as np, soundfile as sf

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
ASR = os.environ.get("ASR_DIR", os.path.join(ROOT, "assets/asr/sherpa-onnx-whisper-small"))
SR = 48000

def sh(cmd): return subprocess.run(cmd, capture_output=True, text=True)

def norm(w):
    w = unicodedata.normalize("NFD", w.lower()); w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9%]", "", w)

def ruido_db(p):
    """ruído de fundo: nível RMS do 5º percentil de janelas de 50 ms (dBFS)"""
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout
    x = np.frombuffer(r, np.float32)
    if len(x) < 1600: return None
    n = len(x) // 800; rms = np.sqrt((x[:n * 800].reshape(n, 800) ** 2).mean(1) + 1e-12)
    return round(float(20 * np.log10(np.percentile(rms, 5))), 1)

def medir(p):
    r = sh(["ffmpeg", "-hide_banner", "-i", p, "-af", "astats=metadata=0,ebur128=peak=true", "-f", "null", "-"]).stderr
    def g(pat, default=None):
        m = re.findall(pat, r); return float(m[-1]) if m else default
    return {"dur": float(sh(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]).stdout or 0),
            "lufs": g(r"I:\s+(-?[\d.]+) LUFS"), "pico_dbtp": g(r"Peak:\s+(-?[\d.]+) dBFS"),
            "ruido_db": ruido_db(p), "clipping": int(g(r"Number of samples clipped:\s+(\d+)", 0) or 0) if "clipped" in r else 0}

def tratar(src, dst):
    af = ("highpass=f=70,afftdn=nf=-28:nr=10:tn=1,equalizer=f=250:t=q:w=1.2:g=-2,equalizer=f=3500:t=q:w=1.0:g=2,"
          "deesser=i=0.4,acompressor=threshold=-20dB:ratio=2.5:attack=15:release=180:makeup=2,loudnorm=I=-16:TP=-1.5:LRA=11")
    sh(["ffmpeg", "-y", "-v", "error", "-i", src, "-af", af, "-ar", str(SR), "-ac", "1", dst])

def pausas(path, noise="-38dB", d=0.22):
    r = sh(["ffmpeg", "-hide_banner", "-i", path, "-af", f"silencedetect=noise={noise}:d={d}", "-f", "null", "-"]).stderr
    st = [float(x) for x in re.findall(r"silence_start: (-?[\d.]+)", r)]; en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r)]
    return list(zip(st, en + [None] * (len(st) - len(en))))

def encurtar_pausas(a, sr, sil, limite=1.1, alvo=0.75):
    """pausas longas viram 'alvo' segundos (corta no meio do silêncio, com fade de 20 ms); retorna áudio e mapa de tempo"""
    out, mapa, cur, pos = [], [], 0, 0.0
    for s, e in sil:
        if e is None or e - s <= limite: continue
        cut0 = s + alvo / 2; cut1 = e - alvo / 2
        i0, i1 = int(cut0 * sr), int(cut1 * sr)
        seg = a[cur:i0].copy(); out.append(seg); mapa.append((cur / sr, i0 / sr, pos)); pos += len(seg) / sr; cur = i1
    seg = a[cur:]; out.append(seg); mapa.append((cur / sr, len(a) / sr, pos))
    for k in range(len(out) - 1):                       # fades curtos nas emendas
        f = min(int(0.02 * sr), len(out[k]), len(out[k + 1]))
        if f: out[k][-f:] *= np.linspace(1, 0, f); out[k + 1][:f] *= np.linspace(0, 1, f)
    return np.concatenate(out), mapa

def reconhecedor():
    import sherpa_onnx
    return sherpa_onnx.OfflineRecognizer.from_whisper(encoder=f"{ASR}/small-encoder.int8.onnx", decoder=f"{ASR}/small-decoder.int8.onnx",
                                                      tokens=f"{ASR}/small-tokens.txt", language="pt", task="transcribe", num_threads=2)

VOG = re.compile(r"[aeiouáéíóúâêôãõàü]+", re.I)
def silabas(w): return max(1, len(VOG.findall(w)))

def micro_segmentos(a16, b0, b1):
    """micro-pausas (≥70 ms abaixo do ruído) dentro de um trecho: fronteiras reais entre grupos de palavras"""
    x = a16[int(b0 * 16000): int(b1 * 16000)]
    if len(x) < 3200: return [(b0, b1)]
    n = len(x) // 160; rms = np.sqrt((x[:n * 160].reshape(n, 160) ** 2).mean(1) + 1e-12); db = 20 * np.log10(rms)
    thr = max(np.percentile(db, 15) + 6, db.max() - 32); quiet = db < thr; segs = []; i = 0; start = 0
    while i < n:
        if quiet[i]:
            j = i
            while j < n and quiet[j]: j += 1
            if j - i >= 7 and i > start: segs.append((b0 + start * .01, b0 + i * .01)); start = j
            i = j
        else: i += 1
    if start < n: segs.append((b0 + start * .01, b1))
    return segs or [(b0, b1)]

def distribuir(toks, segs):
    """espalha as palavras pelos micro-segmentos na proporção das sílabas (respeita as fronteiras reais)"""
    sil = [silabas(w) for w in toks]; tot_s = sum(sil); dur = sum(e - s for s, e in segs)
    out = []; acc = 0.0
    def tempo(frac):                                   # fração do tempo de fala → instante real (pulando as micro-pausas)
        alvo = frac * dur
        for s, e in segs:
            if alvo <= e - s: return s + alvo
            alvo -= e - s
        return segs[-1][1]
    for w, k in zip(toks, sil):
        t0 = tempo(acc / tot_s); acc += k; t1 = tempo(acc / tot_s); out.append((w, t0, t1))
    return out

def transcrever(a, sr, rec, sil):
    """trechos de fala entre pausas (juntando trechos curtos, até ~20 s) → texto do Whisper + palavras com tempo estimado"""
    a16 = a if sr == 16000 else np.interp(np.arange(0, len(a), sr / 16000), np.arange(len(a)), a).astype(np.float32)
    dur = len(a) / sr; falas = []; t = 0.0
    for s, e in sil:
        if s > t + 0.05: falas.append([t, s])
        t = e if e is not None else dur
    if t < dur - 0.05: falas.append([t, dur])
    def rms50(b0, b1):
        x = a16[int(b0 * 16000): int(b1 * 16000)]; n = len(x) // 800
        return np.sqrt((x[:n * 800].reshape(n, 800) ** 2).mean(1) + 1e-12)
    picadas = []
    for f0, f1 in falas:                                # fala corrida longa (Whisper só aceita < 30 s): corta nos pontos mais silenciosos
        segs = [[f0, f1]]
        while any(b - a > 18 for a, b in segs):
            i = next(k for k, (a, b) in enumerate(segs) if b - a > 18); a, b = segs[i]
            r = rms50(a, b); lo, hi = int(5 / 0.05), len(r) - int(5 / 0.05)
            j = lo + int(np.argmin(np.convolve(r, np.ones(5) / 5, "same")[lo:hi])); c = a + j * 0.05
            segs[i:i + 1] = [[a, c], [c, b]]
        picadas += segs
    falas = picadas
    blocos = []
    for f in falas:                                     # junta falas curtas
        if blocos and (f[0] - blocos[-1][1] < 0.35 or blocos[-1][1] - blocos[-1][0] < 1.2) and f[1] - blocos[-1][0] < 20: blocos[-1][1] = f[1]
        else: blocos.append(list(f))
    words = []
    for b0, b1 in blocos:
        s = rec.create_stream(); s.set_option("max_tokens_per_second", "12"); s.accept_waveform(16000, a16[int(max(0, b0 - .05) * 16000): int(min(dur, b1 + .05) * 16000)]); rec.decode_stream(s)
        toks = s.result.text.strip().split()
        if not toks: continue
        for w, t0, t1 in distribuir(toks, micro_segmentos(a16, b0, b1)):
            words.append({"w": w, "start": round(t0, 3), "end": round(t1, 3), "bloco": [round(b0, 3), round(b1, 3)]})
    return words

def frases_roteiro(txt):
    paras = [p.strip() for p in re.split(r"\n\s*\n", open(txt).read()) if p.strip()]; out = []
    for pi, p in enumerate(paras):
        sents = [x.strip() for x in re.split(r"(?<=[.!?…])\s+|(?<=\.\.\.)\s+", p) if x.strip()]
        for si, s in enumerate(sents): out.append({"para": pi, "sent": si, "text": s})
    return out

def glossario(frases):
    """termos do roteiro com maiúscula, acento ou sigla: usados para corrigir a grafia do que o Whisper ouviu"""
    termos = set()
    for f in frases:
        for w in re.findall(r"[\wÀ-ÿ'’-]+", f["text"]):
            if len(w) > 3 and (w[0].isupper() or any(c in w for c in "áéíóúâêôãõç")) : termos.add(w)
    return {norm(t): t for t in termos}

def alinhar(frases, words, gl):
    sw = [(i, norm(w)) for i, f in enumerate(frases) for w in f["text"].split()]
    tw = [norm(w["w"]) for w in words]
    sm = difflib.SequenceMatcher(a=[x[1] for x in sw], b=tw, autojunk=False)
    dono = [None] * len(words)                          # a que frase pertence cada palavra falada
    stoks = [w for f in frases for w in f["text"].split()]
    for a0, b0, n in sm.get_matching_blocks():
        for k in range(n):
            dono[b0 + k] = sw[a0 + k][0]
            if not re.search(r"\d", words[b0 + k]["w"]): words[b0 + k]["w"] = stoks[a0 + k]   # mesma palavra: usa a grafia do roteiro (acentos, maiúsculas, nomes)
    for op, a0, a1, b0, b1 in sm.get_opcodes():          # palavras trocadas/acrescentadas: herdam a frase vizinha
        if op in ("replace", "insert"):
            ref = sw[a0][0] if a0 < len(sw) else sw[-1][0]
            for k in range(b0, b1): dono[k] = dono[k] if dono[k] is not None else ref
    last = 0
    for k in range(len(dono)):
        if dono[k] is None: dono[k] = last
        last = dono[k] = max(dono[k], last)              # monotônico
    vocab = {x[1] for x in sw}
    for w in words:                                      # grafia de nomes pelo glossário (ex.: "conilom" → "conilon"), só em palavra fora do roteiro
        n = norm(w["w"])
        if n in vocab or len(n) < 4: continue
        cand = difflib.get_close_matches(n, list(gl), n=1, cutoff=0.86)
        if cand and n != cand[0]: w["corrigido_de"] = w["w"]; w["w"] = re.sub(r"[\wÀ-ÿ'’-]+", gl[cand[0]], w["w"], count=1)
    out, faltou = [], []
    for i, f in enumerate(frases):
        ws = [w for w, d in zip(words, dono) if d == i]
        if not ws: faltou.append(f); continue
        out.append({"para": f["para"], "sent": f["sent"], "start": ws[0]["start"], "end": ws[-1]["end"], "text": " ".join(w["w"] for w in ws),
                    "roteiro": f["text"], "words": [{"w": w["w"], "start": w["start"], "end": w["end"]} for w in ws]})
    diffs = [(o["roteiro"], o["text"]) for o in out if norm(o["roteiro"].replace(" ", "")) != norm(o["text"].replace(" ", ""))]
    return out, faltou, diffs

def main():
    a = sys.argv[1:]; ep, roteiro = a[0], a[1]
    saida = a[a.index("--saida") + 1] if "--saida" in a else "03_AUDIO"; cortar = "--sem-cortar-pausas" not in a
    arqs = [x for x in a[2:] if not x.startswith("--") and x not in (saida,)]
    od = os.path.join(ep, saida); os.makedirs(od, exist_ok=True); tmp = os.path.join(od, "_voz_tmp"); os.makedirs(tmp, exist_ok=True)
    num = lambda p: [int(x) for x in re.findall(r"\d+", os.path.basename(p))] or [10 ** 9]
    arqs = sorted(arqs, key=num)
    info = []
    for k, p in enumerate(arqs):
        m = medir(p); dst = os.path.join(tmp, f"{k:02d}.wav"); tratar(p, dst); m["arquivo"] = os.path.basename(p); m["tratado"] = dst; info.append(m)
    gap = np.zeros(int(0.45 * SR), np.float32); partes = []
    for m in info:
        x, _ = sf.read(m["tratado"], dtype="float32"); partes += [x, gap]
    audio = np.concatenate(partes[:-1]) if partes else np.zeros(1, np.float32)
    raw = os.path.join(tmp, "junto.wav"); sf.write(raw, audio, SR)
    if cortar: audio, _ = encurtar_pausas(audio, SR, pausas(raw, d=1.1))
    out_wav = os.path.join(od, "narracao.wav"); sf.write(out_wav, audio, SR)
    words = transcrever(audio, SR, reconhecedor(), pausas(out_wav))
    frases = frases_roteiro(roteiro); sents, faltou, diffs = alinhar(frases, words, glossario(frases))
    total = len(audio) / SR
    json.dump({"voice": "voz do Tom (gravação original)", "speed": 1.0, "total": round(total, 3), "sentences": sents, "fonte": "voz.py"},
              open(os.path.join(od, "timing.json"), "w"), ensure_ascii=False, indent=1)
    final = medir(out_wav)
    rel = ["# Revisão do áudio gravado", "", "| Arquivo | Duração | Loudness | Pico | Ruído de fundo | Clipping |", "|---|---|---|---|---|---|"]
    for m in info:
        rel.append(f"| {m['arquivo']} | {m['dur']:.1f} s | {m['lufs']} LUFS | {m['pico_dbtp']} dB | {m['ruido_db']} dB | {m['clipping']} amostras |")
    rel += ["", f"**Narração final:** {total:.1f} s · {final['lufs']} LUFS · pico {final['pico_dbtp']} dB (tratamento leve; pausas acima de 1,1 s encurtadas para 0,75 s)" if cortar else f"**Narração final:** {total:.1f} s (pausas mantidas)",
            "", "**Precisão da sincronização:** começo e fim de cada trecho vêm das pausas reais da gravação, e as micro-pausas internas (≥ 70 ms) também viram fronteiras. Entre duas fronteiras, o tempo de cada palavra é estimado pelas sílabas: é um alinhamento por pausas, não um reconhecimento palavra por palavra.", ""]
    alertas = []
    for m in info:
        if m["clipping"] > 50: alertas.append(f"- {m['arquivo']}: áudio estourado ({m['clipping']} amostras). Grave um pouco mais longe do microfone ou com volume de entrada menor.")
        if m["ruido_db"] is not None and m["ruido_db"] > -50: alertas.append(f"- {m['arquivo']}: ruído de fundo alto ({m['ruido_db']} dB). Grave num cômodo menor, com cortina ou roupas por perto, longe de ventilador ou geladeira.")
        if m["lufs"] is not None and m["lufs"] < -35: alertas.append(f"- {m['arquivo']}: gravação muito baixa ({m['lufs']} LUFS). Aproxime o celular (15 a 20 cm da boca).")
    rel += ["## Alertas de gravação", *(alertas or ["- Nenhum problema sério encontrado."]), ""]
    rel += ["## O que foi falado diferente do roteiro (a legenda segue o que foi falado)", *([f"- Roteiro: “{r}”\n  Falado: “{t}”" for r, t in diffs] or ["- Nada relevante."]), ""]
    corr = [w for w in words if "corrigido_de" in w]
    rel += ["## Grafias corrigidas pelo glossário do roteiro", *([f"- “{w['corrigido_de']}” → “{w['w']}” em {w['start']:.1f} s" for w in corr] or ["- Nenhuma."]), ""]
    rel += ["## Frases do roteiro que não encontrei na gravação (conferir)", *([f"- [{f['para']}.{f['sent']}] {f['text']}" for f in faltou] or ["- Nenhuma."])]
    open(os.path.join(od, "revisao-audio.md"), "w").write("\n".join(rel) + "\n")
    print(json.dumps({"narracao": out_wav, "dur": round(total, 2), "frases": len(sents), "faltando": len(faltou), "diferencas": len(diffs), "alertas": len(alertas)}, ensure_ascii=False))

if __name__ == "__main__":
    main()
