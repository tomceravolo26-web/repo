> **Voz (28/12/2026):** use `scripts/voz_natural.py`, conforme "VOZ PADRÃO" em `skill/youtube-channel-producer/SKILL.md`. Isso substitui toda menção a Kokoro, pf_dora e voz_clone.py neste arquivo.

# Pipeline de produção (um episódio por ciclo)

```
episode_queue.csv → pesquisa → roteiro → narração → trilha/efeitos → visuais → decupagem → render → QC → correções → 08_FINAL
```

| # | Etapa | Quem/Como | Saída |
|---|---|---|---|
| 1 | Escolher o próximo episódio "pendente" em `episode_queue.csv` | Claude | linha marcada "em produção" |
| 2 | Pesquisa com fontes primárias, ficha de checagem | Claude + Skill (`fact-checking.md`) | `01_RESEARCH/` |
| 3 | Roteiro (gancho ≤ 20 s, capítulos, CTA) e versão para voz (números por extenso, grafia fonética) | Claude + templates | `02_SCRIPT/roteiro.md`, `narracao-final-revisada.txt` |
| 4 | Narração local | `tts.py` (Kokoro) | `03_AUDIO/narracao.wav` + `timing.json` (tempo de cada frase) |
| 5 | Trilha e efeitos | `music.py` | `03_AUDIO/trilha.wav`, `sfx_*.wav` |
| 6 | Visuais: cenas SVG, gráficos de dados, camadas de parallax, contadores | Claude (`brand.py`, `scenes.py`, `visuals.py` do episódio) | `04_VISUALS/` |
| 7 | Decupagem: 1 plano por frase, com movimento, transição e efeito justificados | `06_EDITING/make_spec.py` | `edit_spec.json` |
| 8 | Render | `render_video.py` | `08_FINAL/*.mp4` + `.srt` |
| 9 | QC técnico | `validate_video.py` | `08_FINAL/QC/qc_tecnico.json` + folha de contato |
| 10 | QC visual e narrativo (Claude olha quadros e nota de 0 a 10) | `quality_control.md` | `08_FINAL/QC/relatorio-qualidade.md` |
| 11 | Correções e novo render se alguma nota < 8 ou falha técnica | Claude | versão nova (a anterior é mantida) |
| 12 | Shorts (decupagem vertical própria, legenda queimada) | `make_shorts.py` + `render_video.py` | `08_FINAL/shorts/` |
| 13 | Metadados (título, descrição, capítulos, tags, fontes) e ZIP do episódio | Claude | `08_FINAL/` |
| 14 | Atualizar `progress.md` e preparar a pesquisa do próximo episódio | Claude | — |

Comando único (depois das etapas 2, 3, 6 e 7 escritas):
```
python3 FACTORY/scripts/produce_episode.py EP00X-NOME
```

**Regras:** nunca sobrescrever um episódio publicado; renders novos ganham sufixo `-v2`, `-v3`. Nada é publicado sem autorização explícita do Tom.

---
# Padrão 2.0 (vale para todos os episódios a partir do EP002)

Ordem obrigatória. Nenhuma etapa pula a anterior.

1. **Pesquisa** → `01_RESEARCH/` (fontes primárias, números conferidos).
2. **Roteiro** → `02_SCRIPT/` (gancho de 5–15 s, 3–4 atos, frases curtas para a voz).
3. **Direção de arte própria** → `00_DIRECAO/direcao-de-arte.md`, a partir de `art_direction_template.md`. Antes de escrever, leia `creative_history.md`. A seção "O que NÃO repetir" é obrigatória. Paleta, tipografia, cenários-assinatura e humor sonoro têm que ser diferentes do episódio anterior, a menos que haja um motivo escrito.
4. **Narração** → `tts.py` (voz e velocidade escolhidas na direção) → `03_AUDIO/narracao.wav` + `timing.json`.
5. **Plano de cenas** → `05_STORYBOARD/plano-de-cenas.md`, uma linha por cena: texto narrado | duração | imagem | câmera | gráficos/animação | som | transição | **função narrativa**. Uma cena sem função narrativa é cortada.
6. **Assets** → camadas próprias do episódio, num arquivo `assets_<ep>.py` novo (pode importar utilitários de `assets_v5.py`, mas os cenários são criados para este tema). Imagens por IA, quando houver: no máximo 4, com créditos gratuitos e aprovação.
7. **Spec de cena** → `06_EDITING/spec.py` com `SUBS = {...}` próprio (fonte, cor, palavras-chave da legenda).
8. **Trilha + SFX** → `music.py <dir> <dur> <seed> <humor>`, com o humor da direção.
9. **Render** → `render_v5.py`: prévia (`--preview`) de 3 cenas-chave primeiro, depois o render integral.
10. **QC 2.0** (`quality_control.md`) → relatório em `08_FINAL/QC/`. Reprovou: corrige e renderiza de novo.
11. **Pacote de entrega** (lista abaixo) → ZIP. **Nada é publicado sem autorização explícita.**
12. **Registro** → uma linha nova em `creative_history.md` e atualização de `episode_queue.csv` / `progress.md`.

