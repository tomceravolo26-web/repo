"""Narração com a voz do Tom (autorizada por ele), versão NATURAL. Padrão desde 28/12/2026: o Tom ouviu e escolheu esta voz.
Modelo: Qwen3-TTS 1.7B Base (Apache 2.0), local, grátis, CPU. Rode com o Python do ambiente próprio: .venv-voz/bin/python
Uso: .venv-voz/bin/python scripts/voz_natural.py <roteiro.txt> <saida.wav> [--ref assets/voz_tom/referencia_tom.wav] [--vel 1.06]
Por que é diferente de voz_clone.py: gera blocos de vários parágrafos (a entonação liga uma frase na outra), usa só o timbre da
referência (sem copiar o tom de leitura dela) e o ritmo.py mantém pausas variadas. NÃO use atempo extra depois.
Confere cada bloco com o Whisper (números têm de bater) e refaz com outra semente. Blocos prontos ficam em <saida>_blocos (retoma se cair).
Regra: só a voz do próprio Tom. Nunca clonar outra pessoa."""
import sys, os, re, gc, ctypes, difflib, subprocess, numpy as np, soundfile as sf
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.dirname(AQUI); sys.path.insert(0, AQUI)
opt = {"--ref": f"{RAIZ}/assets/voz_tom/referencia_tom.wav", "--vel": "1.06", "--modelo": f"{RAIZ}/assets/qwen3-tts-1.7b", "--tent": "3", "--max": "340"}
pos = []; i = 1
while i < len(sys.argv):
    if sys.argv[i] in opt: opt[sys.argv[i]] = sys.argv[i + 1]; i += 2
    else: pos.append(sys.argv[i]); i += 1
roteiro, saida = pos[:2]; base = os.path.splitext(saida)[0]; os.makedirs(base + "_blocos", exist_ok=True)
import torch, librosa, voz
from numeros_pt import so_numeros, para_algarismos
from qwen_tts import Qwen3TTSModel
torch.set_num_threads(os.cpu_count() or 2)
paras = [" ".join(p.split()) for p in open(roteiro).read().split("\n\n") if p.strip()]
blocos = []                                                     # parágrafos inteiros, até ~340 caracteres (~22 s) por bloco
for p in paras:
    if blocos and len(blocos[-1]) + len(p) < int(opt["--max"]): blocos[-1] += " " + p
    else: blocos.append(p)
rec = voz.reconhecedor(); m = None; pr = None
def ouvir(w, sr):
    a = librosa.resample(w, orig_sr=sr, target_sr=16000); txt = []; k = 0
    while k < len(a):                                           # Whisper ouve até 30 s: corta no ponto mais silencioso entre 18 e 27 s
        f = len(a)
        if f - k > 27 * 16000:
            z = a[k + 18 * 16000:k + 27 * 16000]; e = np.convolve(z ** 2, np.ones(3200), "valid"); f = k + 18 * 16000 + int(e.argmin()) + 1600
        s = rec.create_stream(); s.accept_waveform(16000, a[k:f]); rec.decode_stream(s); txt.append(s.result.text); k = f
    return " ".join(txt)
_n = lambda t: re.sub(r'\bnum(a?)\b', r'em um\1', t, flags=re.I)   # 'num' falado vira 'em um' na transcrição
def nota(ouvido, certo):
    n = lambda t: [voz.norm(x) for x in re.sub(r"[\d.,%$R]+", " ", para_algarismos(t)).split() if voz.norm(x)]
    sin = {"ta": "esta", "pra": "para", "pro": "para", "ce": "voce"}; f = lambda t: [sin.get(x, x) for x in n(t)]
    return difflib.SequenceMatcher(None, f(ouvido), f(certo)).ratio(), so_numeros(_n(ouvido)) == so_numeros(_n(certo))
partes = []; log = []
for b, t in enumerate(blocos):
    arq = f"{base}_blocos/{b:02d}.wav"; tx = f"{base}_blocos/{b:02d}.txt"
    if not (os.path.exists(arq) and os.path.exists(tx) and open(tx).read() == t):
        if m is None:
            m = Qwen3TTSModel.from_pretrained(opt["--modelo"], device_map="cpu", dtype=torch.bfloat16)
            pr = m.create_voice_clone_prompt(ref_audio=opt["--ref"], x_vector_only_mode=True)
        melhor = None
        for k in range(int(opt["--tent"])):
            torch.manual_seed(1 + 10 * k)
            w, sr = m.generate_voice_clone(text=t, language="Portuguese", voice_clone_prompt=pr, max_new_tokens=int(len(t) * 1.1) + 30)
            gc.collect(); ctypes.CDLL('libc.so.6').malloc_trim(0)
            w = np.asarray(w[0], np.float32); o = ouvir(w, sr); r, ok = nota(o, t); seg = len(w) / sr
            ritmo_ok = 9 < len(t) / seg < 20
            q = r + (0.3 if ok else 0) + (0.3 if ritmo_ok else 0)
            print(f"[{b}] tentativa {k+1}: {seg:.1f}s texto {r:.2f} números {'ok' if ok else 'CONFERIR: ' + o}", flush=True)
            if melhor is None or q > melhor[0]: melhor = (q, w, sr, r, ok, o)
            if r >= .92 and ok and ritmo_ok: break
        q, w, sr, r, ok, o = melhor; sf.write(arq, w, sr); open(tx, "w").write(t)
        open(f"{base}_blocos/{b:02d}.log", "w").write(("" if ok and r >= .92 else "ATENÇÃO, conferir: ") + f"texto {r:.2f}, números {ok}\nroteiro: {t}\nouvido:  {o}\n"); gc.collect()
        if b < len(blocos) - 1: sys.stdout.flush(); os.execv(sys.executable, [sys.executable] + sys.argv)   # a memória cresce a cada bloco e o processo trava no disco: recomeça limpo e retoma
    w, sr = sf.read(arq, dtype="float32"); w, _ = librosa.effects.trim(w, top_db=38); partes += [w, np.zeros(int(sr * (.38 if b % 2 else .46)), np.float32)]
    log.append(open(f"{base}_blocos/{b:02d}.log").read())
sf.write(base + "_bruto.wav", np.concatenate(partes[:-1]), sr)
subprocess.run([sys.executable, f"{AQUI}/ritmo.py", base + "_bruto.wav", saida, "--vel", opt["--vel"]], check=True)
open(base + "-voz-log.txt", "w").write("\n".join(log)); print("ok", saida, f"{sf.info(saida).duration:.1f}s", "| ATENÇÃO em", sum(l.startswith("ATEN") for l in log), "bloco(s)")
