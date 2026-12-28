"""Acabamento leve da narração: limita pausas longas (sem igualar todas), ajusta o andamento e o volume.
Uso: python3 ritmo.py entrada.wav saida.wav [--max 0.45] [--vel 1.0]"""
import sys, subprocess, re, numpy as np, soundfile as sf
def arg(n, d): return float(sys.argv[sys.argv.index(n) + 1]) if n in sys.argv else d
src, dst = sys.argv[1:3]; mx, vel = arg("--max", .45), arg("--vel", 1.0)
a, sr = sf.read(src, dtype="float32"); a = a if a.ndim == 1 else a.mean(1)
r = subprocess.run(["ffmpeg", "-hide_banner", "-i", src, "-af", "silencedetect=noise=-38dB:d=0.15", "-f", "null", "-"], capture_output=True, text=True).stderr
st = [float(x) for x in re.findall(r"silence_start: (-?[\d.]+)", r)]; en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r)]
out, cur = [], 0
for s, e in zip(st, en):
    d = e - s; alvo = 0.04 if s <= 0.05 else (d if d <= mx else mx + (d - mx) * .25)   # comprime o excesso, mantém a variação
    if d - alvo < .02: continue
    c0, c1 = int((s + alvo / 2) * sr), int((e - alvo / 2) * sr); seg = a[cur:c0].copy(); f = min(240, len(seg))
    if f: seg[-f:] *= np.linspace(1, 0, f)
    out.append(seg); cur = c1; a[cur:cur + 240] *= np.linspace(0, 1, len(a[cur:cur + 240]))
out.append(a[cur:]); sf.write(dst + ".tmp.wav", np.concatenate(out), sr)
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", dst + ".tmp.wav", "-af", f"atempo={vel},highpass=f=65,equalizer=f=3500:t=q:w=1:g=1.5,acompressor=threshold=-20dB:ratio=2:attack=15:release=180,loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", "48000", "-ac", "1", dst], check=True)
subprocess.run(["rm", dst + ".tmp.wav"])
