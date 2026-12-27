#!/bin/bash
# view.sh NNN "t1 t2 t3 t4" : contact sheet + neighbor check + closing strip, side by side
S=/tmp/claude-0/s/869988156575/scratchpad/v4; n=$1; f=$S/ep$n/MICRO_BUILD_EP$n.mp4; d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $f)
$S/look3.sh $n "$2" >/dev/null 2>&1 & ffmpeg -v error -y -ss $(echo "$d-2.7"|bc) -i $f -vf "fps=2,scale=400:-1,tile=5x1" -frames:v 1 $S/ep$n/chkz.png &
PYTHONPATH=$S/../lib /home/user/Micro-build-/.venv/bin/python $S/blackvid.py $n &
PYTHONPATH=$S/../lib /home/user/Micro-build-/.venv/bin/python $S/evenodd.py $S/ep$n 2>&1 | tail -5; wait; ls $S/ep$n/*chk*.png $S/ep$n/look.png
grep -n "^FX" -A6 /home/user/Micro-build-/episodes_v2/episode-$n/edit_spec.py | cut -c1-500
