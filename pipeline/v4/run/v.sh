#!/bin/bash
# v.sh NNN : test frames in two rows -> ttest/e.png
S=/tmp/claude-0/s/869988156575/scratchpad/v4
ffmpeg -v error -y -i $S/ep$1/tf/s.png -vf "scale=5120:-1,split[a][b];[a]crop=2560:ih:0:0[c];[b]crop=2560:ih:2560:0[d];[c][d]vstack" $S/ttest/e.png
cd /home/user/Micro-build-; for n in "$1"; do MB_V2_WORK=/tmp/claude-0/s/869988156575/scratchpad/v4/.. PYTHONPATH=/tmp/claude-0/s/869988156575/scratchpad/v4/../lib OMP_NUM_THREADS=1 .venv/bin/python pipeline/v4/vestslip.py $n; done
