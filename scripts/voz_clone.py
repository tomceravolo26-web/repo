"""Narração com a voz CLONADA do Tom (autorizada por ele em 19/12/2026), modelo Chatterbox Multilingual (MIT, local, grátis).
Uso: python3 voz_clone.py <roteiro.txt> <saida.wav> [--ref assets/voz_tom/referencia_tom.wav] [--exag 0.5] [--cfg 0.5]
Gera frase a frase (o modelo é mais estável com trechos curtos), junta com pausas naturais e grava a narração.
Depois rode voz.py nessa saída para tratamento, transcrição, tempos por palavra e relatório.
Regra: só a voz do próprio Tom, com a autorização dele. Nunca clonar a voz de outra pessoa."""
import sys, os, re, numpy as np, soundfile as sf
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.dirname(AQUI)
def arg(k, d): return sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d
roteiro, saida = [a for a in sys.argv[1:] if not a.startswith("--") and a not in (arg("--ref", None), arg("--exag", None), arg("--cfg", None))][:2]
ref = arg("--ref", os.path.join(RAIZ, "assets/voz_tom/referencia_tom.wav")); exag = float(arg("--exag", 0.5)); cfg = float(arg("--cfg", 0.5))
import torch; torch.set_num_threads(os.cpu_count() or 2)
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
local = os.path.join(RAIZ, "assets/chatterbox")
m = ChatterboxMultilingualTTS.from_local(local, "cpu") if os.path.exists(os.path.join(local, "s3gen.pt")) else ChatterboxMultilingualTTS.from_pretrained("cpu")
m.prepare_conditionals(ref, exaggeration=exag)
paras = [p.strip() for p in open(roteiro).read().split("\n\n") if p.strip()]
out = []; sr = m.sr
for i, p in enumerate(paras):
    frases = [f for f in re.split(r"(?<=[.!?…])\s+", p) if f.strip()]
    for j, f in enumerate(frases):
        w = m.generate(f, language_id="pt", exaggeration=exag, cfg_weight=cfg).squeeze().cpu().numpy()
        out.append(w); out.append(np.zeros(int(sr * (0.32 if j < len(frases) - 1 else 0.6)), np.float32))
        print(f"[{i}.{j}] {len(w)/sr:.1f}s  {f[:60]}", flush=True)
sf.write(saida, np.concatenate(out), sr); print("ok", saida)
