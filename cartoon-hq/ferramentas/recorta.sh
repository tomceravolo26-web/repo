#!/bin/bash
# recorta.sh <id>... : tira o fundo verde e grava em recortes/. Rode DEPOIS de anotar o personagem em rigs.json
source "$(dirname "$0")/ambiente.sh"; cd "$H"; $VI recortar.py "$BRUTA" "$ARTE" "$@"
