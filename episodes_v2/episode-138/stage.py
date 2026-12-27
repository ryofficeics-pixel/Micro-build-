"""Ep 138: a stick of spaghetti is bent by two clamps until it snaps; the bending wave that runs off breaks each half again. Beam equation solved with finite elements. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch
BOOKS=[]; DESK_Z=0.; TOP=0.; N=470; BEND=(62,170); CUT=170; SLOW=500.; ZE=1.62; LH=(2.78,3.12); KC=.41; RS=.026; C2=.6/.04**2; LIM=(1.34,1.37); NE=(56,62)      # clamps move in; first snap; how much slower; height of the ends; the two halves; curvature at the snap (radius 10 cm); drawn stick radius; bending stiffness over mass per length (0.6 m2/s) in units; a half snaps again where its curvature passes this many times KC
def fe(n,h):
    """beam stiffness and mass, 2 values per node (height, slope); time in units where stiffness = mass per length = 1"""
    k=np.array([[12,6*h,-12,6*h],[6*h,4*h*h,-6*h,2*h*h],[-12,-6*h,12,-6*h],[6*h,2*h*h,-6*h,4*h*h]])/h**3; m=h/420*np.array([[156,22*h,54,-13*h],[22*h,4*h*h,13*h,-3*h*h],[54,13*h,156,-22*h],[-13*h,-3*h*h,-22*h,4*h*h]]); K=np.zeros((2*n+2,)*2); M=K.copy()
    for i in range(n): s=slice(2*i,2*i+4); K[s,s]+=k; M[s,s]+=m
    return K,M
rate=lambda f:1+9*sm(CUT+44,CUT+92,f)      # after the second snaps time runs up to ten times faster (50 times slower than real)
class Part:
    def __init__(s,n,h,y,v,a,clamp):
        s.n,s.h,s.y,s.v,s.clamp=n,h,y.copy(),v.copy(),clamp; s.K,s.M=fe(n,h); s.C=6e-4*s.K*h*0+2.5e-4*s.K; f=2 if clamp else 0; s.f=f
        s.a=np.zeros_like(y); s.a[f:]=np.linalg.solve(s.M[f:,f:],-(s.K@y+s.C@v)[f:]); s.inv=None
    def step(s,dt):
        f=s.f; b,g=.25,.5
        if s.inv is None: s.inv=np.linalg.inv((s.M+g*dt*s.C+b*dt*dt*s.K)[f:,f:]); s.dt=dt
        yp=s.y+dt*s.v+dt*dt*(.5-b)*s.a; vp=s.v+dt*(1-g)*s.a; r=-(s.K@yp+s.C@vp)[f:]; s.a[f:]=s.inv@r; s.y=yp+b*dt*dt*s.a; s.v=vp+g*dt*s.a
    def curv(s): t=s.y[1::2]; return np.gradient(t,s.h)
def solve(L,n,lim):
    """per frame after the snap: list of pieces, each (first node s, slopes at its nodes); plus where and when it snapped"""
    h=L/n; x=np.arange(n+1)*h; y=np.zeros(2*n+2); y[::2]=KC*x*x/2; y[1::2]=KC*x; P=[(0,Part(n,h,y,0*y,None,True))]; sub=40; dt=1/30/SLOW*math.sqrt(C2)/sub; O=[]; ev=[]
    for f in range(N+4-CUT):
        O.append([(i0,p.y.copy(),p.v.copy()) for i0,p in P])
        for _ in range(int(sub*rate(CUT+f))):
            for q,(i0,p) in enumerate(P): p.step(dt)
            if len(ev)<1 and f>4:
                p=P[0][1]; c=p.curv(); lo,hi=int(p.n*.25),int(p.n*.93); j=lo+int(np.argmax(np.abs(c[lo:hi])))
                if abs(c[j])>lim*KC:
                    a=Part(j,h,p.y[:2*j+2],p.v[:2*j+2],None,True); b=Part(p.n-j,h,p.y[2*j:],p.v[2*j:],None,False); P=[(0,a),(j,b)]; ev.append((CUT+f,j*h,c[j]/KC)); O[-1]=[(i0,p.y.copy(),p.v.copy()) for i0,p in P]
    return O,ev,h
SOL=[solve(LH[i],NE[i],LIM[i]) for i in(0,1)]
kap=lambda f:max(1e-4,KC*sm(*BEND,f)) if f<CUT else KC
LT=sum(LH); LM=LT/2
def ends(f):
    """clamp places: half distance and tilt of the outer ends"""
    k=kap(f); return math.sin(k*LM)/k,k*LM
def before(f,n=90):
    k=kap(f); s=np.linspace(-LM,LM,n); return np.c_[np.sin(k*s)/k,0*s,ZE+(np.cos(k*s)-math.cos(k*LM))/k]
TAU=np.r_[0,np.cumsum([rate(f) for f in range(CUT,N+8)])]; tau=lambda f:TAU[max(0,f-CUT)]; g_=245/(30*SLOW)**2
def fly(form,cm0,vel,f0,f):
    """a loose piece: free flight of its middle, then it drops flat on the desk (first touch, short tip-over)"""
    def at(u): p=form(u); s=tau(u)-tau(f0); return p-p.mean(0)+cm0+vel*s-np.array([0,.5*g_*s*s])
    lo=lambda u:at(u)[:,1].min()+ZE
    if lo(f)>RS: return at(f)
    a,b=f0,f
    while b-a>1: c=(a+b)//2; a,b=(a,c) if lo(c)<=RS else (c,b)
    p=at(b); c=p.mean(0); d=p[-1]-p[0]; an=math.atan2(d[1],d[0]); goal=min((0,math.pi,-math.pi),key=lambda q:abs(q-an)); w=f-b; k=min(1,(w/11)**2); r=(goal-an)*k+(.05*math.sin(math.pi*min(1,(w-11)/8)) if w>11 else 0); q=p-c; q=np.c_[q[:,0]*math.cos(r)-q[:,1]*math.sin(r),q[:,0]*math.sin(r)+q[:,1]*math.cos(r)]; q+=[c[0]+vel[0]*25*(1-math.exp(-w/9)),0]; q[:,1]+=RS-ZE-q[:,1].min(); return q
def shape(side,f):
    """pieces of one half after the snap, as curves in the picture plane. Slopes give the shape; a loose piece's middle moves on by itself"""
    O,ev,h=SOL[side]; q=O[min(f-CUT,len(O)-1)]; X,T0=ends(CUT); sg=-1 if side==0 else 1; R=[]
    def walk(sl,p0): d=np.c_[np.cos(sl),np.sin(sl)]; m=(d[1:]+d[:-1])/2*h; return p0+np.r_[[[0,0]],np.cumsum(m,0)]
    # local frame of the clamp: x runs inwards along the stick, start direction T0 above level; it bends down from there (slope = -y')
    loc=lambda sl:T0-sl
    for i0,y,v in q:
        if i0==0: R.append(walk(loc(y[1::2]),np.zeros(2)))
        else:
            fe_=ev[0][0]; j=i0; O0=O[fe_-CUT]; whole=walk(np.r_[loc(O0[0][1][1::2]),loc(O0[1][1][3::2])],np.zeros(2)); sl0=loc(O0[1][1][1::2]); p0=whole[j:]; cm0=p0.mean(0)
            v0=O0[1][2]; nd=np.c_[np.sin(sl0),-np.cos(sl0)]*1.; vel=(v0[::2,None]*nd).mean(0)*(1/30/SLOW*math.sqrt(C2)); R.append(fly(lambda u:walk(loc(O[min(u-CUT,len(O)-1)][1][1][1::2]),np.zeros(2)),cm0,vel,fe_,f))
    return [np.c_[sg*(X-p[:,0]) ,0*p[:,0],ZE+p[:,1]] for p in R]
