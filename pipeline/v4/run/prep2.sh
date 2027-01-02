#!/bin/bash
# prep2.sh ep "new takes: S/Bob U/Luna" "scenes": act, cloth (parallel), scenes
S=/tmp/claude-0/s/869988156575/scratchpad; cd /home/user/Micro-build-; export MB_V2_WORK=$S PYTHONPATH=$S/lib OMP_NUM_THREADS=1; e=episodes_v2/episode-$1; mkdir -p $S/v4/ep$1
for t in $2; do nice .venv/bin/python pipeline/v4/act.py $e ${t%%/*} 2>&1 | grep -E "PERF|Error"; done; for t in $2; do nice .venv/bin/python pipeline/v4/cloth.py ep$1 ${t%%/*} ${t##*/} > $S/v4/ep$1/c${t%%/*}${t##*/}.log 2>&1 & done; wait; $S/v4/scenes.sh $e "$3"
