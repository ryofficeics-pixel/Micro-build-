"""Paper helicopter and the same paper with its wings folded shut, let go together (SI). Each blade is cut into 12 pieces; the air pushes every piece square to its surface."""
import numpy as np,math
SLOW=8.; M=.00025; RB=.052; CH=.020; PITCH=math.radians(16); H=.78; RHO=1.2
def drop(T,open_,dt=2e-5):
    r=(np.arange(12)+.5)/12*RB; dr=RB/12; I=.00013*RB**2/3+1e-8; z=v=w=ph=0.; O=[]; n=int(round(1/30/SLOW/dt))
    for f in range(T):
        O.append((z,ph,v,w))
        for _ in range(n):
            if z<=-H: v=0; w*=1-dt/.03; ph+=w*dt; continue
            if open_:
                ut=w*r; V=np.hypot(ut,v)+1e-9; un=v*math.cos(PITCH)-ut*math.sin(PITCH); q=.5*RHO*CH*dr*2.*np.tanh(2.4*un/V)*V*V; F=2*q.sum()*math.cos(PITCH); Tq=2*(q*r).sum()*math.sin(PITCH)-2*(.5*RHO*CH*dr*.045*ut*np.abs(ut)*r).sum()
            else: F=.5*RHO*.0004*1.1*v*v; Tq=0.
            v+=(9.81-F/M)*dt; w+=Tq/I*dt; z-=v*dt; ph+=w*dt
    return np.array(O)
if __name__=='__main__':
    A,B=drop(220,True),drop(220,False)
    for f in range(0,200,12): print(f,'open',round(A[f,0]*25,2),'v',round(A[f,2],2),'turns/s',round(A[f,3]/6.28,1),' shut',round(B[f,0]*25,2),'v',round(B[f,2],2))
