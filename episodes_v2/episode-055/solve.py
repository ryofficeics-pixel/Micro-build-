"""Balloon on a string (SI): the stretched rubber pushes the air out of the neck, the leaving air pushes the balloon the other way. Plus foam beads caught in the leaving air."""
import numpy as np,math
SLOW=14.; RHO=1.2; R0=.035; RN=.0022; P0=2300.; MB=.0026; MUS=.05; TRACK=.200
def fly(T,dt=2e-5):
    x=v=0.; V=4/3*math.pi*R0**3; O=[]; n=int(round(1/30/SLOW/dt)); A=math.pi*RN**2; Vm=4/3*math.pi*.018**3
    for f in range(T):
        r=(V/(4/3*math.pi))**(1/3); O.append((x,r,v)); 
        for _ in range(n):
            r=(V/(4/3*math.pi))**(1/3); P=P0*max(0,1-(.018/r)**4)*(1+.25*(R0/r-1)); ve=math.sqrt(2*P/RHO); V=max(Vm,V-A*ve*.8*dt); m=MB+RHO*V; F=.8*RHO*A*ve*ve-.5*RHO*math.pi*r*r*.45*v*abs(v)-(MUS*m*9.81*(1 if v>1e-3 else 0)); v+=F/m*dt; x+=v*dt
            if x>TRACK: x=TRACK; v=-.12*v if v>.05 else 0.
    return np.array(O)
def beads(T,O,x0,n=34,seed=4,dt=1e-4):
    """x (along the string, mouth of the neck starts at 0), y, z of foam beads (3 mm, 0.4 mg) on a shelf below the jet"""
    g=np.random.default_rng(seed); p=np.c_[-g.uniform(.006,.040,n),g.uniform(-.013,.013,n),np.full(n,-.004)]; v=np.zeros((n,3)); L=[]; m,rb=4e-7,.0015; k=int(round(1/30/SLOW/dt)); off=np.zeros(n,bool)
    for f in range(T):
        L.append(p.copy()); x,r,_=O[min(f,len(O)-1)]; P=P0*max(0,1-(.018/r)**4); u0=math.sqrt(2*P/RHO)*.9
        for _ in range(k):
            d=np.maximum(x-p[:,0],1e-4); b=RN+.10*d; q=np.hypot(p[:,1],p[:,2]); u=u0*np.minimum(1,6*2*RN/d)*np.exp(-(q/b)**2)*(p[:,0]<x); w=np.stack([-u,.10*u*p[:,1]/b,.10*u*p[:,2]/b],1)-v; s=np.linalg.norm(w,axis=1)[:,None]; F=.5*RHO*math.pi*rb**2*.6*s*w; F[:,2]-=m*9.81; v+=F/m*dt; p=p+v*dt
            on=(p[:,2]<-.004)&(p[:,0]>-.052)&(np.abs(p[:,1])<.022); p[on,2]=-.004; v[on,2]=np.abs(v[on,2])*.3; v[on,:2]*=.985
    return np.array(L)
if __name__=='__main__':
    O=fly(160); B=beads(160,O,0)
    for f in range(0,160,10): print(f,'x cm',round(O[f,0]*100,1),'r cm',round(O[f,1]*100,2),'v',round(O[f,2],2),' beads x',(B[f,:,0].mean()*100).round(1),'z',(B[f,:,2].min()*100).round(1),(B[f,:,2].max()*100).round(1))
