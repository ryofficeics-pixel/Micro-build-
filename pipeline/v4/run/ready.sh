#!/bin/bash
# ready.sh NNN.. : after narration is recorded -> layout, drawn explainer, audio check, then list.txt (queues the episode for master2.sh)
S=/tmp/claude-0/s/869988156575/scratchpad; cd /home/user/Micro-build-; export MB_V2_WORK=$S PYTHONPATH=$S/lib
for n in $*; do e=episodes_v2/episode-$n; w=$S/v4/ep$n
 if grep -q ^STORY $e/edit_spec.py; then .venv/bin/python pipeline/v4/auto.py $e > $w/auto.log 2>&1 || { tail -2 $w/auto.log; continue; }; tail -1 $w/auto.log | sed 's/ *| render.*//'; fi
 rm -rf $w/diag; node pipeline/v4/diagram.js $e/diagram.html $w/diag $S/v3/cut 2>&1 | tail -1
 .venv/bin/python pipeline/v4/finish.py $w --audio 2>&1 | grep -vE "^\[\(" | tail -4
 grep -q ^STORY $e/edit_spec.py && sed -n 's/.*render list: //p' $w/auto.log > $w/list.txt; done
