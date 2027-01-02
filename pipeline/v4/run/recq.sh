#!/bin/bash
# recorder: the next 12 episodes without narration, alone on the processor (the renders are paused and go on afterwards; sharing it makes both crawl)
S=/tmp/claude-0/s/869988156575/scratchpad/v4
E="$*"; [ "$E" ] || E=$(awk '$1>67{print $1}' $S/clothq.txt | while read n; do [ -s $S/ep$n/vo/index.json ] || echo $n; done | head -12 | tr '\n' ' '); [ "$E" ] || exit 0
touch $S/recwant; go(){ for p in $(pgrep -f "pipeline/v4/c(am|loth)[.]py"); do kill -CONT $p 2>/dev/null; done; rm -f $S/recwant; }; trap go EXIT; trap 'exit 1' TERM INT
for t in $(seq 6); do
 while pgrep -f "quick[.]sh|finish[.]py|retf[.]sh|scene[.]py" >/dev/null || [ $(free -m | awk 'NR==2{print $7}') -lt 6000 ]; do sleep 5; done
 for p in $(pgrep -f "pipeline/v4/c(am|loth)[.]py"); do kill -STOP $p; done
 date -u "+%T recording $E"; $S/record6.sh $E && { date -u "+%T RECORDED"; break; }
done
