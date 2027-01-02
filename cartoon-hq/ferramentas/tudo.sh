#!/bin/bash
# tudo.sh preparar <ep>... : voz + legenda + desenhos de vários episódios, em sequência e sem ninguém olhando (rode com nohup)
# tudo.sh fechar   <ep>... : teste rápido + som + vídeo final + auditoria + cópia leve para postar
D="$(cd "$(dirname "$0")" && pwd)"; source "$D/ambiente.sh"; cd "$H"; M=$1; shift
if [ "$M" = preparar ]; then for e in "$@"; do [ -f ep/$e/words.json ] || "$D/vozes.sh" $e; done; "$D/artes.sh" "$@"; echo PREPARADO "$@"; exit; fi
for e in "$@"; do
 RASCUNHO=1 $VI -W ignore fumaca_teste.py $e 2>&1 | tail -4; $VI -W ignore som.py $e 2>&1 | tail -2
 FINAL=1 $VI -W ignore render.py $e final 2>&1 | grep -v fontconfig | tail -2; $VI -W ignore revisar.py out/${e}_final.mp4 $e 2>&1 | grep -E "^(OK|VER)"
 ffmpeg -v error -y -i out/${e}_final.mp4 -c:v libx264 -preset veryfast -b:v 9500k -maxrate 13M -bufsize 20M -c:a copy -movflags +faststart out/${e}_postar.mp4; ls -la out/${e}_postar.mp4 | awk '{print $5/1e6" MB"}'
done; echo FECHADO "$@"
