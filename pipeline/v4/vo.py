"""python vo.py lines.json outdir : approved narrator, one wav per line (skips lines already made). lines.json = ["text", ...] or an edit_spec.py (STORY/EXPL/PAY)"""
import sys,json,wave; from pathlib import Path; from math import gcd
sys.path.insert(0,str(Path(__file__).resolve().parents[2])); import numpy as np
from scipy.signal import resample_poly,butter,sosfiltfilt
from pipeline.voice.tts import get_provider; from pipeline.voice.narrate import trim_speech,finish_line,write_wav
def rd48(p):  # band-limited resample (linear interpolation adds harsh images above 12 kHz)
    w=wave.open(str(p)); sr=w.getframerate(); x=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(float)/32768; g=gcd(48000,sr); return resample_poly(x,48000//g,sr//g).astype(np.float32)
if __name__=='__main__':
    if sys.argv[1].endswith('.py'): import runpy; q=runpy.run_path(sys.argv[1]); L=[x for s in q['STORY'] for x,_ in s[3]]+[x for x,_ in q['EXPL']]+[q['PAY'][3]]
    else: L=json.load(open(sys.argv[1]))
    o=Path(sys.argv[2]); o.mkdir(parents=True,exist_ok=True); p=None; out={}
    for t in L:
        k=''.join(c if c.isalnum() else '_' for c in t.lower())[:60]; r=o/f'{k}.raw.wav'
        if not r.exists(): p=p or get_provider(); p.synth(t,r)
        x=finish_line(trim_speech(rd48(r))); write_wav(o/f'{k}.wav',x); out[t]=[f'{k}.wav',round(len(x)/48000,3)]; print(out[t],flush=True)
    json.dump(out,open(o/'index.json','w'),indent=1)
    if p: p.close()
