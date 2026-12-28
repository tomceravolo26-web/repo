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
| 13 | Crítico | O Tom não quer gravar sempre → voz clonada dele (Chatterbox pt-BR, MIT, local) | scripts/voz_clone.py | funcionou | semelhança 0,91 (real 0,96, Dora 0,69); 7 Shorts EP002 |
| 14 | Crítico | Clone pode errar número → conferência Whisper com números exatos e até 4 tentativas | voz_clone.py + numeros_pt.py | funcionou | pegou 2.779 no lugar de 2.769 |
| 15 | Alto | Legenda com erro do reconhecimento de fala → texto do roteiro com tempos reais (exceto frases realmente faladas diferente) | legenda_roteiro.py | funcionou | EP002 longo |
| 16 | Alto | Números por extenso na legenda (caminho por palavra) → expressões fundidas em algarismos | render_v5.py | funcionou | conferido no .srt |
| 17 | Médio | Clone e Whisper juntos estouram a memória → um processo por vez | fluxo | adotado | — |
| 12 | Baixo | Teste da HyperFrames: motor HTML com bons efeitos, mas exige reescrever a fábrica | testes/ | avaliado: não adotado | relatório de 19/12 |
| 18 | Alto | Cena abre vazia esperando a palavra-chave → cenário entra no início da cena; só o número entra na palavra | spec EP004 | funcionou | EP004: 5 cenas corrigidas, conferido nas folhas |
| 19 | Alto | Contador animado mostra número errado no 1º quadro ("≈ 200 mi", "< 0 s") → número fixo quando o valor é a mensagem | spec | funcionou | Shorts 3, 5 e 6 do EP004 |
| 20 | Alto | Shorts: câmera com centro fora de 960 empurra o conteúdo para a legenda → câmera sempre em y 960 nos Shorts | shorts/common | funcionou | EP004 Shorts |
| 21 | Médio | Âncora W("mil") casa com "dois mil e…" → ancorar em palavra única da frase | spec | funcionou | Short 7 do EP004 |
| 22 | Médio | Clone estoura memória com 6+ frases novas ou frase de 25+ palavras → 4 frases por processo e frases curtas | voz_clone (fluxo) | adotado | EP004 |
| 23 | Baixo | Render final do longo em "medium" passa de 10 min → FINAL_PRESET=veryfast quando preciso | render_v5.py | adotado | EP004: 7 min, 88,9 MB |
| 24 | Médio | Títulos, descrição, capítulos e .srt eram conferidos à mão → conferência automática do pacote | scripts/checa_pacote.py | implementado (27/12) | rodou em EP002 a EP004; em um episódio de teste com defeitos plantados, pegou todos |
| 25 | Crítico | Voz "muito clonada" (Tom): frases geradas soltas, lentas, pausas iguais, tom de leitura → blocos longos, só o timbre da referência, pausas variadas, roteiro falado | voz_natural.py, ritmo.py | escolhida pelo Tom em 28/12 | variação de entonação medida: 2,8 semitons contra 1,5 copiando a referência no mesmo modelo |
| 26 | Alto | Contador animado passa por valores falsos ("< 6.319", "314 mil barris/dia") → C() devolve número fixo com pop | spec EP005 (C) | funcionou | folhas do EP005 |
| 27 | Alto | Plano parado ≥ 3 s quando a última chave de câmera chega cedo → deriva linear da câmera até o corte em todas as cenas | spec EP005 (laço final) | implementado | relatório do 2º render |
| 28 | Alto | Shorts: legenda "inteligente" subia para o topo e batia no conteúdo quando há silhueta embaixo → smart_pos False nos Shorts | shorts/common.py | implementado | Shorts 1 e 5 do EP005 |
| 29 | Médio | Conferência de números da voz lia "12 mil" (Whisper) como 12 e 1000 e refazia blocos certos; "anos vinte e trinta" somava 50 → numeros_pt converte "N mil" em algarismos antes; roteiro diz "anos vinte e os anos trinta" | numeros_pt.py, roteiro | funcionou | EP005: blocos certos na 1ª tentativa |
| 30 | Médio | Palavra curta logo após vírgula pode virar outra ("só que Dubai" → "do bairro") → reescrever a frase e gerar o bloco de novo; nunca aceitar ATENÇÃO com palavra trocada | roteiro / voz_natural | adotado | EP005 |

