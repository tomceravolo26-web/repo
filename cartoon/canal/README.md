# Fábrica "Juro Que Aconteceu"

Canal irmão do "Por Trás de Tudo": mesma fábrica, outro assunto e outro visual. **Nome aprovado pelo Tom em 29/12/2026.** Produção segue sem pedir aprovação; publicar só com autorização explícita.

- **Promessa:** histórias reais, absurdas demais para inventar.
- **Assinatura:** toda história termina com "e eu juro que aconteceu". O símbolo é a mão que jura.
- **Visual:** cartoon em nanquim, 5 cores (cobalto `#3a50ad`, salmão `#ef8468`, creme `#f3e4c6`, ouro `#e2a534`, vermelho `#c2352c`), legenda amarela `#ffe21a`, fonte Fredoka Bold.
- **Voz:** Kokoro `pf_dora`, 1,0 no longo e 1,05 nos Shorts.
- **Custo:** R$ 0. **Nada é publicado sem autorização explícita do Tom.**

## O que muda entre os dois canais
| | Por Trás de Tudo | Juro Que Aconteceu |
|---|---|---|
| Pergunta | Como isso funciona? | Isso aconteceu mesmo? |
| Visual | documentário, direção de arte por episódio | cartoon em nanquim, elenco novo por história |
| Voz | clone do Tom | `pf_dora` |
| Semana | 1 longo + 7 Shorts | só Shorts, 14: 10 histórias + 4 "E se" |
| Longo | domingo 18h, 6 a 8 min | suspenso em 02/01/2027, ver "Só Shorts" |
| Shorts | 12h | 10h e 19h, todos os dias |

O Tom posta este canal à mão pelo YouTube: o vidIQ grátis não aceitou o segundo canal.

## Só Shorts (pedido do Tom, 02/01/2027)
Os longos tinham de 3 a 5 views; os Shorts, perto de 1.000. Longos suspensos.
Regras do YouTube a partir de 01/02/2027 (blog.youtube e support.google.com/youtube/answer/12843009, por resumo de busca):
- Entrar no programa: 1.000 inscritos e 20 milhões de views qualificadas de Shorts em 90 dias, **ou** 8.000 horas qualificadas em 365 dias. Os dois caminhos não se somam.
- Receber anúncio de Shorts no mês: 10 milhões de views qualificadas nos últimos 90 dias.
- Recursos de fãs e Shopping: 500 inscritos e 3 milhões de views de Shorts em 90 dias, ou 3.000 horas.

**Quando voltar ao longo:** com 1.000 inscritos, ou quando uma história passar de 10 mil views em Short. Aí, um longo só, do tema que já provou.

## Etapas de cada episódio
1. Pauta da `fila.csv` → 2. `pesquisa.md` (fato sem fonte ou com fontes em conflito não entra, ou entra como estimativa) → 3. 5 Shorts em `roteiros/` → 4. voz (`../voz.py`) → 5. elenco e cenários novos → 6. cenas com `../kit.py` → 7. som → 8. checagem → 9. `08_FINAL/` com capa, legendas e metadados → 10. aprovação do Tom → 11. `fila-publicacao.md`. As tarefas automáticas estão em `rotinas.md`.

O elenco é desenhado uma vez por semana e serve para todos os Shorts daquela história.

## Checagem antes de entregar
- [ ] 1080×1920 (Short) ou 1920×1080 (longo), 30 fps, −14 LUFS, pico ≤ −1,5 dBTP, sem congelamento nem tela preta
- [ ] Folha de contato olhada; nada cortado na borda nem embaixo da legenda; texto entre y 288–1248 e x 120–888
- [ ] Imagem nova a cada ~2,3 s; câmera nunca parada; rosto muda a cada 0,3–0,8 s
- [ ] Todo número com fonte; estimativa narrada como estimativa; nenhuma pessoa viva desenhada
- [ ] 5 problemas escritos em `critica.md` e corrigidos
- [ ] `python3 scripts/checa_pacote.py cartoon/epNN_nome` sem ERRO
