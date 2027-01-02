# Fila de publicação no YouTube (canal Por Trás de Tudo, via vidIQ)

Conta vidIQ: platformAccountId UCA2ZD6xM6JQtY9VWRWWGLVg (@portrastudo).
O plano grátis do vidIQ envia no máximo 3 vídeos do YouTube por dia (zera à meia-noite do Pacífico, 5h em Brasília).
A tarefa diária lê esta fila, confere o status de cada item no vidIQ e envia os 3 primeiros que ainda não foram enviados.

Regras da fila:
- Só entra aqui rascunho que o Tom VIU e APROVOU (ele respondeu "pode"/"manda ver" para aquela versão exata). Anote a data da aprovação.
- Nunca mude a revision: se o rascunho mudar, ele precisa de nova aprovação.
- **Voz nova (28/12/2026):** os itens 11 a 24 trocaram de vídeo no MESMO postId. O vidiq_social_post_status desses posts mostra dois registros: o antigo (`completed`, que ficou privado e sem data) e o atual. Olhe SÓ o publicationId da última coluna: se ele estiver `draft`, ainda falta enviar, mesmo que o antigo diga `completed`.
- Ordem = ordem de envio (sempre pela data de publicação).

| # | postId | revision | publica em (BRT) | título | aprovado em | publicationId da versão atual |
|---|---|---|---|---|---|---|
| 1 | 49a3e6d4-9a6a-4f4f-a332-c91d70533382 | 428bb209 | 20/12 18h | Por que o café ficou tão caro? | 20/12 (enviado) |  |
| 2 | 987b82c0-003b-48fd-b694-ec33148f59af | d7aa38a6 | 21/12 12h | O café quase dobrou de preço | 20/12 (enviado) |  |
| 3 | 2fdd15b5-50c2-440f-8bc2-4ee6f6d72aae | 3d079522 | 22/12 12h | Uma seca no Brasil muda o café em Nova York | 20/12 (enviado) |  |
| 4 | 082954cc-27bf-4ece-a8ab-e519ad666201 | 1d52c5dd | 23/12 12h | BH teve a maior queda do café do Brasil | 20/12 |  |
| 5 | c59ef935-0a7d-42cb-805e-07ee7a632bf1 | a0546eeb | 24/12 12h | Seu café é uma mistura | 20/12 |  |
| 6 | fc5a9747-3139-4b7d-b8e6-ca1246b05a92 | 41581c18 | 25/12 12h | A maior safra de café da história vem aí | 20/12 |  |
| 7 | cffe57d4-aaa9-434b-a075-636c2a00f60d | 784a55ca | 26/12 12h | 3 de cada 4 sacas exportadas eram de arábica | 20/12 |  |
| 8 | ea4dc2fb-ddf4-47f8-a69c-4866f711b721 | 9017b7d7 | 27/12 12h | O preço do café começa numa flor | 20/12 |  |
| 9 | 69aa9264-c15c-48f4-8722-7a4fdd70f71a | 381c7ed3 | 27/12 18h | Como um clube vira empresa? (EP003 longo) | 20/12 |  |
| 10 | 9fe8d46d-d931-47e0-86b5-b3329e526e8b | adcfe3a2 | 28/12 12h | Ronaldo comprou um clube… e vendeu | 20/12 |  |
| 11 | a19542c5-a4dd-4aea-80b7-95f508c5cf10 | 513a3e89 | 29/12 12h | Por que seu clube deve tanto? | 28/12, voz nova (enviado) | 641008b0-6f63-4da2-8022-80b3c266b261 |
| 12 | f8dede97-79f4-4794-87a5-b71d3d48f463 | 2da12a22 | 30/12 12h | O que é SAF, em 40 segundos | 28/12, voz nova (enviado) | 29cc2340-d1bb-4276-871d-cb248f153a37 |
| 13 | e5cbbbd8-3a29-445c-801b-282ba7adaca5 | 5d2781d1 | 31/12 12h | Como a SAF paga a dívida antiga? | 28/12, voz nova (enviado) | 6f2805a6-2136-46cc-b586-e705717ea939 |
| 14 | 4fc245d1-3989-48f0-8523-3936dd1ced54 | 96696100 | 01/01 12h | R$ 913 milhões… mas só 600 eram dinheiro novo (SUSPENSO em 31/12 a pedido do Tom: não enviar) | | 3e6315c3-186c-483c-96b5-e16fa4f17358 |
| 15 | cb3ee8cb-83f4-49c9-ac09-72728d5da417 | ce6e5ac9 | 02/01 12h | Quando a SAF dá errado (SUSPENSO em 31/12 a pedido do Tom: não enviar) | | 6fddd52f-5418-4378-a44f-f44a7c67ec6a |
| 16 | 39faba21-00bf-407a-b081-a9513a68003b | f0b00e75 | 03/01 12h | Flamengo, Corinthians, São Paulo e Palmeiras não são SAF (SUSPENSO em 31/12 a pedido do Tom: não enviar) | | 71bdc4cd-7ce5-4fe1-9aad-113245560c18 |
| 17 | 252a7c38-c6d5-43d4-9e98-349109dcecff | 76c4ad37 | 03/01 18h | O que acontece nos segundos de um Pix? (EP004 longo) (SUSPENSO em 31/12 a pedido do Tom: não enviar) | | 4d8be8bb-11e7-4a08-ba9a-faecf9b6f2fb |
| 18 | 156ea920-2ff2-40ed-b269-0991d539959c | a9873fe9 | 04/01 12h | As 4 paradas de um Pix (SUSPENSO em 31/12 a pedido do Tom: não enviar) | | e8f1863f-dfbd-40c5-82d7-a52396a1f163 |
| 19 | 6a37629a-d2b3-4f2e-b736-c86d0970b30a | 7a83f162 | 05/01 12h | No Pix, seu dinheiro não viaja (SUSPENSO em 31/12 a pedido do Tom: não enviar) | | ddefd4f8-600f-4461-9e1f-9d0326c4f05e |
| 20 | 006e0ab8-3417-4a0b-85d9-c9307e851640 | d5271876 | 06/01 12h | Todo Pix tem 40 segundos. Depois disso… (SUSPENSO em 31/12 a pedido do Tom: não enviar) | | 32ebc259-e540-4b9a-9c1d-1ddb69a8818b |
| 21 | ccb1435a-4cd6-476e-ac0f-5e5963689175 | 5889b8b6 | 07/01 12h | O Pix é de graça. Então quem paga? (SUSPENSO em 31/12 a pedido do Tom: não enviar) | | 7711aece-9aac-4c90-bfdb-62e3d830d693 |
| 22 | ea562584-46b5-44bb-a24b-3fcd350c5a0e | 9024dc5f | 08/01 12h | O catálogo de 1 bilhão de chaves Pix (SUSPENSO em 31/12 a pedido do Tom: não enviar) | | 41b123eb-e0cd-463c-b0f2-f0aab2c11a8c |
| 23 | f87a7a7e-16c4-4e97-a903-cbe215a30e27 | 241a84cd | 09/01 12h | Quase 320 milhões de Pix em um só dia (SUSPENSO em 31/12 a pedido do Tom: não enviar) | | 8d98c7e7-b074-43c8-a1d9-418afbeaa480 |
| 24 | ed0fb687-7a54-4b2d-bc67-d2c4ba80242e | be069d00 | 10/01 12h | Celular novo? Seu Pix pode ter limite de R$ 200 (SUSPENSO em 31/12 a pedido do Tom: não enviar) | | 43e50dd9-1e95-45f8-bd08-f45b606a3ac1 |
| 25 | e79280e1-8275-429e-8ca6-c99c61a6403f | b37d3880 | 01/01 11h | Este avião ficou sem combustível no ar | 31/12, estilo documentário | d5f3329c-b7da-4fc0-8e71-8842ede2f283 |
| 26 | 8a6cee5c-9ec1-4d5d-8fe8-2959db4d5363 | a6008efb | 01/01 19h | O homem que vendeu a Torre Eiffel | 31/12, estilo documentário | 47090fe3-c73f-4f93-9c18-ad1ac63f8f9f |
| 27 | 75960f43-d8c4-44d0-aabd-10ae04a4b78a | 61d352d5 | 02/01 11h | O Brasil já usou café como lenha de trem | 31/12, estilo documentário | ab22e4d9-9f1f-455c-8c85-489b1d216958 |
| 35 | 7e02e661-62e7-4b91-851e-acaf1bd45384 | dd04ff9a | 02/01 19h | E se você vendesse espetinho todo fim de semana? | 02/01/2027, aprovado e adiantado a pedido do Tom ("o mais rápido possível") | 1c4e7a00-ee3a-43b5-9133-f79b81346241 |
| 29 | b47f6519-6e79-42b5-9c0a-4f032134e7f2 | 677bea5b | 03/01 11h | 28.800 patinhos caíram no mar. A ciência agradeceu | 31/12, estilo documentário | a6dd8952-6a47-48f6-a27e-89d5b44e603b |
| 30 | e2d521a7-c990-4386-8375-4713e825c0b7 | 5daceb74 | 03/01 19h | Ele trocou a cor do time. E a torcida se revoltou | 31/12, estilo documentário | 0593d6aa-cdcb-4b30-966c-1c0e4816ea67 |
| 36 | f5d6c5f9-a1ac-4993-94ae-822620f91555 | ccbaaf9a | 04/01 11h | E se a internet do Brasil caísse por 24 horas? | 02/01/2027, linha "E se..." | e599e9eb-2ee5-475a-8c98-e935c2f1820e |
| 37 | 43b53e31-1597-4210-be92-e4317819c0a0 | f0d3fa39 | 04/01 19h | E se todo brasileiro ganhasse 1 milhão amanhã? | 02/01/2027, linha "E se..." | b6613ead-b0e6-4fce-956d-56a30c8b46ed |
| 38 | d4494fac-368d-40e3-8650-f996bc08d300 | 2bd94c50 | 05/01 11h | Elétrico, híbrido ou gasolina: qual sai mais barato? | 02/01/2027, linha "E se..." | c4ccf33e-6ad8-432c-a4c5-c06bad322b87 |
| 31 | 16159b9d-f4aa-4a36-ab75-5a69aba7daa1 | e6700137 | 05/01 19h | O exército que perdeu para um pássaro | 01/01/2027, estilo cartoon HQ; só a data mudou em 02/01, com o ok do Tom | 9998a650-6e3f-48b6-9840-63c6dd15db74 |
| 28 | 92d20a42-f950-45eb-af96-2c7b959c806e | 85839c42 | 06/01 11h | Ford construiu uma cidade na Amazônia. E nunca pisou nela | 31/12, estilo documentário; só a data mudou em 02/01, a pedido do Tom | 949a4058-0b0d-4285-a0e6-a3f12f59be18 |
| 32 | de229137-5983-4224-af80-3f7601fca70d | 4a964eef | 06/01 19h | O dinheiro era falso. As notas, não. | 01/01/2027, estilo cartoon HQ; só a data mudou em 02/01, com o ok do Tom | b8135c2f-6802-4bf7-87b1-112011ba007d |
| 33 | 738a47a9-5869-4765-9096-d67bb2e7c19f | 97da8d7e | 07/01 11h | Dois anos de obra. Vinte minutos no mar. | 01/01/2027, estilo cartoon HQ; só a data mudou em 02/01, com o ok do Tom | 194fef15-3c80-46cf-8d59-3f95e891553e |
| 34 | 0284b0b1-cdad-4c2f-82fb-54ef27a3aa3a | a080fca8 | 07/01 19h | A nota de 100 quintilhões que valia 20 centavos | 01/01/2027, estilo cartoon HQ; só a data mudou em 02/01, com o ok do Tom | d17b3a5f-305b-45f1-9ed2-3e61cc1f07e0 |

## Calendário (novo desde 31/12/2026)
O canal passou para o estilo documentário (fotos reais, histórias reais). O formato antigo de 1 longo + 7 Shorts por semana parou.
- 01/01 a 03/01, 11h e 19h: os 6 primeiros Shorts em estilo documentário (itens 25 a 30), 2 por dia.
- Itens 14 a 24 (SAF e Pix, inclusive o longo do Pix) foram suspensos e ficam privados. Nada foi apagado.
- 04/01 a 07/01, 11h e 19h: itens 36, 37, 38, 31, 28, 32, 33 e 34. Envio previsto: 36, 37, 38 em 03/01; 31, 28, 32 em 04/01; 33, 34 em 05/01.
- Desde 02/01/2027 a linha do canal é "E se..." em cartoon HQ (branch cartoon-2d), 2 vídeos por dia, às 11h e 19h. História antiga entra de vez em quando, no máximo 1 por semana. Próximo horário livre: 08/01 11h.
- Longo novo só depois de ver qual Short prendeu mais.
- EP005 (Dubai), já produzido no estilo antigo, fica guardado: não agendar sem o Tom pedir.
