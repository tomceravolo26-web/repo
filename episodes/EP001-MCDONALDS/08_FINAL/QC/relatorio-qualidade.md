# Relatório de qualidade — EP001 "Como o McDonald's realmente ganha dinheiro?"

**Versão avaliada:** render v4 (entrega). Versões anteriores guardadas em `06_EDITING/` (v1 rascunho, v2, v3).

## 1. QC técnico (automático, `validate_video.py`)
| Arquivo | Resolução | fps | Duração | Loudness | Pico real | Pretos | Congelados ≥3 s | Silêncios >2,5 s | Resultado |
|---|---|---|---|---|---|---|---|---|---|
| Vídeo longo | 1920×1080 | 30 | 6:12 | −14,0 LUFS | −1,5 dBTP | 0 | 0 | 0 | ✅ aprovado |
| Short 01 | 1080×1920 | 30 | 0:45 | −14,1 LUFS | −1,5 dBTP | 0 | 0 | 0 | ✅ aprovado |
| Short 02 | 1080×1920 | 30 | 0:41 | −14,0 LUFS | −1,6 dBTP | 0 | 0 | 0 | ✅ aprovado |
| Short 03 | 1080×1920 | 30 | 0:40 | −14,0 LUFS | −2,1 dBTP | 0 | 0 | 0 | ✅ aprovado |

Folhas de contato em `QC/folha-de-contato.jpg` (36 quadros do longo) e `QC/short0X/`.

## 2. Problemas encontrados e corrigidos (4 rodadas de render)
| Rodada | Problema | Correção |
|---|---|---|
| v1 | Vídeo cortava em 21 s: cálculo das transições (xfade) | Cada plano ganhou 1 s de folga; a transição seguinte corta o excesso |
| v1b | Render abortado por falta de memória (79 planos num só filtro) | Montagem em grupos de até 10 planos, emendados em cortes secos |
| v1c | Quadro congelado de 3 s após o contador de números | Contador ganhou zoom lento contínuo |
| v2 | 4 enquadramentos cortavam texto (gráfico de margens, Arcos Dorados) | Novos enquadramentos |
| v3 | Os próprios gráficos de barras tinham rótulos saindo da tela (bug de layout) | Gráficos refeitos (barras mais curtas, rótulos dentro da área segura) |
| Shorts v1 | Legenda colidia com textos dos cartões; planos horizontais recortados ficavam ilegíveis | Legenda no topo, numa caixa; 5 planos trocados por cartões verticais nativos |

## 3. Checagem visual e narrativa
- Cada plano está preso a uma frase da narração (79 planos, média de 4,7 s). A imagem muda quando o assunto muda, não por tempo fixo.
- Movimentos variados: zoom in/out, pans, push em detalhe, detalhe recuando, parallax em camadas, números animados, revelação de gráficos por wipe.
- O gancho em 18 s apresenta o paradoxo (US$ 139 bi vendidos x receita de US$ 26,9 bi) e a pergunta.
- A estrutura é origem → mecanismo → números → outro lado → resposta. A conclusão responde ao título ("ser dono do ponto, da marca e de uma fatia das vendas").
- Todos os números têm fonte primária (10-K 2025, release, 20-F da Arcos Dorados). Cálculos próprios aparecem marcados como tal.
- Não há logotipo de terceiros desenhado. Todas as ilustrações, gráficos, a trilha e os efeitos são originais.

## 4. Nota interna (0–10)
| Critério | Nota | Comentário honesto |
|---|---|---|
| Roteiro | 8 | Fontes primárias, progressão clara, sem números inventados |
| Gancho | 8 | Paradoxo concreto em menos de 20 s |
| Narração | **6–7 (estimada)** | Voz neural local (Kokoro, pt-BR), com ritmo, pausas e pronúncias conferidos por fonemas. **Eu não consigo ouvir**, e o português desse modelo costuma soar menos natural que vozes comerciais. Precisa da sua escuta. |
| Qualidade visual | **7** | Identidade consistente e gráficos limpos, mas 100% ilustração vetorial, sem fotografias. Algumas cenas são simples. |
| Movimentação | 8 | Variada e justificada plano a plano |
| Edição | 8 | Cortes na fala, transições com função (wipe revela dado, fade-to-black antes de capítulo) |
| Trilha | **6** | Original e sem risco de direitos autorais, mas é uma trilha ambiente sintetizada simples |
| Ritmo | 8 | 6:12 com capítulos curtos; pausas de suspense nos dados-chave |
| Clareza | 9 | Receita, vendas do sistema, margem e lucro sempre separados |
| Originalidade | 8 | Ângulo "o hambúrguer x o aluguel" com dados auditáveis e visual próprio |

**Abaixo de 8:** narração, visual e trilha. Não aumentei essas notas porque são limites reais das ferramentas gratuitas desta sessão:
- **Narração:** se, ao ouvir, a voz não estiver boa, a fábrica troca em 1 comando: outra voz do Kokoro (`pm_santa`, `pf_dora`) ou um MP3 gravado por você ou gerado no Clipchamp, colocado em `03_AUDIO/narracao.wav`. Depois é só rodar `tts.py` (para os tempos) e `render_video.py`.
- **Visual:** dá para trocar ilustrações por fotos de banco com licença comercial. O terminal daqui não baixa de Pexels e Pixabay. Se você salvar as fotos em `04_VISUALS/fotos/`, a decupagem aceita PNG ou JPG no lugar do SVG.
- **Trilha:** dá para trocar `03_AUDIO/trilha.wav` por uma faixa da Biblioteca de Áudio do YouTube (sem atribuição) e renderizar de novo; o ducking é automático.

**Veredito:** tecnicamente pronto e publicável. Editorialmente, a aprovação depende da sua escuta da narração.
