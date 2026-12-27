#!/bin/bash
# testf.sh NNN.. : builds the real scenes and renders 2 rough frames of every shot with the real people -> epNNN/tf.png (the scenes stay for the full render)
S=/tmp/claude-0/s/869988156575/scratchpad; cd /home/user/Micro-build-; export MB_V2_WORK=$S PYTHONPATH=$S/lib OMP_NUM_THREADS=1; renice -n 15 $$ >/dev/null
mw(){ while :; do [ $(free -m | awk 'NR==2{print $7}') -gt 4500 ] && break; sleep 5; done; }
for n in $*; do e=episodes_v2/episode-$n; w=$S/v4/ep$n; mkdir -p $w/tf; [ -f $w/RENDERED ] && continue
 .venv/bin/python - $e $w/list.txt > $w/tf/plan <<'P'
import runpy,re,sys
SH=runpy.run_path(sys.argv[1]+'/shots.py')['SHOTS']; o={}
for q in open(sys.argv[2]).read().strip().split(';'): s,a,b,_=q.split('|'); a,b=int(a),int(b); o.setdefault(s,[]).extend([a+int((b-a)*.2),a+int((b-a)*.85)])
print(' '.join(sorted({re.search(r'/w(\w+)\.blend',SH[s]['blend'])[1] for s in o}))); print(' '.join(f'{s}:'+','.join(map(str,x[:3])) for s,x in o.items()))
P
 for s in $(sed -n 1p $w/tf/plan); do mw; [ -f $w/w$s.blend ] || $S/v4/scenes.sh $e $s; done
 for j in $(sed -n 2p $w/tf/plan); do mw; TH=2 .venv/bin/python pipeline/v4/cam.py $e/shots.py ${j%%:*} "[${j##*:}]" 50 8 $w/tf 2>&1 | grep -E "^[A-Za-z]*Error|, line"; done
 a=""; k=0; for i in $w/tf/[A-Z]_????.png; do a="$a -i $i"; k=$((k+1)); done; r=$(( (k+4)/5 )); p=$(( r*5-k )); ffmpeg -v error -y $a -filter_complex "$(for ((i=0;i<k;i++)); do echo -n "[$i]scale=400:-1,setsar=1[v$i];"; done)$(for ((i=0;i<k;i++)); do echo -n "[v$i]"; done)concat=n=$k:v=1,tile=5x$r" -frames:v 1 $w/tf.png; rm -rf "$S/v4/ep$n/cache"; rm -f $S/v4/ep$n/w?.blend $S/v4/ep$n/w?.blend1; echo "TEST $n $(sed -n 2p $w/tf/plan)"; done
