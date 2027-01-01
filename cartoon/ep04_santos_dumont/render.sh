#!/bin/bash
# Grava os vídeos pedidos (ou todos): blocos, som e junção.
cd "$(dirname "$0")"
for i in ${@:-short01 short02 short03 short04 short05 short06 short07 longo}; do python3 serie.py $i seg && python3 serie.py $i som && python3 serie.py $i junta && echo "PRONTO $i $(date +%T)"; rm -f /tmp/cartoon_cache/m4_*.npy; done
