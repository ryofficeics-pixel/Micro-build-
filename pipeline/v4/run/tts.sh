#!/bin/bash
# tts.sh eps.. : narration for each episode, skipping lines already made
cd /home/user/Micro-build-; S=/tmp/claude-0/s/869988156575/scratchpad; export PYTHONPATH=$S/lib MB_V2_WORK=$S OMP_NUM_THREADS=${OT:-1}
for e in $*; do d=episodes_v2/episode-$e; f=$d/lines.json; [ -f $f ] || f=$d/edit_spec.py; nice -n 10 .venv/bin/python pipeline/v4/vo.py $f $S/v4/ep$e/vo > $S/v4/ep$e/vo2.log 2>&1; echo vo $e $? $(date +%T); done
