"""Revisão sistemática do vídeo INTEIRO renderizado (etapas 1 e 2 do QC 3.0).
Uso: python3 revisao_completa.py <video.mp4> <pasta_saida> [--legendas legendas_posicao.json] [--passo 1.0]
- Técnica: resolução, fps, codecs, duração, integridade (decodifica tudo), quadros pretos/congelados, loudness, pico, silêncios.
- Audiovisual: 1 quadro por segundo do vídeo todo em folhas de contato (1 por minuto, com o tempo carimbado), para olhar trecho por trecho.
- Repetição: acusa planos quase idênticos que voltam em pontos distantes (imagem repetida).
- Monotonia: acusa trechos de 6 s ou mais com pouquíssima mudança na imagem.
- Áudio: loudness momentânea por segundo; trechos com música alta demais ou voz sumindo.
Gera revisao-completa.md com a lista de momentos para eu olhar e corrigir. Não substitui olhar as folhas."""
import os, sys, json, re, subprocess
import numpy as np, cv2

def sh(c): return subprocess.run(c, capture_output=True, text=True)
a = sys.argv[1:]; vid, out = a[0], a[1]; os.makedirs(out, exist_ok=True)
passo = float(a[a.index("--passo") + 1]) if "--passo" in a else 1.0
pr = json.loads(sh(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", vid]).stdout)
v = [s for s in pr["streams"] if s["codec_type"] == "video"][0]; au = [s for s in pr["streams"] if s["codec_type"] == "audio"]
dur = float(pr["format"]["duration"]); W, H = int(v["width"]), int(v["height"])
integ = sh(["ffmpeg", "-v", "error", "-i", vid, "-f", "null", "-"]).stderr.strip()
bd = sh(["ffmpeg", "-i", vid, "-vf", "blackdetect=d=0.4:pix_th=0.06", "-an", "-f", "null", "-"]).stderr
fz = sh(["ffmpeg", "-i", vid, "-vf", "freezedetect=n=0.002:d=3", "-an", "-f", "null", "-"]).stderr
blacks = re.findall(r"black_start:([\d.]+)", bd); freezes = re.findall(r"freeze_start: ([\d.]+)", fz)
eb = sh(["ffmpeg", "-i", vid, "-af", "ebur128=peak=true:metadata=1,ametadata=print:key=lavfi.r128.M", "-f", "null", "-"]).stderr
I = re.findall(r"I:\s+(-?[\d.]+) LUFS", eb); pk = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", eb)
mom = [float(x) for x in re.findall(r"lavfi.r128.M=(-?[\d.]+)", eb)]
sil = sh(["ffmpeg", "-i", vid, "-af", "silencedetect=noise=-45dB:d=1.5", "-f", "null", "-"]).stderr
silences = re.findall(r"silence_start: ([\d.]+)", sil)
# quadros: 1 por "passo" segundos
cap = cv2.VideoCapture(vid); fps = cap.get(cv2.CAP_PROP_FPS) or 30
frames, ts = [], []
t = 0.0
while t < dur:
    cap.set(cv2.CAP_PROP_POS_FRAMES, int(t * fps)); ok, fr = cap.read()
    if ok: frames.append(fr); ts.append(t)
    t += passo
cap.release()
small = [cv2.resize(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY), (48, int(48 * H / W))).astype(np.float32) for f in frames]
# folhas por minuto
tw = 240 if W > H else 150; th = int(tw * H / W)
for m in range(int(np.ceil(dur / 60))):
    idx = [i for i, x in enumerate(ts) if m * 60 <= x < (m + 1) * 60]
    if not idx: continue
    cols = 10 if W > H else 15; rows = int(np.ceil(len(idx) / cols)); sheet = np.full((rows * (th + 18), cols * tw, 3), 30, np.uint8)
    for k, i in enumerate(idx):
        r, c = divmod(k, cols); im = cv2.resize(frames[i], (tw, th)); sheet[r * (th + 18): r * (th + 18) + th, c * tw:(c + 1) * tw] = im
        cv2.putText(sheet, f"{int(ts[i] // 60)}:{ts[i] % 60:04.1f}", (c * tw + 4, r * (th + 18) + th + 14), 0, .45, (230, 230, 230), 1, cv2.LINE_AA)
    cv2.imwrite(os.path.join(out, f"folha-min{m + 1:02d}.jpg"), sheet, [cv2.IMWRITE_JPEG_QUALITY, 82])
# monotonia e repetição
diffs = [float(np.abs(small[i] - small[i - 1]).mean()) for i in range(1, len(small))]
mono, run = [], 0
for i, d in enumerate(diffs):
    run = run + passo if d < 1.2 else 0
    if run >= 6 and (not mono or ts[i + 1] - mono[-1] > 6): mono.append(ts[i + 1] - run)
rep = []
for i in range(len(small)):
    for j in range(i + int(20 / passo), len(small)):
        if np.abs(small[i] - small[j]).mean() < 2.0: rep.append((ts[i], ts[j])); break
_b = [(-60 < x < -26) for x in mom[::10]]   # ametadata imprime a cada 100 ms → 1 valor por segundo
voz_baixa, _r = [], 0
for i, b_ in enumerate(_b):                 # só trechos de 3 s seguidos (pausas naturais não contam)
    _r = _r + 1 if b_ else 0
    if _r == 3: voz_baixa.append(i - 2)
rel = ["# Revisão completa do vídeo (sistemática)", "", f"Arquivo: `{os.path.basename(vid)}` · {W}×{H} · {v.get('r_frame_rate')} fps · {v['codec_name']} + {au[0]['codec_name'] if au else 'SEM ÁUDIO'} {au[0].get('channels', '') if au else ''} canais · {dur:.1f} s", "",
       "## Etapa 1: técnica", f"- Integridade (decodificação completa): {'OK' if not integ else 'ERROS: ' + integ[:300]}",
       f"- Quadros pretos (≥ 0,4 s): {', '.join(blacks) + ' (conferir se é cena escura proposital)' if blacks else 'nenhum'}", f"- Imagem congelada (≥ 3 s): {', '.join(freezes) if freezes else 'nenhuma'}",
       f"- Loudness integrada: {I[-1] if I else '?'} LUFS (alvo −14) · pico {pk[-1] if pk else '?'} dBFS", f"- Silêncios ≥ 1,5 s: {', '.join(silences) if silences else 'nenhum'}",
       f"- Trechos de 3 s ou mais com áudio baixo demais (momentâneo < −26 LUFS): {len(voz_baixa)}" + (f" (a partir de {', '.join(str(x) + ' s' for x in voz_baixa[:10])})" if voz_baixa else ""),
       "", "## Etapa 2: audiovisual (todo o vídeo, 1 quadro por segundo)", f"- Folhas de contato: {int(np.ceil(dur / 60))} arquivos `folha-minNN.jpg` com {len(ts)} quadros no total. **Olhar todas antes de aprovar.**",
       f"- Trechos com imagem quase parada por 6 s ou mais: {', '.join(f'{x:.0f} s' for x in mono) if mono else 'nenhum'}",
       f"- Planos que se repetem em pontos distantes: {', '.join(f'{a:.0f}s≈{b:.0f}s' for a, b in rep[:12]) if rep else 'nenhum'}"]
if "--legendas" in a:
    L = json.load(open(a[a.index("--legendas") + 1])); cima = [x for x in L if x["posicao"] != "baixo"]
    rel.append(f"- Legendas: {len(L)} blocos; {len(cima)} movidos para cima porque havia conteúdo importante embaixo" + (f" (em {', '.join(str(x['t']) + ' s' for x in cima[:10])})" if cima else ""))
rel += ["", "## Etapa 3: revisão como espectador", "Preencher depois de ver as folhas e ouvir o áudio: história clara? narração agradável? algum trecho cansativo? o final entrega a promessa da abertura?"]
open(os.path.join(out, "revisao-completa.md"), "w").write("\n".join(rel) + "\n")
print(json.dumps({"ok": not integ and not blacks and not freezes, "folhas": int(np.ceil(dur / 60)), "monotonia": len(mono), "repeticoes": len(rep), "voz_baixa_s": len(voz_baixa)}))
