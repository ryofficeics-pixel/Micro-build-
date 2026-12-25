#!/bin/bash
# grid.sh dir out.png width per_row FRAME..  : tile frames; all the same size
d=$1; o=$2; w=$3; n=$4; shift 4; a=(); l=""; i=0; for f in $*; do a+=(-i $d/$f.png); l="$l[$i:v]scale=$w:$((w*16/9)),format=rgb24,setsar=1[v$i];"; i=$((i+1)); done
lay=""; ins=""; for ((k=0;k<i;k++)); do lay="$lay|$((k%n*w))_$((k/n*(w*16/9)))"; ins="$ins[v$k]"; done; ffmpeg -v error -y "${a[@]}" -filter_complex "$l${ins}xstack=inputs=$i:layout=${lay#|}:fill=black" -frames:v 1 -update 1 $o