## Entregáveis por episódio (`08_FINAL/`)
- MP4 1920×1080, 30 fps, H.264 (High), AAC estéreo 48 kHz, −14 LUFS, legenda queimada
- `.srt` separado
- Thumbnail com direção própria (não reaproveita o layout da anterior) + 2 variações
- `roteiro.md` e `narracao.mp3`
- `metadados-youtube.md`: 3 títulos, descrição com fontes e capítulos, tags
- `ideias-de-shorts.md`: 3 cortes com tempo de início e fim e gancho próprio
- `QC/relatorio-qualidade.md` (resumo) + folha de contato
- Arquivos de projeto: `00_DIRECAO`, `05_STORYBOARD`, `06_EDITING/spec.py`, assets

---
# Modo fábrica contínua (desde 18/12/2026, a pedido do Tom)
- Todo episódio = **1 longo + 3 Shorts verticais** (padrão em `skill/references/shorts-standard.md`; exemplo em `episodes/EP002-CAFE/06_EDITING/shorts/`).
- Não pedir permissão para começar nenhuma etapa. Ao fim: commit + push no GitHub (`tomceravolo26-web/repo`) e cópia dos MP4/thumbnail/metadados para `Downloads/Por Tras de Tudo/<EP>/` no computador do Tom, quando estiver conectado.
- Voz: `pf_dora` (1,0 longo · 1,05 Shorts).
- Publicar ou gastar créditos continua exigindo autorização explícita do Tom.

---
# Padrão 3.0: fábrica que aprende (desde 19/12/2026)
- **Semana = 1 longo (sexta) + 7 Shorts (1 por dia):** 3 do episódio + 4 curiosidades da mesma pesquisa.
- **Antes de entregar:** 10 ganchos por roteiro (`02_SCRIPT/ganchos.md`, com o escolhido marcado); toda palavra importante muda algo na tela; cortar o que sobra; crítica com 5 problemas em `08_FINAL/QC/critica.md`, corrigidos antes da entrega.
- **Pacote de postagem:** `08_FINAL/pacote-de-postagem.md` (modelo em `skill/templates/pacote-de-postagem-template.md`). Agendar só depois de "manda ver"; conferir os agendados para não duplicar.
- **Aprendizado:** com o canal no ar, rodar `skill/references/learning-loop.md` toda semana e atualizar `aprendizados.md` antes da pauta seguinte.
- **Shorts:** zona segura y 288–1248 / x 120–888 (`"safe": SAFE`) e legenda karaokê (`"karaoke": True`).

---
# Padrão 3.1: a voz do Tom e a produtora que aprende (desde 19/12/2026)

**A narração principal é a voz do Tom.** A voz sintética (pf_dora) só entra como provisória, quando ele não gravar. Nunca recriar nem imitar a voz dele.

## Fluxo (7 fases)
1. **Planejamento:** pesquisa → narrativa → roteiro → direção criativa → 3+ referências audiovisuais em `producao/banco-referencias.md` (dizendo o que foi assistido e o que foi só lido). Entregar `02_SCRIPT/roteiro-para-gravar.txt` (grafia normal, um parágrafo por bloco, e os Shorts separados) + `producao/guia-de-gravacao.md`. **Parar e esperar o áudio.**
2. **Gravação:** o Tom grava e manda os arquivos.
3. **Preparação:** `python3 scripts/voz.py <ep> 02_SCRIPT/roteiro-para-gravar.txt <arquivos...>` faz ordem, medição, tratamento leve, transcrição (Whisper small offline), alinhamento ao roteiro, `timing.json` com palavras e `revisao-audio.md`. Ler o relatório: o que foi falado diferente, frases faltando, alertas. Palavra que não deu para entender: perguntar ao Tom, sem inventar. Shorts: `--saida 03_AUDIO/short0N`.
4. **Produção:** plano de cenas a partir dos tempos reais. Cena nova no início da frase (`S`), elemento no instante da palavra (`W(p, s, "palavra")`). Cena que precisa de mais tempo ganha mais tempo; nunca cortar no meio da frase. Trilha gerada depois do corte, com o humor da direção.
5. **Finalização:** `render_v5.py`. A legenda vem do que foi falado, em karaokê com os tempos reais e posição adaptativa (sobe quando há conteúdo embaixo); sai também o `.srt`.
6. **Controle de qualidade (3 etapas):** técnica (`validate_video.py`) → audiovisual (`revisao_completa.py` no vídeo inteiro + olhar TODAS as folhas + `QC/critica.md` com 5 problemas) → como espectador (`QC/revisao-espectador.md`, 9 perguntas). Problema encontrado = corrigir e renderizar de novo.
7. **Aprendizado:** atualizar `producao/historico-producao.md`, `banco-melhorias.md`, `padrao-qualidade.md` (se o padrão mudou), `banco-referencias.md` e `producao/evolucao/<EP>-relatorio-evolucao.md`. Todo problema vira mudança concreta no processo; não repetir erro já registrado.

## Conferência do pacote (obrigatória, antes de criar os rascunhos no vidIQ)
`python3 scripts/checa_pacote.py <EP>` confere títulos, descrição, capítulos, tags e legendas. Só siga com 0 ERRO; leia cada AVISO e corrija ou registre o motivo de aceitar.
