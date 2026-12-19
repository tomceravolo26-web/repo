# B. Banco de melhorias

Prioridade: **Crítico** (compromete a qualidade) · **Alto** · **Médio** · **Baixo** (refinamento estético).
Status: aberto · implementado · funcionou · não funcionou.

| # | Prioridade | Problema → melhoria | Onde | Status | Verificação |
|---|---|---|---|---|---|
| 1 | Crítico | Voz sintética como narrador → narração gravada pelo Tom, com tratamento leve | `scripts/voz.py` | implementado (19/12) | testado com áudio de 4 min: 53 frases alinhadas, 90% com início a ≤ 0,05 s do real |
| 2 | Crítico | Cenas e legendas por estimativa → tempos vindos da gravação real (pausas + sílabas) e âncora por palavra `W(p, s, "palavra")` | `voz.py`, `render_v5.py` | implementado | a âncora W resolveu "dobrou" em 6,36 s (fala real) |
| 3 | Crítico | Legenda cobrindo gráfico → posicionamento adaptativo: mede bordas e contraste na faixa de baixo do vídeo sem legenda e sobe a legenda quando há conteúdo | `render_v5.py` | implementado | no EP002, 2 blocos subiram na cena da seca (chão rachado) |
| 4 | Alto | Revisão por amostragem → revisão sistemática do vídeo inteiro (1 quadro/s, folhas por minuto, monotonia, repetição, áudio por segundo) | `scripts/revisao_completa.py` | implementado | EP002: 253 quadros, 0 trechos monótonos, 0 repetições |
| 5 | Alto | Shorts fora da zona segura → `safe` + câmera centralizada | shorts/common.py | funcionou | 7 Shorts conferidos no quadro 0,05 s |
| 6 | Alto | Legenda estática → karaokê (palavra acende ao ser dita) | render_v5 | funcionou | conferido em quadros |
| 7 | Médio | Subtítulo com números por extenso → algarismos (mapa de grafia) | spec SUBS | funcionou | — |
| 8 | Médio | Mapas estáticos → revelação com máscara e trajetos animados (técnica tipo Johnny Harris, solução própria) | cine.py | aberto | — |
| 9 | Médio | Trilha genérica → trilha composta para o corte final: picos nas revelações, silêncio antes do dado-virada | music.py | aberto | — |
| 10 | Médio | Legenda com emendas visíveis entre palavras destacadas (caixa por trecho) | render_v5 (ASS) | aberto | quadros do EP002 |
| 11 | Baixo | Gancho do Short 2 do café com painel pequeno | short02 | aberto | — |
| 12 | Baixo | Teste da HyperFrames: motor HTML com bons efeitos, mas exige reescrever a fábrica | testes/ | avaliado: não adotado | relatório de 19/12 |
