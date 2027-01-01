# Fábrica "Por Trás de Tudo"

Produção automática dos mini-documentários do canal **Por Trás de Tudo** (YouTube, PT-BR). Custo R$ 0.

- `setup.sh`: instala tudo num ambiente novo (voz Kokoro, fontes, bibliotecas)
- `production_pipeline.md`: as 12 etapas do padrão 2.0
- `quality_control.md`: checklist de QC
- `art_direction_template.md` + `creative_history.md`: direção de arte própria por episódio, sem repetir a anterior
- `episode_queue.csv`: fila de episódios
- `scripts/`: motor de cena (`cine.py`), render (`render_v5.py`), voz (`tts.py`, padrão `pf_dora`), trilha (`music.py`), QC (`validate_video.py`)
- `skill/`: a skill youtube-channel-producer
- `branding/`: logo, banner, avatar, manual

Vídeos, áudios e imagens renderizadas não ficam no repositório (são grandes): as camadas são regeneradas pelos scripts `assets_*.py`, e cada episódio entrega o pacote em `episodes/<EP>/08_FINAL/`.

- `cartoon-hq/`: estilo cartoon 2D (01/01/2027): marionetes com boca sincronizada, números animados, transições e o primeiro episódio. Comece por `cartoon-hq/GUIA.md`

**Regra:** nada é publicado sem a autorização explícita do Tom.
