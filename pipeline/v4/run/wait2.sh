S=/tmp/claude-0/s/869988156575/scratchpad; cd /home/user/Micro-build-; export MB_V2_WORK=$S PYTHONPATH=$S/lib; n=$1; W=$2
until [ $(ls $S/v4/ep$n/fn | grep -c "^W_[0-9]*.png") -ge $W ]; do sleep 4; done; sleep 2; .venv/bin/python pipeline/v4/finish.py $S/v4/ep$n 2>&1 | grep -vE "^\[\("
cd $S/v4/ep$n; f=MICRO_BUILD_EP$n.mp4; D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $f); ffmpeg -v error -y -i $f -vf "fps=14/$D,scale=270:-1,tile=7x2" -frames:v 1 sheet.png
