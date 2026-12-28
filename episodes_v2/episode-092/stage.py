"""Ep 92: five books on a block. They slide out one after the other: the top one by half its length, then the top two by a quarter, then a sixth, an eighth, a tenth. In the end the top book is completely past the edge. One nudge more, and they fall (contact simulation). Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch
BOOKS=[]; DESK_Z=0.; TOP=0.; N=398; NB,L,TH,WD=5,2.1,.30,1.5; EDGE,HZ=-.80,2.70; SAFE=.96; ST,LEN=(28,84,150,178,206),20; NUDGE,FALL=(310,320),320; SLOW=2.1; G=245.; MU,MUD=.35,.45
# book 0 lies on the block, book 4 on top. The move number n takes the top n books out by L/(2n)
shift=lambda f,i: sum(SAFE*L/(2*n)*sm(ST[n-1],ST[n-1]+LEN,f) for n in range(NB-i,NB+1))+.085*L*sm(*NUDGE,f)
X0=EDGE-L/2-.03
def fallsim():
    p=np.array([[X0+shift(FALL,i),HZ+TH*(i+.5),0.] for i in range(NB)]); v=np.zeros((NB,3)); I=(L*L+TH*TH)/12; hx,hz=L/2,TH/2; C=np.array([(-hx,-hz),(hx,-hz),(hx,hz),(-hx,hz)]); sub=100; dt=1/30/SLOW/sub; k,c=2.2e5,170.; O=[]; bl=np.array([EDGE-1.6,HZ/2,0.]); bh=(1.6,HZ/2)
    pairs=[(i,j) for i in range(NB) for j in range(NB) if i!=j]
    def push(F,a,pt,n,d,b,mu):      # corner pt of a is d deep in b (or a fixed thing, b None); n points from b to a
        ra=pt-p[a,:2]; va=v[a,:2]+v[a,2]*np.array([-ra[1],ra[0]]); vb=0.
        if b is not None: rb=pt-p[b,:2]; vb=v[b,:2]+v[b,2]*np.array([-rb[1],rb[0]])
        q=va-vb; vn=q@n; fn=max(0.,k*d-c*vn); t=np.array([-n[1],n[0]]); vt=q@t; f=fn*n-np.clip(c*vt,-mu*fn,mu*fn)*t; F[a,:2]+=f; F[a,2]+=ra[0]*f[1]-ra[1]*f[0]
        if b is not None: F[b,:2]-=f; F[b,2]-=rb[0]*f[1]-rb[1]*f[0]
    for fr in range(FALL,N+6):
        O.append(p.copy())
        for _ in range(sub):
            F=np.zeros((NB,3)); F[:,1]=-G; cs,sn=np.cos(p[:,2]),np.sin(p[:,2]); W=np.stack([p[:,None,0]+C[None,:,0]*cs[:,None]-C[None,:,1]*sn[:,None],p[:,None,1]+C[None,:,0]*sn[:,None]+C[None,:,1]*cs[:,None]],-1)
            for a in range(NB):
                for q in range(4):
                    w=W[a,q]
                    if w[1]<0: push(F,a,w,np.array([0,1.]),-w[1],None,MUD)
                    elif w[1]<HZ and w[0]<EDGE:
                        d1,d2=HZ-w[1],EDGE-w[0]; push(F,a,w,np.array([0,1.]) if d1<d2 else np.array([1.,0]),min(d1,d2),None,MU)
                # the block's upper edge against the book
                e=np.array([EDGE,HZ]); r=e-p[a,:2]; u=(r[0]*cs[a]+r[1]*sn[a],-r[0]*sn[a]+r[1]*cs[a])
                if abs(u[0])<hx and abs(u[1])<hz: s=-1. if u[1]<0 else 1.; push(F,a,e,-s*np.array([-sn[a],cs[a]]),hz-abs(u[1]),None,MU)
            D=W[:,:,None,:]-p[None,None,:,:2]; U=D[...,0]*cs+D[...,1]*sn; V_=-D[...,0]*sn+D[...,1]*cs; hit=(np.abs(U)<hx)&(np.abs(V_)<hz)
            for a in range(NB): hit[a,:,a]=False
            for a,q,b in zip(*np.nonzero(hit)):
                u,w=U[a,q,b],V_[a,q,b]; du,dw=hx-abs(u),hz-abs(w); n=np.array([cs[b],sn[b]])*np.sign(u) if du<dw else np.array([-sn[b],cs[b]])*np.sign(w); push(F,a,W[a,q],n,min(du,dw),b,MU)
            v[:,:2]+=F[:,:2]*dt; v[:,2]+=F[:,2]/I*dt; p+=v*dt
    return np.array(O)
_c=os.path.join(os.environ.get('MB_V2_WORK','/tmp'),'v4/ep092/solve.npz')
if os.path.exists(_c) and __name__!='__main__': SIM=np.load(_c)['a']
else: SIM=fallsim(); np.savez(_c,a=SIM)
def pose(f,i):
    if f<FALL: return X0+shift(f,i),HZ+TH*(i+.5),0.
    return tuple(SIM[min(f-FALL,len(SIM)-1),i])
who=dict(Bob=('ep005:K',(-1.75,-2.0,0,-50),0),Luna=('ep009:U',(3.0,-1.9,0,-145),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.2),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G_):
    K=Kit(G_); K.park(); TT=range(K.F0,K.F0+K.T); wd=K.wood('blockw',(.45,.27,.13),(.70,.48,.27),axis=2,rough=.5); pg=K.mat('pages',(.86,.80,.66),rough=.9); rd=K.mat('mark',(.75,.03,.02),rough=.4)
    K.box('block',(2.35,1.9,HZ),(EDGE-1.175,.0,HZ/2),wd,.04); K.box('line',(.03,.012,HZ),(EDGE-.02,-.955,HZ/2),rd,.003)
    col=[(.42,.05,.04),(.03,.13,.30),(.60,.33,.04),(.04,.20,.11),(.55,.48,.38)]
    for i in range(NB):
        c=K.mat(f'cover{i}',col[i],rough=.55,bump=(60.,.12)); e=.035; q=[K.box(f'pg{i}',(L-.07,WD-.09,TH-2*e+.004),(0,0,0),pg,.004),K.box(f'cb{i}',(L,WD,e),(0,0,0),c,.012),K.box(f'ct{i}',(L,WD,e),(0,0,0),c,.012),K.box(f'cs{i}',(L-.008,.04,TH-.008),(0,0,0),c,.014),K.box(f'lab{i}',(L*.42,.012,TH*.42),(0,0,0),K.mat('gold',(.80,.60,.25),rough=.3,metal=1),.004)]
        for o,d in zip(q,((0,0,0),(0,0,-TH/2+e/2),(0,0,TH/2-e/2),(0,-WD/2+.014,0),(0,-WD/2-.008,0))): [setattr(v,'co',v.co+K.V(d)) for v in o.data.vertices]
        for f in TT:
            x,z,a=pose(f,i)
            for o in q: o.location=(x,0,z); o.rotation_euler=(0,-a,0); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
def faces(G_,shot): watch(G_,FALL+14,True)
if __name__=='__main__':
    print('top book past the edge by',round(X0+shift(200,4)-L/2-EDGE,2),'reach',round(shift(200,4)/L,3)); 
    for n in range(1,NB+1): m=np.mean([X0+shift(200,i) for i in range(NB-n,NB)]); e=EDGE if n==NB else X0+shift(200,NB-n-1)+L/2; print('top',n,'middle of mass inside the edge below by',round(e-m,3))
    for f in(320,333,343,353,363,378,397): print(f,[(round(x,2),round(z,2),round(math.degrees(a))) for x,z,a in SIM[f-FALL]])
