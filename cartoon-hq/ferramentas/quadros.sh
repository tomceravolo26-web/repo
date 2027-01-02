#!/bin/bash
# quadros.sh <ep> q t1 t2 ... -> out/q.jpg   |   FINAL=1 quadros.sh <ep> final -> out/<ep>_final.mp4
source "$(dirname "$0")/ambiente.sh"; [ -z "$FINAL" ] && export RASCUNHO=1; cd "$H"; $VI -W ignore render.py "$@" 2>&1 | grep -vi fontconfig
