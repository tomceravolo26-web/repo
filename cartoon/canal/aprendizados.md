# Aprendizados

Preencher toda semana com o canal no ar: retenção nos 3 primeiros segundos, views, inscritos por 1.000 views, o que muda.

Da produção do EP01:
- Dois números do roteiro caíram na checagem (nº de candidatos e nº de cédulas). Buscar a divergência **antes** de gravar a voz.
- Placa e texto em cena: conferir a câmera no começo e no fim do plano, senão corta na borda ou passa embaixo da legenda.
- Guardar as peças em disco e dividir entre processos: 4 processos com cópia própria estouraram a memória.
- Renderizar 1 quadro de cada plano não pega erro do 1º quadro (objeto com tamanho zero) nem de piscada; testar também o começo de cada plano.
- Conferir se a imagem não adianta a história (nome no bonde, piada no cartaz).

Da produção do EP02:
- Corpo de personagem precisa de algo na frente (mesa, amurada, multidão) para esconder onde o desenho acaba.
- No vertical, a metade de baixo do mar ficava vazia: virou fundo do mar, com peixes e a lagosta andando.
- Balão de fala na horizontal: manter y acima de 430 na cena, senão corta em cima.
- Fonte bloqueada pela rede: usar resumo de busca, cruzar duas fontes e deixar fora o que diverge.

Da produção do EP03:
- Gráfico na tela afirma um fato: a linha do preço subia num trecho sobre a economia sair da crise. Conferir título e direção de todo gráfico.
- Quem fala no balão tem que ser quem a narração cita (o chefe manda parar, não o químico).
- Texto em desenho espelhado sai ao contrário: fazer versão sem texto ou não espelhar.
- Personagem de regata precisa do tom de pele em todas as peças (corpo, braço, mão).
- Metáfora visual de economia precisa ser testada como conta: gangorra inverte oferta e preço, porque o lado pesado desce e o outro sobe. Usar colunas com setas.

Números do canal em 01/01/2027, 15h39 (print do Tom; 3 dias no ar, 4 Shorts e o longo do EP01):
- Total: 3,5 mil views, 62 curtidas (1,8%), 6 inscritos (1,7 por 1.000 views).
- S1 (história inteira, abre com "São Paulo, 1959"): 271. S2 (abre com "dava para votar num rinoceronte"): 1,2 mil. S3 (abre com "Tiraram a candidata da cidade"): 1,2 mil. S4 (partido rinoceronte): 830 em 3 horas.
- Hipótese, não conclusão: abrir pelo absurdo funciona melhor que abrir por lugar e data. O S1 também foi o primeiro Short do canal, o que pode explicar parte da diferença.
- Falta: "escolheram assistir", duração média de cada Short e views do longo.
- 01/01, 15h43: S3 com 1.254 views em 21 h, 17 curtidas, +2 inscritos; subiu nas primeiras horas (umas 4, lidas no gráfico) e parou. S4 com 851 em 3 h, 13 curtidas, +1 inscrito, ainda subindo.
- Público do S3: 18 a 24 anos 7%, 25 a 34 27%, 35 a 44 26%; o resto não apareceu no print.

Da produção do EP04:
- O cache de peças encheu o disco (48 GB) no meio do vídeo longo. `render.sh` agora limpa `/tmp/cartoon_cache/` depois de cada vídeo.
- Numa cena com vários personagens, o gesto que conta a história precisa encostar em quem o faz: o dedo do Alberto parecia ser do menino ao lado.
- Objeto que sustenta alguém (telhado do bombeiro) precisa descer até o fim da tela.
- Capítulo do YouTube precisa ter 10 s ou mais: conferir os tempos antes de fechar a descrição.

S4 do EP01 (partido rinoceronte), print do Tom em 01/01/2027 às 23h35, umas 11 h no ar:
- 481 visualizações intencionais, 42,4% continuaram assistindo e 57,6% passaram direto. Duração média 0:18 de 0:42 (uns 43%). 15 curtidas (3,1% das intencionais), 0 compartilhamentos.
- Subiu por volta de 3 h e estacionou perto de 480. "Visualizações intencionais" não é a mesma conta das 851 views do print anterior: não comparar uma com a outra.
- Leitura: o problema está na abertura (mais da metade passa direto) e, depois, na duração. Curva de retenção ainda em processamento (até 2 dias).

Longos, relato do Tom em 02/01/2027: 3 a 5 views cada; Shorts de histórias, mais de 1.000. Longos suspensos (ver `README.md`).

- 02/01/2027: regravar depois de mudar uma cena exige apagar `filme/shortNN/p*.mp4`; sem isso o render reaproveita os blocos antigos.
