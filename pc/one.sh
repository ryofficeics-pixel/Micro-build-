#!/bin/bash
# one.sh NNN [baju] : (baju: movement and clothes only) one episode from movement to finished video, on the PC. Every step is skipped when its result is there. OUT = Windows folder
n=$1; R=/home/user/Micro-build-; S=/tmp/claude-0/s/869988156575/scratchpad/v4; w=$S/ep$n; e=episodes_v2/episode-$n; cd $R; export MB_V2_WORK=$S/.. PYTHONPATH= OMP_NUM_THREADS=1 PY=.venv/bin/python
say(){ echo "[$(date +%H:%M)] $n $*"; }; die(){ say "GAGAL: $*"; exit 1; }
[ "$(cat $w/fresh 2>/dev/null)" = "${FRESH:-1}" ] || { [ -d $w ] && rm -rf $w/fn $w/RENDERED $w/BLACKSEEN $w/finish.log $w/cut $w/tf; mkdir -p $w; echo "${FRESH:-1}" > $w/fresh; }
mkdir -p $w/vo; M=$(free -g | awk 'NR==2{print $2}'); N=$(nproc); CP=$(((M-4)*10/6)); [ $CP -lt 2 ] && CP=2; [ $CP -gt $((N/2+1)) ] && CP=$((N/2+1))      # half a GB each
export MEMMIN=3300 WORKERS=$((M>=11?2:1))
exec 8>$w/lock; flock 8      # the clothes lane may be busy with this episode
# 1 movement
sig=$(cat $e/stage.py | md5sum | cut -c1-12); if [ "$(cat $w/act.ok 2>/dev/null)" != $sig ]; then say "gerakan"; rm -f $w/perf_*.npz
 T=$($PY -c "import sys;sys.path[:0]=['$e','pipeline/v4'];import stage;print(*stage.TAKES)" 2>/dev/null | tail -1); [ "$T" ] || die "stage.py"
 echo $T | tr ' ' '\n' | xargs -P3 -I{} sh -c "$PY pipeline/v4/act.py $e {} > $w/act_{}.log 2>&1"
 for t in $T; do [ -s $w/perf_$t.npz ] || { tail -3 $w/act_$t.log; die "gerakan $t"; }; done; rm -rf $w/fn $w/RENDERED $w/cut; echo $sig > $w/act.ok; fi
# 2 clothes
$PY pipeline/v4/clothsig.py $w --check; J=$(grep "^$n " pc/clothq.txt | cut -d' ' -f2-); [ "$J" ] || die "daftar baju"
for try in 1 2; do m=; for j in $J; do [ -s $w/cl_${j/\//_}.npz ] || m="$m $j"; done; [ "$m" ] && { say "baju:$m"; CP=$CP pipeline/v4/run/cloth.sh $n "${m# }"; }; done
for j in $J; do [ -s $w/cl_${j/\//_}.npz ] || die "baju $j"; done
flock -u 8; [ "$2" = baju ] && exit 0
# 3 narration
for try in 1 2 3; do $PY $S/lines.py $n | grep -q "^0 lines" && break; say "narasi"; .venv-tts/bin/python -u -W ignore pipeline/v4/vobatch.py $S/lines.json 6 4 > $w/vob.log 2>&1; grep -E "^batch|RETRY|Error" $w/vob.log | tail -4; done
$PY $S/lines.py $n | grep -q "^0 lines" || { tail -3 $w/vob.log; die "narasi"; }
$PY pipeline/v4/vo.py $e/edit_spec.py $w/vo > $w/vo2.log 2>&1 || { tail -2 $w/vo2.log; die "narasi"; }
# 4 scenes, cut-outs, layout, test frames
IFS='|' read t a c <<< "$(python3 $S/tfspec.py $n)"
if [ ! -e $w/cut/done ]; then say "adegan"; pipeline/v4/run/prep.sh $n "$a" ${c:+"$c"} > $w/prep.log 2>&1; ls $w/cut/A_*.png >/dev/null 2>&1 || { tail -3 $w/prep.log; die "adegan"; }; touch $w/cut/done; fi
$PY $S/fixrows.py $n; $S/ready.sh $n > $w/ready.log 2>&1; [ -s $w/list.txt ] || { tail -3 $w/ready.log; die "tata waktu"; }
for s in $($PY -c "import runpy,re;print(*sorted({re.search(r'/w(\w+)\.blend',v['blend']).group(1) for v in runpy.run_path('$e/shots.py')['SHOTS'].values()}))"); do [ -f $w/w$s.blend -a -n "$(ls $w/cache 2>/dev/null)" ] || $S/scenes.sh $e $s; done
[ -s $w/tf/s.png ] || { PAR=$WORKERS pipeline/v4/run/tf.sh $n "$t" 30 12 > $w/tf.log 2>&1; cp $w/tf/s.png "$OUT/periksa/EP${n}_uji.png" 2>/dev/null; }
# 5 pictures
if [ ! -f $w/RENDERED ]; then say "render: $(cat $w/list.txt)"
 for try in 1 2 3 4; do pipeline/v4/render.sh $e $w/fn "$(cat $w/list.txt)" > $w/render.log 2>&1; $PY $S/badpng.py $w/fn | grep BAD && continue
  [ -f $w/BLACKSEEN ] || { touch $w/BLACKSEEN; BLACK=--del $PY $S/black.py $w/fn | grep BAD && continue; }
  $PY - $w "$(cat $w/list.txt)" <<'P' && { touch $w/RENDERED; break; }
import sys,os
m=[1 for q in sys.argv[2].strip().split(';') for s,a,b,_ in [q.split('|')] for i in range(int(a),int(b)+1) if not os.path.exists(f'{sys.argv[1]}/fn/{s}_{i:04d}.png')]
sys.exit(1 if m else 0)
P
 done; [ -f $w/RENDERED ] || { tail -3 $w/fn.a.log; die "render"; }; fi
# 6 explainer, sound, video
say "menyusun video"; rm -rf $w/diag; node pipeline/v4/diagram.js $e/diagram.html $w/diag $w/cut 2>&1 | tail -1; [ -f $w/diag/D_0001.png ] || die "diagram"
$PY pipeline/v4/finish.py $w > $w/finish.log 2>&1; tail -1 $w/finish.log; grep -q PASS $w/finish.log || die "pemeriksaan akhir"
pipeline/v4/small.sh $w/MICRO_BUILD_EP$n.mp4 $S/small/MICRO_BUILD_EP${n}_small.mp4 || die "versi kecil"
$PY pipeline/v4/clicks.py $w/mix.wav $w/MICRO_BUILD_EP$n.mp4 $S/small/MICRO_BUILD_EP${n}_small.mp4
ffmpeg -v error -y -i $w/MICRO_BUILD_EP$n.mp4 -vf "fps=1/2,scale=270:-1,tile=13x2" -frames:v 1 -update 1 "$OUT/periksa/EP$n.png"
cp $w/MICRO_BUILD_EP$n.mp4 $S/small/MICRO_BUILD_EP${n}_small.mp4 "$OUT/selesai/" || die "menyalin"
rm -rf $w/cache $w/w*.blend* $w/diag $w/fn_mid $w/fr; exit 0
