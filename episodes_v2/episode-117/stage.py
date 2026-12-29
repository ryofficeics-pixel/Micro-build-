"""Ep 117: two hoppers pour a small and a middle sand pile, and a tube full of sand is lifted off a third. Fast or slow, big or small: every slope ends at the same 34 degrees, the lines on the board behind. Volumes are kept exactly. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; N=310; G=245.; TA=math.tan(math.radians(34)); ZT=.06; YB=1.30      # slope; top of the tray; board
PILES=((-1.75,.52,24,150),(-.30,.82,24,150)); ZF=1.42; HR,HC,HH=.42,.45,1.10; SP=.05      # hoppers: x, end radius, open, empty; height of the spouts; hopper size; spout
X3,R3,r0=1.72,1.20,.62; U0,U1=166,236; V3=R3**3*TA/3; H0=V3/r0**2      # lifted tube: place, end radius, tube; lifted from, clear of the pile (volumes over pi)
wall=lambda z:np.where(z<HC,SP+(HR-SP)*np.clip(z/HC,0,1),HR)
_z=np.linspace(0,HH,500); _V=np.r_[0,np.cumsum(((wall(_z[1:])+wall(_z[:-1]))/2)**2*np.diff(_z))]
def rad(i,f): x,R,a,b=PILES[i]; return R*min(1,max(0,(f-a-3)/(b-a)))**(1/3)      # even flow: volume grows with time
def left(i,f): x,R,a,b=PILES[i]; return float(np.interp(R**3*TA/3*(1-min(1,max(0,(f-a)/(b-a)))),_V,_z))
def column(f):      # gap under the tube, level, how conical the top is
    zg=TA*(R3-r0)*sm(U0,U1,f) if f<U1 else TA*(R3-r0); out=2*(r0*zg**2/(2*TA)+zg**3/(6*TA**2)); k=sm(.55,1.,zg/(TA*(R3-r0))); return zg,(V3-out)/r0**2,k
def col_h(f,r):
    zg,L,k=column(f); return np.where(r>r0,np.maximum(0,zg-TA*(r-r0)),L+k*TA*(2*r0/3-r)) if zg>1e-4 else np.where(r<=r0,H0,0.)
tube_z=lambda f:sm(U0,U1,f)*TA*(R3-r0)+.95*sm(U1-4,U1+34,f)
def grains(i,n,seed):      # grains that fall from hopper i, run down the slope and stop: positions per frame (-9 = not there)
    x,R,t0,t1=PILES[i]; g=np.random.default_rng(seed); T0=np.sort(g.uniform(t0,t1,n)); th=g.uniform(0,2*np.pi,n)+.5*np.sin(T0*.9); u=np.sqrt(g.uniform(0,1,n)); rs=.05*np.sqrt(g.uniform(0,1,n)); cs=math.cos(math.atan(TA)); out=[]
    for f in range(-39,N+3):
        Rf=rad(i,f); top=TA*Rf; t=(f-T0)/30; h=ZF-ZT-top; tf=math.sqrt(2*max(h,.05)/G); P=np.full((n,3),-9.); k=(t>=0)&(t<tf); P[k]=np.c_[rs[k]*np.cos(th[k]),rs[k]*np.sin(th[k]),ZF-.5*G*t[k]**2]
        s=t-tf; k=s>=0; goal=np.array([rad(i,q) for q in (T0+4)])*(.15+.85*u)*1.0; v=5.5; d=np.minimum(goal,v*np.maximum(s,0)*(1-.35*np.clip(v*s/np.maximum(goal,.02)/1.6,0,1))); r=np.maximum(d,rs); z=ZT+top-TA*r+.007; z=np.where(r>Rf+.02,-9.,z); on=k&(s*30<16); P[on]=np.c_[r[on]*np.cos(th[on]),r[on]*np.sin(th[on]),z[on]]; P[P[:,2]>-5]+=[x,0,0]; out.append(P)
    return np.array(out,'f4')
def skirt(n,seed):      # grains that run down round the lifted tube
    g=np.random.default_rng(seed); T0=g.uniform(U0,U1,n); th=g.uniform(0,2*np.pi,n); q=g.uniform(0,1,n); out=[]
    for f in range(-39,N+3):
        zg=column(f)[0]; s=(f-T0)/30; P=np.full((n,3),-9.); r=r0+np.minimum(3.6*s,q*zg/TA); k=(s>=0)&(s<.45)&(zg>.02); P[k]=np.c_[X3+r[k]*np.cos(th[k]),r[k]*np.sin(th[k]),ZT+zg-TA*(r[k]-r0)+.008]; out.append(P)
    return np.array(out,'f4')
who=dict(Bob=('ep005:K',(-2.70,-1.45,0,-42),0),Luna=('ep009:U',(3.05,-1.75,0,-150),0)); bn=((-1.2,-6.4,4.2),(0,-.2,1.5),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G_):
    K=Kit(G_); K.park(); TT=range(K.F0,K.F0+K.T); sd=K.mat('sand',(.74,.55,.31),rough=.82,noise=(42.,(.56,.39,.20),8.),bump=(105.,.6)); gr=K.mat('grain',(.80,.62,.38),rough=.7); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); st=K.mat('steel',(.74,.74,.76),rough=.2,metal=1); wx=K.wood('beamw',(.18,.09,.04),(.38,.21,.10),axis=0,rough=.45); wz=K.wood('postw',(.18,.09,.04),(.38,.21,.10),axis=2,rough=.45); nv=K.mat('board',(.018,.045,.12),rough=.55); wh=K.mat('chalk',(.85,.85,.82),rough=.7); tr=K.mat('tray',(.55,.56,.57),rough=.4,coat=.2); co=K.mat('cordm',(.80,.74,.60),rough=.8)
    XM=.32; K.box('tray',(5.75,2.75,ZT),(XM,0,ZT/2),tr,.02); K.box('boardb',(5.75,.05,1.55),(XM,YB+.07,.80),nv,.01)
    for x,R in((PILES[0][0],PILES[0][1]),(PILES[1][0],PILES[1][1]),(X3,R3)):      # lines at the slope of sand
        q=0
        for h in np.arange(.22,1.45,.20):
            half=min(h/TA,R*.98+.02); q+=1
            for s in(-1,1): z1=ZT+h-half*TA; K.tube(f'ln{x}{q}{s}',[(x+s*half*u,YB+.043,ZT+h-(ZT+h-z1)*u) for u in(0,.5,1)],.009,wh,6)
    ZB=3.05
    for s in(-1,1): K.box(f'post{s}',(.22,.22,ZB),(XM+s*2.72,1.62,ZB/2),wz,.03)
    K.box('beam',(5.9,.24,.24),(XM,1.62,ZB),wx,.03)
    for i,(x,R,a_,b_) in enumerate(PILES):
        prof=[(SP,0),(HR,HC),(HR,HH)]; w=.03; g=K.lathe(f'hop{i}',tight([(SP,-.03),(SP+w,-.03),(SP+w+.004,.0),(HR+w,HC-.01),(HR+w,HH),(HR,HH),(HR,HC),(SP,0),(SP,-.03)]),K.mat('hglass',(.985,.99,.985),rough=0,trans=1,ior=1.46),(x,0,ZF),96); g.visible_shadow=False
        K.lathe(f'ring{i}',tight([(HR+w+.004,.78),(HR+w+.07,.78),(HR+w+.07,.88),(HR+w+.004,.88),(HR+w+.004,.78)]),br,(x,0,ZF),96); y0=HR+w+.05; K.box(f'arm{i}',(.10,1.62-y0,.08),(x,(1.62+y0)/2,ZF+.83),br,.015); K.box(f'hang{i}',(.084,.08,ZB-ZF-.80),(x,1.47,(ZB+ZF+.80)/2),br,.015)
        gate=K.box(f'gate{i}',(.30,.12,.018),(0,0,0),K.mat('redm',(.72,.03,.02),rough=.3,coat=.4),.004)
        for f in TT: gate.location=(x-.09-.17*sm(a_-4,a_,f)+.17*sm(b_-1,b_+3,f)*0,0,ZF-.042); gate.keyframe_insert('location',frame=f)
        # sand in the hopper: outside of a solid that fits the glass, top drawn down in the middle while it runs
        n=72; an=np.linspace(0,2*np.pi,n,endpoint=False); k1,k2=24,14; fr=[]
        for f in TT:
            L=left(i,f); V=[]
            if L<.02: fr.append(np.tile([x,0.,ZF-.0],((k1+k2)*n,1))+np.random.default_rng(1).normal(0,1e-4,((k1+k2)*n,3))-[0,0,3]); continue
            Rt=float(wall(L)); dip=min(.62*Rt,L*.9)*sm(a_,a_+16,f)
            for z in np.linspace(0,L+dip*.33,k1): r=float(wall(z))-.002; V.append(np.c_[x+r*np.cos(an),r*np.sin(an),np.full(n,ZF+z)])
            Rt=float(wall(L+dip*.33))-.002
            for u in np.linspace(0,1,k2+1)[1:]: r=Rt*(1-u)+.002; V.append(np.c_[x+r*np.cos(an),r*np.sin(an),np.full(n,ZF+L+dip*.33-dip*u)])
            fr.append(np.concatenate(V))
        o=K.mesh(f'hsand{i}',fr[0],[(p*n+j,p*n+(j+1)%n,(p+1)*n+(j+1)%n,(p+1)*n+j) for p in range(k1+k2-1) for j in range(n)]+[tuple(range(n))[::-1],tuple((k1+k2-1)*n+j for j in range(n))],sd); K.anim(o,fr)
        # core of the falling stream
        fr=[]; q=np.linspace(0,1,24); a8=np.linspace(0,2*np.pi,12,endpoint=False)
        for f in TT:
            on=a_<f<b_; hz=ZF-ZT-TA*rad(i,f); fall=min(1,(max(0,f-a_)/30)**2*.5*G/hz) if on else 0; r=(.030 if on else 1e-4)*(1-.35*q); fr.append(np.concatenate([np.c_[x+r[m]*np.cos(a8)*(1+.12*np.sin(3*a8+m-f)),r[m]*np.sin(a8),np.full(12,ZF-hz*fall*q[m])] for m in range(24)]))
        o=K.mesh(f'stream{i}',fr[0],[(m*12+j,m*12+(j+1)%12,(m+1)*12+(j+1)%12,(m+1)*12+j) for m in range(23) for j in range(12)],sd); K.anim(o,fr)
    # the piles: polar height fields with small steps where the last slides stopped
    na,nr=160,70; al=np.linspace(0,2*np.pi,na,endpoint=False); Fp=[(p*na+j,(p+1)*na+j,(p+1)*na+(j+1)%na,p*na+(j+1)%na) for p in range(nr-1) for j in range(na)]+[tuple(range(na))]
    def pile(nm,x,Rf,hf,seed):
        g=np.random.default_rng(seed); C=[(g.integers(2,9),g.uniform(0,6.28),g.uniform(4,16)) for _ in range(9)]; jit=g.normal(0,.0032,(nr,na)); fr=[]
        for f in TT:
            R=max(Rf(f),.004); e=1+sum(.006*np.sin(m*al+p) for m,p,_ in C[:6]); u=np.linspace(0.004,1,nr)[:,None]; r=u*R*e; z=hf(f,u*R); w=sum(np.sin(m*al[None]+p+q*u-.10*min(f,U1)) for m,p,q in C)*.0022*np.sin(np.pi*u); z=np.maximum(z+(w+jit)*min(1,R*3)*(u<.985),0)
            fr.append(np.stack([x+r*np.cos(al),r*np.sin(al),ZT+.001+z],-1).reshape(-1,3)-[0,0,0 if R>.01 else .1])
        o=K.mesh(nm,fr[0],Fp,sd); K.anim(o,fr)
    for i in range(2): pile(f'pile{i}',PILES[i][0],lambda f,i=i:rad(i,f),lambda f,r,i=i:TA*np.maximum(0,rad(i,f)-r),20+i)
    pile('pile2',X3,lambda f:(r0-.004 if f<=U0 else r0+column(f)[0]/TA),lambda f,r:col_h(f,r),30)
    U=np.array([(1,0,-.35),(-.5,.87,-.35),(-.5,-.87,-.35),(0,0,.9)],'f4'); F4=[(0,1,3),(1,2,3),(2,0,3),(0,2,1)]
    def cloud(nm,O,seed):
        n=O.shape[1]; g=np.random.default_rng(seed); q=g.uniform(0,6.28,n); c,s=np.cos(q),np.sin(q); s_=g.uniform(.010,.017,n); B=np.stack([U[None,:,0]*c[:,None]-U[None,:,1]*s[:,None],U[None,:,0]*s[:,None]+U[None,:,1]*c[:,None],np.broadcast_to(U[None,:,2],(n,4))],2)*s_[:,None,None]; fr=[(B+O[min(f+39,len(O)-1)][:,None,:]).reshape(-1,3) for f in TT]; o=K.mesh(nm,fr[0],[tuple(v+4*j for v in t) for j in range(n) for t in F4],gr,False); K.anim(o,fr)
    cloud('g0',grains(0,3500,1),1); cloud('g1',grains(1,6500,2),2); cloud('g2',skirt(4200,3),3); g=np.random.default_rng(8)
    n=420; th=g.uniform(0,6.28,n); L=[]      # single grains lying on the tray round the feet of the piles
    for f in TT:
        P=np.full((n,3),-9.)
        for m,(x,Rf) in enumerate(((PILES[0][0],rad(0,f)),(PILES[1][0],rad(1,f)),(X3,(r0+column(f)[0]/TA) if f>U0 else 0))):
            k=slice(m*140,m*140+140); r=Rf+np.random.default_rng(m).exponential(.045,140); P[k]=np.c_[x+r*np.cos(th[k]),r*np.sin(th[k]),np.full(140,ZT+.006 if Rf>.05 else -9.)]
        L.append(P)
    Lq=np.array(L); cloud('g3',np.concatenate([Lq]) if K.F0==-39 else np.concatenate([np.repeat(Lq[:1],max(0,K.F0+39),0),Lq]),9)
    # the tube on its cord
    T=K.lathe('tube',tight([(r0+.004,0),(r0+.035,0),(r0+.035,1.22),(r0+.004,1.22),(r0+.004,0)]),br,(0,0,0),128); bail=K.tube('bail',[((r0+.02)*math.cos(u),0,1.16+.42*math.sin(u)) for u in np.linspace(0,math.pi,40)],.022,st,10); K.box('arm3',(.14,1.75,.12),(X3,.80,ZB+.10),br,.02); K.lathe('pulley',[(.10,-.035),(.075,-.012),(.075,.012),(.10,.035)],st,(X3,-.06,ZB+.12),40,(0,math.pi/2,0))
    for f in TT:
        for o in(T,bail): o.location=(X3,0,ZT+tube_z(f)+.002); o.keyframe_insert('location',frame=f)
    K.tube('cord',np.array([[(X3,0,ZT+tube_z(f)+1.58+(ZB+.12-ZT-tube_z(f)-1.58)*u) for u in np.linspace(0,1,6)] for f in TT]),.014,co,8)
def faces(G_,shot): watch(G_,100,True)
if __name__=='__main__':
    print('sand in the hoppers up to',[round(left(i,0),2) for i in(0,1)],'of',HH,'; tube filled to',round(H0,2)); print([(f,round(rad(0,f),2),round(rad(1,f),2),tuple(round(float(q),2) for q in column(f)),round(tube_z(f),2)) for f in(20,40,80,150,170,200,220,236,270)])
    r=np.linspace(0,1.6,4000); print('volume kept',[round(float((2*r*col_h(f,r)).sum()*(r[1]-r[0])/V3),3) for f in(100,190,210,240)],'edge step',[round(float(col_h(f,np.array([r0-1e-3]))[0]-column(f)[0]),2) for f in(190,220,236)])
