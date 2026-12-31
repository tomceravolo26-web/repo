# Experimento SAF 2.0: Short 3D (60,7 s)
Motor: three.js desenhado quadro a quadro no Chrome (sem placa de vídeo), voz `voz_natural.py`, tempo real por palavra e trilha sintetizada.
Ordem: `roteiro.txt` → `scripts/voz_natural.py` → `ritmo.py --max 0.30 --vel 1.07` → `align.py` (wav2vec2 português, gera words.json) → `film.js` → `run.sh 0` e `run.sh 1` → `mix.py` → `join.sh`.
Precisa de: `npm i three`, fontes de `assets/fonts` ao lado do index.html e servidor em localhost:8123. Os caminhos apontam para /home/claude/saf2.
Lições: misturar brilho em RGB (em YUV o verde vira roxo); título e legenda têm faixa reservada; quadros-chave antes do render cheio.

Pronúncia: a voz lia "time" em inglês. O texto da voz (`roteiro-para-voz.txt`) usa "tíme"; a legenda usa "time". Conferir com `confere_pronuncia.py`: o Whisper corrige sozinho e esconde o erro.