who=dict(Bob=('ep005:K',(-3.15,-1.1,0,-58),0),Luna=('ep009:U',(3.15,-1.1,0,-138),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.2),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); wd=K.wood('rail',(.40,.22,.10),(.62,.40,.21),axis=0,rough=.5); wz=K.wood('post',(.50,.30,.14),(.76,.53,.30),axis=2,rough=.45); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); sp=K.mat('pasta',(.86,.60,.20),rough=.42,coat=.25,sss=.25,sssr=(.10,.05,.02)); re=K.mat('red',(.78,.05,.03),rough=.3,coat=.5)
    K.box('railbase',(6.9,.62,.14),(0,.05,.07),wd,.03); K.box('railslot',(6.6,.10,.03),(0,.05,.145),br,.008)
    for d in(-1,1):
        p=K.box(f'clamppost{d}',(.26,.26,ZE-.30),(0,0,0),wz,.02); ft=K.box(f'clampfoot{d}',(.55,.50,.14),(0,0,0),wz,.02); j=K.box(f'clampjaw{d}',(.36,.17,.19),(0,0,0),br,.02); s=K.cyl(f'clampscrew{d}',.05,.16,(0,0,0),br,None,.01,24); kn=K.cyl(f'clampknob{d}',.11,.07,(0,0,0),re,None,.015,32)
        X=lambda f:ends(f)[0]; T=lambda f:ends(f)[1]; off=.05
        K.key(p,lambda f,d=d:((d*(X(f)+.12),.16,.28+(ZE-.30)/2),None)); K.key(ft,lambda f,d=d:((d*(X(f)+.12),.10,.21),None))
        def at(u,w): return lambda f,d=d:((d*(X(f)+u*math.cos(T(f))-(-w)*math.sin(T(f))*1.),0,ZE-u*math.sin(T(f))+w*math.cos(T(f))),(0,d*T(f),0))
        K.key(j,at(off,0)); K.key(s,at(off,.16)); K.key(kn,at(off,.26))
    # the stick: whole until the snap, then up to four pieces, each always there but hidden under the desk until needed
    hid=lambda n:np.c_[np.linspace(0,.5,n),np.zeros(n),np.full(n,-4.)]; m=80
    def res(P): d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; u=np.linspace(0,d[-1],m); return np.stack([np.interp(u,d,P[:,i]) for i in range(3)],1)
    def rod(nm,fr):
        o=K.tube(nm,np.array(fr),RS,sp,14); n=len(o.data.vertices)//14; me=o.data; cap=K.mesh(nm+'x',[(0,0,-9),(0,.01,-9),(.01,0,-9)],[(0,1,2)],sp); return o
    rod('stick',[res(before(f)) if f<CUT else hid(m) for f in TT])
    for i in(0,1):
        S=[shape(i,f) if f>=CUT else [] for f in TT]
        for q in(0,1): rod(f'stick{i}{q}',[res(s[q]) if len(s)>q else hid(m) for s in S])
    # crumbs that fly off at each snap
    g=np.random.default_rng(5); ev=[(CUT,before(CUT-1,301)[int(300*LH[0]/LT)])]+[(SOL[i][1][0][0],shape(i,SOL[i][1][0][0])[1][0]) for i in(0,1) if SOL[i][1]]
    for e,(f0,p) in enumerate(ev):
        for c in range(9):
            r=g.uniform(.008,.02); v=np.array([g.normal(0,.006),g.normal(0,.004),abs(g.normal(.006,.005))])*g.uniform(.5,1.6); b=K.box(f'crumb{e}{c}',(r*2,r*1.4,r),(0,0,0),sp,.002); w=g.uniform(-.06,.06,3); K.key(b,lambda f,f0=f0,p=p,v=v,w=w:((tuple(np.maximum(p+v*(tau(f)-tau(f0))-[0,0,.5*g_*(tau(f)-tau(f0))**2],[-9,-9,.012])),tuple(w*(tau(f)-tau(f0))*.5)) if f>=f0 else ((0,0,-4),(0,0,0))))
def faces(G,shot): watch(G,CUT-6,True)
if __name__=='__main__':
    for i in(0,1): O,ev,h=SOL[i]; print('half',i,'snaps again at',[(f,round(a,2),round(float(c),2)) for f,a,c in ev],'highest curvature share seen',round(max(np.abs(np.gradient(q[0][1][1::2],h)).max() for q in O)/KC,2))
    print('radius at the snap cm',round(4/KC,1),'time from first to second snap ms',[round((SOL[i][1][0][0]-CUT)/30/SLOW*1000,2) for i in(0,1) if SOL[i][1]]); print('clamp x',round(ends(1)[0],2),round(ends(CUT)[0],2),'tilt',round(math.degrees(ends(CUT)[1])),'middle height',round(before(CUT-1)[:,2].max(),2)); 
    for f in(CUT,CUT+20,CUT+60,CUT+150,N): print(f,[[p[0].round(2).tolist(),p[-1].round(2).tolist()] for i in(0,1) for p in shape(i,f)])
