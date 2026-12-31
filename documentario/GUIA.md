# Estilo documentário (padrão do canal desde 31/12/2026)

O Tom aprovou os 6 primeiros vídeos deste estilo. Este guia vale mais que qualquer regra antiga do repositório sobre formato, visual e quantidade.

## O que entregar por semana
3 Shorts verticais, 1080×1920, 55 a 70 s, cada um com uma história real diferente. Longo só quando o Tom pedir.

## Ordem de trabalho
1. `bash ../setup.sh` (voz) e `bash montar.sh` (motor, uns 20 min).
2. **Tema:** próximos 3 "pendente" de `pautas.md`. Varie: no máximo 1 de futebol por semana. Nada de SAF.
3. **Pesquisa:** abra 3 ou mais fontes por história. Fato sem fonte sai. Se as fontes divergem, use a versão segura ou diga isso no vídeo.
4. **Roteiro** (`ep/<ep>/roteiro.txt`, 130 a 170 palavras, blocos separados por linha em branco): fato forte na primeira frase, personagem, conflito, virada, pergunta final. Sem "olá", sem pedir curtida, sem clickbait.
   `ep/<ep>/voz.txt` é o mesmo texto, com o MESMO número de palavras, na grafia que a voz lê certo ("time" vira "tíme"). Números por extenso nos dois.
5. **Voz** (só a do Tom): `../.venv-voz/bin/python ep/voz_lote.py 5 <semente> <ep>...` repetido até não sobrar bloco (3 por lote se faltar memória). Depois, dentro de `ep/`: `junta.py <ep>...` e `../scripts/ritmo.py` com `--max 0.32 --vel 1.08`, saída em `narr.wav` a 48 kHz.
6. **Sincronia:** em `ep/`, `../../.venv-voz/bin/python align.py <ep>`. Leia as diferenças que ele imprime: palavra importante errada = refazer o bloco. Números na legenda vêm da lista `G`; acrescente os novos.
7. **Fotos:** `v/bin/python fetch.py nome "c ilike '%x%' and c ilike '%y%';;outra busca" 6` (acervo Flickr CC BY 2.0). Fotos do Wikimedia: `wit.py` e `witget.py`; anote autor e licença em `wit/lic.json` só depois de conferir.
   **Confira o título original de cada foto:** a legenda automática erra (uma torre de Praga apareceu como Torre Eiffel).
   `../.venv-voz/bin/python prep.py depth|cut|sr <ids>`. `sr` só para lugares e objetos, nunca rostos.
8. **Cenas:** crie `cenas_<ep>.py` copiando a estrutura das prontas. 20 a 25 cenas, 2 a 3,5 s cada, presas às palavras com `T('palavra')`. Prévia: `v/bin/python render.py <ep> q`. Final: `render.py <ep> r 0 1`.
9. **Som:** acrescente o episódio em `som.py` (CFG e os efeitos por palavra) e rode. Rode de novo se mexer nas cenas.
10. **Capa** (`capas.py`), nome em `fecha_nomes.py` e `fecha.py`, `fecha.py <ep>`.
11. **Revisão:** `folha.sh` no MP4 final e olhe TODOS os quadros. Confira −14 LUFS, pico abaixo de −1 dB, tela preta, imagem congelada, texto cortado, legenda por cima de texto.

## Regras de imagem
- Foto de pessoa pública baixada da internet NÃO entra, nem cópia nem link. Use a `ficha` com silhueta, lugares e objetos.
- Imagem que não é do fato leva "Imagem ilustrativa" na tela (`ilu(id)`). Montagem e efeito também são avisados.
- Não recriar escudos, uniformes nem documentos como se fossem reais.
- Sem imagem noturna da Torre Eiffel. Sem rosto de criança em destaque.
- Descrição com fontes (links) e crédito de cada foto: `pacote.py`.

## Visual
Fonte Anton branca; placa dourada na palavra que importa e vermelha no perigo; legenda com a palavra falada em dourado; etiqueta de lugar e data; uma paleta por vídeo.
