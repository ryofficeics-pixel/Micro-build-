#!/bin/bash
# resound.sh mix.wav IN.mp4 OUT.mp4 : same picture (copied, not re-encoded), sound encoded again from the mix; then checked for clicks and peak
set -e; H=$(cd "$(dirname "$0")"; pwd); PY=${MB_PYTHON:-$H/../../.venv/bin/python}; [ "$2" != "$3" ] || { echo "IN and OUT must differ"; exit 1; }
L=$($PY -c "import sys;sys.path.insert(0,'$H');import clicks;print(clicks.LEVEL)")
ffmpeg -v error -y -i "$2" -i "$1" -map 0:v -map 1:a -c:v copy -af "$L" -c:a aac -aac_coder fast -b:a 192k -movflags +faststart -shortest "$3"
$PY "$H/clicks.py" "$1" "$3"
ffmpeg -hide_banner -nostats -i "$3" -af ebur128=peak=true:framelog=quiet -f null - 2>&1 | awk '/I:/{i=$2}/Peak:/{p=$2}END{print "loudness",i,"LUFS, peak",p,"dB"; exit !(p<=-1 && i>-17 && i<-13.5)}'
ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets:format=duration,size -of csv=p=0 "$3" | paste -sd' '
