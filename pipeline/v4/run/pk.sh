#!/bin/bash
# pk.sh NNN "x,y,z,dist" azimuth "P:20,60,90 H:.." : pose previews of solved takes, one row per take -> epNNN/pk.png
cd /home/user/Micro-build-; export S=/tmp/claude-0/s/869988156575/scratchpad/v4; export MB_V2_WORK=$S/.. PYTHONPATH=$S/../lib OMP_NUM_THREADS=1; w=$S/ep$1; mkdir -p $w/pk; rm -f $w/pk/*.png; export PEEKAT="($2)"
echo $4 | tr ' ' '\n' | xargs -P2 -I{} sh -c 'j={}; .venv/bin/python pipeline/v4/peek.py episodes_v2/episode-'$1' ${j%%:*} "[${j##*:}]" '$w'/pk/${j%%:*}.png '$3' >/dev/null 2>&1'
cd $w/pk; n=$(ls *.png | wc -l); [ $n = 1 ] && cp *.png ../pk.png || ffmpeg -v error -y $(ls *.png | sed 's/^/-i /') -filter_complex "vstack=$n" ../pk.png; echo "PK $1 $n"
