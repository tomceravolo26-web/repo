# C. Padrão de qualidade do canal (mínimo obrigatório; evolui a cada episódio)

Versão 3.1 · 19/12/2026

## Narração
- Voz do Tom: gravada por ele ou gerada com `scripts/voz_natural.py` (autorizada em 19/12, versão escolhida em 28/12/2026). `pf_dora` e `voz_clone.py` aposentados.
- Roteiro em tom de conversa e pausas variadas; ver "VOZ PADRÃO" na skill.
- Tratamento leve (passa-alta, ruído, EQ, de-esser, compressão 2,5:1). Pausas de até 1,1 s ficam; as maiores viram 0,75 s. Respirações ficam.
- Relatório `03_AUDIO/revisao-audio.md` com alertas de gravação e o que foi falado diferente do roteiro.

## Sincronização
- Cada cena começa no início da frase que a justifica (tempo real da gravação) e termina quando o assunto muda.
- Todo número, nome ou objeto citado entra na tela no instante da palavra (`W(p, s, "palavra")`), com tolerância de 0,3 s.
- Nenhuma transição no meio de uma frase.

## Legendas
- Texto = o que foi falado (transcrição revisada), com a grafia do roteiro para nomes, acentos e siglas e números em algarismos.
- No máximo 2 linhas e 38 caracteres (longo) ou 20 caracteres (Shorts) por bloco; quebra na pausa ou na pontuação.
- Posição adaptativa: embaixo por padrão; sobe quando há conteúdo importante na faixa de baixo. Nunca na borda nem fora da zona segura.
- Karaokê discreto (só a palavra falada acende); destaque fixo só em números e palavras-chave.
- `.srt` separado sempre.

## Imagem
- Direção de arte própria; nada repetido do episódio anterior sem motivo escrito.
- Nenhum plano parado por mais de 6 s; nenhuma imagem repetida em pontos distantes sem intenção.
- Shorts: gancho no quadro 1; zona segura y 288–1248 / x 120–888.

## Técnica
- Longo: 1920×1080, 30 fps, H.264, AAC estéreo, −14 LUFS ±1, pico ≤ −1 dBTP. Shorts: 1080×1920.
- Sem quadro preto acidental nem imagem congelada; o arquivo decodifica do começo ao fim.

## Revisão (3 etapas obrigatórias)
1. Técnica (`validate_video.py` + `revisao_completa.py`).
2. Audiovisual: todas as folhas de contato (1 quadro/s) + crítica com 5 problemas.
3. Como espectador: relatório respondendo às 9 perguntas do Master Prompt 3.0.
