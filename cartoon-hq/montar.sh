#!/bin/bash
# Prepara uma máquina Linux limpa para o estilo cartoon. Só fontes grátis e de uso comercial livre.
set -e
cd "$(dirname "$0")"; M="${MODELOS:-$HOME/modelos}"; mkdir -p "$M" recortes out
[ "$(free -m | awk '/Swap/{print $2}')" -gt 8000 ] || { fallocate -l 12G /swapf && chmod 600 /swapf && mkswap /swapf && swapon /swapf; } || echo "sem swap: gere uma imagem por vez"
[ -x v/bin/python ] || python3 -m venv v --system-site-packages
v/bin/pip install -q openvino tokenizers huggingface_hub skia-python pillow numpy scipy opencv-python-headless soundfile
[ -x vvoz/bin/python ] || python3 -m venv vvoz --system-site-packages
vvoz/bin/pip install -q qwen-tts soundfile librosa
v/bin/python - "$M" <<'P'
import sys;from huggingface_hub import snapshot_download as d;M=sys.argv[1]
d('OpenVINO/FLUX.2-klein-4B-int8-ov',local_dir=M+'/klein')                     # Apache 2.0
d('Qwen/Qwen3-TTS-12Hz-1.7B-Base',local_dir=M+'/qwen3-tts-1.7b')               # Apache 2.0
d('jonatasgrosman/wav2vec2-large-xlsr-53-portuguese',local_dir=M+'/w2v',allow_patterns=['config.json','preprocessor_config.json','vocab.json','special_tokens_map.json','pytorch_model.bin'])
P
ln -sfn "$M/qwen3-tts-1.7b" ../assets/qwen3-tts-1.7b
echo "MONTADO. Falta só a voz de referência do Tom em ../assets/voz_tom/referencia_tom.wav (Google Drive: referencia_tom_por_tras_de_tudo.wav)"
echo "Use: export KLEIN=$M/klein W2V=$M/w2v"
