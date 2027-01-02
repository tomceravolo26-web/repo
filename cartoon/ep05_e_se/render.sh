#!/bin/bash
# Grava os vídeos pedidos (ou todos): blocos, som e junção.
cd "$(dirname "$0")"
for i in ${@:-short01 short01}; do python3 serie.py $i seg && python3 serie.py $i som && python3 serie.py $i junta && echo "PRONTO $i $(date +%T)"; rm -f /tmp/cartoon_cache/m[345]_*.npy; done
