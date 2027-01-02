#!/bin/bash
# vozes.sh <ep>... : narra, junta, acerta o ritmo e alinha cada episódio (uns 12 min por episódio)
source "$(dirname "$0")/ambiente.sh"; cd "$H/ep"
for e in "$@"; do
 for i in 1 2 3 4 5 6 7 8; do $VV -W ignore voz_lote.py 3 7 $e 2>&1 | grep -vi "warn\|pad_token" | tail -3
  $VV - $e <<'P' && break
import sys,os
k=sys.argv[1];P=[" ".join(p.split()) for p in open(f'{k}/voz.txt').read().split("\n\n") if p.strip()];B=[]
for p in P:
    if B and len(B[-1])+len(p)<340: B[-1]+=" "+p
    else: B.append(p)
sys.exit(0 if all(os.path.exists(f'{k}/bruto_blocos/{i:02d}.wav') for i in range(len(B))) else 1)
P
 done
 $VV junta.py $e; $VV ../../scripts/ritmo.py $e/bruto.wav $e/narr.wav --max 0.30 --vel 1.10 | tail -2; $VV -W ignore align.py $e 2>&1 | grep -vi warn; $VI ../srt.py $e
done; echo FIM-VOZES
