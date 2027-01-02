#!/bin/bash
# prep.sh episode_dir "TAKE TAKE ..." "SHOT SHOT ..." : clothes for each take (both characters), then the scenes. One light process, safe next to a render.
ep=$1; n=ep${ep: -3}; E=$MB_V2_WORK/v4/$n; export OMP_NUM_THREADS=1; P=${MB_PYTHON:-.venv/bin/python}
for t in $2; do for c in ${CAST:-Bob Luna}; do [ -s "$E/cl_${t}_$c.npz" ] && [ "$E/cl_${t}_$c.npz" -nt "$E/perf_$t.npz" ] || nice -n 10 $P pipeline/v4/cloth.py $n $t $c > "$E/c$t$c.log" 2>&1; done; done
for s in $3; do nice $P pipeline/v4/scene.py "$ep" $s > "$E/b_$s.log" 2>&1; grep -hE "^SAVED|Error" "$E/b_$s.log"; done
grep -hE "SIM|Error" $E/c*.log | cut -c1-120
