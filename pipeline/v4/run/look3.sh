#!/bin/bash
# look3.sh NNN "t1 t2 t3 t4" : contact sheet + four big frames + frame-to-frame jump check
S=/tmp/claude-0/s/869988156575/scratchpad/v4; cd $S/ep$1; m=MICRO_BUILD_EP$1.mp4
ffmpeg -v error -y -i $m -vf "fps=1/2.2,scale=250:-1,tile=10x2" -frames:v 1 sheet_c.png; a=""; for t in ${2:-1 4 8 12}; do ffmpeg -v error -y -ss $t -i $m -frames:v 1 -vf scale=540:-1 b_$t.png; a="$a -i b_$t.png"; done; ffmpeg -v error -y $a -filter_complex hstack=4 big.png; ffmpeg -v error -y -i sheet_c.png -i big.png -filter_complex "[0]scale=2160:-1[a];[a][1]vstack" look.png
# flicker: odd/even frame alternation = median |f(t)-f(t-1)| vs |f(t)-f(t-2)|
cd /home/user/Micro-build-; PYTHONPATH=/tmp/claude-0/s/869988156575/scratchpad/lib .venv/bin/python - $S/ep$1/$m <<'P'
import cv2,sys,numpy as np
c=cv2.VideoCapture(sys.argv[1]); F=[]
while 1:
    ok,f=c.read()
    if not ok or len(F)>540: break
    F.append(cv2.resize(cv2.cvtColor(f,6),(270,480),interpolation=3).astype(np.float32))
sh=[cv2.Laplacian(f[:330],5).std() for f in F]; r=[]
for t in range(2,len(F)):
    if abs(F[t]-F[t-1]).mean()<12: r.append(abs(sh[t]-2*sh[t-1]+sh[t-2])/sh[t-1])
print('sharpness wobble median %.4f p95 %.4f'%(np.median(r),np.percentile(r,95)))
P
