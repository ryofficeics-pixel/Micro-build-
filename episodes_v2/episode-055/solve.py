"""Balloon on a string (SI): the stretched rubber pushes the air out of the neck, the leaving air pushes the balloon the other way."""
import numpy as np,math
SLOW=14.; RHO=1.2; R0=.035; RN=.0022; P0=2300.; MB=.0026; MUS=.30; TRACK=.215
def fly(T,dt=2e-5):
    x=v=0.; V=4/3*math.pi*R0**3; O=[]; n=int(round(1/30/SLOW/dt)); A=math.pi*RN**2; Vm=4/3*math.pi*.018**3
    for f in range(T):
        r=(V/(4/3*math.pi))**(1/3); O.append((x,r,v)); 
        for _ in range(n):
            r=(V/(4/3*math.pi))**(1/3); P=P0*max(0,1-(.018/r)**4)*(1+.25*(R0/r-1)); ve=math.sqrt(2*P/RHO); V=max(Vm,V-A*ve*.8*dt); m=MB+RHO*V; F=.8*RHO*A*ve*ve-.5*RHO*math.pi*r*r*.45*v*abs(v)-(MUS*m*9.81*(1 if v>1e-3 else 0)); v+=F/m*dt; x+=v*dt
            if x>TRACK: x=TRACK; v=-.12*v if v>.05 else 0.
    return np.array(O)
if __name__=='__main__':
    O=fly(160)
    for f in range(0,160,10): print(f,'x cm',round(O[f,0]*100,1),'r cm',round(O[f,1]*100,2),'v',round(O[f,2],2))
