#!/bin/bash
# Compressed copy for Google Drive (its connector takes at most ~7 MB a file).
# small.sh IN.mp4 OUT.mp4 : 1080x1920 kept, two passes, <= 6.7 MB; prints size, similarity, sha256.
set -e; I=$1; O=$2; T=$(mktemp -d "$(dirname "$O")/smXXXX"); trap 'rm -r "$T"' EXIT
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$I")
B=$(python3 -c "print(int(6.5e6*8/$D/1000-132))")
X="-threads 2 -c:v libx264 -preset slow -b:v ${B}k -pix_fmt yuv420p -passlogfile $T/p"
ffmpeg -v error -y -i "$I" $X -pass 1 -an -f null /dev/null
ffmpeg -v error -y -i "$I" $X -pass 2 -c:a aac -aac_coder fast -b:a 128k -movflags +faststart "$O"
S=$(stat -c %s "$O"); Q=$(ffmpeg -v info -threads 2 -i "$O" -i "$I" -lavfi ssim -f null - 2>&1 | sed -n 's/.*All:\([0-9.]*\).*/\1/p')
N=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$O")
python3 - <<P
import sys
ok=$S<=6.9e6 and $Q>.96 and abs($N-$D)<.1
print('SMALL','OK' if ok else 'BAD','$(basename "$O")',$S,'ssim',$Q,'$(sha256sum "$O"|cut -d" " -f1)'); sys.exit(not ok)
P
