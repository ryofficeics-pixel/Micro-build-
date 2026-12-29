"""Ep 139: a small leather whip on a spring arm. The arm snaps over, a loop runs down the whip and the thin tip cracks. Units: 1 = 4 cm; z 0 = desk."""
import sys,os,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch
BOOKS=[]; DESK_Z=0.; TOP=0.; N=470; L=3.; A=.95; A0,A1,HANG=170,30,1.2; M=48; RATIO=30.; PX,PZ=-.35,2.92; REL=110      # whip, arm; arm angles (0 = right, 90 = up), how steeply the whip hangs at first; links; how much lighter the tip is; pivot; arm let go
TX_=[(-999,0.),(REL,0.),(REL+100,.86),(REL+145,1.055),(N+60,2.15)]      # film frame -> time of the simulation (slowest round the crack)
def sim(nt=70000,t_end=2.2):
    """whip as links of fixed length on a driven arm; gravity is too slow to matter here; a little air drag after the crack"""
    l=L/M; r=np.linspace(1,1/math.sqrt(RATIO),M+1); m=r**2; iw=1/m; iw[0]=0.; s=lambda x:x*x*(3-2*x); a0,a1=math.radians(A0),math.radians(A1); f=lambda t:A*np.array([math.cos(a0+(a1-a0)*s(min(1,max(0,t)))),math.sin(a0+(a1-a0)*s(min(1,max(0,t))))])
    P=f(0)+np.arange(M+1)[:,None]*l*np.array([-math.cos(HANG),-math.sin(HANG)]); V=np.zeros_like(P); dt=t_end/nt; out=[]; R=range(M); R1=range(M-1); R2=range(1,M)
    for i in range(nt+1):
        t=i*dt
        if i%50==0: out.append(np.r_[t,np.linalg.norm(V[-1]),P.ravel()])
        P[0]=f(t); V[0]=(f(t+1e-5)-f(t-1e-5))/2e-5; ah=(f(t+2e-4)-2*f(t)+f(t-2e-4))/4e-8; D=np.diff(P,axis=0); W=np.diff(V,axis=0); acc=-V*(.0 if t<1. else .9*min(1,(t-1.)*4))*(1+.05*np.linalg.norm(V,axis=1)[:,None]); acc[0]=ah
        dd=(D*D).sum(1); g=(D*np.diff(acc,axis=0)).sum(1)+(W*W).sum(1)+60*(D*W).sum(1)+450*(dd-l*l); Q=np.zeros((M,M)); Q[R,R]=dd*(iw[:-1]+iw[1:]); o=(D[:-1]*D[1:]).sum(1)*iw[1:-1]; Q[R1,R2]=-o; Q[R2,R1]=-o; lam=np.linalg.solve(Q,g); G=np.zeros_like(P); G[:-1]+=lam[:,None]*D; G[1:]-=lam[:,None]*D; acc+=G*iw[:,None]; acc[0]=ah; V+=acc*dt; P+=V*dt
    return np.array(out)
FN=os.path.join(os.environ.get('MB_V2_WORK','/tmp'),'v4/ep139/whip.npz')
def load():
    if not os.path.exists(FN): os.makedirs(os.path.dirname(FN),exist_ok=True); np.savez_compressed(FN,o=sim())
    return np.load(FN)['o']
O=load(); tm=lambda f:float(np.interp(f,[a for a,_ in TX_],[b for _,b in TX_])); iv=O[:,0]<1.6; KC=int(np.argmax(np.where(iv,O[:,1],0))); TC=O[KC,0]; CR=next(f for f in range(REL,N) if tm(f)>=TC); TIP=O[KC,2:].reshape(-1,2)[-1]
def shape(f):
    t=tm(f); i=min(int(np.searchsorted(O[:,0],t)),len(O)-1); i=max(i,1); u=np.clip((t-O[i-1,0])/(O[i,0]-O[i-1,0]),0,1); return (O[i-1,2:]*(1-u)+O[i,2:]*u).reshape(-1,2)
