#!/bin/bash
# Prepara uma máquina limpa para o estilo documentário. Rode depois de ../setup.sh (que cria ../.venv-voz). Leva uns 20 min. Só fontes grátis.
set -e
cd "$(dirname "$0")"; mkdir -p mod/da mod/w2v cap img depth cut sr wit out sheets tmpd
[ -x v/bin/python ] || python3 -m venv v
v/bin/pip install -q skia-python opencv-python-headless numpy scipy soundfile duckdb pyarrow pillow requests
for f in sfx/*.flac; do o="${f%.flac}.wav"; [ -f "$o" ] || ffmpeg -y -v error -i "$f" "$o"; done
g(){ [ -s "$2" ] || { curl -fsSL --retry 5 -o "$2.p" "$1" && mv "$2.p" "$2"; }; }
H=https://huggingface.co
for f in config.json model.safetensors preprocessor_config.json; do g $H/depth-anything/Depth-Anything-V2-Small-hf/resolve/main/$f mod/da/$f; done
for f in config.json preprocessor_config.json vocab.json special_tokens_map.json pytorch_model.bin; do g $H/jonatasgrosman/wav2vec2-large-xlsr-53-portuguese/resolve/main/$f mod/w2v/$f; done
g https://github.com/danielgatis/rembg/releases/download/v0.0.0/isnet-general-use.onnx mod/u2net_human.onnx
g https://github.com/xinntao/Real-ESRGAN/releases/download/v0.1.0/RealESRGAN_x4plus.pth mod/esr.pth
v/bin/python dl.py BootsofLagrangian/commoncatalog-cc-by-recap-qwen3p5-35b-a3b data/ cap 2
[ -s foto.db ] || v/bin/python db.py
echo MONTADO
