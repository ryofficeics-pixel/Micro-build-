"""Domino chain, solved: every domino turns about its front bottom edge without sliding; its top edge leans on the back of the next one, so the whole falling group has one degree of freedom.
Each new hit is inelastic (shared angular momentum about the pivots, taken as shared kinetic energy x KEEP). Slow motion SLOW."""
import math,numpy as np
H=[1.05*1.5**i for i in range(6)]; TH=[.17*h for h in H]; WD=[.52*h for h in H]; SLOW=2.5; G=245/900/SLOW**2; KEEP=.62; RHO=1.
X=[0.]      # front edge of each domino; free gap .42 of its own height
for i in range(5): X.append(X[-1]+.46*H[i]+TH[i+1])
M=[RHO*h*t*w for h,t,w in zip(H,TH,WD)]; I=[m*(h*h+t*t)/3 for m,h,t in zip(M,H,TH)]
cz=lambda i,a:H[i]/2*math.cos(a)+TH[i]/2*math.sin(a)      # height of the centre when turned by a about the front edge
def back(i,phi):
    """angle of domino i when it leans on i+1 turned by phi"""
    bx,bz=X[i+1]-TH[i+1]*math.cos(phi),TH[i+1]*math.sin(phi); f=lambda a:(X[i]+H[i]*math.sin(a)-bx)*math.cos(phi)-(H[i]*math.cos(a)-bz)*math.sin(phi); lo,hi=0.,math.pi/2
    if f(hi)<0: return hi
    for _ in range(50):
        m=(lo+hi)/2; lo,hi=(m,hi) if f(m)<0 else (lo,m)
    return (lo+hi)/2
def group(n,a):
    A=[0.]*6; A[n]=a
    for i in range(n-1,-1,-1): A[i]=back(i,A[i+1])
    return A
def solve(frames,t0,push,sub=40):
    """angles per frame; before the tipping point domino 0 follows push(frame) (Bob), then gravity takes over"""
    out=[]; n=0; a=0.; v=0.; free=False; crit=math.atan(TH[0]/H[0]); hit=[]; E=1e-5; done=False
    for f in frames:
        for s in range(sub):
            if done: break
            q=f+s/sub
            if not free:
                b=max(a,push(q)); v=(b-a)*sub; a=b
                if a>crit*1.02: free=True; v=max(v,.004)
                continue
            top=back(n,0.) if n<5 else math.pi/2; A=group(n,a); B=group(n,a+E); J=[(y-x)/E for x,y in zip(A,B)]; Me=sum(I[i]*J[i]**2 for i in range(n+1)); T=-sum(M[i]*G*(cz(i,B[i])-cz(i,A[i]))/E for i in range(n+1)); v+=T/Me/sub; v=max(v,.0015); a+=v/sub
            if n<5 and a>=top:
                K=.5*Me*v*v; hit.append(round(q,1)); n+=1; a=1e-4; A=group(n,a); B=group(n,a+1e-4); J=[(y-x)/1e-4 for x,y in zip(A,B)]; v=math.sqrt(2*K*KEEP/sum(I[i]*J[i]**2 for i in range(n+1)))
            elif n==5 and a>=math.pi/2: a=math.pi/2; hit.append(round(q,1)); done=True
        out.append(group(n,a) if free else [a]+[0.]*5)
    return np.array(out),hit
if __name__=='__main__':
    A,h=solve(range(1,200),25,lambda q:max(0,(q-25)*.013)); print('heights cm',[round(q*4,1) for q in H],'line',round(X[-1],1),'hits at frames',h,'mass g wood .65:',[round(m*64*.65,1) for m in M],'energy last/first',round(M[-1]*H[-1]/(M[0]*H[0]))); print(np.degrees(A[::15]).round(0))
