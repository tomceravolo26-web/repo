"""Gera a voz dos 8 vídeos. FALA troca a escrita pela pronúncia, sem mexer na legenda. Uso: python3 voz.py [ID...]"""
import sys, os
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI + "/../../scripts")
import tts
from kokoro_onnx import Kokoro
FALA = {"Santos-Dumont": "Santos Dumôn", "Aída de Acosta": "Aída de Acósta", "Wright": "Ráit", "Eiffel": "Eifél"}
_c = Kokoro.create
def create(s, texto, **k):
    for a, b in FALA.items(): texto = texto.replace(a, b)
    return _c(s, texto, **k)
Kokoro.create = create
tts.PAUSE_SENT, tts.PAUSE_PARA, tts.PAUSE_ELLIPSIS = .12, .22, .28
for i in sys.argv[1:] or ["longo"] + [f"short{k:02d}" for k in range(1, 8)]:
    tts.main(f"{AQUI}/roteiros/{i}.txt", f"{AQUI}/filme/{i}/audio", "pf_dora", 1.0 if i == "longo" else 1.05)
