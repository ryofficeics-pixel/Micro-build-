#!/bin/bash
# stk.sh NNN.. : quick sheets under each other -> stk.png
S=/tmp/claude-0/s/869988156575/scratchpad/v4; rm -f $S/stk.png; a="";f="";k=0; for n in $*; do [ -f $S/ep$n/q/s.png ] || { echo "no $n"; continue; }; a="$a -i $S/ep$n/q/s.png"; f="$f[$k]scale=2500:-1,pad=2500:max(460\\,ih)[v$k];"; g="$g[v$k]"; k=$((k+1)); done; ffmpeg -v error -y $a -filter_complex "$f${g}vstack=$k" $S/stk.png
