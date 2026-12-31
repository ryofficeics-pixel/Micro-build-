"""Ep 147: Bob wants a bottle of tap water. Close to the spout the water is wider than the bottle neck and sprays him; Luna sees it, he lets the bottle down on a rope, and the same water slips in.
Scenes: R rain (bottle high, Bob ducks), C cold (Bob shivers, Luna signals), H haul (he lets the rope out), P proud (bottle low, filling). Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,tight
BOOKS=[]; DESK_Z=0.; TOP=0.
SLOW=8.; G_=245/(30*SLOW)**2; V0=9./(30*SLOW); R0=.235; ZS=4.05                       # gravity and starting speed per frame (8 times slower), stream radius at the spout, spout height
vel=lambda d:math.sqrt(V0*V0+2*G_*max(d,0)); rad=lambda d:R0*math.sqrt(V0/vel(d)); Q=math.pi*R0**2*V0
HB,RN,RB=1.76,.130,.60; LOW,HIGH=.22,1.99                                               # bottle height, inside of the neck, body; height of the shelf it stands on
mouth=lambda z:ZS+.05-(z+HB)                                                            # fall from the spout to the bottle mouth
RX,RY,PZ,RZ,PR=1.50,.10,4.55,1.04,.15                                                    # rail x, rope y, upper pulley z, height of the level rope, pulley radius
NS=dict(R=170,C=130,H=185,P=150)
pi=math.pi; fl=lambda f,x,y:(0.,np.array([0,0,1.]))
TAKES=dict(
 R=dict(N=NS['R'],cast=dict(Bob=dict(clip='duck1',start=lambda i:88+max(0,i)*.62,x=.30,y=-1.05,stand0=(.30,-1.05),aim=-105,floor=fl,neck=.5,hips=1,lift=lambda f:27*(1-sm(30,58,f)),keys=lambda f:(-6,8*(1-sm(30,58,f)),0)),
                            Luna=dict(clip='point1',start=lambda i:40+max(0,i)*.5,x=-2.05,y=-.75,stand=(-2.05,-.75),aim=-35,wide=6,floor=fl,neck=.3,keys=lambda f:(6,14,0)))),
 C=dict(N=NS['C'],cast=dict(Bob=dict(clip='cold1',start=lambda i:60+max(0,i)*1.,lift=8,hips=1,chest=18,x=1.05,y=-1.75,stand=(1.05,-1.75),aim=-105,floor=fl,neck=.3,keys=lambda f:(-10*sm(60,85,f),14,0)),
                            Luna=dict(clip='point1',start=lambda i:255+max(0,i)*.9,x=-1.75,y=-1.2,stand=(-1.75,-1.2),aim=-40,floor=fl))),
 H=dict(N=NS['H'],cast=dict(Bob=dict(clip='pull1',start=lambda i:258-min(max(0,i-16),150)*.98,x=4.6,y=RY,heading=pi,face=(-1,0,0),floor=fl,curl=(62,74,52),lift=68,hips=1,keys=lambda f:(0,-34,0),haul=dict(y=RY,z=RZ,ahead=.50,gap=.24)),
                            Luna=dict(clip='point1',start=lambda i:560+max(0,i)*.9,x=-1.9,y=-.9,stand=(-1.9,-.9),aim=-20,floor=fl))),
 P=dict(N=NS['P'],cast=dict(Bob=dict(clip='cheer1',start=lambda i:112+max(0,i)*.9,chest=12,x=1.75,y=-1.1,stand=(1.75,-1.1),aim=-130,floor=fl),
                            Luna=dict(clip='point1',start=lambda i:36+max(0,i)*.6,x=-1.55,y=-1.05,stand=(-1.55,-1.05),aim=-50,floor=fl))))
bn=((-1.2,-6.4,4.0),(0,-.2,2.0),320)
SHOTS={s:dict(N=NS[s],who=['Bob','Luna'],bounce=bn) for s in TAKES}
IN=[(0,.13),(RB-.10,.13),(RB-.055,.19),(RB-.055,1.02),(RB-.10,1.14),(.33,1.27),(.18,1.36),(RN,1.44),(RN,HB)]      # inside of the bottle, bottom to mouth
OUT_=[(0,0),(RB-.07,0),(RB-.01,.05),(RB,.12),(RB,1.03),(RB-.045,1.17),(.37,1.31),(.235,1.40),(.185,1.47),(.185,HB-.12),(.22,HB-.10),(.22,HB-.015),(.20,HB)]
LEVEL=dict(R=(.02,.0010),C=(.16,.0008),H=(.24,.0012),P=(.45,Q/(pi*(RB-.055)**2)))            # water depth at the start of each scene and rise per frame (P: all of the stream goes in)
def paths(K,shot):
    """height of the shelf on every frame F0.. ; in H it comes down exactly as far as Bob's fist goes forward"""
    T=K.T
    if shot in 'RC': return np.full(T,HIGH),None
    if shot=='P': return np.full(T,LOW),None
    hx=np.asarray(K.G['PF']['haul_x'],float); lead=T-len(hx); hx=np.r_[np.full(lead,hx[0]),hx]; return LOW+(hx-hx[-1]),hx
