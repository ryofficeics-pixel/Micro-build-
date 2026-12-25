#!/bin/bash
# scenes.sh epdir "S1 S2": build scenes, print problems
S=/tmp/claude-0/s/869988156575/scratchpad; n=ep${1: -3}; for s in $2; do nice .venv/bin/python pipeline/v4/scene.py $1 $s > $S/v4/$n/b_$s.log 2>&1; grep -E "^SAVED|^[A-Za-z]*Error|, line" $S/v4/$n/b_$s.log | grep -v Deprec | tail -4; done
