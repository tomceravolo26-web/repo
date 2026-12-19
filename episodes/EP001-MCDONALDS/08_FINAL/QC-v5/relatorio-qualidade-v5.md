# Relatório de qualidade — EP001 v5 (versão cinematográfica)

**Arquivo:** `EP001-v5-como-o-mcdonalds-ganha-dinheiro.mp4` · 6:14 · 1920×1080 · 30 fps · 40 cenas
**Referência analisada:** `video01-mcdonalds-PREVIA-sem-voz.mp4` (protótipo)

## O que mudou em relação ao protótipo
| Protótipo | v5 |
|---|---|
| Uma imagem plana por trecho, com zoom ou pan sobre o quadro inteiro | Motor de cena 2,5D novo (`scripts/cine.py`): cada cena tem de 4 a 8 camadas com profundidade, e uma câmera virtual se move entre elas (parallax de verdade, desfoque de foco nas camadas da frente e do fundo) |
| Fundos chapados | Cenários com profundidade: cidade à noite (céu, prédios ao longe, rua, loja iluminada, pedestres desfocados em primeiro plano, bokeh e faróis passando), mesa de investigação com luz de abajur sobre o 10-K, deserto dos anos 50 com filtro sépia, Des Plaines à noite, vista aérea do terreno, corredor de shopping em perspectiva, mapa-múndi real em pontos (dados de terra/oceano) |
| Gráficos estáticos revelados por cortina | Barras que crescem quadro a quadro, números que contam até o valor enquanto a narração fala, quadrados que acendem um a um (95 de 100), linha do tempo que se desenha |
| Texto parado | Tipografia animada (entra deslizando, "pop", tachado animado em LUCRO), lower thirds com data e local, cartões de capítulo com faixas de cinema e luz passando |
| Mesma transição em tudo | 11 tipos, cada um com uma função: corte seco (ritmo), dissolve (passagem de tempo), fade-to-black (antes de capítulo), whip/hblur (mudança brusca de assunto), wipe (revela gráfico), zoom-in (entrar no mapa), flash (revelações) |
| Sem pós-produção | Gradação de cor por cena (sépia nos anos 50, quente na mesa, fria em 1955), vinheta e granulação de filme |
| Legenda simples | Legenda queimada em Inter SemiBold 58 px, sombra suave, fade de entrada, até 38 caracteres por linha, palavras-chave em dourado; texto da cena nunca invade a faixa da legenda |
| — | Efeitos sincronizados: whoosh nas trocas bruscas, hit nas revelações, tick quando os números entram, riser antes da virada |

## QC técnico
Resolução, fps e codec corretos · nenhum trecho preto · nenhum trecho parado ≥ 3 s · −14,0 LUFS · pico −1,5 dBTP · nenhum silêncio acidental · **aprovado**. Folha de contato: `QC-v5/folha-de-contato.jpg`.

## Correções feitas durante o QC (3 renders)
1. Contadores apareciam como "0,0" antes da hora → passam a surgir só quando começam a contar.
2. Elementos com animação "pop" apareciam pequenos antes de entrar → agora entram com fade.
3. Barra da receita saía da tela pela esquerda → refeita com escala horizontal correta.
4. Lower thirds eram cortados quando a câmera aproximava → viraram camada fixa de tela (HUD).
5. Textos de cena colidiam com a legenda → toda informação na tela fica acima de y = 850.
6. O brilho atrás dos objetos aparecia como um disco duro → refeito com degradê gaussiano.
7. A cena da Arcos Dorados ficava 12 s parada → a câmera continua até o fim.
8. Cartões de custos: rótulos sobre os ícones → reposicionados.
9. Cena do terreno: passos sobrepostos ao título → passos descem para a base da tela.

## Nota interna (0–10)
| Critério | Protótipo | v5 | Comentário |
|---|---|---|---|
| Roteiro | 8 | 8 | O mesmo roteiro verificado |
| Gancho | 7 | 8 | Abre em cena de cidade com profundidade, depois o paradoxo em gráfico animado |
| Narração | — | 6–7 (estimada) | Voz local Kokoro, sincronizada frase a frase. Eu não consigo ouvir: a naturalidade precisa da sua escuta |
| Qualidade visual | 6 | 8 | Cenários com luz, profundidade e cor; continua sendo ilustração estilizada, não fotografia |
| Movimentação | 6 | 9 | Câmera planejada por cena, com cortes internos de enquadramento |
| Edição | 6 | 8 | Cada troca acompanha a fala; transições com função |
| Trilha | — | 6 | Original, mas sintetizada e simples |
| Ritmo | 7 | 8 | Média de 9 s por cena, com 2 a 4 eventos visuais dentro de cada uma |
| Clareza | 8 | 9 | Números entram no momento exato em que são ditos |
| Originalidade | 7 | 8 | Linguagem visual própria; nenhuma imagem de terceiros |

**Pontos fracos que ainda restam:**
- **Visual:** não há fotos reais nem geração de imagens gratuita disponível aqui, então "realista" significa cenário ilustrado com luz e profundidade, não fotorrealismo.
- **Cena do terreno:** ainda tem um retângulo grande (o "lote" da textura) que deixa a composição carregada.
- **Trilha e voz:** são as primeiras candidatas a troca. A fábrica aceita um MP3 seu ou uma faixa da Biblioteca de Áudio do YouTube e renderiza de novo sozinha.
