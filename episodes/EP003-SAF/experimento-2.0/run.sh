#!/bin/bash
# blocos de 91 quadros (~3 s); retoma se cair
cd /home/claude/saf2; N=$(python3 -c "import json;print(round(json.load(open('web/words.json'))['dur']*30))"); w=$1
for i in $(seq $w 2 40); do a=$((i*91)); b=$((a+91)); [ $a -ge $N ] && break; [ $b -gt $N ] && b=$N; o=seg/$(printf %02d $i).mp4; [ -f $o ] || python3 film.py $a $b 30 $o; done; echo FIM$w
