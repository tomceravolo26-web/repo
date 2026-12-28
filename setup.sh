# Whisper small (transcrição offline da voz do Tom), sherpa-onnx, publicado no GitHub
pip install -q --break-system-packages sherpa-onnx
if [ ! -f assets/asr/sherpa-onnx-whisper-small/small-encoder.int8.onnx ]; then
  mkdir -p assets/asr && curl -sL -o /tmp/ws.tar.bz2 https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-small.tar.bz2 && tar xjf /tmp/ws.tar.bz2 -C assets/asr && rm -f /tmp/ws.tar.bz2 assets/asr/sherpa-onnx-whisper-small/small-encoder.onnx assets/asr/sherpa-onnx-whisper-small/small-decoder.onnx
fi
# Voz clonada do Tom (autorizada por ele): Chatterbox Multilingual pt-BR (MIT). Precisa de huggingface.co e *.hf.co liberados.
pip install -q --break-system-packages chatterbox-tts
python3 - <<'PY'
import os
from huggingface_hub import snapshot_download
snapshot_download('ResembleAI/chatterbox', allow_patterns=['ve.pt','conds.pt','grapheme_mtl_merged_expanded_v1.json','Cangjie5_TC.json','s3gen.pt','t3_mtl23ls_v2.safetensors'], local_dir='assets/chatterbox')
snapshot_download('ResembleAI/Chatterbox-Multilingual-pt-br', allow_patterns=['t3_pt_br.safetensors','s3gen_v3.pt'], local_dir='assets/chatterbox-ptbr')
d='assets/chatterbox-ptbr'
for a,b in [('t3_pt_br.safetensors','t3_mtl23ls_v2.safetensors'),('s3gen_v3.pt','s3gen.pt')]:
    if not os.path.exists(f'{d}/{b}'): os.symlink(a, f'{d}/{b}')
for f in ['ve.pt','conds.pt','grapheme_mtl_merged_expanded_v1.json','Cangjie5_TC.json']:
    if not os.path.exists(f'{d}/{f}'): os.symlink(f'../chatterbox/{f}', f'{d}/{f}')
PY
# VOZ PADRÃO desde 28/12/2026: voz do Tom com Qwen3-TTS 1.7B (Apache 2.0), em ambiente separado (usa outra versão do transformers)
[ -x .venv-voz/bin/python ] || python3 -m venv .venv-voz --system-site-packages
.venv-voz/bin/pip install -q qwen-tts
.venv-voz/bin/python -c "from huggingface_hub import snapshot_download as d; d('Qwen/Qwen3-TTS-12Hz-1.7B-Base', local_dir='assets/qwen3-tts-1.7b')"
