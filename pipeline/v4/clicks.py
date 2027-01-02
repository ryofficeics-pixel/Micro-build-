"""clicks.py mix.wav video.. : biggest difference between the levelled mix and what each video really plays. ffmpeg's default AAC mode sometimes adds a click that is not in the mix (Ep 93, right channel, 0.29 s): use -aac_coder fast. Over LIMIT = audible risk."""
import subprocess as sp,numpy as np,sys
LEVEL='loudnorm=I=-15:TP=-2:LRA=9,aresample=192000,alimiter=limit=0.72:attack=2:release=60:level=false,aresample=48000'; LIMIT=.12
def rd(*a): return np.frombuffer(sp.run(['ffmpeg','-v','error',*map(str,a),'-ac','2','-ar','48000','-f','s16le','-'],capture_output=True).stdout,np.int16).reshape(-1,2)/32768
def worst(q,v):
    n=min(len(q),len(v)); best=(9,0,None)
    for k in(0,1024,2112):      # some encoders start late
        r=np.abs(q[:n-k]-v[k:][:n-k]); best=min(best,(r.mean(),k,r.max(1)),key=lambda x:x[0])
    return float(best[2].max()),int(best[2].argmax())/48000
if __name__=='__main__':
    q=rd('-i',sys.argv[1],'-af',LEVEL); bad=0
    for f in sys.argv[2:]: w,t=worst(q,rd('-i',f)); bad+=w>LIMIT; print('CLICK' if w>LIMIT else 'sound ok',f.split('/')[-1],f'worst {w:.3f} at {t:.2f} s')
    sys.exit(bad>0)
