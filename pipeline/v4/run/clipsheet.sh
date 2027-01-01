#!/bin/bash
# clipsheet.sh name=ID .. : what does a captured clip look like on Bob? 8 poses over its length, front view -> ttest/clip_<name>.png (frame numbers printed = values for start)
cd /home/user/Micro-build-; export S=/tmp/claude-0/s/869988156575/scratchpad/v4; export MB_V2_WORK=$S/.. PYTHONPATH=$S/../lib OMP_NUM_THREADS=1
.venv/bin/python pipeline/v4/clips.py "$@" 2>&1 | grep -E "^CLIP|Error" | sed 's/ hip.*//'
one(){ n=${1%%=*}; d=$S/clipsheets/episode-9$2; mkdir -p $d $S/ep9$2
 .venv/bin/python - $n $d <<'P'
import sys,os,numpy as np; n,d=sys.argv[1:]; L=len(np.load(os.environ['MB_V2_WORK']+f'/v3/v2/{n}.npz')['pose'])
st=max(1,(L-20)//160); print(n,'length',L,'poses at',[10+int(st*20*i) for i in range(8)])
open(d+'/stage.py','w').write(f"import numpy as np\nfl=lambda f,x,y:(0.,np.array([0,0,1.]))\nTAKES=dict(V=dict(N=160,cast=dict(Bob=dict(clip='{n}',start=lambda i:10+max(0,i)*{st},x=0,y=0,stand0=(0,0),aim=-90,floor=fl))))\n")
P
 .venv/bin/python pipeline/v4/act.py $d V 2>&1 | grep -E "Error|, line" | tail -2; PEEKAT="(0,0,.95,3.6)" .venv/bin/python pipeline/v4/peek.py $d V "[1,21,41,61,81,101,121,141]" $S/ttest/clip_$n.png -65 2>&1 | grep Error; ffmpeg -v error -y -i $S/ttest/clip_$n.png -vf "untile=3x3,scale=300:-1,crop=230:ih,tile=8x1" -frames:v 1 $S/ttest/cl_$n.png; rm -rf $S/ep9$2; }
export -f one; i=10; for a in "$@"; do echo "$a $i"; i=$((i+1)); done | xargs -P2 -L1 bash -c 'one $0 $1'
