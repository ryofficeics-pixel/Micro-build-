#!/bin/bash
# prep.sh NNN "A SCENE Bob FRAME [mirror]" "C SCENE Luna FRAME" .. : builds all scenes of a solved episode, cuts the people out for the explainer and draws a few explainer pictures (cut/, dp.png)
cd /home/user/Micro-build-; export S=/tmp/claude-0/s/869988156575/scratchpad/v4; export MB_V2_WORK=$S/.. PYTHONPATH=$S/../lib OMP_NUM_THREADS=1; n=$1; shift; w=$S/ep$n; e=episodes_v2/episode-$n
sc=$(.venv/bin/python -c "import runpy,re;print(*sorted({re.search(r'/w(\w+)\.blend',v['blend']).group(1) for v in runpy.run_path('$e/shots.py')['SHOTS'].values()}))")
echo $sc | tr ' ' '\n' | xargs -P2 -I{} $S/scenes.sh $e {}
rm -rf $w/cut; mkdir -p $w/cut; iA=0; iC=0; m=
for c in "$@"; do set -- $c; eval "k=\$i$1"; .venv/bin/python pipeline/v4/run/cutout.py $w/w$2.blend $w/cut/$1_$k.png $3 $4 ${6:--90} 2>&1 | grep -E "^CUT|Error"; [ "$5" = mirror ] && m="$m $1_$k"; eval "i$1=$((k+1))"; done
.venv/bin/python pipeline/v4/run/cutlight.py $w/cut $m; echo "PREP $n"
