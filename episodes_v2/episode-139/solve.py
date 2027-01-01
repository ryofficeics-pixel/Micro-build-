"""Ep 139: the whip, worked out as 44 links of fixed length that get lighter towards the tip, thrown by a hand with a stiff handle; gravity and air drag. Real units (m, s); plane: x = the way of the throw, y = up, 0 = shoulder.
Two throws: F (fast, then stop: it cracks), S (slow, no stop: it flops)."""
import os,math,numpy as np
M=44; L=1.45; RATIO=float(os.environ.get("RAT",1000)); HN=.17      # links, length, how much lighter the tip is per length, handle
ss=lambda x:(lambda u:u*u*(3-2*u))(min(1,max(0,x)))
def hand(p):      # p 0..1 = share of the throw -> hand, handle angle (0 = forward, 90 = up)
    u=ss(p); a=math.radians(122+(20-122)*u); r=.33+.13*math.sin(math.pi/2*min(1,2*u)); b=math.radians(150+(24-150)*ss(p*1.15-.15)); return np.array([r*math.cos(a),r*math.sin(a)]),b
def tip(p): h,b=hand(p); return h+HN*np.array([math.cos(b),math.sin(b)])
def sim(T,t_end,nt,hang=1.35):
    l=L/M; w=np.linspace(1,1/math.sqrt(RATIO),M+1); m=w**2; iw=1/m; iw[0]=0; f=lambda t:tip(t/T); dt=t_end/nt; G0=np.array([0,-9.8]); ev=max(1,nt//1400)
    P=f(0)+np.arange(M+1)[:,None]*l*np.array([-math.cos(hang),-math.sin(hang)]); V=np.zeros_like(P); out=[]; R=range(M); R1=range(M-1); R2=range(1,M); cd=.55*1.2*(.014*w)/(.150*m)      # air: shape x density x width / mass per metre
    for i in range(nt+1):
        t=i*dt
        if i%ev==0: out.append(np.r_[t,np.linalg.norm(V[-1]),P.ravel()])
        e=T*1e-4; P[0]=f(t); V[0]=(f(t+e)-f(t-e))/(2*e); ah=(f(t+10*e)-2*f(t)+f(t-10*e))/(100*e*e); sp=np.linalg.norm(V,axis=1); acc=G0-V*np.minimum(cd*sp*(.5 if t<T else 1.),400)[:,None]; acc[0]=ah
        D=np.diff(P,axis=0); W=np.diff(V,axis=0); k1=60/max(T,.15); dd=(D*D).sum(1); g=(D*np.diff(acc,axis=0)).sum(1)+(W*W).sum(1)+2*k1*(D*W).sum(1)+k1*k1*(dd-l*l)/2
        Q=np.zeros((M,M)); Q[R,R]=dd*(iw[:-1]+iw[1:]); o=(D[:-1]*D[1:]).sum(1)*iw[1:-1]; Q[R1,R2]=-o; Q[R2,R1]=-o; lam=np.linalg.solve(Q,g); G=np.zeros_like(P); G[:-1]+=lam[:,None]*D; G[1:]-=lam[:,None]*D; acc+=G*iw[:,None]; acc[0]=ah; V+=acc*dt; P+=V*dt
    return np.array(out)
if __name__=='__main__':
    W_=os.environ['MB_V2_WORK']+'/v4/ep139/'; os.makedirs(W_,exist_ok=True)
    for nm,T,te,nt in(('F',.085,.52,160000),('S',1.1,2.6,130000)):
        o=sim(T,te,nt); np.savez_compressed(W_+f'whip_{nm}.npz',o=o); i=int(np.argmax(o[:,1])); P=o[:,2:].reshape(len(o),-1,2); print(nm,'fastest tip',round(o[i,1]),'m/s at',round(o[i,0],4),'s, throw ends',T,'tip there',P[i,-1].round(2),'stretch',(np.linalg.norm(np.diff(P,axis=1),axis=2).sum(1).max()/L).round(4),'x',P[...,0].min().round(2),P[...,0].max().round(2),'lowest',P[...,1].min().round(2))
        for j in np.linspace(0,len(o)-1,16).astype(int): print('  ',round(o[j,0],3),'hand',hand(o[j,0]/T)[0].round(2),'mid',P[j,22].round(2),'tip',P[j,-1].round(2),round(o[j,1],1))
