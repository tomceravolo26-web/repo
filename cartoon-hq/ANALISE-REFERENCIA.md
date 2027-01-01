# Engenharia reversa do vídeo de referência

Arquivo: gravação de tela do Instagram, 91 s (o vídeo útil vai de 0 a 89,8 s), 384×832, 60 qps. Examinei 182 quadros (1 a cada 0,5 s), mais trechos a 5, 6 e 7 quadros por segundo, e medi áudio e movimento por código. **Não ouvi o áudio**: ritmo, pausas e batidas vêm de medição de volume e frequência.

## O que o vídeo faz, em números
| Medida | Referência |
|---|---|
| Picos de mudança visual | 88 em 89,6 s, um a cada 1,0 s |
| Momentos parados | 0,9% das amostras |
| Cenários de verdade | 9, reaproveitados com a câmera andando dentro deles |
| Pausas da fala acima de 0,18 s | 27 |
| Batida grave da trilha | pulsos a cada ~1,06 s, perto de 113 BPM |
| Legenda | 1 a 4 palavras, a 70% da altura, uma palavra entra por vez |

## A técnica
1. **Linguagem:** HQ americana com nanquim. Contorno preto grosso e irregular, hachura na sombra, cor chapada, luz amarela de um lado só.
2. **Personagens:** cada pose é UMA ilustração recortada. O corpo não é redesenhado quadro a quadro. Eles entram, inclinam, escorregam, tremem e trocam de pose atrás de uma fumaça ou de um corte.
3. **Rosto:** olhos grandes e brancos com pupila pequena, sobrancelha grossa. É isso que dá expressão legível no celular.
4. **Boca:** quase não mexe. Em 46,9 a 49 s o cunhado "fala" com a mesma boca aberta e um balão. O narrador está fora da cena. **Aqui nós vamos além da referência**, com boca sincronizada.
5. **Mãos:** muitas são só antebraço e mão, grandes, entrando de fora do quadro (44,5 s com a caneta, 54,5 s com a faca, 59,5 s com o dinheiro, 66 s com o pano).
6. **Câmera:** o cenário é um palco maior que a tela; a câmera desliza e aproxima. O fundo anda menos que a mesa.
7. **Camadas:** parede, lâmpada com cone de luz, personagem, mesa na frente do corpo, objetos sobre a mesa, etiquetas, papéis no ar.
8. **Números:** são objetos. Batem, balançam, amassam o que está embaixo, soltam fumaça.
9. **Texto:** sempre tipografia nítida por cima da arte, nunca desenhada por IA.
10. **Área calma:** a legenda cai sobre a mesa ou o asfalto, nunca sobre um rosto.

## Linha do tempo
| Tempo | O que acontece | O que copiamos da técnica |
|---|---|---|
| 0,0 | Já abre com personagem, número gigante e armadilhas | Primeiro quadro completo, sem introdução |
| 2,2 | Maço de dinheiro cruza a tela girando e cai na mesa | Objeto em arco com giro e pouso |
| 4,0 a 5,2 | Mão cresce em direção à câmera | Aproximação com antecipação |
| 7,2 | Três vizinhos sobem atrás da mesa | Entrada por trás do primeiro plano |
| 8,8 a 10,9 | Cegonheira: a câmera desce de carro em carro | Um cenário, várias informações |
| 11,0 | Confete e placa pendurada descem juntos | Placa com corrente e pêndulo |
| 13 a 15 | A mesma placa é trocada três vezes | Substituição por queda |
| 15,5 a 18 | Etiquetas amarelas coladas nos carros crescem e se juntam para comparar | Número sai do objeto e vira protagonista |
| 18,5 | Etiqueta gigante entorta a prateleira | Número com peso |
| 20,0 a 21,2 | Hodômetro 0.463, 0.849, 1.000 | Dígito gira um a um |
| 21,5 a 23,4 | Visor da bomba conta até R$ 17.246 e o recibo sai impresso | Contador e papel no mesmo objeto |
| 24 a 29,5 | Três recibos pendurados lado a lado, com linha tracejada | Comparação por comprimento |
| 31,5 a 34,2 | Luz apaga, tensão, selo "8 anos" bate e a luz volta | Iluminação conta história |
| 38 a 40 | Placas de estrada passam pelo carro | O dado faz parte do lugar |
| 44,5 a 45,8 | Mão risca um X vermelho por cima de tudo | Saída por risco |
| 46,0 | Nuvens cobrem a tela | Transição de fumaça |
| 53,5 a 55,5 | Faca corta a etiqueta e sobra "−48,8%" | Porcentagem virou ação física |
| 56 a 61,5 | Plataforma com correntes desce e o preço cai junto | Valor e altura andam juntos |
| 62 a 64 | Personagem pendurado na corrente tenta puxar o preço | Personagem interage com o número |
| 66 e 69 | Pano apaga o preço do para-brisa | Saída por limpeza |
| 70,0 a 70,7 | Placa vermelha esmaga o carro | Impacto com fumaça e cacos |
| 72 a 78 | Pilhas de papel crescem, holofote isola uma delas | Gráfico de barras como objeto |
| 78,3 | Estouro em estrela, papéis na cara da câmera e "+R$ 24 mil" | Clímax do vídeo |
| 81,5 a 84 | Papel gigante dobra em cima do personagem | O número pesa no corpo |
| 86,0 | Chicote lateral com linhas de velocidade | Troca rápida |
| 87,0 | Dígitos do preço desmancham e caem | Saída dígito a dígito |
| 88,0 | Volta à cena inicial com outro personagem | Fecho que emenda com o começo |

## O que não foi copiado
Personagens, falas, tema, marca, trilha, arte e textos da referência. Os elementos do Instagram na gravação foram ignorados.
