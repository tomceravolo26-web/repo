# Teste HyperFrames × motor atual (cine) — Short 01 do café, 19/12/2026

**Como foi feito:** HyperFrames 0.10.49 (Apache 2.0) instalada aqui com npx, sem custo. O Short 01 foi reconstruído em HTML + GSAP com o mesmo roteiro, a mesma voz e o mesmo áudio (o mix foi extraído do Short do motor cine), para comparar só a imagem. Renderizou de verdade: MP4 1080×1920, 43 s, em cerca de 1,5 min.

## O que a HyperFrames faz melhor
- Animações de interface prontas e fáceis: traço que se desenha (o X sobre a prateleira), carimbo "RECORDE" batendo com tremida, chips com mola, legenda que acende palavra por palavra.
- Um verificador automático (`hyperframes check`) que pega texto fora da zona segura, sobreposição e contraste.
- Documentação com regras de Shorts que nós não seguíamos: zona segura comum a Shorts, Reels e TikTok (y 288–1248, x 120–888) e a base da legenda no máximo em y 1248.

## O que ficou pior no primeiro teste
- Legenda e objetos se sobrepuseram em 3 cenas; no contorno da legenda, os espaços entre palavras sumiram.
- Fundos ilustrados com parallax e câmera 2,5D dão mais trabalho no HTML do que no nosso motor.
- Precisaria reescrever toda a fábrica (assets, specs, tarefa semanal) em HTML.

## Decisão
**Não adotar a HyperFrames como motor agora.** O motor cine gera Shorts mais limpos hoje e já está automatizado. Do teste, foram levados para o motor cine:
1. zona segura das 3 redes (`"safe": SAFE`) e câmera dos Shorts centralizada;
2. legenda karaokê (a palavra falada acende);
3. passe do crítico + checagem da zona segura no QC 3.0.

Vale reavaliar se precisarmos de vinhetas e motion design mais elaborados (por exemplo, a abertura do canal). Arquivos do teste: `testes/short01-hyperframes.mp4` (fora do Git, é grande) e `testes/gen_short01_hyperframes.py`.
