# Configuração da fábrica — Por Trás de Tudo

| Item | Padrão |
|---|---|
| Vídeo longo | 1920×1080, 30 fps, H.264 (CRF 19), AAC 192 kbps 48 kHz, −14 LUFS, pico ≤ −1,5 dBTP |
| Shorts | 1080×1920, 30 fps, 30–60 s, legenda queimada (Montserrat ExtraBold) |
| Narração | Kokoro v1.0 (Apache-2.0), voz `pf_dora` (pt-BR, feminina, escolhida pelo Tom em 18/12/2026), velocidade 1,0 (longo e Shorts); pausas: 0,32 s entre frases, 0,85 s entre parágrafos, 0,7 s em reticências |
| Tratamento da voz | passa-alta 70 Hz, compressão 2,5:1, loudnorm −16 LUFS antes da mixagem |
| Trilha | sintetizada pela própria fábrica (`music.py`), Lá menor, pads + pulso + arpejo; −17 dB com ducking sob a voz |
| Efeitos | whoosh (capítulos), hit (revelações), tick (números), riser (antes de dados) — todos sintetizados |
| Plano médio | 3–6 s; um plano por frase da narração |
| Movimentos | zoom in/out, pan horizontal/vertical, push em detalhe, detalhe recuando, parallax em camadas, contador animado |
| Transições | corte seco (padrão), wipe para revelar gráficos, dissolve após capítulos, fade-to-black antes de capítulos |
| Identidade | #101827 · #D6A84B · #F4F1EA · #64748B · Montserrat ExtraBold + Inter (ver `09-SKILL/.../brand-guidelines.md`) |
| Legendas | SRT gerado dos tempos exatos de cada frase, com grafia correta dos nomes (tabela `spelling` no edit_spec) |
| Licenças | só material próprio (ilustrações, gráficos, trilha, efeitos) ou com licença comercial explícita |

## Ferramentas (todas locais e gratuitas)
Python 3, FFmpeg 6.1 (libx264, libass, xfade, zoompan), rsvg-convert, Kokoro-ONNX + espeak-ng (fonemas), NumPy/SciPy, Pillow, openpyxl, docx (Node).
Modelos de voz em `assets/tts_models/` (baixados do GitHub do kokoro-onnx; 354 MB).

## Padrão 2.0 (desde 18/12/2026)
- Direção de arte própria por episódio (`art_direction_template.md`) + histórico (`creative_history.md`)
- Motor: `cine.py` + `render_v5.py` (legenda configurável por episódio via `SUBS`)
- Trilha: `music.py` com 6 humores
- Imagem IA: opcional, ≤ 4 por episódio, só com créditos gratuitos e aprovação do Tom
- Custo: R$ 0. Nada de assinatura, API paga ou compra de créditos
