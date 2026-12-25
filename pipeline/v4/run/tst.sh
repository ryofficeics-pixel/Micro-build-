#!/bin/bash
# tst.sh epdir pct "A:5,60 W:20" : quick test frames in a row -> t/s.png
S=/tmp/claude-0/s/869988156575/scratchpad; n=ep${1: -3}; o=$S/v4/$n/t; rm -rf $o; mkdir -p $o; for j in $3; do TH=2 nice .venv/bin/python pipeline/v4/cam.py $1/shots.py ${j%%:*} "[${j##*:}]" $2 8 $o 2>&1 | grep -E "^LOCK|^[A-Za-z]*Error|, line" ; done; cd $o; f=$(ls *_????.png); a=""; k=0; for i in $f; do a="$a -i $i"; k=$((k+1)); done; ffmpeg -v error -y $a -filter_complex hstack=$k s.png; echo $f
