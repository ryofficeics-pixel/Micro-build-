#!/bin/bash
# look.sh NNN t1 t2 t3 t4 : four larger frames under the contact sheet
cd $(dirname $0)/ep$1; f=MICRO_BUILD_EP$1.mp4; D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $f); ffmpeg -v error -y -i $f -vf "fps=14/$D,scale=270:-1,tile=7x2" -frames:v 1 sheet.png
n=$1; shift; i=0; for t in $*; do ffmpeg -v error -y -ss $t -i $f -frames:v 1 -vf scale=472:-1 -update 1 l$i.png; i=$((i+1)); done; ffmpeg -v error -y -i l0.png -i l1.png -i l2.png -i l3.png -filter_complex "hstack=4,scale=1890:-1" -update 1 full.png; ffmpeg -v error -y -i sheet.png -i full.png -filter_complex vstack -update 1 look.png
