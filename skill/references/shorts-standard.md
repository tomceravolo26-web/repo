# Padrão dos Shorts — Por Trás de Tudo

## O que faz o Short prender
1. **Quadro 1 = gancho.** O primeiro quadro já mostra o elemento principal (número subindo, mapa com o dado, conflito na mesma tela). Nada aparece com fade no início, e a primeira cena usa corte seco.
2. **Frase 1 = gancho falado** (até 2 s): um número chocante, uma consequência inesperada ("uma seca no Brasil muda o preço em Nova York") ou um recorte local (cidade/time do público). Proibido: "olá", "neste vídeo", nome do canal.
3. **Nova informação a cada 3–5 s**: corte de cena ou elemento que entra na tela junto com a palavra falada.
4. **Fecho:** pergunta ou loop que leva ao vídeo longo ("por que demorou pra baixar? tá no vídeo completo"), com o logo no fim.

## Roteiro
- 90–110 palavras, de 35 a 45 s, com 5 ou 6 parágrafos curtos.
- Só números da pesquisa do episódio, com o período.
- Cada Short tem um ângulo diferente: (a) o número mais chocante, (b) o mecanismo "como funciona", (c) o recorte local ou a curiosidade.

## Técnica
- `tts.py <txt> 03_AUDIO/short0N pf_dora 1.05`; trilha com `music.py 03_AUDIO/short0N <dur> <seed> <humor>`.
- Spec em `06_EDITING/shorts/short0N_spec.py` com `SUBS = subs(N)` (veja `episodes/EP002-CAFE/06_EDITING/shorts/common.py`).
- Render: `CINE_W=1080 CINE_H=1920 python3 render_v5.py <ep> <spec> <saída>`.
- Zonas seguras: conteúdo em y 200–1180; legenda em y ≈ 1250–1420 (`margin_v` 520); nada importante à direita de x 960 abaixo de y 1100, nem abaixo de y 1500 (botões e título do YouTube).
- QC: folha de contato com 12 quadros, incluindo o quadro 0,05 s (o gancho precisa estar visível nele).

## Publicação (quando o Tom autorizar)
Título curto com o gancho, com #shorts. No campo "vídeo relacionado", apontar para o longo do episódio.