def spill(z): return min(1.,max(0,(rad(mouth(z))-RN-.002)/.045))                       # share of the water that is too wide for the neck
def drops(K,zs,bob,m,slots=190,rate=2.3,seed=3):
    """water thrown off the rim: every drop flies under gravity, bounces once off the shelf, the desk or Bob, then is gone"""
    T=K.T; g=np.random.default_rng(seed); free=np.full(slots,-90); C=np.zeros((T,slots,3)); S=np.zeros((T,slots)); D=np.tile([0,0,1.],(T,slots,1)); n=0
    for b in np.arange(-70,T-1,1/rate):
        if g.uniform()>spill(zs[max(0,int(b))])**.6: continue
        k=int(np.argmin(free));
        if free[k]>b-2: continue
        a=g.uniform(0,2*pi); z0=zs[max(0,int(b))]+HB; r0=.26; p=np.array([r0*math.cos(a),r0*math.sin(a),z0+.10]); h=g.uniform(.010,.050); v=np.array([h*math.cos(a),h*math.sin(a),g.uniform(-.004,.045)]); s=g.uniform(.020,.046); hit=0; age=0; f=int(math.ceil(b)); prev=max(0,f-1)
        path=[]
        while hit<2 and f<T and age<200:
            v[2]-=G_; p=p+v; age+=1; t=max(0,f); zb=zs[t]; h_=bob[t] if bob is not None else None; top=None
            if p[2]<.02: top=.02
            elif abs(p[0]-.05)<.62 and abs(p[1])<.56 and zb-.1<p[2]<zb+.015 and v[2]<0: top=zb+.015
            elif h_ is not None and np.hypot(p[0]-h_[0],p[1]-h_[1])<.20+.12*(p[2]<h_[2]-.15) and p[2]<h_[2]+.27: top=p[2]
            elif np.hypot(p[0],p[1])<RB and zb<p[2]<zb+1.15: top=p[2]; 
            if top is not None:
                hit+=1; p[2]=top; q=g.uniform(0,2*pi); w=g.uniform(.008,.022); v=np.array([w*math.cos(q),w*math.sin(q),g.uniform(.018,.040)]); s*=.55
            if f>=0: path.append((f,p.copy(),v.copy(),s if hit<2 else 0))
            f+=1
        if not path: continue
        i0,i1=path[0][0],path[-1][0]; C[free[k]+1 if free[k]>=0 else 0:i0,k]=path[0][1]
        for f_,p_,v_,s_ in path: C[f_,k]=p_; S[f_,k]=s_; D[f_,k]=v_
        if i0>0: S[i0-1,k]=0
        C[i1+1:,k]=path[-1][1]; free[k]=i1+1; n+=1
    fi=(1+5**.5)/2; U=[]                                                     # one round drop: subdivided octahedron
    import itertools
    V=[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]; F=[(0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5)]
    for _ in range(2):
        mid={}; F2=[]
        def md(a,b):
            q=(min(a,b),max(a,b))
            if q not in mid: w=np.array(V[a])+np.array(V[b]); V.append(tuple(w/np.linalg.norm(w))); mid[q]=len(V)-1
            return mid[q]
        for a,b,c in F: x,y,z=md(a,b),md(b,c),md(c,a); F2+=[(a,x,z),(x,b,y),(z,y,c),(x,y,z)]
        F=F2
    U=np.array(V); nv=len(U); u=D/(np.linalg.norm(D,axis=2)[...,None]+1e-9); st=1+np.minimum(.9,np.linalg.norm(D,axis=2)*4.)       # fast drops are a little longer than wide
    X=U[None,None]*S[...,None,None]; al=(U[None,None]*u[:,:,None]).sum(-1,keepdims=True)*S[...,None,None]*u[:,:,None]; X=X+al*(st-1)[...,None,None]+C[:,:,None]
    o=K.mesh('drops',X[0].reshape(-1,3),[(k*nv+a,k*nv+b,k*nv+c) for k in range(slots) for a,b,c in F],m); K.anim(o,X.reshape(T,-1,3)); o.visible_shadow=False; print('DROPS',n,'in the air',int((S>0).sum(1).mean()))
