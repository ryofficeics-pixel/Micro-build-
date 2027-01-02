"""v4 soundtrack: warm, low, smooth. Hard rule: no jitter, no sudden high pitch. Everything except the voice is kept below ~2 kHz."""
import wave,math,sys,numpy as np; from pathlib import Path; from scipy.signal import butter,sosfiltfilt,fftconvolve
SR=48000; mid=lambda k:440*2**((k-69)/12)
lp=lambda x,f,o=4:sosfiltfilt(butter(o,f,'low',fs=SR,output='sos'),x,axis=0); hp=lambda x,f:sosfiltfilt(butter(2,f,'high',fs=SR,output='sos'),x,axis=0)
def rd(p): w=wave.open(str(p)); return np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(float)/32768
def env(n,a,r): e=np.ones(n); a=min(int(a*SR),n//2); r=min(int(r*SR),n//2); e[:a]=.5-.5*np.cos(np.pi*np.arange(a)/a); e[n-r:]=.5+.5*np.cos(np.pi*np.arange(r)/r); return e
class Mix:
    def __init__(s,dur,seed=3): s.N=int(dur*SR); s.vo=np.zeros((s.N,2)); s.mus=np.zeros((s.N,2)); s.sfx=np.zeros((s.N,2)); s.rng=np.random.default_rng(seed); s.dur=dur
    def add(s,b,t,x,g=1.,pan=0.):
        i=int(t*SR); n=min(len(x),s.N-i)
        if n>0 and i>=0: a=(pan+1)*math.pi/4; b[i:i+n,0]+=x[:n]*g*math.cos(a)*1.41; b[i:i+n,1]+=x[:n]*g*math.sin(a)*1.41
    def step(s,t,g=1.,pan=0.,f=300):   # soft footfall
        n=int(.2*SR); u=np.arange(n)/SR; x=lp(s.rng.normal(size=n),f)*np.exp(-u*30)*1.6+np.sin(2*np.pi*88*u)*np.exp(-u*28)*.5; s.add(s.sfx,t,x*env(n,.004,.05),.32*g,pan)
    def whoosh(s,t,d=.7,g=1.,f=900): n=int(d*SR); s.add(s.sfx,t-d/2,lp(s.rng.normal(size=n),f)*np.sin(np.pi*np.linspace(0,1,n))**2,.16*g)
    def pop(s,t,g=1.,f=240,pan=0.): n=int(.22*SR); u=np.arange(n)/SR; s.add(s.sfx,t,np.sin(2*np.pi*np.cumsum(f*(1+.35*np.minimum(1,u/.06)))/SR)*np.exp(-u*18)*env(n,.006,.05),.26*g,pan)
    def splash(s,t,g=1.,pan=0.):   # soft watery step: low wash plus one round bubble
        n=int(.45*SR); u=np.arange(n)/SR; s.add(s.sfx,t,lp(s.rng.normal(size=n),1100)*np.exp(-u*11)*env(n,.012,.1),.20*g,pan); m=int(.16*SR); v=np.arange(m)/SR; s.add(s.sfx,t+.07,np.sin(2*np.pi*np.cumsum(260+900*v)/SR)*env(m,.02,.09),.10*g,pan)
    def thud(s,t,g=1.): n=int(.9*SR); u=np.arange(n)/SR; s.add(s.sfx,t,np.sin(2*np.pi*np.cumsum(46+38*np.exp(-u*10))/SR)*np.exp(-u*4.5)*env(n,.006,.1),.42*g)
    def chime(s,t,f,g=1.,d=1.3,pan=0.): n=int(d*SR); u=np.arange(n)/SR; f=min(f,760); s.add(s.sfx,t,(np.sin(2*np.pi*f*u)*np.exp(-u*3.2)+(.12*np.sin(2*np.pi*f*2.32*u)*np.exp(-u*9) if f*2.32<1700 else 0))*env(n,.007,.3),.16*g,pan)      # a glass, gently tapped
    def hum(s,t,f,g=1.,d=2.,pan=0.): n=int(d*SR); u=np.arange(n)/SR; f=min(f,600); s.add(s.sfx,t,(np.sin(2*np.pi*f*u)+.18*np.sin(4*np.pi*f*u)+lp(s.rng.normal(size=n),700)*.10)*env(n,.18,.45),.085*g,pan)      # a steady, round, blown note
    def rustle(s,t,d=.5,g=1.): n=int(d*SR); m=lp(np.abs(s.rng.normal(size=n)),9,2); m/=m.max(); s.add(s.sfx,t,lp(s.rng.normal(size=n),1800)*m*np.sin(np.pi*np.linspace(0,1,n)),.10*g)
    def tone(s,k,d,a,r,h=(1,.3,.1)): u=np.arange(int(d*SR))/SR; f=mid(k); return sum(g*np.sin(2*np.pi*f*(i+1)*u) for i,g in enumerate(h) if f*(i+1)<1900)*np.exp(-u*r)*env(len(u),a,.25)
    def music(s,chords,bar=2.0,start=0.):   # felt pads + soft low plucks (highest note: C6 region is never reached)
        t=start; j=0
        while t<s.dur:
            ch=chords[j%len(chords)]
            for q,k in enumerate(ch): s.add(s.mus,t-.15 if t>.15 else t,s.tone(k,bar+.7,.45,.15),.050,(-.45,.45)[q%2])
            s.add(s.mus,t,s.tone(ch[0]-12,bar,.03,.9,(1,.4,.15)),.10)
            for i in range(int(bar/.5)): s.add(s.mus,t+i*.5,s.tone(min(ch[(i*2+1)%len(ch)]+12,79),.9,.006,4.2,(1,.22)),.050,math.sin(i*1.7+j)*.45)
            t+=bar; j+=1
    def voice(s,t,x): x=hp(x,75); x=lp(x,13000,2); s.add(s.vo,t,x/np.abs(x).max()*.72,1.)
    def render(s,out):
        air=lp(s.rng.normal(size=(s.N,2)),380)*.035; mus=lp(s.mus,2000); sfx=lp(s.sfx,2200)+air; ir=s.rng.normal(size=(int(1.2*SR),2))*np.exp(-np.arange(int(1.2*SR))/SR*5)[:,None]; ir/=np.sqrt((ir**2).sum(0))
        wet=lp(np.stack([fftconvolve((mus+.3*sfx)[:,c],ir[:,c])[:s.N] for c in(0,1)],1),1800); k=int(.12*SR); ve=fftconvolve(np.abs(s.vo).sum(1),np.hanning(2*k)/k,'same'); duck=(1-.5*np.clip(ve/.12,0,1))[:,None]; duck=lp(duck,4,2)
        s.bed=(mus+wet*.25)*duck+sfx*(.5+.5*duck); m=s.vo+s.bed; e=np.ones(s.N); a=int(.03*SR); e[:a]=np.linspace(0,1,a); b=int(.6*SR); e[-b:]=.5+.5*np.cos(np.pi*np.linspace(0,1,b)); m*=e[:,None]; m*=min(1,.9/np.abs(m).max())
        for p,x in((out,m),(str(out)[:-4]+'_bed.wav',s.bed)): w=wave.open(str(p),'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes()); w.close()
def qc(mix,bed):
    """Returns list of faults. Bed: high-pitch and jitter checks. Mix: clicks, level jumps."""
    F=[]; b=rd(bed).reshape(-1,2).mean(1); m=rd(mix).reshape(-1,2).mean(1); n=4800; w=np.hanning(n); f=np.fft.rfftfreq(n,1/SR)
    P=np.array([np.abs(np.fft.rfft(b[i:i+n]*w))**2 for i in range(0,len(b)-n,n//2)]); tot=P.sum(1).max(); hi=10*np.log10(P[:,f>2200].sum(1).max()/tot+1e-12)
    if hi>-30: F.append(f'bed has high-pitched content {hi:.1f} dB (limit -30)')
    q=hp(b,200); e=np.sqrt(fftconvolve(q**2,np.ones(480)/480,'same').clip(0))[::240]; g=np.fft.rfftfreq(200,1/200); z=0   # stutter = loudness shaking at one steady rate, 14-45 times a second
    for i in range(0,len(e)-200,50):
        a=e[i:i+200]
        if a.mean()>.25*e.mean()+1e-4: s_=np.abs(np.fft.rfft((a-a.mean())*np.hanning(200)))*4/200; z=max(z,float(s_[(g>=14)&(g<=45)].max()/a.mean()))
    if z>.35: F.append(f'bed stutters, depth {z:.2f} (limit 0.35)')
    j=np.abs(np.diff(b)).max()
    if j>.05: F.append(f'click in bed {j:.3f}')
    if np.abs(m).max()>=.999: F.append('clipping')
    print('sound QC: bed >2.2 kHz %.1f dB, stutter depth %.2f, biggest step %.4f'%(hi,z,j),'FAULTS' if F else 'ok',F); return F
