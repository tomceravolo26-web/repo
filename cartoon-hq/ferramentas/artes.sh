#!/bin/bash
# artes.sh <ep>... : gera as imagens de ep/<ep>/arte.json que ainda faltam, em grupos de 4 (as com "ref" vão por último)
source "$(dirname "$0")/ambiente.sh"; cd "$H"
for e in "$@"; do $VI - "$e" "$BRUTA" <<'P' | while read -r g; do SO="$g" $VI gerar_imagem.py ep/$e/arte.json "$BRUTA"; done
import json,os,sys
L=[x for x in json.load(open(f'ep/{sys.argv[1]}/arte.json')) if not os.path.exists(f'{sys.argv[2]}/{x["id"]}.png')]
a=[x['id'] for x in L if 'ref' not in x];b=[x['id'] for x in L if 'ref' in x]
for k in(a,b):
    for i in range(0,len(k),4): print(' '.join(k[i:i+4]))
P
done; echo FIM-ARTE
