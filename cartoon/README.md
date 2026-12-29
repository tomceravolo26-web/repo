# Juro Que Aconteceu (cartoon em nanquim)

Canal, fila, calendário e checagem: `canal/README.md`. Como criar o canal: `canal/criar-canal.md`. Voz: `voz.py`.

- `PAUTAS.md`: 10 histórias com fontes
- `kit.py`: motor reutilizável (nanquim, texturas, câmera, acabamento, legenda)
- `ep01_cacareco/`: `arte.py`, `elenco2.py` e `cenarios.py` (desenhos), `teste.py` (cena 1), `filme.py` (cenas 2 a 15 e legendas), `som.py` (efeitos e trilha), `folha_cenas.jpg`, `ROTEIRO.md`, `folha_elenco.jpg`

Rodar: `apt-get install librsvg2-bin`, `pip install scipy opencv-python-headless pillow numpy soundfile kokoro-onnx`, instalar `fonts/Fredoka.ttf` (licença OFL), gerar a voz com `scripts/tts.py` a partir de `ep01_cacareco/teste/narracao.txt` e depois `python3 ep01_cacareco/teste.py render`.
As pausas da narração do teste são mais curtas que o padrão da fábrica: 0,12 s entre frases e 0,28 s nas reticências (`PAUSE_*` em `tts.py`), velocidade 1,05.
Elenco e cenário são de um episódio só: não reaproveitar em outra história. Nada é publicado sem autorização do Tom.

Filme completo (cerca de 10 min em 4 núcleos), dentro de `ep01_cacareco/`: gerar a voz de `filme/narracao.txt` em `filme/audio/` com pausas 0,12/0,22/0,28; `python3 filme.py seg` gera os blocos `filme/pNN.mp4` (dá para refazer só um: `seg 17`); `python3 som.py` gera `filme/audio/mix.wav`; juntar os blocos com `ffmpeg -f concat` e `loudnorm=I=-14:TP=-2`. Para ver quadros soltos: `python3 filme.py still saida.jpg 12 30.5`.

Longo e Shorts 2 a 7 (também em `ep01_cacareco/`): `planos.py` diz o que aparece em cada trecho da narração; `python3 serie.py ID seg && python3 serie.py ID som && python3 serie.py ID junta` (ID = longo, short02 a short07); `still` tira quadros soltos. Para envio: H.264, crf 24 ou 25, até 95 MB. Publicação: `canal/fila-publicacao.md`.
