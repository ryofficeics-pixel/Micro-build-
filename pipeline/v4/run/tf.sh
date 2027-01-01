#!/bin/bash
# tf.sh NNN "X:20,60 U:30" [percent samples] : test frames of finished scenes -> epNNN/tf/s.png
cd /home/user/Micro-build-; export S=/tmp/claude-0/s/869988156575/scratchpad/v4; export MB_V2_WORK=$S/.. PYTHONPATH=$S/../lib OMP_NUM_THREADS=1 SPP_K=1; n=$1; w=$S/ep$n; rm -rf $w/tf; mkdir -p $w/tf
sed 's/lock=(1,N)/shake=0/' episodes_v2/episode-$n/shots.py > $w/tf/shots.py
echo $2 | tr ' ' '\n' | xargs -P${PAR:-2} -I{} sh -c 'j={}; .venv/bin/python pipeline/v4/cam.py '$w'/tf/shots.py ${j%%:*} "[${j##*:}]" '${3:-34}' '${4:-16}' '$w'/tf 2>&1 | grep -E "^[A-Za-z]*Error|, line"'
k=$(ls $w/tf/[A-Z]_????.png | wc -l); .venv/bin/python pipeline/v4/run/tfcrop.py episodes_v2/episode-$n $w/tf; echo "TF $n $k pictures"
