"""Narração local e gratuita com Kokoro (Apache-2.0), voz pt-BR.
Gera um WAV por frase, junta com pausas controladas e salva os tempos exatos de cada frase.
Uso: python3 tts.py <narracao.txt> <pasta_saida> [voz] [velocidade]
Saída: narracao.wav (44,1 kHz, estéreo, -16 LUFS aprox.) e timing.json"""
import sys, os, re, json, subprocess
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro

MODEL_DIR = os.path.join(os.path.dirname(__file__), "..", "assets", "tts_models")
PAUSE_SENT, PAUSE_PARA, PAUSE_ELLIPSIS = 0.32, 0.85, 0.7

def split_sentences(p):
    # divide em frases e marca reticências como pausa dramática
    parts = re.split(r"(?<=[.?!])\s+|(?<=\.\.\.)\s*", p.strip())
    out = []
    for s in parts:
        s = s.strip()
        if not s: continue
        out.append((s.replace("...", ","), s.endswith("...")))
    return out

def main(txt, outdir, voice="pf_dora", speed=1.0):
    os.makedirs(outdir, exist_ok=True)
    k = Kokoro(os.path.join(MODEL_DIR, "kokoro-v1.0.onnx"), os.path.join(MODEL_DIR, "voices-v1.0.bin"))
    paras = [p for p in open(txt, encoding="utf-8").read().split("\n\n") if p.strip()]
    sr = 24000; chunks = []; timing = []; t = 0.25
    chunks.append(np.zeros(int(sr * 0.25), dtype=np.float32))
    for pi, p in enumerate(paras):
        sents = split_sentences(p)
        for si, (s, dramatic) in enumerate(sents):
            a, sr = k.create(s, voice=voice, speed=speed, lang="pt-br")
            a = a.astype(np.float32)
            # remove silêncio nas bordas para ritmo consistente
            nz = np.where(np.abs(a) > 0.01)[0]
            if len(nz): a = a[max(0, nz[0] - 600): nz[-1] + 1200]
            d = len(a) / sr
            timing.append({"para": pi, "sent": si, "start": round(t, 3), "end": round(t + d, 3), "text": s})
            chunks.append(a); t += d
            gap = PAUSE_PARA if si == len(sents) - 1 else (PAUSE_ELLIPSIS if dramatic else PAUSE_SENT)
            chunks.append(np.zeros(int(sr * gap), dtype=np.float32)); t += gap
            print(f"p{pi}.{si} {d:5.2f}s  {s[:60]}", flush=True)
    audio = np.concatenate(chunks)
    raw = os.path.join(outdir, "_narracao_raw.wav"); sf.write(raw, audio, sr)
    final = os.path.join(outdir, "narracao.wav")
    # tratamento: passa-alta, leve compressão, normalização de loudness, 44,1 kHz estéreo
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", raw, "-af",
                    "highpass=f=70,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120,loudnorm=I=-16:TP=-1.5:LRA=9",
                    "-ar", "44100", "-ac", "2", final], check=True)
    os.remove(raw)
    json.dump({"voice": voice, "speed": speed, "total": round(t, 3), "sentences": timing}, open(os.path.join(outdir, "timing.json"), "w"), ensure_ascii=False, indent=1)
    print("OK", final, round(t, 1), "s")

if __name__ == "__main__":
    a = sys.argv
    main(a[1], a[2], a[3] if len(a) > 3 else "pf_dora", float(a[4]) if len(a) > 4 else 1.0)
