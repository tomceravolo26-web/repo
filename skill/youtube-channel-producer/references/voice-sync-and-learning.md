# Voz do Tom, sincronização e aprendizado (padrão 3.1)

## Receber o áudio
1. Liste cada arquivo: nome, duração, formato. Ordem: pelo número no nome; sem número, pela posição do conteúdo no roteiro.
2. Rode `python3 FACTORY/scripts/voz.py <ep> <ep>/02_SCRIPT/roteiro-para-gravar.txt <arquivos...>` (Shorts: `--saida 03_AUDIO/short0N`, um arquivo por Short).
3. Leia `03_AUDIO/revisao-audio.md`:
   - **Alertas de gravação** (estouro, ruído, volume baixo): explique ao Tom como gravar melhor (veja `FACTORY/producao/guia-de-gravacao.md`).
   - **Falado diferente do roteiro:** a legenda segue o que foi falado. Confira se a cena ainda faz sentido.
   - **Frases faltando:** a cena dessa frase é removida ou fundida com a vizinha.
   - Palavra que o Whisper errou e que não dá para deduzir pelo roteiro: pergunte ao Tom, sem inventar.
4. Tratamento leve e natural: respirações e pausas de até 1,1 s ficam. Sem processamento pesado.
5. Tomadas repetidas (ele erra, pausa e repete): fique com a última, corte a anterior e registre no relatório.

## Sincronizar
- Cada cena começa no início da sua frase: `"start": [p, s]` (tempo real).
- Elemento que acompanha uma palavra: `W(p, s, "palavra", ajuste)`; para eventos dentro da frase, use W em vez de segundos fixos.
- A cena dura o tempo da fala. Se uma informação pedir mais tempo de tela, estique o plano com movimento lento, nunca congele.
- Precisão: início e fim de trecho vêm das pausas reais (~0,05 s); palavras no meio do trecho são estimadas pelas sílabas (~0,2 s). Diga isso no QC.

## Legendas
- `render_v5.py` usa as palavras reais (`words` do timing.json) para quebrar os blocos e acender o karaokê.
- A posição adaptativa mede a faixa de baixo no vídeo sem legenda (bordas e contraste); havendo conteúdo, a legenda sobe para a faixa de cima, que fica dentro da zona segura. Para forçar, use `SUBS["smart_pos"] = False`.

## Revisão em 3 etapas
1. **Técnica:** `validate_video.py` + o bloco técnico de `revisao_completa.py`.
2. **Audiovisual:** `python3 FACTORY/scripts/revisao_completa.py <mp4> <ep>/08_FINAL/QC --legendas /tmp/v5_<EP>/legendas_posicao.json`. Olhe todas as folhas (1 quadro/s). Escreva `QC/critica.md` com 5 problemas e corrija.
3. **Como espectador:** `QC/revisao-espectador.md` com as 9 perguntas: entenderia a história? a narração é agradável? a edição prende? as imagens ajudam? as legendas são confortáveis? há trecho cansativo? parece profissional? continuaria assistindo? o final entrega a promessa?

## Referências
Para cada episódio, pelo menos 3 em `FACTORY/producao/banco-referencias.md`: canal, link, técnica, por que funciona, como adaptar e o que não copiar. Diga se foi **assistido** (vidIQ video_watch, só com o OK do Tom, porque gasta crédito) ou só **lido** (making-of, transcrição, artigo).

## Aprendizado
No fim de cada episódio: atualize o histórico, o banco de melhorias (problema → ação → verificação → status), o padrão de qualidade (se mudou) e o relatório de evolução do episódio. O foco do próximo episódio sai daí.
