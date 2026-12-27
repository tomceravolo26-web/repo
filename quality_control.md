# Controle de qualidade

Nenhum vídeo é "concluído" sem passar pelas três camadas abaixo.

## 1. Técnico (automático — `validate_video.py`)
- [ ] Resolução e proporção corretas (1920×1080 ou 1080×1920), 30 fps, H.264 + AAC
- [ ] Nenhum trecho preto > 0,5 s; nenhum trecho sem movimento ≥ 3 s
- [ ] Loudness integrado entre −16 e −12 LUFS; pico real ≤ −0,5 dBTP (sem clipping)
- [ ] Nenhum silêncio > 2,5 s fora dos cartões de capítulo
- [ ] Duração dentro do alvo (longo 6–8 min; Short 30–60 s)

## 2. Visual (Claude inspeciona a folha de contato e quadros isolados)
- [ ] Imagem corresponde à frase falada (conferir pelo `montagem_*.json`)
- [ ] Movimentos variados e justificados; sem zoom exagerado
- [ ] Textos legíveis, sem erro de digitação, sem texto cortado pelo enquadramento
- [ ] Cores da identidade; nenhum logo de terceiros desenhado ou deformado
- [ ] Sem repetição excessiva da mesma imagem em sequência

## 3. Narrativo
- [ ] Gancho em até 20 s responde "por que ficar?"
- [ ] Progressão clara (origem → mecanismo → números → outro lado → resposta)
- [ ] Sem repetição desnecessária; números com fonte e período
- [ ] Conclusão entrega o que o título promete

## 4. Nota interna (0–10, meta ≥ 8 em cada critério)
Roteiro · Gancho · Narração · Qualidade visual · Movimentação · Edição · Trilha · Ritmo · Clareza · Originalidade.
A nota é honesta: quando uma limitação técnica impede chegar a 8, isso é registrado, não maquiado.

---
# QC 2.0: checklist obrigatório (nota honesta de 0 a 10; abaixo de 8 em qualquer item que eu consiga verificar, o vídeo volta)

**Direção**: segue a própria direção de arte? Repete algo de "O que NÃO repetir"?
**Imagem**: cada plano tem função narrativa? Há plano estático por mais de 6 s? Algum texto foi cortado na borda ou ficou sob a legenda? Há objeto sobreposto de forma confusa?
**Câmera**: variedade de movimentos (pelo menos 4 tipos)? Zoom genérico em mais de 30 % das cenas reprova.
**Edição**: os primeiros 15 s têm gancho visual? O corte acompanha o ritmo da fala? As transições têm motivo?
**Áudio**: −14 LUFS ±1, pico ≤ −1 dBTP, sem silêncio acima de 1,5 s fora das pausas, música abaixada sob a voz, SFX sincronizados ao evento.
**Sincronia**: cada número aparece na tela em até 0,5 s da fala dele? A legenda bate com o `timing.json`?
**Legenda**: lida em celular (tamanho ≥ 52 px a 1080p), no máximo 2 linhas, dentro da área segura.
**Exportação**: 1920×1080, 30 fps, H.264, estéreo, sem quadro preto ou congelado (blackdetect/freezedetect), duração igual à da narração ±1 s.
**Direitos**: sem marca registrada desenhada, sem material de terceiros, música e SFX próprios ou da Biblioteca do YouTube.
**Limites declarados**: nota da narração e da trilha marcadas como "estimada" (não consigo ouvir).

---
# QC 3.0: passe do crítico (obrigatório)
Antes de entregar, assista ao vídeo (folha de contato + quadros nos cortes) como um crítico exigente e escreva `QC/critica.md` com **5 problemas concretos** (tempo, o que está errado, como corrigir). Corrija e registre o que mudou. Também conferir:
- 1º quadro e 1ª frase: o gancho está ali? Foi o melhor dos 10?
- Cada palavra importante da narração muda algo na tela (número, ícone, corte, destaque)?
- Algum trecho pode sair sem perder o sentido? Se pode, sai.
- Shorts: nada de texto fora de y 288–1248 / x 120–888.

---
# Pacote de postagem (automático, 27/12/2026)
Antes de criar os rascunhos no vidIQ, rode `python3 scripts/checa_pacote.py <EP>`: títulos, descrição, capítulos, tags e legendas.
- [ ] 0 ERRO. Cada AVISO foi lido e corrigido ou aceito com motivo.
