# EP004 — Pix: ficha de pesquisa e checagem

Pergunta central: **o que acontece nos segundos entre apertar "confirmar" e o comprovante aparecer?**
Série: A Máquina Por Trás. Pesquisa feita em 21/12/2026.

## Fatos usados (com fonte e período)

| Fato | Número | Fonte (primária primeiro) |
|---|---|---|
| Limite máximo de um Pix (canal primário), do recebimento da ordem à liquidação; passou disso, é rejeitado | 40 s | BC, Manual de Tempos do Pix, §1.1, p. 3 |
| Meta de experiência do pagador (t0' a t6a) | 50% em até 6,0 s; 99% em até 10,0 s | BC, Manual de Tempos do Pix, §4.1.2.1, p. 11 |
| Meta da consulta ao diretório de chaves (experiência do pagador) | 99% em até 2 s | BC, Manual de Tempos do Pix, §4.2.2.1, p. 15 |
| Meta de autorização pelo banco recebedor (t3'−t2) | 50% em 1,4 s; 95% em 2,3 s | BC, Manual de Tempos do Pix, §4.1.1.2, p. 10 |
| Tempo dentro do sistema do BC (SPI) | 99% abaixo de 4,6 s (meta de nível de serviço) | BC, Relatório Anual do SPI 2025, p. 19 |
| O SPI faz liquidação bruta em tempo real; liquidada, a transação é irrevogável | — | BC, Relatório Anual do SPI 2025, p. 4 |
| Participantes diretos têm Contas Pagamento Instantâneo (Contas PI) no BC; a liquidação troca saldos entre as Contas PI dos dois participantes | — | Relatório SPI 2025, p. 5; Manual de Tempos, p. 9 |
| Acesso pela Rede do Sistema Financeiro Nacional (RSFN) | — | Relatório SPI 2025, p. 5 |
| Mensagens no padrão (pacs.008, pacs.002) | — | Manual de Tempos, p. 9 |
| Disponibilidade do SPI | 99,98% em dez/2025 (mínimo normativo 99,90%) | Relatório SPI 2025, p. 18 |
| Tarifa do BC | R$ 0,01 a cada 10 Pix, cobrada do participante direto creditado | Relatório SPI 2025, p. 19 |
| Pix gratuito para pessoa física (regra geral, com exceções) | — | BC, regulamento do Pix (2020); Agência Brasil, out/2020 |
| Transações em 2025 | quase 80 bilhões (+25,7%) | BC, Relatório de Gestão do Pix (2026), p. 14; Agência Gov, 16/11/2026 |
| Valor em 2025 | mais de R$ 35 trilhões (+33,8%) | idem |
| Recorde diário 2025 | 313.339.328 transações em 05/12/2025 | Relatório SPI 2025, p. 13; Relatório de Gestão |
| Recorde diário mais recente | 319,7 milhões em 06/11/2026 | Agência Gov, 16/11/2026 |
| Maior valor em um dia | R$ 193,4 bilhões em 19/12/2025 | Agência Gov; Relatório de Gestão (gráfico) |
| Chaves | mais de 920 milhões no fim de 2025; mais de 1 bilhão em 2026 | Relatório de Gestão, p. 18; Agência Gov |
| Usuários | 154 milhões de pessoas físicas em out/2026 (89% dos adultos); 14 milhões de empresas | Agência Gov, 16/11/2026 |
| Lançamento | 16/11/2020 (6 anos em 16/11/2026) | Agência Gov |
| Dispositivo não cadastrado | limite de R$ 200 por transação e R$ 1.000 por dia (pessoas naturais), desde nov/2024 | Relatório de Gestão, p. 11 |
| Mecanismo Especial de Devolução (MED) | em funcionamento desde 2021; autoatendimento desde out/2025 | Relatório de Gestão, p. 10 |
| Picos de horário | 10h–14h e 16h–19h | Relatório SPI 2025, p. 14 |

## Cuidados
- Os tempos de 6 s, 10 s, 2 s, 1,4 s e 4,6 s são **metas (níveis de serviço)** do BC, não tempos medidos. O roteiro diz "a meta é" / "a regra é".
- O limite de 40 s é regra por transação (rejeição).
- "3 segundos" do título de trabalho foi descartado: não há fonte para esse número.
- O pedido de "número de instituições participantes" ficou fora (só apareceu em resumo, sem citação literal).

## Fontes (links)
- https://www.bcb.gov.br/content/estabilidadefinanceira/pix/Regulamento_Pix/IX_ManualdeTemposdoPix.pdf
- https://www.bcb.gov.br/content/estabilidadefinanceira/relatorios_SPI/relatorio_anual_spi_2025.pdf
- https://www.bcb.gov.br/content/estabilidadefinanceira/pix/relatorio_de_gestao_pix/relatorio_gestao_pix_2026.pdf
- https://agenciagov.ebc.com.br/noticias/202611/pix-celebra-6-anos-como-motor-de-inclusao-e-eficiencia-financeira-em-todo-o-brasil
- https://movimentoeconomico.com.br/economia/2026/08/11/chaves-pix-chegam-a-920-milhoes-e-sistema-movimenta-r-35-tri-em-2025/
- https://agenciabrasil.ebc.com.br/economia/noticia/2020-10/pessoas-fisicas-nao-poderao-ser-cobradas-por-uso-do-pix
