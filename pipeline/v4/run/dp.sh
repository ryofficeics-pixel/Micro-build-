#!/bin/bash
# dp.sh NNN [cutdir] : explainer sheet before narration exists: 5 s per section, pictures at 1.0 / 2.4 / 4.6 s of each -> epNNN/dp/s.png
cd /home/user/Micro-build-; R=$PWD; w=/tmp/claude-0/s/869988156575/scratchpad/v4/ep$1; cut=${2:-$w/cut}; rm -rf $w/dp; mkdir -p $w/dp/o
n=$(grep -c '^ *(r,d,k)=>' episodes_v2/episode-$1/diagram.html)
node -e "const n=$n;console.log('const T='+JSON.stringify([...Array(n).keys()].map(i=>i*5))+',DUR='+n*5+';')" > $w/dp/secs.js
sed "s#../../pipeline/v4/dlib.js#file://$R/pipeline/v4/dlib.js#" episodes_v2/episode-$1/diagram.html > $w/dp/d.html
fr=$(node -e "console.log([...Array($n).keys()].flatMap(i=>[30,72,138].map(q=>i*150+q+1)).join())"); node pipeline/v4/diagram.js $w/dp/d.html $w/dp/o $cut $fr 2>&1 | tail -3
cd $w/dp; ffmpeg -v error -y -pattern_type glob -i 'o/*.png' -vf "scale=230:-1,tile=$((n*3/2+1))x2" -frames:v 1 s.png; echo "DP $1 $n sections"
