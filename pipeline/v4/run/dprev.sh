#!/bin/bash
# dprev.sh ep "T-guess": preview each explainer section near its end (needs secs.js) -> dt/s.png
S=/tmp/claude-0/s/869988156575/scratchpad; e=episodes_v2/episode-$1; o=$S/v4/ep$1/dt; rm -rf $o; [ -f $e/secs.js ] || echo 'const T=[0,3.8,7.6,11.4,15.2,19],DUR=22.8;' > $e/secs.js
F=$(node -e 'eval(require("fs").readFileSync(process.argv[1],"utf8").replace("const ","var ").replace(",DUR",";var DUR"));let o=[];T.forEach((a,i)=>{let b=i+1<T.length?T[i+1]:DUR;o.push(Math.round((a+(b-a)*.45)*30)+1,Math.round((a+(b-a)*.93)*30))});console.log(o.join(","))' $e/secs.js)
node pipeline/v4/diagram.js $e/diagram.html $o $S/v3/cut $F && cd $o && ffmpeg -v error -y -pattern_type glob -i 'D_*.png' -vf "scale=270:-1,tile=12x1" -frames:v 1 s.png
