#!/bin/bash
# record.sh NNN.. : narration for these episodes in batches (renders must not be running), then trim + index
cd /home/user/Micro-build-; S=/tmp/claude-0/s/869988156575/scratchpad; .venv/bin/python $S/v4/lines.py $*; .venv-tts/bin/python -u -W ignore pipeline/v4/vobatch.py $S/v4/lines.json 10 4 > $S/v4/vobatch.log 2>&1; grep -E "^batch|RETRY|Error" $S/v4/vobatch.log | tail -30
.venv/bin/python $S/v4/lines.py $* | grep -q "^0 lines" || { echo "LINES MISSING"; exit 1; }
for n in $*; do PYTHONPATH=$S/lib OMP_NUM_THREADS=1 .venv/bin/python pipeline/v4/vo.py episodes_v2/episode-$n/edit_spec.py $S/v4/ep$n/vo > $S/v4/ep$n/vo2.log 2>&1 || echo "vo $n failed"; done
