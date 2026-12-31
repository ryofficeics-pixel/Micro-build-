#!/bin/bash
# master2.sh : until the queue is empty, takes the lowest episode with list.txt and no RENDERED -> build scenes, render, repair bad frames, finish, contact sheet, clean up. Rerun after any stop.
S=/tmp/claude-0/s/869988156575/scratchpad; cd /home/user/Micro-build-; export MB_V2_WORK=$S PYTHONPATH=$S/lib OMP_NUM_THREADS=1
fin(){ local w=$1 ep=$2 n=$3; rm -rf $w/diag.t; [ -d $w/diag ] || node pipeline/v4/diagram.js $ep/diagram.html $w/diag.t $([ -d $w/cut ] && echo $w/cut || echo $S/v3/cut) 2>&1 | tail -1; [ -d $w/diag ] || { [ -f $w/diag.t/D_0001.png ] && mv $w/diag.t $w/diag || { echo "FAIL explainer $n"; return; }; }
 .venv/bin/python pipeline/v4/finish.py $w 2>&1 | grep -vE "^\[\(" > $w/finish.log; date "+rendered $n %T $(tail -1 $w/finish.log)"; grep -q PASS $w/finish.log && rm -rf $w/cache $w/w*.blend* $w/diag $w/fn_mid $w/fn_old $w/fr; }
( for w in $S/v4/ep[0-2]??; do [ -f $w/RENDERED ] && [ -f $w/list.txt ] && ! grep -qs PASS $w/finish.log && ! pgrep -f "finish.py $w" >/dev/null && { n=${w##*ep}; echo "finishing $n left over"; fin $w episodes_v2/episode-$n $n; }; done ) & FP=$!
while :; do e=; for d in $S/v4/ep[0-2]??/list.txt; do q=$(dirname $d); [ -f $q/RENDERED ] || { e=$(basename $q); break; }; done
 [ -z "$e" ] && { wait; echo "queue done"; exit 0; }
 n=${e#ep}; w=$S/v4/$e; ep=episodes_v2/episode-$n
 for s in $(.venv/bin/python -c "import runpy,re;print(*sorted({re.search(r'/w(\w+)\.blend',v['blend']).group(1) for v in runpy.run_path('$ep/shots.py')['SHOTS'].values()}))"); do [ -f $w/w$s.blend ] && [ -n "$(ls $w/cache 2>/dev/null)" ] || $S/v4/scenes.sh $ep $s; done
 if [ -d $w/fn_old ]; then PATCH=$w/fn_old PATCH_OBJS=Bob.mindfront,Bob.boots pipeline/v4/render.sh $ep $w/fn "$(cat $w/list.txt)"
 elif [ $n -le 7 ]; then bash $S/v4/queue.sh ${n#00}; else pipeline/v4/render.sh $ep $w/fn "$(cat $w/list.txt)"; fi
 .venv/bin/python $S/v4/badpng.py $w/fn | grep BAD && continue
 [ -f $w/BLACKSEEN ] || { touch $w/BLACKSEEN; BLACK=--del .venv/bin/python $S/v4/black.py $w/fn | grep BAD && continue; }      # half-made frames
 .venv/bin/python - $w "$(cat $w/list.txt)" <<'P' || { echo "missing frames $n"; X_=$((${X_:-0}+1)); [ $X_ -ge 3 ] && exit 1; sleep 20; continue; }
import sys,os
m=[1 for q in sys.argv[2].strip().split(';') for s,a,b,_ in [q.split('|')] for i in range(int(a),int(b)+1) if not os.path.exists(f'{sys.argv[1]}/fn/{s}_{i:04d}.png')]
sys.exit(1 if m else 0)
P
 [ $(df -m $S | awk 'NR==2{print $4}') -lt 2500 ] && { echo 'DISK LOW'; sleep 60; continue; }
 touch $w/RENDERED; [ -n "$FP" ] && wait $FP      # assembly runs beside the next episode, one at a time
 fin $w $ep $n & FP=$!; done
