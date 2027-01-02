#!/bin/bash
# up.sh : starts whatever of the production line is not running (after a machine restart). Safe to call any time.
S=/tmp/claude-0/s/869988156575/scratchpad/v4; cd /home/user/Micro-build-; export MEMMIN=${MEMMIN:-4500}
r(){ pgrep -f "^(/bin/)?bash $S/$1" >/dev/null || { shift; (setsid nohup "$@" 2>&1 &); echo "started $1"; }; }
r master2.sh bash -c "exec bash $S/master2.sh >> $S/master.log 2>&1"
r watch.sh bash -c "exec bash $S/watch.sh >> $S/watch.log 2>&1"
r prio.sh bash -c "exec bash $S/prio.sh > /dev/null 2>&1"
r clothq.sh bash -c "export CP=3; exec bash $S/clothq.sh >> $S/clothq.log 2>&1"
r ptq.sh bash -c "exec bash $S/ptq.sh $(awk '$1>48{printf "%s ",$1}' $S/clothq.txt) >> $S/ptqm.log 2>&1"
# narration: 12 more episodes when fewer than 5 recorded ones are waiting for their test frames; a render left paused goes on
if ! pgrep -f "recq[.]sh" >/dev/null; then for p in $(pgrep -f "pipeline/v4/c(am|loth)[.]py"); do kill -CONT $p; done; rm -f $S/recwant
 k=$(awk '{print $1}' $S/clothq.txt | while read n; do [ -s $S/ep$n/vo/index.json ] && [ ! -e $S/ep$n/list.txt ] && [ ! -e $S/ep$n/list.look ] && echo $n; done | wc -l); [ $k -lt 5 ] && r recq.sh bash -c "exec bash $S/recq.sh >> $S/rec.log 2>&1"; fi
