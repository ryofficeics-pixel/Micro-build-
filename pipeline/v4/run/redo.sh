#!/bin/bash
# redo.sh NNN "t1 t2 t3 t4" : explainer or captions changed -> draw the explainer again and reassemble (needs fn/; no animation is rendered)
cd /home/user/Micro-build-; S=/tmp/claude-0/s/869988156575/scratchpad; export MB_V2_WORK=$S PYTHONPATH=$S/lib OMP_NUM_THREADS=1; w=$S/v4/ep$1; [ -d $w/fn ] || $S/v4/unpack.sh $1
rm -rf $w/diag $w/diag.t; node pipeline/v4/diagram.js episodes_v2/episode-$1/diagram.html $w/diag.t $S/v3/cut 2>&1 | tail -n 1; mv $w/diag.t $w/diag
.venv/bin/python pipeline/v4/finish.py $w 2>&1 | grep -vE "^\[\(" > $w/finish.log; tail -n 1 $w/finish.log; grep -q PASS $w/finish.log && rm -rf $w/diag; $S/v4/look3.sh $1 "$2"
