# Padrão dos Shorts — Por Trás de Tudo

## O que faz o Short prender
1. **Quadro 1 = gancho.** O primeiro quadro já mostra o elemento principal (número subindo, mapa com o dado, conflito na mesma tela). Nada aparece com fade no início, e a primeira cena usa corte seco.
2. **Frase 1 = gancho falado** (até 2 s): um número chocante, uma consequência inesperada ("uma seca no Brasil muda o preço em Nova York") ou um recorte local (cidade/time do público). Proibido: "olá", "neste vídeo", nome do canal.
3. **Nova informação a cada 3–5 s**: corte de cena ou elemento que entra na tela junto com a palavra falada.
4. **Fecho:** pergunta ou loop que leva ao vídeo longo ("por que demorou pra baixar? tá no vídeo completo"), com o logo no fim.

## Volume e ângulos (padrão 3.0)
7 Shorts por semana: 3 tirados do episódio (número chocante, mecanismo, recorte local) + 4 curiosidades rápidas da mesma pesquisa (um fato por Short, 25–35 s). Para cada um, escreva 10 ganchos e use o mais forte.

## Roteiro
- 90–110 palavras, de 35 a 45 s, com 5 ou 6 parágrafos curtos.
- Só números da pesquisa do episódio, com o período.
- Cada Short tem um ângulo diferente: (a) o número mais chocante, (b) o mecanismo "como funciona", (c) o recorte local ou a curiosidade.

## Técnica
- `tts.py <txt> 03_AUDIO/short0N pf_dora 1.05`; trilha com `music.py 03_AUDIO/short0N <dur> <seed> <humor>`.
- Spec em `06_EDITING/shorts/short0N_spec.py` com `SUBS = subs(N)` (veja `episodes/EP002-CAFE/06_EDITING/shorts/common.py`).
- Render: `CINE_W=1080 CINE_H=1920 python3 render_v5.py <ep> <spec> <saída>`.
- **Zona segura comum a Shorts, Reels e TikTok: y 288–1248 e x 120–888** (aprendido no teste da HyperFrames). Desenhe na grade y 200–1180 / x 80–1000 e use `"safe": SAFE` em cada cena (o motor encolhe para a zona); fundos de tela cheia levam `full=True`. Legenda com a base em y ≈ 1240 (`margin_v` 680).
- Legenda cinética: `"karaoke": True` acende cada palavra no momento em que é falada; palavras-chave ficam na cor de destaque.
- Câmera dos Shorts com y entre 940 e 980 (centro da tela): câmera mais alta empurra o conteúdo para baixo da legenda.
- Ritmo: troque o plano a cada 1–2 s ou faça algo mudar na tela a cada 2–4 s.
- QC: folha de contato com 12 quadros, incluindo o quadro 0,05 s (o gancho precisa estar visível nele).

## Publicação (quando o Tom autorizar)
Título curto com o gancho, com #shorts. No campo "vídeo relacionado", apontar para o longo do episódio.
