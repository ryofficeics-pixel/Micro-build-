#!/bin/bash
# render.sh episode_dir outdir "SHOT|first|last|spp;..." : two workers (2 threads each) walk the same list from both ends until they meet. Rerun the same line after a stop.
ep=$1; out=$2; mkdir -p "$out"; IFS=';' read -ra J <<<"$3"; n=${#J[@]}
job(){ TH=2 OMP_NUM_THREADS=2 "${MB_PYTHON:-.venv/bin/python}" pipeline/v4/cam.py "$ep/shots.py" "$1" "$2" 75 "$3" "$out"; }
left(){ local i; for ((i=$2;i<=$3;i++)); do [ -s "$out/$(printf '%s_%04d.png' $1 $i)" ] || return 0; done; return 1; }
(for ((k=0;k<n;k++)); do IFS='|' read -r s a b p <<<"${J[k]}"; left $s $a $b && job $s "range($a,$((b+1)))" $p; done) > "$out.a.log" 2>&1 &
(for ((k=n-1;k>=0;k--)); do IFS='|' read -r s a b p <<<"${J[k]}"; left $s $a $b && job $s "range($b,$((a-1)),-1)" $p; done) > "$out.b.log" 2>&1 & wait
ls "$out" | grep -vc tmp
