"""blackvid.py NNN.. : frames of finished videos with a pure-black area that the frames around them do not have"""
import subprocess,numpy as np,sys
from concurrent.futures import ThreadPoolExecutor
S='/tmp/claude-0/s/869988156575/scratchpad/v4'; W,H=90,160
def one(n):
    d=np.frombuffer(subprocess.run(['nice','ffmpeg','-v','error','-threads','1','-i',f'{S}/ep{n}/MICRO_BUILD_EP{n}.mp4','-vf',f'scale={W}:{H}:flags=area','-pix_fmt','gray','-f','rawvideo','-'],capture_output=True).stdout,np.uint8).reshape(-1,H,W)
    b=(d<6).mean((1,2)); r=[]
    for i in range(1,len(b)-1):
        e=np.minimum(np.abs(d[i].astype(int)-d[i-1]),np.abs(d[i].astype(int)-d[i+1])); q=float((e>40).mean())
        if b[i]>max(b[i-1],b[i+1])+.03 or (q>.05 and np.abs(d[i+1].astype(int)-d[i-1]).mean()<8): r.append((i,round(i/30,2),round(float(b[i]),2),round(q,2)))
    return n,len(d),r
with ThreadPoolExecutor(3) as ex:
    for n,k,r in ex.map(one,sys.argv[1:]): print(n,k,'ok' if not r else r[:6],flush=True)
