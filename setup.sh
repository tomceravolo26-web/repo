# Whisper small (transcrição offline da voz do Tom), sherpa-onnx, publicado no GitHub
pip install -q --break-system-packages sherpa-onnx
if [ ! -f assets/asr/sherpa-onnx-whisper-small/small-encoder.int8.onnx ]; then
  mkdir -p assets/asr && curl -sL -o /tmp/ws.tar.bz2 https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-small.tar.bz2 && tar xjf /tmp/ws.tar.bz2 -C assets/asr && rm -f /tmp/ws.tar.bz2 assets/asr/sherpa-onnx-whisper-small/small-encoder.onnx assets/asr/sherpa-onnx-whisper-small/small-decoder.onnx
fi
