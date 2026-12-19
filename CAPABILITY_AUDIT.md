# CAPABILITY_AUDIT — o que esta sessão consegue de verdade (18/12/2026)

Legenda: ✅ Disponível · ⚠️ Disponível com limitações · ❌ Indisponível

| Capacidade | Status | Como foi verificado / observações |
|---|---|---|
| Acessar os arquivos anteriores do projeto | ✅ | Pasta `POR-TRAS-DE-TUDO/` com os 99+ arquivos da v1/v2 está no ambiente de trabalho. Nada foi apagado; o EP001 copia e reaproveita esse material. |
| Skill youtube-channel-producer | ⚠️ | Os arquivos da Skill existem em `09-SKILL/` (e no ZIP). Ela só é carregada automaticamente nas próximas conversas **se você tiver adicionado o ZIP às suas Skills**; nesta sessão eu sigo o conteúdo dela diretamente dos arquivos. |
| Pesquisa na internet | ✅ | Busca e leitura de páginas funcionam (relatório 10-K do McDonald's conferido direto no PDF). O terminal não acessa sites comuns (só GitHub e registros de pacotes). |
| Criar e salvar arquivos | ✅ | Todos os entregáveis estão em disco e são enviados por arquivo. |
| Execução de código | ✅ | Python 3, Node, shell; 2 núcleos de CPU, sem GPU. |
| Gerar imagens | ⚠️ | Não existe gerador de imagens gratuito nesta sessão. Há conectores pagos (Higgsfield, OpenArt, vidIQ) que **não foram usados** porque exigem créditos. Alternativa usada: ilustrações vetoriais originais (SVG → PNG), gráficos de dados, mapas esquemáticos e camadas de parallax feitos por código. Sem fotografias. |
| Gerar narração (áudio) | ✅ | **Kokoro v1.0** (modelo aberto, licença Apache-2.0, uso comercial permitido) rodando localmente via ONNX, voz pt-BR `pm_alex`. Arquivos baixados do GitHub do projeto kokoro-onnx. Velocidade ≈ 1,6 s de áudio por segundo de CPU. |
| Avaliar a narração de ouvido | ❌ | Eu não consigo ouvir áudio. Verifiquei por fonemas (espeak), duração de cada frase, loudness, picos e silêncios; a naturalidade da voz precisa da sua escuta. |
| FFmpeg / renderização | ✅ | FFmpeg 6.1 com libx264, libass, zoompan, xfade, loudnorm, sidechaincompress. |
| Produzir MP4 | ✅ | Vídeo longo 1920×1080 30 fps e Shorts 1080×1920 renderizados e conferidos com ffprobe. |
| Inspecionar imagens e quadros de vídeo | ✅ | Extração de quadros + leitura visual das folhas de contato. |
| Criar ZIP | ✅ | |
| Trilha sonora e efeitos | ✅ | Sintetizados por código (`music.py`): 100% originais, sem risco de Content ID. Limitação: soam como trilha eletrônica ambiente simples, não como orquestra. |
| Publicar no YouTube | ⚠️ | Possível via conectores, mas **não foi feito**: exige canal criado e sua autorização explícita. |
| Baixar fotos de bancos (Pexels/Pixabay/Wikimedia) | ❌ | O terminal não acessa esses sites. Por isso o visual é 100% ilustrado. |

## Conclusão
A fábrica consegue ir do roteiro ao MP4 final, com narração, sem custo e sem intervenção humana, exceto em três pontos: escutar e aprovar a voz, decidir publicar e (opcional) trocar ilustrações por fotos reais licenciadas.

---
# Atualização 2.0 (18/12/2026, 15:30): auditoria para o padrão cinematográfico

| Recurso | Situação real | Uso no novo processo |
|---|---|---|
| Motor de cena 2,5D próprio (`cine.py`) | ✅ Camadas com profundidade, câmera virtual com keyframes, parallax, desfoque de foco, contadores e barras animados quadro a quadro, tipografia cinética, gradação de cor, vinheta, granulação, letterbox. 1080p30 a cerca de 60 ms por quadro, 2 processos | Base de toda cena |
| Ilustração e cenários por código (SVG + texturas procedurais) | ✅ Ilimitado e gratuito. Limite: estilizado, não fotográfico | Cenários, objetos, diagramas, infográficos |
| Mapas reais | ✅ Pacote `global-land-mask` (terra/oceano offline): mapas de pontos de qualquer região | Geografia, expansão, cadeias de suprimento |
| Geração de imagem por IA | ⚠️ Só os créditos gratuitos que já existem nas suas contas: OpenArt 40 créditos (ex.: Seedream 5.5 a 9 créditos por imagem ≈ 4 imagens), vidIQ 20 créditos diários (GPT Image 2.6 a 12 créditos ≈ 1 imagem/dia), Higgsfield 10 créditos | Só para 1 a 4 imagens-herói por episódio (abertura, revelação, thumbnail), com a sua aprovação antes do primeiro uso de cada conta. Sem compra de créditos |
| Geração de vídeo por IA | ❌ Nenhum modelo cabe nos créditos gratuitos (o mais barato da OpenArt custa 25 créditos por 5 s a 720p; o resto de 40 a 1.300) | Não usado |
| Fotos e vídeos de banco (Pexels, Pixabay, Wikimedia) | ❌ Pelo terminal · ⚠️ Pelo navegador do app é possível ver e escolher, mas baixar arquivo exige a sua permissão a cada download | Opcional: você salva fotos em `04_VISUALS/fotos/` e o motor usa como camada |
| Voz | ⚠️ Kokoro local (Apache-2.0): 3 vozes pt-BR (`pm_alex`, `pm_santa`, `pf_dora`), controle de velocidade e pausas. Não tem controle fino de emoção. Vozes comerciais (vidIQ) custam cerca de 28 créditos a cada 1.000 caracteres, fora do orçamento | A interpretação vem do roteiro: frases curtas, pontuação, reticências e blocos por emoção. A naturalidade continua limitada, e isso é dito com honestidade |
| Trilha | ✅ Sintetizada por código em 6 humores (negócios, mistério, futebol, tecnologia, história, ciência) · ⚠️ Simples | Escolhida pela direção criativa; você pode trocar por uma faixa da Biblioteca de Áudio do YouTube |
| Efeitos sonoros | ✅ Sintetizados (whoosh, hit, tick, riser) | Sincronizados aos eventos da cena |
| Avaliar áudio de ouvido | ❌ Eu não escuto | Checagem por medição: loudness, pico, silêncio, duração de cada frase |
| Inspecionar vídeo | ✅ Quadros e folhas de contato | QC visual obrigatório |
