"""Two equal pieces of paper let go together (SI). Flat sheet: falling-plate equations of Andersen, Pesavento & Wang (2005). Folded dart, weight in the nose: lift and drag along its path, nose follows the wind."""
import numpy as np,math
G_=9.81; RHO=1.2; SLOW=8.; L=.036; GS=.080      # sheet width in the plane of motion (m), paper weight kg/m2
def sheet(T,th0=.30,dt=2e-5,v0=0.,w0=0.,va=0.):
    m=GS*L; m22=3/8*math.pi*RHO*L*L; I=GS*L**3/12+5/256*math.pi*RHO*L**4; x=np.zeros(2); u=v0*math.cos(va-th0); v=v0*math.sin(va-th0); w=w0; th=th0; O=[]; fr=1/30/SLOW; n=int(round(fr/dt))
    for f in range(T):
        O.append((x[0],x[1],th))
        for _ in range(n):
            V=math.hypot(u,v)+1e-9; Ga=-1.2*L*u*v/V+math.pi*L*L*w/2; D=RHO*L*(1.4-(u*u-v*v)/V**2)*V
            du=(((m+m22)*w*v)-RHO*Ga*v-m*G_*math.sin(th)-D*u)/m; dv=(-m*w*u+RHO*Ga*u-m*G_*math.cos(th)-D*v)/(m+m22); dw=(-m22*u*v-math.pi*RHO*L**4/16*(.2*V/L+.2*abs(w))*w)/I
            u+=du*dt; v+=dv*dt; w+=dw*dt; th+=w*dt; x=x+np.array([u*math.cos(th)-v*math.sin(th),u*math.sin(th)+v*math.cos(th)])*dt
    return np.array(O)
VT,GL=1.15,6.5      # speed at which lift carries the dart; glide ratio
def dart(T,a0=-.55,dt=5e-5,s0=.05):
    x=np.zeros(2); s=s0; a=a0; O=[]; n=int(round(1/30/SLOW/dt)); b=a0
    for f in range(T):
        O.append((x[0],x[1],b))
        for _ in range(n):
            q=(s/VT)**2; s+=(-G_*math.sin(a)-G_*q/GL)*dt; a+=(G_*q-G_*math.cos(a))/max(s,.05)*dt; b+=(a+.09-b)*min(1,s/.05*dt); x=x+s*dt*np.array([math.cos(a),math.sin(a)])
    return np.array(O)
if __name__=='__main__':
    A,B=sheet(260),dart(260)
    for f in range(0,260,16): print(f,'sheet',(A[f,:2]*25).round(2),round(math.degrees(A[f,2])),' dart',(B[f,:2]*25).round(2),round(math.degrees(B[f,2])))
