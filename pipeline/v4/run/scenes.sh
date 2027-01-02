#!/bin/bash
# scenes.sh epdir "S1 S2": build scenes (then the episode's own post.py, if it has one), print problems; a step that was stopped (memory) is done again
S=/tmp/claude-0/s/869988156575/scratchpad; export MB_V2_WORK=$S PYTHONPATH=$S/lib; n=ep${1: -3}
mem(){ while [ $(free -m | awk 'NR==2{print $7}') -lt ${MEMMIN:-4500} ]; do sleep 5; done; }
for s in $2; do L=$S/v4/$n/b_$s.log; for t in 1 2 3; do mem; nice .venv/bin/python pipeline/v4/scene.py $1 $s > $L 2>&1 && break; done
 ok=1; if [ -f $1/post.py ]; then ok=; for t in 1 2 3 4; do mem; nice .venv/bin/python $1/post.py $s >> $L 2>&1 && { ok=1; break; }; done; fi
 [ "$ok" ] || { rm -f $S/v4/$n/w$s.blend; echo "POST FAILED $n $s"; }
 grep -E "^SAVED|^PIN|^[A-Za-z]*Error|, line" $L | grep -v Deprec | tail -4; done
