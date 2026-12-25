import json,wave,sys,numpy as np,glob
from scipy.signal import stft
def rd(p): w=wave.open(p); return np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(float)/32768,w.getframerate()
def f0(x,sr):
    n=int(.04*sr); o=[]
    for i in range(0,len(x)-n,int(.02*sr)):
        y=x[i:i+n]-x[i:i+n].mean()
        if np.sqrt((y**2).mean())<.02: continue
        a=np.correlate(y,y,'full')[n-1:]; lo,hi=int(sr/400),int(sr/90); k=lo+a[lo:hi].argmax()
        if a[k]>.5*a[0]: o.append(sr/k)
    return np.array(o)
def tone(x,sr):
    f,t,Z=stft(x,sr,nperseg=1024); P=(abs(Z)**2).mean(1); e=[P[(f>=a)&(f<b)].sum() for a,b in((100,300),(300,800),(800,2000),(2000,4000),(4000,8000))]; return 10*np.log10(np.array(e)/sum(e))
for lab,fs in((a.split('=')[0],a.split('=')[1].split(',')) for a in sys.argv[1:]):
    F=[];T=[]
    for p in fs: x,sr=rd(p); F.append(np.median(f0(x,sr))); T.append(tone(x,sr))
    print(lab,len(fs),'pitch median',np.median(F).round(),'range',np.min(F).round(),np.max(F).round(),'tone dB',np.mean(T,0).round(1))
