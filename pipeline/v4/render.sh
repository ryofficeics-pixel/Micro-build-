#!/bin/bash
# render.sh episode_dir outdir "SHOT|first|last|spp;..." : two workers (2 threads each) walk the same list from both ends until they meet. Rerun the same line after a stop.
# Shots with a standing camera: first every second frame, then between.py makes the ones in between, then whatever it refused is rendered. NOHALF=1 renders all.
ep=$1; out=$2; mkdir -p "$out"; IFS=';' read -ra J <<<"$3"; n=${#J[@]}; PY=${MB_PYTHON:-.venv/bin/python}
# picture size in % of 1080x1920: 65 since the 10 MB limit (12 % faster than 75, looks the same after compression; 55 is soft). Kept per episode in out.pct; frames already there without it are 75.
[ -s "$out.pct" ] || { ls "$out" | grep -q png && echo 75 || echo ${PCT:-65}; } > "$out.pct"; PCT=$(<"$out.pct")
job(){ TH=${TH:-2} OMP_NUM_THREADS=2 $PY pipeline/v4/cam.py "$ep/shots.py" "$1" "$2" $PCT "$3" "$out"; }
left(){ local i; for ((i=$2;i<=$3;i++)); do [ -n "$HALF" ] && ((i%2==0 && i!=$2 && i!=$3)) && continue; [ -s "$out/$(printf '%s_%04d.png' $1 $i)" ] || return 0; done; return 1; }
pass(){ (for ((k=0;k<n;k++)); do IFS='|' read -r s a b p <<<"${J[k]}"; left $s $a $b && job $s "range($a,$((b+1)))" $p; done) >> "$out.a.log" 2>&1 &
[ "${WORKERS:-2}" = 1 ] && { wait; return; }      # WORKERS=1: little memory
(for ((k=n-1;k>=0;k--)); do IFS='|' read -r s a b p <<<"${J[k]}"; left $s $a $b && job $s "range($b,$((a-1)),-1)" $p; done) >> "$out.b.log" 2>&1 & wait; }
if [ -z "$NOHALF$PATCH" ]; then export HALF=1; pass; unset HALF; $PY pipeline/v4/between.py "$ep/shots.py" "$out" "$3"; fi
pass; ls "$out" | grep -vc tmp
