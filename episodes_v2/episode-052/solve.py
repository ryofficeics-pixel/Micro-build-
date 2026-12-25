"""Paper strip held at one end, wind along its top side. Chain of 33 points (SI, per metre of width): weight, stiffness, stretch, air drag, and the wind's side push = momentum of the wind x how strongly the paper bends it."""
import numpy as np,math
L=.165; NP=33; DS=L/(NP-1); MA=.080*DS; EI=2.6e-4; JW=.32; ON=((70,150),(196,300)); SLOW=2.   # wind on between these frames
def wind(f): return max(min(1,max(0,(f-a)/14.))*min(1,max(0,(b-f)/8.)) for a,b in ON)
def solve(N=320,dt=2.5e-5,a0=.12):
    x=np.stack([np.arange(NP)*DS*.8,-np.arange(NP)*DS*.6],1); v=np.zeros((NP,2)); O=[]; s=np.arange(1,NP-1)*DS; fr=1/30/SLOW; n=int(round(fr/dt)); rt=np.array([DS*math.cos(a0),DS*math.sin(a0)]); w=0.
    for f in range(-39-90,N-39):
        if f>=-39: O.append(x.copy())
        for _ in range(n):
            w+=(wind(f)-w)*dt/.03; J=JW*w*(1+.10*math.sin(f*.9+1.3*math.sin(f*.37))); d=np.diff(x,axis=0); l=np.linalg.norm(d,axis=1); F=np.zeros((NP,2)); F[:,1]-=MA*9.81
            g=(500.*(l-DS)/l)[:,None]*d+.03*(np.diff(v,axis=0)*d/l[:,None]).sum(1)[:,None]*d/l[:,None]; F[:-1]+=g; F[1:]-=g; b=x[:-2]-2*x[1:-1]+x[2:]; q=EI/DS**3*b; F[:-2]-=q; F[1:-1]+=2*q; F[2:]-=q
            F[1:-1]-=(J*np.exp(-s/.35))[:,None]*b/DS; F-=(.9+3.0*w+(6 if f<-45 else 0))*DS*v; v+=F/(MA*1.6)*dt; v[:2]=0; x=x+v*dt; x[0]=0; x[1]=rt
    return np.array(O)
if __name__=='__main__':
    O=solve()*100
    for f in range(40,280,12): print(f,round(wind(f),2),'tip cm',O[f+39][-1].round(1),'middle',O[f+39][16].round(1))
