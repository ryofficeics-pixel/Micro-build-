#!/bin/bash
# master.sh : everything still to render, in order; resumable (rerun the same line)
cd /home/user/Micro-build-; S=/tmp/claude-0/s/869988156575/scratchpad; export MB_V2_WORK=$S PYTHONPATH=$S/lib
for n in 3 4 5 6 7; do [ -f $S/v4/ep00$n/RENDERED ] && continue; bash $S/v4/queue.sh $n; .venv/bin/python $S/v4/badpng.py $S/v4/ep00$n/fn | grep -q BAD && bash $S/v4/queue.sh $n; touch $S/v4/ep00$n/RENDERED; date "+rendered $n %T"; done
for d in $S/v4/ep0*/list.txt; do e=$(basename $(dirname $d)); [ -f $S/v4/$e/RENDERED ] && continue; n=${e#ep}
 for i in 1 2; do pipeline/v4/render.sh episodes_v2/episode-$n $S/v4/$e/fn "$(cat $d)"; .venv/bin/python $S/v4/badpng.py $S/v4/$e/fn | grep -q BAD || break; done; touch $S/v4/$e/RENDERED; date "+rendered $n %T"; done