def set_(G):
    K=Kit(G); shot=G['shot']; K.park(); T=K.T; TT=range(K.F0,K.F0+T); zs,hx=paths(K,shot); L0,LR=LEVEL[shot]; ix=lambda f:int(min(max(f-K.F0,0),T-1))
    wa=K.mat('water',(.80,.93,1.),rough=0,trans=1,ior=1.333); gl=K.mat('glass',(.96,.99,.975),rough=0,trans=1,ior=1.47); br=K.mat('brass',(.80,.56,.20),rough=.17,metal=1); re=K.mat('red',(.78,.05,.03),rough=.25,coat=.6); wd=K.wood('post',(.45,.27,.13),(.70,.48,.27),axis=2,rough=.5); wf=K.wood('foot',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); st=K.mat('steel',(.55,.56,.58),rough=.25,metal=1)
    # tap
    a=np.linspace(0,pi/2,20); P=np.r_[[(0,1.95,ZS+.62),(0,1.2,ZS+.62),(0,.6,ZS+.62)],np.c_[0*a,.42-.42*np.sin(a),ZS+.20+.42*np.cos(a)],[(0,0,ZS+.12)]]; K.tube('pipe',P,.20,br,40); K.lathe('spout',[(.20,.22),(.30,.20),(.31,.02),(.30,0),(.245,0),(.235,.02),(.235,.18)],br,(0,0,ZS)); K.cyl('valve',.27,.40,(0,.95,ZS+.62),br,(pi/2,0,0),.03); K.cyl('stem',.06,.34,(0,.95,ZS+.98),br,None,.01,24)
    K.lathe('knob',[(0,.10),(.10,.10),(.12,.05),(.10,-.06),(0,-.08)],br,(0,.95,ZS+1.17),40); [K.cyl(f'knoba{i}',.045,.62,(0,.95,ZS+1.17),re,(pi/2,0,i*pi/2+.5),.02,24) for i in(0,1)]
    K.box('tpost',(.34,.34,ZS+1.0),(0,2.05,(ZS+1.0)/2),wd,.03); K.box('tfoot',(1.7,1.3,.16),(0,2.05,.08),wf,.03); K.cyl('flange',.34,.08,(0,1.86,ZS+.62),br,(pi/2,0,0),.02)
    # hoist: rail, shelf on a sliding clamp, two pulleys
    K.box('rail',(.20,.20,PZ+.15),(RX,.42,(PZ+.15)/2),wd,.02); K.box('railfoot',(1.0,1.3,.14),(RX+.18,.42,.07),wf,.03); up=(RX+PR+.02,RY,PZ); lo=(RX+3*PR+.02,RY,RZ+PR)
    K.box('arm_',(.62,.12,.12),(RX+.18,.30,PZ),wd,.02); K.box('arm2',(.12,.62,.12),(lo[0],.42,lo[2]),wd,.02); K.box('stand2',(.12,.12,lo[2]+.05),(lo[0],.66,(lo[2]+.05)/2),wd,.02)
    sh=K.box('shelf',(1.12,1.06,.09),(0,0,0),wf,.03); cl=K.box('clamp',(.42,.42,.34),(0,0,0),wf,.04); eye=K.tube('eye',np.c_[.055*np.cos(np.linspace(0,2*pi,33)),0*np.linspace(0,1,33),.055*np.sin(np.linspace(0,2*pi,33))],.014,st,10); bar=K.box('bar',(.62,.16,.09),(0,0,0),wf,.02)
    K.key(sh,lambda f:((.02,0,zs[ix(f)]-.045),None)); K.key(bar,lambda f:((.90,.30,zs[ix(f)]-.10),None)); K.key(cl,lambda f:((RX,.36,zs[ix(f)]-.10),None)); K.key(eye,lambda f:((RX,RY,zs[ix(f)]+.12),None))
    # bottle and what is in it
    o=K.lathe('bottle',tight([*OUT_,(.150,HB+.004),*IN[::-1]]),gl); o.visible_shadow=False; K.key(o,lambda f:((0,0,zs[ix(f)]),None))
    seg=64; b=np.linspace(0,2*pi,seg,endpoint=False); iz=np.array([q[1] for q in IN[1:]]); ir=np.array([q[0] for q in IN[1:]]); ri=lambda z:np.interp(z,iz,ir)+.003; lv=lambda f:min(1.16,.13+L0+LR*max(0,f)); fr=[]
    for f in TT:
        h=lv(f); zz=np.linspace(.128,h,14); V=[(0*q,0*q,.128) for q in b]; V+=[(ri(z)*math.cos(q),ri(z)*math.sin(q),z) for z in zz for q in b]; amp=.030 if shot=='P' else .012
        for r in (ri(h)-.03)*np.linspace(1,0,12): V+=[(r*math.cos(q),r*math.sin(q),h-.012+amp*math.exp(-2.2*r)*math.sin(13*r-.75*f)+.006*math.sin(3*q+.3*f)*r) for q in b]
        fr.append(np.array(V)+[0,0,zs[ix(f)]])
    k=len(fr[0])//seg; o=K.mesh('bottlewater',fr[0],[(i*seg+j,i*seg+(j+1)%seg,(i+1)*seg+(j+1)%seg,(i+1)*seg+j) for i in range(k-1) for j in range(seg)],wa); o.visible_shadow=False; K.anim(o,fr)
    # stream from the spout, through the neck, to the water in the bottle
    n,k=130,40; q=np.linspace(0,2*pi,k,endpoint=False); fr=[]
    for f in TT:
        z_=zs[ix(f)]; zm=z_+HB; L=ZS+.05-(z_+lv(f)-.03); s_=spill(z_); V=[]
        for i in range(n):
            d=L*i/(n-1); z=ZS+.05-d; r=rad(d)*(1+.012*math.sin(9*d-.9*f)*min(1,d)); lim=RN-.012
            if z<zm+.10: t=sm(zm+.10,zm-.04,z) if z>zm-.04 else 1.; r=r*(1-t)+min(r,lim)*t
            if s_>0 and z<zm-.05: r*=1-.10*s_*(.5+.5*math.sin(17*z-1.1*f))
            r*=1+.45*math.exp(-(L-d)/.045); V+=[(r*math.cos(c)*(1+.03*math.sin(3*c+5*d-.5*f)),r*math.sin(c),z) for c in q]
        fr.append(np.array(V))
    o=K.mesh('stream',fr[0],[(i*k+j,(i+1)*k+j,(i+1)*k+(j+1)%k,i*k+(j+1)%k) for i in range(n-1) for j in range(k)],wa); K.anim(o,fr); o.visible_shadow=False
    if shot!='P':      # sheet of water thrown off the rim, torn at its edge
        m,k=16,96; q=np.linspace(0,2*pi,k,endpoint=False); g=np.random.default_rng(5); ph=g.uniform(0,6.28,8); w8=g.integers(3,17,8); sp=g.uniform(.25,.8,8)*g.choice([-1,1],8); fr=[]
        for f in TT:
            z_=zs[ix(f)]; s_=spill(z_); zm=z_+HB; rs=rad(mouth(z_)); e=sum(np.sin(w8[i]*q+ph[i]+sp[i]*f*.5) for i in range(8))/8; R_=s_*(.24+.17*e); V=[]
            for side in(0,1):
                for j in range(m):
                    u=(j if side==0 else m-1-j)/(m-1); t=.020*(1-u)**.6+.004; r=rs*.86+u*R_; z=zm+.03+.20*u*s_-(.34+.10*e)*u*u*s_+(t if side==0 else 0)
                    if s_<=0: r=0*q+rs*.5; z=0*q+zm-.1
                    V+=list(np.c_[r*np.cos(q),r*np.sin(q),z+0*q])
            fr.append(np.array(V))
        o=K.mesh('sheet',fr[0],[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(2*m-1) for j in range(k)],wa); K.anim(o,fr); o.visible_shadow=False
        bob=K.joint('Bob','head'); drops(K,zs,bob,wa)
        if shot=='C':      # it still drips from the brim of his hat
            wet=K.mat('water2',(.80,.93,1.),rough=0,trans=1,ior=1.333)
            for i in range(9):
                t0=-10+i*17; an=.9*math.sin(i*2.4); d=K.lathe(f'drip{i}',[(.020*math.sin(v),-.020*math.cos(v)*(1.25 if v>pi/2 else 1)) for v in np.linspace(0,pi,16)],wet,n=20); d.visible_shadow=False
                def pos(f,t0=t0,an=an):
                    h=bob[ix(min(max(f,K.F0),t0+7))]; t=f-t0-7; a_=math.radians(-105)+an; z=h[2]+.115-(G_*.5*t*t if t>0 else 0); return ((h[0]+.235*math.cos(a_),h[1]+.235*math.sin(a_),z) if f>=t0 and z>0 else (h[0],h[1],h[2]+.1)),None
                K.key(d,pos)
    # wet desk
    g=np.random.default_rng(9); q=np.linspace(0,2*pi,120,endpoint=False); e=sum(np.sin(w*q+p_)/w for w,p_ in zip((2,3,5,7,11),g.uniform(0,6.28,5))); R=1.25+.22*e; V=[]
    for u,h in((1,.0),(.985,.010),(.95,.018),(.8,.022),(.4,.022),(.01,.022)): V+=list(np.c_[u*R*np.cos(q)-.05,.75*u*R*np.sin(q)-.15,0*q+h])
    o=K.mesh('puddle',V,[(i*120+j,i*120+(j+1)%120,(i+1)*120+(j+1)%120,(i+1)*120+j) for i in range(5) for j in range(120)],wa); o.visible_shadow=False
    # rope: from the clamp over the upper pulley, down, round the lower one, level to Bob's fists, slack behind him. Its points belong to the rope, so the stripes travel with it
    xe=lambda f:zs[ix(f)]+.17; ax=lo[0]
    def line(f):
        arc=lambda c,a0,a1,nn=22:[(c[0]+PR*math.cos(t),RY,c[2]+PR*math.sin(t)) for t in np.linspace(a0,a1,nn)]; W=[(RX+.02,RY,xe(f))]+arc(up,pi,0)+arc(lo,pi,1.5*pi)
        if shot=='H': fa,fb=K.fist('Bob','l')[ix(f)],K.fist('Bob','r')[ix(f)]; W+=[tuple(fa),tuple(fb)]; tail=fb
        else: tail=np.array([ax+.55,RY,.03]); W=W[:-22]+arc(lo,pi,1.25*pi,12)+[(ax+.10,RY,.50),(ax+.25,RY,.12),tuple(tail)]
        hx_=(hx[ix(f)]-hx[-1]) if hx is not None else (HIGH-LOW if shot in 'RC' else 0.); lead=[]
        if shot=='H': lead=[(tail[0]+.10,RY+.02,tail[2]-.16),(tail[0]+.17,RY-.02,tail[2]*.45),(tail[0]+.28,RY-.10,.06),(tail[0]+.55,RY-.25,.03)]
        W+=lead; e_=np.array(W[-1]); W+=[(e_[0]+.35*i+0*i,e_[1]+.16*math.sin(i*1.25),.03) for i in range(1,10)]
        W=np.array(W,float); return W
    N_=520; tot=9.6; fr=[]
    for f in TT:
        W=line(f); s_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(W,axis=0),axis=1))]; u=np.linspace(0,min(tot,s_[-1]),N_); X=np.stack([np.interp(u,s_,W[:,i]) for i in range(3)],1); fr.append(X)
    fr=np.array(fr); from scipy.ndimage import gaussian_filter1d as gf; fr=np.concatenate([fr[:,:1],gf(fr,2.,axis=1,mode='nearest')[:,1:-1],fr[:,-1:]],1); r1=K.mat('cord',(.82,.78,.70),rough=.85,bump=(60,.4)); r2=K.mat('cordr',(.70,.06,.04),rough=.85); o=K.tube('Bob_rope' if shot=='H' else 'rope',fr if shot=='H' else fr[0],.021,r1,9); o.data.materials.append(r2)
    for p in o.data.polygons: p.material_index=1 if (p.index//9)%26<5 else 0
    for nm,c,sg in(('pulleyup',up,-1),('pulleylow',lo,1)):
        w=K.lathe(nm,[(0,-.05),(PR+.03,-.05),(PR+.03,-.035),(PR-.022,-.012),(PR-.022,.012),(PR+.03,.035),(PR+.03,.05),(0,.05)],br,c,56,(pi/2,0,0)); [setattr(K.cyl(nm+f'h{i}',.026,.112,(.085*math.cos(i*pi*2/3),.085*math.sin(i*pi*2/3),0),st,None,.004,18),'parent',w) for i in range(3)]; K.cyl(nm+'ax',.03,.36,(c[0],c[1]+.10,c[2]),st,(pi/2,0,0),.005,20)
        if shot=='H': K.key(w,lambda f,sg=sg:(c,(pi/2,sg*(hx[ix(f)]-hx[0])/PR,0)))
    print('SHELF',round(float(zs[0]),2),'->',round(float(zs[-1]),2),'spill',round(spill(zs[0]),2),'->',round(spill(zs[-1]),2))
def faces(G,shot):
    face,b=G['face'],G['blink']; w=lambda *a:list(a); N=NS[shot]
    if shot=='R':
        face('Bob',dict(browInnerUp=w((1,.4),(30,.6),(52,.9)),eyeWide=w((1,.2),(30,.4),(50,.0)),eyeSquint=w((40,0),(58,.9)),mouthPress=w((40,0),(60,.8)),jawOpen=w((1,.05),(36,.22),(56,.0)),eyeBlink=b([14])+[(48,0),(56,.95),(N,.95)]))
        face('Luna',dict(browInnerUp=w((1,.3),(50,.8),(N,.6)),eyeWide=w((1,.1),(50,.4),(N,.2)),jawOpen=w((40,.0),(54,.18),(100,.05)),mouthSmile=w((60,.0),(130,.5)),eyeBlink=b([20,72,124])))
    elif shot=='C':
        face('Bob',dict(browInnerUp=w((1,.9),(N,.8)),browDownLeft=w((1,.2),(60,.5),(N,.3)),mouthFrown=w((1,.7),(70,.9),(N,.6)),mouthPress=w((1,.5),(N,.4)),eyeSquint=w((1,.5),(N,.35)),eyeBlink=b([9,31,64,69,104])))
        face('Luna',dict(browOuterUpLeft=w((1,.2),(24,.7)),browOuterUpRight=w((1,.2),(24,.7)),eyeWide=w((1,.1),(24,.3)),mouthSmile=w((1,.3),(30,.9),(N,.8)),jawOpen=w((10,.0),(24,.15),(44,.05),(60,.14),(80,.03)),eyeBlink=b([16,52,98])))
    elif shot=='H':
        face('Bob',dict(browDownLeft=w((1,.4),(N,.2)),browDownRight=w((1,.4),(N,.2)),eyeSquint=w((1,.4),(N,.2)),mouthPress=w((1,.7),(120,.5),(N,.0)),cheekPuff=w((1,.4),(60,.2),(N,0)),mouthSmile=w((100,.0),(N,.7)),eyeBlink=b([22,71,128])))
        face('Luna',dict(mouthSmile=w((1,.5),(N,.9)),jawOpen=w((1,.05),(20,.18),(40,.04),(80,.16),(100,.04)),browOuterUpLeft=w((1,.4),(N,.5)),eyeBlink=b([30,88,140])))
    else:
        face('Bob',dict(mouthSmile=w((1,.9),(N,1.)),jawOpen=w((1,.3),(30,.45),(60,.2),(90,.42),(N,.25)),eyeSquint=w((1,.5),(N,.6)),browInnerUp=w((1,.4),(N,.4)),eyeBlink=b([26,74,121])))
        face('Luna',dict(mouthSmile=w((1,.9),(N,1.)),jawOpen=w((1,.15),(40,.35),(80,.1),(110,.3)),eyeSquint=w((1,.4),(N,.5)),eyeBlink=b([18,60,110])))
if __name__=='__main__':
    for n,z in(('high',HIGH),('low',LOW)): d=mouth(z); print(n,'fall cm',round(d*4,1),'speed m/s',round(vel(d)*30*SLOW*.04,2),'times',round(vel(d)/V0,2),'stream mm',round(80*rad(d),1),'neck mm',round(80*RN,1),'spill',round(spill(z),2))
    print('fills in frames',round(1.0*pi*.545**2/Q))
