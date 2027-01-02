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

## Modo econômico (padrão desde 02/01/2027): gastar pouco do limite de uso
1. **Cenas prontas:** `from kit import *`. O episódio é uma lista curta de cenas e elementos (modelo: `ep_espeto.py`, umas 50 linhas). `kit.py` tem personagem vivo, objeto, fila de gente, etiqueta que encolhe sozinha, placa, número que rola, calendário, grade de 10 a 100 itens, conta com ícones, pilhas que comparam, lista com visto, relógio, chuva, fumaça, festa. Câmera, tremor e sons saem sozinhos. Faça 2 a 4 cenas exclusivas por episódio, para os vídeos não ficarem com a mesma cara. Cena nova que serve para outros entra no `kit.py`.
2. **Um comando:** `nohup ferramentas/tudo.sh preparar ep1 ep2 ep3 &` faz voz, legenda e desenhos de todos. Escreva os episódios enquanto isso e espere com `sleep` longo, sem ficar olhando. Depois `ferramentas/tudo.sh fechar ep1` faz teste, som, vídeo, auditoria e a cópia leve.
3. **Reaproveitar:** no máximo 6 a 8 desenhos novos por episódio. Olhe `PERSONAGENS.md` antes.
4. **Revisão enxuta:** `ferramentas/olhar.py <ep>` dá 2 instantes por cena e avisa etiqueta que não cabe. Uma folha de 12 quadros por vez; depois da correção, só os trechos mexidos. Nada de olhar todas as folhas.
5. **Pesquisa em lote:** use `ep/_pesquisa-lote-*.md` primeiro. Quando acabar, pesquise 6 histórias de uma vez e guarde num lote novo.
6. **Erros que já pegamos:** primeira cena nunca começa vazia (o assunto do vídeo tem de estar na tela no instante 0); nada importante nos 0,4 s antes de uma transição em íris; personagem cortado na cintura precisa de balcão na frente ou y=1930; legenda (y=1400) não pode cobrir boca; objeto recortado com sombra verde: `ferramentas/sombra.py`.
7. Não leia os arquivos `ep_*.py` antigos nem `palco.py` inteiros: `kit.py` e `ep_espeto.py` bastam.

## Passo a passo (máquina limpa até o MP4)
Tudo roda de dentro de `cartoon-hq/`. Os atalhos ficam em `ferramentas/` e já sabem os caminhos (`ferramentas/ambiente.sh`).
1. **Montar a máquina:** `bash montar.sh` (baixa uns 13 GB; 8 GB de RAM pedem 12 GB de swap, o script cria). Voz de referência do Tom em `../assets/voz_tom/referencia_tom.wav`, nunca no GitHub.
2. **História:** próximas "a conferir" de `PAUTAS.md`, com temas bem diferentes entre si. 3 fontes ou mais. Fato sem fonte sai. Guarde em `ep/<ep>/pesquisa.md`.
3. **Roteiro:** `ep/<ep>/roteiro.txt`, 170 a 205 palavras, blocos separados por linha em branco. Contradição forte na 1ª frase, lugar e data, problema, ideia maluca, escalada com números, virada, consequência, pergunta final que divide opinião. `voz.txt` tem as mesmas palavras, na grafia que a voz lê certo ("time" vira "tíme").
4. **Voz:** `ferramentas/vozes.sh <ep>...` (uns 12 min por episódio). Grava `words.json`, com o tempo de cada palavra e de cada letra, e a legenda. Confira a narração transcrevendo de volta.
5. **Plano de cenas:** 14 a 21 cenas. Para cada uma: cenário, quem está, o que a pessoa FAZ, qual número vira objeto, como entra e como sai. Não repetir a transição anterior nem a ordem do episódio anterior.
6. **Arte:** `ep/<ep>/arte.json` (modelo: `ep/emus/arte.json`) e `ferramentas/artes.sh <ep>` EM SEGUNDO PLANO (uns 2,5 min por imagem, 4 a 5 min as que têm `ref`). Umas 10 a 13 imagens por episódio. Antes, veja `PERSONAGENS.md` e reaproveite cenário e elenco. Personagem antigo como `ref`: `ferramentas/base_para_ref.py`. Olhe cada imagem (`ferramentas/folha.py`) e refaça a que saiu errada ou anacrônica.
7. **Rig:** `achar_rosto.py arte/x.png z.png` mede os olhos; `ferramentas/zoom.py` mostra a boca com grade. Anote com `ferramentas/rig.py` e SÓ DEPOIS rode `ferramentas/recorta.sh <ids>` (quem tem rig mantém a moldura). Confira com `teste.py <nome> .6 saida.png`.
8. **Episódio:** copie a estrutura de `ep_emus.py`. Tempo sempre com `T('palavra',n)`: n conta as repetições e ignora pontuação, então confira qual é a ocorrência certa.
9. **Conferir parado:** `fumaca_teste.py <ep>` (com `RASCUNHO=1`) acha erro de código; `ferramentas/quadros.sh <ep> q 1.0 2.5 ...` mostra os quadros em `out/q.jpg`.
10. **Som e final:** `TRILHA` no episódio escolhe a música (`golpe`, `marcha`, `mar`, `cigana`). `som.py <ep>` e `FINAL=1 ferramentas/quadros.sh <ep> final` em segundo plano (5 a 10 min).
11. **Revisar:** `revisar.py out/<ep>_final.mp4 <ep>` e olhar TODAS as folhas de `out/folhas`. Procure: personagem com a cintura aparecendo (ponha `trigal`, `parapeito`, `mureta`, mesa ou água na frente), etiqueta em cima de olho ou boca, texto cortado, gente flutuando, cena vazia por mais de 1 s, explosão em cima de rosto. Corrija e renderize de novo.
12. **Capa e postagem:** função em `capas.py`, `capa.py <ep> out/capa_<ep>.png` (JPG abaixo de 2 MB). `ep/<ep>/pacote.md` com título, descrição, fontes e tags. Cópia do MP4 abaixo de 95 MB: `ffmpeg -i x.mp4 -c:v libx264 -b:v 9500k -maxrate 13M -bufsize 20M -c:a copy -movflags +faststart y.mp4`.
13. **Salvar:** artes novas em `recortes/`, elenco em `PERSONAGENS.md`, `PAUTAS.md` atualizado, tudo na branch `cartoon-2d`. MP4 e capas na branch `videos`, em outra pasta (worktree), para não misturar com o código. O .gitignore barra MP4: use `git add --sparse -f`.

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
