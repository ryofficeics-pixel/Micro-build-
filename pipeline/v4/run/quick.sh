#!/bin/bash
# quick.sh NNN.. : props and stand-ins only, small rough frames of every shot -> epNNN/q/s.png (finds errors and bad cameras in a minute or two)
S=/tmp/claude-0/s/869988156575/scratchpad; cd /home/user/Micro-build-; export QUICK=1 MB_V2_WORK=$S PYTHONPATH=$S/lib OMP_NUM_THREADS=1 SPP_K=1 TH=2; renice -n 10 $$ >/dev/null
mw(){ while :; do [ $(free -m | awk 'NR==2{print $7}') -gt 2800 ] && break; sleep 5; done; }
for n in $*; do e=episodes_v2/episode-$n; w=$S/v4/ep$n; mkdir -p $w; t0=$(date +%s); rm -rf $w/q $w/qcache $w/q*.blend*; mkdir -p $w/q
 eval $(.venv/bin/python - $e <<'P'
import runpy,re,sys
e=sys.argv[1]; P=runpy.run_path(e+'/edit_spec.py'); SH=runpy.run_path(e+'/shots.py')['SHOTS']; o={}
for q in list(P['STORY'])+[P['PAY']]: s,a,mx=q[:3]; o.setdefault(s,set()).update({min(a+10,SH[s]['N']),min(a+int(mx*.85),SH[s]['N'])})
print('SC="'+' '.join(sorted({re.search(r'/w(\w+)\.blend',v['blend'])[1] for v in SH.values()}))+'" J="'+' '.join(f'{s}:'+','.join(map(str,sorted(x))) for s,x in o.items())+'"')
P
)
 for s in $SC; do mw; .venv/bin/python pipeline/v4/scene.py $e $s > $w/bq_$s.log 2>&1; grep -E "^[A-Za-z]*Error|, line" $w/bq_$s.log | grep -v Deprec | tail -3; done
 for j in $J; do mw; .venv/bin/python pipeline/v4/cam.py $e/shots.py ${j%%:*} "[${j##*:}]" 25 14 $w/q 2>&1 | grep -E "^[A-Za-z]*Error|, line"; done
 cd $w/q; f=$(ls *_????.png 2>/dev/null); a=""; k=0; for i in $f; do a="$a -i $i"; k=$((k+1)); done; [ $k -gt 1 ] && ffmpeg -v error -y $a -filter_complex hstack=$k s.png; cd /home/user/Micro-build-; echo "QUICK $n $J $(( $(date +%s)-t0 )) s"; rm -rf $w/qcache $w/q*.blend*; done
 rm -rf $w/qcache
