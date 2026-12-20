"""Narração com a voz CLONADA do Tom (autorizada por ele em 19/12/2026).
Modelo: Chatterbox Multilingual pt-BR (Resemble AI, licença MIT), local e grátis, em CPU.
Uso: python3 voz_clone.py <roteiro.txt> <saida.wav> [--ref assets/voz_tom/referencia_tom.wav] [--exag 0.5] [--cfg 0.5]
Gera frase a frase, confere cada frase com o Whisper (refaz até 2 vezes se faltar palavra) e junta com pausas naturais.
Depois rode voz.py na saída (tratamento, tempos por palavra, relatório).
Regra: só a voz do próprio Tom, com a autorização dele. Nunca clonar a voz de outra pessoa."""
import sys, os, re, difflib, numpy as np, soundfile as sf
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.dirname(AQUI); sys.path.insert(0, AQUI)
opts = {"--ref": os.path.join(RAIZ, "assets/voz_tom/referencia_tom.wav"), "--exag": "0.5", "--cfg": "0.5", "--modelo": os.path.join(RAIZ, "assets/chatterbox-ptbr")}
pos = []; i = 1
while i < len(sys.argv):
    if sys.argv[i] in opts: opts[sys.argv[i]] = sys.argv[i + 1]; i += 2
    else: pos.append(sys.argv[i]); i += 1
roteiro, saida = pos[:2]; exag, cfg = float(opts["--exag"]), float(opts["--cfg"])
import gc, torch, librosa; torch.set_num_threads(os.cpu_count() or 2)
from chatterbox.models.s3gen import S3Gen
_o = S3Gen.load_state_dict                        # o decodificador v3 do pacote pt-BR não traz 2 buffers que o código recalcula
S3Gen.load_state_dict = lambda self, sd, strict=True, **k: _o(self, sd, strict=False, **k)
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
import voz
m = ChatterboxMultilingualTTS.from_local(opts["--modelo"], "cpu"); m.prepare_conditionals(opts["--ref"], exaggeration=exag)
rec = voz.reconhecedor()
def ouvir(w):
    a = librosa.resample(w, orig_sr=m.sr, target_sr=16000); s = rec.create_stream(); s.set_option("max_tokens_per_second", "12")
    s.accept_waveform(16000, a); rec.decode_stream(s); return s.result.text
from numeros_pt import so_numeros, para_algarismos
def parecido(ouvido, roteiro):
    """1,0 = igual. Números têm de bater exatamente (um número errado zera a nota); palavras comparadas sem os números."""
    if so_numeros(ouvido) != so_numeros(roteiro): return 0.0
    n = lambda t: [voz.norm(x) for x in re.sub(r"[\d.,%$R]+", " ", para_algarismos(t)).split() if voz.norm(x)]
    return difflib.SequenceMatcher(None, n(ouvido), n(roteiro)).ratio()
paras = [p.strip() for p in open(roteiro).read().split("\n\n") if p.strip()]
out = []; log = []; novas = 0; MAXN = int(os.environ.get('CLONE_MAX_NOVAS', '10'))   # reinicia o processo a cada N frases novas (o modelo vaza memória em CPU)
for i, p in enumerate(paras):
    frases = [f for f in re.split(r"(?<=[.!?…])\s+", p) if f.strip()]
    for j, f in enumerate(frases):
        melhor = None; cache = os.path.join(os.path.splitext(saida)[0] + "_frases", f"{i:02d}_{j:02d}.wav")
        if os.path.exists(cache):                    # frase já gerada: reaproveita se ainda passa na conferência
            w0, _ = sf.read(cache, dtype="float32"); r0 = parecido(ouvir(w0), f)
            if r0 >= 0.85: melhor = (w0, r0)
        if not melhor and novas >= MAXN: print('reiniciando para liberar memória', flush=True); sys.exit(3)
        ntent = 0
        for tent in range(0 if melhor else 4):
            ntent += 1
            w = m.generate(f, language_id="pt", exaggeration=exag, cfg_weight=cfg).squeeze().cpu().numpy()
            r = parecido(ouvir(w), f)
            if melhor is None or r > melhor[1]: melhor = (w, r)
            if r >= 0.85: break
        novas += 1 if ntent else 0
        w, r = melhor; os.makedirs(os.path.dirname(cache), exist_ok=True); sf.write(cache, w, m.sr)
        if r < 0.85: log.append(f"ATENÇÃO [{i}.{j}] conferência baixa ({r:.2f}): revisar esta frase")
        gc.collect()
        out += [w, np.zeros(int(m.sr * (0.30 if j < len(frases) - 1 else 0.55)), np.float32)]
        log.append(f"[{i}.{j}] {len(w)/m.sr:.1f}s conferência {r:.2f} tentativas {ntent}: {f}"); print(log[-1], flush=True)
sf.write(saida, np.concatenate(out), m.sr)
open(os.path.splitext(saida)[0] + "-clone-log.txt", "w").write("\n".join(log) + "\n"); print("ok", saida)