def ang(f): x=min(1,max(0,tm(f))); return math.radians(A0+(A1-A0)*x*x*(3-2*x))
who=dict(Bob=('ep005:K',(-2.6,-1.75,0,-35),0),Luna=('ep009:U',(2.15,-1.7,0,-150),0)); bn=((-1.2,-6.4,5.2),(0,-.2,2.6),320)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); le=K.mat('leather',(.42,.16,.05),rough=.5,coat=.25,bump=(60,.25)); re=K.mat('tip',(.85,.05,.03),rough=.5); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); st=K.mat('steel',(.66,.67,.69),rough=.2,metal=1); wd=K.wood('base',(.36,.20,.09),(.58,.37,.19),axis=0,rough=.5); wz=K.wood('postw',(.36,.20,.09),(.58,.37,.19),axis=2,rough=.5)
    k=12; q=np.linspace(0,2*math.pi,k,endpoint=False); n=140; rr=np.interp(np.linspace(0,1,n),[0,.03,.06,.90,.905,.93,1.],[.15,.15,.135,.045,.062,.062,.022]); fr=[]
    for f in TT:
        P=shape(f); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; u=np.linspace(0,s[-1],n); C=np.c_[np.interp(u,s,P[:,0]),np.interp(u,s,P[:,1])]; h=np.array([1,2,3,2,1.])/9; C[2:-2]=np.stack([np.convolve(C[:,i],h,'valid') for i in(0,1)],1); T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]+1e-9
        fr.append(np.stack([C[:,None,0]-rr[:,None]*np.cos(q)*T[:,None,1],np.sin(q)*rr[:,None],C[:,None,1]+rr[:,None]*np.cos(q)*T[:,None,0]],-1).reshape(-1,3)+[PX,0,PZ])
    F=[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(n-1) for j in range(k)]+[tuple(range(k))[::-1],tuple((n-1)*k+j for j in range(k))]; o=K.mesh('whip',fr[0],F,le); o.data.materials.append(re); o.data.polygons.foreach_set('material_index',[int(i//k>.905*(n-1)) for i in range(len(o.data.polygons))]); K.anim(o,fr)
    # the ring of squeezed air that spreads from the crack
    wh=K.mat('boom',(1,1,1),rough=.6,emit=((1,1,1),.9),alpha=.55); a=np.linspace(0,2*math.pi,72,endpoint=False); fr=[]; q8=np.linspace(0,2*math.pi,8,endpoint=False)
    for f in TT:
        d=f-CR; R_=.05+.135*max(0,d); w=.030*max(0.,1-d/17)*(d>=0); fr.append(np.array([((R_+w*math.cos(b))*math.cos(x),w*math.sin(b),(R_+w*math.cos(b))*math.sin(x)) for x in a for b in q8] if w>0 else np.zeros((576,3)))+[PX+TIP[0],0 if w>0 else .3,PZ+TIP[1] if w>0 else -2.])
    o=K.mesh('ring',[(math.cos(x),.1*math.sin(b),math.sin(x)) for x in a for b in q8],[(i*8+j,i*8+(j+1)%8,((i+1)%72)*8+(j+1)%8,((i+1)%72)*8+j) for i in range(72) for j in range(8)],wh); o.visible_shadow=False; K.anim(o,fr)
    # arm, hub, spring and post
    def turn(o): K.key(o,lambda f:((PX,0,PZ),(0,-ang(f),0)))
    o=K.box('arm',(A-.06,.12,.15),(0,0,0),br,.03)
    for v in o.data.vertices: v.co.x+=A/2-.02
    turn(o); o=K.cyl('socket',.135,.30,(0,0,0),st,None,.03,40)
    for v in o.data.vertices: v.co=(v.co.x+A,v.co.y,v.co.z)
    turn(o); K.cyl('hub',.20,.34,(PX,0,PZ),st,(math.pi/2,0,0),.03,48)
    sp=[(PX+(.20+.012*t)*math.cos(t),.30+.0*t,PZ+(.20+.012*t)*math.sin(t)) for t in np.linspace(0,8*math.pi,260)]; K.tube('spring',sp,.022,st,8)
    K.cyl('axle',.07,.75,(PX,.36,PZ),br,(math.pi/2,0,0),.01,32); K.box('post',(.30,.28,PZ+.25),(PX,.72,(PZ+.25)/2),wz,.03); K.box('foot',(2.1,1.5,.14),(PX,.55,.07),wd,.03)
    t0=REL; K.box('stop',(.16,.80,.12),(PX+.62*math.cos(math.radians(A1))+.10,.42,PZ+.62*math.sin(math.radians(A1))-.17),wd,.02); K.box('stoparm',(.72,.10,.10),(PX+.32,.80,PZ+.16),wd,.02)
def faces(G,shot): watch(G,CR,True)
if __name__=='__main__':
    X=np.array([shape(f) for f in range(1,N+1)]); print('crack at frame',CR,'t',round(TC,3),'tip',(PX+TIP[0]).round(2),(PZ+TIP[1]).round(2),'speed ratio tip/arm',round(O[KC,1]/(A*math.radians(A0-A1)*1.5),1)); print('x',(PX+X[...,0].min()).round(2),(PX+X[...,0].max()).round(2),'z',(PZ+X[...,1].min()).round(2),(PZ+X[...,1].max()).round(2),'stretch',round(max(np.linalg.norm(np.diff(x,axis=0),axis=1).sum() for x in X)/L,3)); print([(f,shape(f)[-1].round(1).tolist(),round(float(np.interp(tm(f),O[:,0],O[:,1])),1)) for f in range(150,471,20)])
