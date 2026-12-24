#!/bin/bash
# render.sh episode_dir outdir "SHOT frames spp;..." "SHOT frames spp;..." : two resumable render queues (2 threads each); rerun the same line after a stop
ep=$1; out=$2; q(){ IFS=';' read -ra J <<<"$1"; for j in "${J[@]}"; do IFS='|' read -r s f n <<<"$j"; TH=2 OMP_NUM_THREADS=2 "${MB_PYTHON:-.venv/bin/python}" pipeline/v4/cam.py "$ep/shots.py" "$s" "$f" 75 "$n" "$out"; done; }
q "$3" > "$out.a.log" 2>&1 & q "$4" > "$out.b.log" 2>&1 & wait; ls "$out" | grep -vc tmp
