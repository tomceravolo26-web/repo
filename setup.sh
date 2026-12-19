#!/bin/bash
# Prepara um ambiente Linux novo para rodar a fábrica (usado pelas tarefas agendadas).
set -e
cd "$(dirname "$0")"
pip install -q --break-system-packages kokoro-onnx soundfile opencv-python-headless global-land-mask scipy numpy pillow
mkdir -p assets/tts_models
B=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
[ -f assets/tts_models/kokoro-v1.0.onnx ] || curl -sL -o assets/tts_models/kokoro-v1.0.onnx $B/kokoro-v1.0.onnx
[ -f assets/tts_models/voices-v1.0.bin ] || curl -sL -o assets/tts_models/voices-v1.0.bin $B/voices-v1.0.bin
mkdir -p ~/.fonts && cp assets/fonts/* ~/.fonts/ && fc-cache -f >/dev/null
which ffmpeg rsvg-convert >/dev/null || echo "AVISO: instale ffmpeg e librsvg2-bin"
echo "Fábrica pronta."
