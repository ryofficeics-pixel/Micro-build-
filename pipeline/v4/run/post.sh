#!/bin/bash
# post.sh NNN : everything to look at before an episode is sent
export S=/tmp/claude-0/s/869988156575/scratchpad/v4 PYTHONPATH=/tmp/claude-0/s/869988156575/scratchpad/lib MB_V2_WORK=/tmp/claude-0/s/869988156575/scratchpad; cd /home/user/Micro-build-; n=$1; w=$S/ep$n
tail -1 $w/finish.log; $S/view.sh $n "1.5 6 11 15" >/dev/null 2>&1; pipeline/v4/small.sh $w/MICRO_BUILD_EP$n.mp4 $S/small/MICRO_BUILD_EP${n}_small.mp4
.venv/bin/python pipeline/v4/clicks.py $w/mix.wav $w/MICRO_BUILD_EP$n.mp4 $S/small/MICRO_BUILD_EP${n}_small.mp4; .venv/bin/python $S/words.py $((10#$n)); .venv/bin/python pipeline/v4/edge.py $n | tail -2
D=$(.venv/bin/python $S/dragtest.py $n | tail -1); echo "$D"; .venv/bin/python - $n "$D" <<'Q'
import sys,re,cv2,numpy as np,os
S=os.environ['S']; n=sys.argv[1]; R=[]
for s,a in re.findall(r"'(\w+)', (\d+)\)",sys.argv[2])[:3]:
    r=[]
    for i in range(int(a)-2,int(a)+4):
        m=cv2.imread(f'{S}/ep{n}/fn/{s}_{i:04d}.png')
        if m is None: m=np.zeros((1440,810,3),np.uint8)
        m=cv2.resize(m,(810,1440))[150:1290]; m=cv2.resize(m,(400,563)); cv2.putText(m,f'{s}{i}',(5,18),0,.55,(0,255,255)); r.append(m)
    R.append(np.hstack(r))
if R: cv2.imwrite(f'{S}/ttest/capb.png',np.vstack(R))
Q
PYTHONPATH=/tmp/claude-0/s/869988156575/scratchpad/lib /home/user/Micro-build-/.venv/bin/python /tmp/claude-0/s/869988156575/scratchpad/v4/ends.py /tmp/claude-0/s/869988156575/scratchpad/v4/ttest/ends.png "$1"
