# Cartoon em nanquim (Shorts desenhados em código)

- `PAUTAS.md`: 10 histórias com fontes
- `kit.py`: motor reutilizável (nanquim, texturas, câmera, acabamento, legenda)
- `ep01_cacareco/`: `arte.py` (elenco e cenário), `teste.py` (cena de teste), `ROTEIRO.md`, `folha_elenco.jpg`

Rodar: `apt-get install librsvg2-bin`, `pip install scipy opencv-python-headless pillow numpy soundfile kokoro-onnx`, instalar `fonts/Fredoka.ttf` (licença OFL), gerar a voz com `scripts/tts.py` a partir de `ep01_cacareco/teste/narracao.txt` e depois `python3 ep01_cacareco/teste.py render`.
As pausas da narração do teste são mais curtas que o padrão da fábrica: 0,12 s entre frases e 0,28 s nas reticências (`PAUSE_*` em `tts.py`), velocidade 1,05.
Elenco e cenário são de um episódio só: não reaproveitar em outra história. Nada é publicado sem autorização do Tom.
