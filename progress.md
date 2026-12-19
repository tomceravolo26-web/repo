# Progresso da fábrica

## Estado atual (18/12/2026)
| Episódio | Etapa | Próxima ação |
|---|---|---|
| EP001 McDonald's | Renderizado (longo + 3 Shorts), QC técnico aprovado, relatório de qualidade feito | Tom ouvir a voz e aprovar; publicar só com autorização |
| EP002 Café | Pesquisa + roteiro + narração prontos | Próximo ciclo: visuais (gráficos IPCA/Conab, mapa Brasil–Vietnã, bolsa), decupagem, render |
| EP003 SAF | Pendente | Pesquisa (Lei 14.193/2021, balanços de clubes) |

## Registro
- 2026-12-18 12:33 · EP001 · auditoria do ambiente (CAPABILITY_AUDIT.md); voz local Kokoro instalada (Apache-2.0)
- 2026-12-18 12:43 · EP001 · narração final gerada (pm_alex, 0,9x): 361,8 s, 73 frases com tempos exatos
- 2026-12-18 12:45 · EP001 · trilha e efeitos sintetizados; 10 ilustrações novas, 3 contadores animados, 4 camadas de parallax, 15 cartões verticais
- 2026-12-18 12:48 · EP001 · render v1 falhou no QC: vídeo cortado em 21 s (cálculo de offsets do xfade) → corrigido (folga de 1 s por plano)
- 2026-12-18 13:02 · EP001 · render v1b morto por falta de memória (80 entradas em um só filtro) → render em grupos de 10 planos + concat
- 2026-12-18 13:04 · EP001 · render v1c: QC técnico aprovado; inspeção visual achou 4 planos com texto cortado nas bordas (gráfico de margens, Arcos Dorados) → enquadramentos refeitos
- 2026-12-18 13:10 · EP001 · Shorts v1: legenda colidia com textos dos cartões e 2 planos horizontais recortados ficavam ruins → legenda no topo com caixa, planos trocados por cartões verticais nativos
- 2026-12-18 13:20 · EP001 · render v2/v3: QC aprovado, mas 3 quadros ainda com rótulos de gráfico saindo da tela → bug no layout dos gráficos de barras corrigido na origem
- 2026-12-18 13:45 · EP001 · render v4 (ENTREGA): QC técnico aprovado, inspeção visual sem texto cortado; Shorts v3 aprovados; relatório de qualidade escrito
- Próximo ciclo: EP002 (café) — gerar visuais, decupagem e render com `produce_episode.py EP002-CAFE`
