#!/bin/bash
# pack.sh NNN : sent episode's raw frames -> one lossless video per shot (fn.pack/), checked pixel for pixel, then the PNGs go. unpack.sh NNN brings them back.
S=/tmp/claude-0/s/869988156575/scratchpad; w=$S/v4/ep$1; grep -q PASS $w/finish.log && [ -s $w/MICRO_BUILD_EP$1.mp4 ] && [ -d $w/fn ] || { echo "skip $1"; exit 1; }
PYTHONPATH=$S/lib nice -n 10 /home/user/Micro-build-/.venv/bin/python - $w <<'E'
import cv2,glob,os,sys,subprocess as sp,numpy as np,json,shutil
w=sys.argv[1]; o=w+'/fn/'; k=w+'/fn.pack'; os.makedirs(k,exist_ok=True); ix={}; other=[p for p in glob.glob(o+'*') if not (len(os.path.basename(p))==10 and p.endswith('.png') and os.path.basename(p)[1]=='_')]
for s in sorted({os.path.basename(p)[0] for p in glob.glob(o+'?_????.png')}):
    F=sorted(glob.glob(f'{o}{s}_????.png')); h,W=cv2.imread(F[0]).shape[:2]; ix[s]=dict(size=[W,h],frames=[int(p[-8:-4]) for p in F]); v=f'{k}/{s}.mkv'
    q=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{h}','-r','30','-i','-','-c:v','libx264rgb','-qp','0','-preset','veryfast','-threads','2',v],stdin=sp.PIPE)
    for p in F: a=cv2.imread(p); assert a.shape==(h,W,3); q.stdin.write(a.tobytes())
    q.stdin.close(); assert q.wait()==0
    r=sp.Popen(['ffmpeg','-v','error','-threads','2','-i',v,'-f','rawvideo','-pix_fmt','bgr24','-'],stdout=sp.PIPE)
    for p in F: assert r.stdout.read(W*h*3)==cv2.imread(p).tobytes(),('differs',p)
    assert not r.stdout.read(1)
for p in other: shutil.copy(p,k) if os.path.isfile(p) else None
json.dump(ix,open(k+'/index.json','w')); shutil.rmtree(o); print('packed',w[-3:],sum(len(x['frames']) for x in ix.values()),'frames')
E
du -sm $w/fn.pack
