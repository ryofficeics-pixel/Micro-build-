#!/bin/bash
# done.sh NNN : after the sheet was looked at -> PLAN row, commit, push
cd /home/user/Micro-build-; S=/tmp/claude-0/s/869988156575/scratchpad/v4; .venv/bin/python - $1 "$(tail -1 $S/ep$1/finish.log)" <<'P' || exit 1
import re,sys
n=int(sys.argv[1]); l=sys.argv[2]; assert l.startswith('PASS'),l
d=float(re.search(r"duration': '([\d.]+)",l)[1]); mb=re.search(r'([\d.]+) MB',l)[1]; p='episodes_v2/PLAN.md'; t=open(p).read(); r=re.compile(rf'^(\| 0*{n} \|.*\|)[^|\n]*\|$',re.M); assert len(r.findall(t))==1
open(p,'w').write(r.sub(lambda m:m[1]+f' done ({d:.1f} s, {mb} MB) |',t))
P
sed -i "s/^\(| $((10#$1)) | .*| .*| \)[^|]*|\$/\1done $(date +%F) |/" episodes_v2/REMAKE.md
MB_V2_WORK=$S/.. .venv/bin/python pipeline/yt/approve.py $((10#$1)) || exit 1; cp $S/ep$1/ep.json episodes_v2/episode-$1/ep.json; git add -A; git commit -qm "Ep $((10#$1)) done

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01EUvN2Bh2XCwbZnNq2FLcQ8"; git push -q origin HEAD; git show --stat HEAD | tail -2; grep -E "^\| 0*$((10#$1)) \|" episodes_v2/PLAN.md
nohup sh -c "$S/pack.sh $1; $S/shrink.sh $1" >> $S/pack.log 2>&1 &   # raw frames -> lossless video, a fifth of the disk space
