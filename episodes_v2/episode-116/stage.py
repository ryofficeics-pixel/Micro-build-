"""Ep 116: a jar of beans with one walnut-sized ball at the bottom, shaken up and down by a crank. Every jump leaves a gap under the ball; beans roll in, the ball can't go back, and it climbs to the top. The beans are solved as hard round grains; the ball's own climb per jolt is set. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,tight,glassware
from scipy.spatial import cKDTree
BOOKS=[]; DESK_Z=0.; TOP=0.; N=310; G=245.; RJ=.88; HJ=2.45; NB=520; RS=(.088,.104); RBIG=.31; Z0=.62; S0,S1=30,268      # jar inside radius, height; beans; big ball; jar floor; shaking from, to
PER=11.; AMP=.45; TS=.5      # film frames per shake, height of a shake, shown at half speed
WF=.1; AX=0.; PX=17.; MU=.3; KN=0.; KV=3.      # grip of the wall; sideways part of the shaking; friction; bounce between beans
def side(f): e=sm(S0,S0+12,f)*(1-sm(S1-10,S1,f)); return AX*e*math.sin(2*math.pi*max(0,f-S0)/PX)
FN=os.environ.get('MB_V2_WORK','/tmp')+'/v4/ep116/beans_v2.npz'
def jar(f): e=sm(S0,S0+12,f)*(1-sm(S1-10,S1,f)); u=(max(0,f-S0)/PER)%1; return AMP*e*(u/.25 if u<.25 else .5*(1+math.cos(math.pi*(u-.25)/.75)))      # up at an even speed, stops short, eases back
ZT=1.43; K0,K1=1,19      # where the ball ends (over the jar floor); jolts during which it climbs
def base(f):      # resting height of the ball: one small step up per jolt, taken while it is in the air
    u=(f-S0)/PER-.25; k=min(max(u,K0),K1)-K0; n=math.floor(k); return RBIG+(ZT-RBIG)*(n+sm(0,.38,k-n))/(K1-K0)
def solve(seed=4,log=False):
    g=np.random.default_rng(seed); n=NB+1; R=np.r_[RBIG,g.uniform(*RS,NB)]; P=np.zeros((n,3)); P[0]=(0.10,-.30,RBIG); th=g.uniform(0,6.28,NB); q=np.sqrt(g.uniform(0,1,NB))*(RJ-.12); P[1:,0]=q*np.cos(th); P[1:,1]=q*np.sin(th); P[1:,2]=.7+np.arange(NB)*.010; W=np.zeros((n,3)); im=1/(R/R[1:].mean())**3; im[0]=0; zb=vb=0.; O=[]; Qr=[]; sub=9; dt=TS/30/sub; mu=MU
    ang=np.tile([1.,0,0,0],(n,1))
    for f in range(-160,N+3):
        for s_ in range(sub):
            zj=jar(f+s_/sub); P0=P.copy(); zp=jar(f+(s_-1)/sub); W[:,2]-=G*dt; W*=.9995; X=P+W*dt
            pr=cKDTree(X).query_pairs(2*RS[1]+.004,output_type='ndarray') if True else 0; big=np.where((np.linalg.norm(X[1:]-X[0],axis=1)<RBIG+RS[1]+.02))[0]+1; pr=np.concatenate([pr[(pr[:,0]!=0)],np.c_[np.zeros(len(big),int),big]]).astype(int); i,j=pr.T
            vb-=G*dt; zb+=vb*dt; fl=zj+base(f+s_/sub)
            if zb<fl: vb=max((zj-zp)/dt,0) if S0<f<S1 else 0.; zb=fl
            X[0]=(.10,-.30,zb)
            for it in range(6):
                d=X[j]-X[i]; L=np.linalg.norm(d,axis=1)+1e-9; pen=R[i]+R[j]-L; c=pen>0; nn=d/L[:,None]; w=im[i]+im[j]+1e-9; k=(np.maximum(pen,0)/w)[:,None]*nn; DX=np.zeros_like(X); cn=np.zeros(n); np.add.at(DX,i,-k*im[i][:,None]); np.add.at(DX,j,k*im[j][:,None]); np.add.at(cn,i,c); np.add.at(cn,j,c)
                # friction: hold back sliding between touching grains
                dv=(X[j]-P0[j])-(X[i]-P0[i]); tv=dv-(dv*nn).sum(1)[:,None]*nn; tl=np.linalg.norm(tv,axis=1)+1e-9; fr=(np.minimum(1,mu*np.maximum(pen,0)/tl)/w)[:,None]*tv; np.add.at(DX,i,fr*im[i][:,None]); np.add.at(DX,j,-fr*im[j][:,None]); X+=DX/np.maximum(1,cn*.55)[:,None]
                xj=side(f+s_/sub); X[:,0]-=xj; r=np.hypot(X[:,0],X[:,1]); o=r>RJ-R; X[o,:2]*=((RJ-R[o])/r[o])[:,None]; X[:,0]+=xj; dz=zj-zp; X[o,2]-=WF*np.clip(X[o,2]-P0[o,2]-dz,-.02,.02); lo=X[:,2]<zj+R; X[lo,2]=zj+R[lo]; X[lo,:2]-=.4*(X[lo,:2]-P0[lo,:2])
            W0=W; W=(X-P0)/dt; hit=np.linalg.norm(W-W0,axis=1)[:,None]; W+=KN*np.minimum(hit,8.)*g.normal(0,1,W.shape)*im[:,None]**.33*(1 if S0<f<S1 else 0); sp=np.linalg.norm(W,axis=1); u0,u1=((f+q_/sub-S0)/PER%1 for q_ in(s_-1,s_)); W[0]=0; W[1:]+=(KV*g.normal(0,1,(NB,3))*[1,1,.5]) if S0+4<f<S1-6 and u0<.25<=u1 else 0; W*=np.minimum(1,22./np.maximum(sp,1e-9))[:,None]; P=X
        if f>=-40: P[0]=(.10,-.30,zb); O.append(P.copy())
        if log and f%30==0: print(f,'ball',P[0].round(2),'top of beans',round(float(np.sort(P[1:,2])[-12:].mean()+.1),2),flush=True)
    return np.array(O,'f4'),R
def beans():
    if not os.path.exists(FN): O,R=solve(); os.makedirs(os.path.dirname(FN),exist_ok=True); np.savez_compressed(FN,O=O,R=R)
    d=np.load(FN); return d['O'],d['R']
def turns(O,R):      # each bean rolls with its way across; 3x3 matrices per frame
    g=np.random.default_rng(3); q=np.linalg.qr(g.normal(size=(len(R),3,3)))[0]; q[np.linalg.det(q)<0,:,0]*=-1; L=[q]
    for a,b in zip(O[:-1],O[1:]):
        v=b-a; w=np.c_[-v[:,1],v[:,0],.35*(v[:,0]-v[:,1])]/R[:,None]*.8; h=np.linalg.norm(w,axis=1)+1e-9; k=w/h[:,None]; h=np.minimum(h,.6); C=np.zeros((len(R),3,3)); C[:,0,1],C[:,0,2],C[:,1,2]=-k[:,2],k[:,1],-k[:,0]; C[:,1,0],C[:,2,0],C[:,2,1]=k[:,2],-k[:,1],k[:,0]; M_=np.eye(3)+np.sin(h)[:,None,None]*C+(1-np.cos(h))[:,None,None]*(C@C); L.append(M_@L[-1])
    return np.array(L)
who=dict(Bob=('ep005:K',(-1.95,-2.0,0,-35),0),Luna=('ep009:U',(1.95,-2.2,0,-155),0)); bn=((-1.2,-6.4,4.2),(0,-.2,1.9),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G_):
    K=Kit(G_); K.park(); from mathutils import Matrix as M; TT=range(K.F0,K.F0+K.T); O,R=beans(); Q=turns(O,R); FL=.10; ZF=Z0+FL; mx=len(O)-1; ix=lambda f:min(max(f+39,0),mx)
    st=K.mat('steel',(.74,.74,.76),rough=.16,metal=1); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); rd=K.mat('redm',(.70,.03,.02),rough=.28,coat=.5); wx=K.wood('basew',(.18,.09,.04),(.38,.21,.10),axis=0,rough=.42)
    th=np.linspace(0,np.pi,9); be=np.linspace(0,2*np.pi,12,endpoint=False); U=np.array([(math.sin(a)*math.cos(b),math.sin(a)*math.sin(b),math.cos(a)) for a in th for b in be]); Fb=[(i*12+j,(i+1)*12+j,(i+1)*12+(j+1)%12,i*12+(j+1)%12) for i in range(8) for j in range(12)]
    U=U*[.94,.86,1.22]; U[:,0]+=.16*(U[:,2]/1.22)**2-.05      # a bean: longer than wide, a little bent
    mats=[K.mat('bean0',(.86,.80,.66),rough=.28,coat=.35,sss=.1,sssr=(.05,.04,.03)),K.mat('bean1',(.30,.035,.02),rough=.22,coat=.5,noise=(9.,(.16,.02,.012),4.)),K.mat('bean2',(.70,.42,.16),rough=.3,coat=.35,noise=(14.,(.45,.20,.07),5.))]
    for c in range(3):
        I=np.arange(1+c,NB+1,3); fr=[(np.einsum('nij,vj->nvi',Q[ix(f)][I],U)*R[I][:,None,None]+O[ix(f)][I][:,None,:]+[0,0,ZF]).reshape(-1,3) for f in TT]; o=K.mesh(f'beans{c}',fr[0],[tuple(v+108*j for v in q) for j in range(len(I)) for q in Fb],mats[c]); K.anim(o,fr)
    # the big hazelnut
    n=96; pr=[]
    for q in np.linspace(0,math.pi,60): r=RBIG*(1+.10*math.exp(-(q/.22)**2)-.05*math.exp(-((math.pi-q)/.5)**2)); pr.append((r*math.sin(q)*(.99),r*math.cos(q)))
    nut=K.lathe('nut',pr[::-1],K.mat('nutm',(.36,.13,.035),rough=.25,coat=.5,noise=(7.,(.20,.06,.015),8.)),n=n); cap=K.lathe('nutcap',[(r*1.006,z*1.006) for r,z in pr[::-1] if z<-RBIG*.70],K.mat('nutc',(.62,.42,.22),rough=.8,bump=(60.,.5)),n=n)
    for f in TT:
        k=(base(f)-RBIG)/(ZT-RBIG); p=O[ix(f)][0]
        for o in(nut,cap): o.location=(p[0],p[1],ZF+p[2]); o.rotation_euler=(.35+.9*k,.5-1.1*k,1.8*k); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
    # jar, lid, platform: all move with the crank
    J=[glassware(K,'jar',(0,0,0),RJ+.052,HJ,floor=FL),K.lathe('lid',tight([(0,HJ+.06),(RJ+.06,HJ+.06),(RJ+.10,HJ+.02),(RJ+.10,HJ-.17),(RJ+.07,HJ-.17),(RJ+.07,HJ+.005),(0,HJ+.005)]),rd,n=128),K.box('plate',(2.75,1.95,.09),(0,0,-.045),br,.02),K.lathe('holder',tight([(RJ+.065,0),(RJ+.15,0),(RJ+.15,.12),(RJ+.065,.12),(RJ+.065,0)]),br,n=128)]
    J+=[K.lathe(f'slide{s}',tight([(.062,-.13),(.13,-.13),(.13,.10),(.062,.10),(.062,-.13)]),br,(s*1.22,0,0),40) for s in(-1,1)]+[K.cyl('rod',.075,.34,(0,0,-.24),st,bev=.01)]
    P0=[tuple(o.location) for o in J]
    for f in TT:
        for o,(x,y,z) in zip(J,P0): o.location=(x,y,z+Z0+jar(f)); o.keyframe_insert('location',frame=f)
    K.box('base',(3.1,2.1,.30),(0,0,.15),wx,.04); K.cyl('bush',.14,.08,(0,0,.33),br,bev=.01)
    for s in(-1,1): K.cyl(f'guide{s}',.055,2.0,(s*1.22,0,1.25),st,bev=.01); K.lathe(f'gk{s}',[(.085*math.sin(q),-.085*math.cos(q)) for q in np.linspace(0,math.pi,16)],br,(s*1.22,0,2.28),32)
    # crank wheel on the front of the base: one turn per jolt
    w=K.lathe('wheel',tight([(0,-.03),(.235,-.03),(.25,-.015),(.25,.015),(.235,.03),(0,.03)]),rd,n=64); k=K.cyl('knob',.045,.20,(0,0,0),st,bev=.015); ax=K.cyl('shaft',.05,.14,(1.0,-1.09,.27),st,(math.pi/2,0,0),.01)
    for o,m in((w,M.Rotation(math.pi/2,4,'X')),(k,M.Translation((0,-.12,.17))@M.Rotation(math.pi/2,4,'X'))): o.data.transform(m)
    for f in TT:
        q=2*math.pi*(min(max(f,S0),S1)-S0)/PER*1.
        for o in(w,k): o.location=(1.0,-1.17,.27); o.rotation_euler=(0,q,0); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
def faces(G_,shot): watch(G_,90,True)
if __name__=='__main__':
    import time; t=time.time(); O,R=solve(log=True); os.makedirs(os.path.dirname(FN),exist_ok=True); np.savez_compressed(FN,O=O,R=R); print(round(time.time()-t),'s')
