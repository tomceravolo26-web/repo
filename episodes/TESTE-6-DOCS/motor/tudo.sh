cd /home/claude/docu; . v/bin/activate
for e in "$@"; do python render.py $e r 0 1 2>&1 | grep quadros >> render.log; done; echo FIM >> render.log
