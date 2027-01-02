# Identidade e personagens do estilo cartoon

## Identidade visual
| Uso | Cor |
|---|---|
| Contorno e texto | `#17101a` |
| Sombra de cenário | `#2a1230`, `#4a1f45` |
| Parede | `#a79bab` |
| Madeira | `#6d2f26` |
| Luz | `#e9bd5b` |
| Dourado do canal | `#d6a84b` |
| Papel e legenda | `#efe9dc`, `#f4ecd6` |
| Dinheiro | `#b9d69a`, `#2f8f63` |
| Perigo e impacto | `#c9284a` |

- Fonte única: Archivo Black. Legenda branca; dado em amarelo; perigo em vermelho; contorno escuro sempre.
- Luz quente vem da esquerda ou de uma lâmpada em cena. Sombra é roxa, nunca cinza.
- Etiqueta amarela = dado. Vermelha = choque ou perda. Verde = confirmado. Branca = contexto. Azul = lugar.
- Legenda a y=1400, sempre sobre mesa, chão ou degradê escuro. Nada importante abaixo de y=1480 nem acima de y=150.

## Regra número 1: um rosto só
Cada personagem nasce de UMA ilustração-base. As outras poses são editadas a partir dela (`"ref"` em `arte.json`) e a cabeça da base é colada por cima com `montar_poses.py`. Pupila, pálpebra e boca são peças do código. O rosto não tem como mudar de uma cena para outra.
Exceção: pose de choque (boca gritando) usa o rosto editado, porque a expressão é outra. Conferir lado a lado com a base antes de aprovar.

## Elenco
| Nome | Quem é | Marca visual | Boca fala? |
|---|---|---|---|
| **Lupa** (`lupa`) | Investigador do canal. Aparece para perguntar e fechar. É o rosto fixo de Por Trás de Tudo | Boina e casaco mostarda, gola azul, óculos redondos, lupa dourada | Sim |
| **O Golpista** (`reis`) | Trapaceiro elegante, anos 1920 | Terno verde, gravata vermelha, bigode fino | Sim |
| **O Gráfico** (`graf`) | Empresário pomposo e ingênuo | Careca, bigodão branco, colete vinho | Não, o bigode cobre |
| **O Caixa** (`caixa`) | Funcionário desconfiado | Viseira verde, gravata-borboleta azul | Não, o dedo cobre |

Todos menos o Lupa podem trocar de papel em outras histórias. Os personagens históricos são caricaturas inventadas, não retratos.

## Criar um personagem
1. Em `ep/<ep>/arte.json`, descreva idade, rosto, roupa e uma pose com braços longe do corpo. Peça sempre "big expressive eyes with large white sclera and small dark pupils".
2. Gere, recorte e anote no `rigs.json`: pescoço, ombros, cotovelos, centro dos olhos, centro e largura da boca, cor da pele.
3. `python teste.py <nome>` desenha a folha com 8 bocas, olhares e poses. Só use depois de olhar a folha.
4. Giro máximo seguro: cabeça 10°, braço 12°, braço "solto" 6°. Acima disso, gere outra pose.

## Elenco novo (emus, vasa, pengo)
| Nome no código | Quem é | Poses | Boca animada |
|---|---|---|---|
| `major`, `major_derrota` | major australiano, 1932 | normal, em pânico com penas | só a normal |
| `emu`, `emu_a`, `emu_b` | o emu arrogante | retrato, dois desenhos de corrida | não |
| `faz` | fazendeiro ex-soldado | normal | sim |
| `rei` | rei nórdico fictício, 1628 | dedo erguido | sim |
| `alm`, `alm_choque` | almirante medroso | normal, gritando | só a normal |
| `juiz` | juiz de peruca | dando de ombros | sim |
| `ilona`, `ilona_choque` | dona de casa húngara, 1946 | normal, chocada | só a normal |
| `vend` | vendedor do mercado | normal | sim |
| `poeta` | poeta sonhador | normal | sim |
| `marujo_a`, `marujo_b` | marinheiro | dois desenhos de corrida | não |
| `gari` | varredor de rua | varrendo | não |

Cenários novos: f_trigo, f_lagoa, f_porto, f_conves, f_fundo, f_museu, f_conselho, f_mercado, f_budapeste, f_sarjeta.

## Elenco novo (02/01/2027, episódio espeto)
- `beto` (vendedor jovem, avental; rig completo) e `beto_triste` (encharcado, mesma cara) · figurantes de fila sem rig: `cli_a` (moça de blusa verde), `cli_b` (homem de bigode, camisa azul), `cli_c` (avó de óculos)
- Objetos: `churras` (carrinho com brasa), `espeto`, `carne`, `carvao`, `molho` · Cenário: `f_rua_n` (rua de bairro à noite, bandeirinhas)

## Elenco novo (02/01/2027, apagao, carros, milhao)
- **`voce`: o protagonista fixo dos vídeos "E se você..."** (moletom verde-azulado; rig completo) e `voce_choque` (gritando) · `padeiro` e `lojista` (rig de braços) · figurantes sem rig: `motorista`, `entregador`
- Objetos: `carro_e` (elétrico azul), `carro_h` (híbrido amarelo), `carro_g` (gasolina vermelho), `carregador`, `bomba`, `caixa24`, `pao`, `porquinho` · Cenários: `f_padaria` (balcão começa em y=1362), `f_sala`, `f_loja`, `f_garagem` (use y=-230 para ver o chão), `f_estrada`, `f_quarto`
- No kit: `Celular`, `Cedula`, `Balao`, `Carro`, `Pilhas(gap=,s=)`. Personagem grande que sai pela base da tela: y=1930, escala 1.05.
