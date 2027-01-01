# Estilo cartoon 2D: como produzir um vídeo

Motor próprio em Python + Skia. Custo zero: arte, voz, som e vídeo saem de modelos e código abertos, rodando no próprio computador. Leia antes: `ANALISE-REFERENCIA.md` (a técnica) e `PERSONAGENS.md` (elenco, cores, regras).

## Peças
| Arquivo | O que faz |
|---|---|
| `gerar_imagem.py` + `estilo.json` | Ilustrações no traço do canal (FLUX.2 klein 4B, Apache 2.0, no processador) |
| `montar_poses.py` | Mesmo rosto em todas as poses |
| `recortar.py` | Tira o fundo verde e melhora a nitidez |
| `boneco.py` + `rigs.json` | Marionete: cabeça, braços, respiração, piscada, olhar, boca |
| `numeros.py` | Etiqueta, placa com corrente, hodômetro, folhinha, pilha, selo |
| `objetos.py` | Nota que ondula, contrato que desenrola, balão, grade, moeda, castelo, carimbo, mar |
| `efeitos.py` | Fumaça, estouro, confete, velocidade, raios, poeira, luz, transições |
| `legenda.py` | Legenda palavra por palavra |
| `som.py` | Trilha e efeitos, lidos da mesma lista de tempos da animação |
| `ep_<nome>.py` | O episódio: uma função por cena, `CENAS`, `TRANS`, `SONS`, `MUSICA` |
| `palco.py` | **Comece por aqui.** Um import só: transições, `monta(globals())`, corrida, jornal, relógio, tiros, água, cédula com qualquer valor, cofre, gangorra |
| `fumaca_teste.py` | Passa pelo episódio inteiro em miniatura e lista erro de código |
| `capas.py` + `capa.py` | Capa de cada episódio |
| `PAUTAS.md` | Banco de histórias |
| `render.py` | Folha de quadros, prévia e final |
| `revisar.py` | Auditoria automática do MP4 |

## Passo a passo
1. **Montar a máquina:** `bash montar.sh` (baixa uns 13 GB; 8 GB de RAM pedem 12 GB de swap, o script cria).
2. **História:** 3 fontes ou mais. Fato sem fonte sai. Guarde em `ep/<ep>/pesquisa.md`.
3. **Roteiro:** `ep/<ep>/roteiro.txt`, 170 a 210 palavras, blocos separados por linha em branco. Cada frase precisa caber em uma ação visível. `voz.txt` é o mesmo texto na grafia que a voz lê certo.
4. **Voz do Tom:** `ep/voz_lote.py 3 7 <ep>` até acabar, `ep/junta.py <ep>`, `../scripts/ritmo.py bruto.wav narr.wav --max 0.30 --vel 1.10`, `ep/align.py <ep>`. O `align.py` grava o tempo de cada palavra E de cada letra. As letras movem a boca.
5. **Plano de cenas:** 14 a 18 cenas. Para cada uma: cenário, quem está, o que a pessoa FAZ, qual número vira objeto, como entra e como sai. Não repetir a transição anterior.
6. **Arte:** `ep/<ep>/arte.json`, depois `gerar_imagem.py`. Uns 2,5 min por imagem; poses editadas, 4 a 7 min. Reaproveite elenco e cenários de outros episódios.
7. **Rig:** anote em `rigs.json` e confira com `teste.py <nome>`.
8. **Episódio:** copie a estrutura de `ep_emus.py` (usa o `palco.py`; o `ep_reis.py` é o primeiro, com tudo dentro). Tempo sempre com `T('palavra')`, nunca no chute.
9. **Conferir parado:** `render.py <ep> q 1.0 2.5 ...` mostra os quadros numa folha em segundos.
10. **Som:** `TRILHA` no episódio escolhe a música: `golpe`, `marcha`, `mar` ou `cigana`. Depois `som.py <ep>`. **Final:** `render.py <ep> final` (uns 10 min).
11. **Revisar:** `revisar.py out/<ep>_final.mp4` e olhar TODAS as folhas. Corrigir e renderizar de novo.

## Receitas de movimento
- Entrar: `volta(pr(t,t0,.35))` passa do ponto e volta. Sair: `antecipa(pr(t,t1,.35))` recua antes de ir.
- Cair: `quique` ou `entra`, mais `baque` no chão, `tremor` na câmera e achatamento de 10%.
- Número que importa: `entra_='carimbo'`, com `estouro` atrás e `tremor`.
- Comparar: dois objetos do mesmo tipo com tamanhos proporcionais ao valor (ver `c7b`).
- O personagem olha para o que está entrando (`olhar`) um instante ANTES de a coisa chegar.
- Nenhum trecho acima de 1,5 s sem acontecimento novo.

## Proibido
- Número ou palavra escritos pelo gerador de imagem.
- Logo, cédula real copiada, retrato de pessoa real.
- Repetir fumaça em duas trocas seguidas.
- Etiqueta ou balão por cima de olho ou boca.
- Publicar sem o "pode" do Tom.
