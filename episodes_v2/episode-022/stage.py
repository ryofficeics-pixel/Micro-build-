"""Ep 22: pepper on water; a soapy finger-tip (here a soapy cotton bud) touches the middle and the pepper runs to the rim. Bob and Luna stand on the rim plank. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); import props; from props import Kit,smooth as sm
BOOKS=[]; DESK_Z=0.; TOP=0.; RI=2.45; ZW=.62; T0=40      # inner radius at the water, water height, frame of the touch
bn=((-1.2,-6.,3.4),(0,-.2,1.),300)
who=dict(Bob=('ep005:K',(2.95,-1.15,0,140),0),Luna=('ep009:U',(-2.85,-1.25,0,40),0))
SHOTS=dict(H=dict(N=130,who=['Bob','Luna'],cast=who,bounce=bn),T=dict(N=130,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G):
    K=Kit(G); bpy=K.bpy; shot=G['shot']; K.park(); gz=K.mat('glaze',(.80,.78,.72),rough=.12,coat=.6); bl=K.mat('glazeblue',(.05,.16,.38),rough=.12,coat=.6); wt=K.mat('water',(.90,.975,1),rough=0,trans=1,ior=1.333); pp=K.mat('pepper',(.030,.020,.013),rough=.85); pb=K.mat('pepperb',(.16,.10,.055),rough=.85); so=K.mat('soap',(.10,.52,.22),rough=.08,trans=.55,ior=1.4,coat=.5); ct=K.mat('cotton',(.90,.88,.84),rough=.95,sss=.2,sssr=(.4,.35,.3)); st=K.mat('stick',(.80,.80,.78),rough=.5)
    K.lathe('dish',[(0,.10),(1.5,.10),(2.1,.22),(2.42,.50),(2.56,.80),(2.66,.98),(2.72,1.0),(2.76,.97),(2.70,.84),(2.55,.44),(2.2,.10),(1.75,.02),(1.70,0),(1.55,0),(1.50,.04),(0,.05)],gz)
    for r,z in((2.585,.86),(2.52,.72)): K.tube(f'band{r}',[(r*math.cos(a),r*math.sin(a),z) for a in np.linspace(0,2*np.pi,121)],.016,bl,6)
    # water surface: ripple ring runs out from the touch
    n,m=70,120; r=np.linspace(0,2.505,n); a=np.linspace(0,2*np.pi,m,endpoint=False); fr=[]
    for f in range(K.F0,K.F0+K.T):
        t=(f-T0) if shot=='T' else -1; z=np.zeros(n)
        if t>0: q=r-.055*t; z=.030*np.exp(-t/38)*np.cos(q*13)*np.exp(-(q/.42)**2)+.012*np.exp(-t/60)*np.cos(r*9-t*.30)*np.exp(-((r-.03*t)/.8)**2)
        z=z+.05*np.exp((r-2.475)/.06)*.8; fr.append(np.stack([np.outer(r,np.cos(a)),np.outer(r,np.sin(a)),np.repeat(z[:,None],m,1)+ZW],-1).reshape(-1,3))
    F=[(i*m+j,(i+1)*m+j,(i+1)*m+(j+1)%m,i*m+(j+1)%m) for i in range(n-1) for j in range(m)]; prof=[(2.505,ZW-.02),(2.45,.485),(2.13,.195),(1.5,.078),(0,.078)]; base=len(F); V0=[(x*math.cos(q),x*math.sin(q),z) for x,z in prof for q in a]; nn=n*m
    F+=[((n-1)*m+j,nn+j,nn+(j+1)%m,(n-1)*m+(j+1)%m) for j in range(m)]+[(nn+i*m+j,nn+(i+1)*m+j,nn+(i+1)*m+(j+1)%m,nn+i*m+(j+1)%m) for i in range(len(prof)-1) for j in range(m)]
    fr=[np.concatenate([q,V0]) for q in fr]; o=K.mesh('water',fr[0],F,wt); K.anim(o,fr); o.visible_shadow=False
    # pepper: irregular grains floating; film front carries each outward, then packs against the rim
    rng=np.random.default_rng(22); N=1500; R0=2.36*np.sqrt(rng.uniform(.0004,1,N)); A0=rng.uniform(0,2*np.pi,N); sz=rng.uniform(.010,.026,N); rank=np.argsort(np.argsort(R0)); RE=np.sqrt(2.06**2+(2.42**2-2.06**2)*(rank+.5)/N)+rng.normal(0,.015,N); ico=np.array([(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)],float); fc=[(0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5)]
    sh=ico[None]*rng.uniform(.6,1.3,(N,6,1)); rt=rng.uniform(0,6.3,N); c,s=np.cos(rt),np.sin(rt); sh=np.stack([sh[...,0]*c[:,None]-sh[...,1]*s[:,None],sh[...,0]*s[:,None]+sh[...,1]*c[:,None],sh[...,2]*.6],-1)*sz[:,None,None]; seq=[]; rr=R0.copy(); aa=A0.copy()
    for f in range(K.F0,K.F0+K.T):
        t=(f-T0) if shot=='T' else -1
        if t>0:      # surface speed behind the spreading front falls with time; grains stop where they pack
            front=.34*t**.80; on=sm(0,.35,front-R0); sp=.165*np.exp(-t/22)+.012*np.exp(-t/60); rr=np.minimum(RE,rr+on*sp*(1+.25*np.sin(A0*7)))
        dr=.006*np.sin(f*.03+A0*3); P=np.stack([rr*np.cos(aa+dr*.3),rr*np.sin(aa+dr*.3),np.full(N,ZW+.006)],1); seq.append((P[:,None]+sh).reshape(-1,3))
    FF=[tuple(i*6+q for q in t) for i in range(N) for t in fc]; half=N//5; p1=K.mesh('pepper',seq[0],FF,pp); p1.data.materials.append(pb)
    for i,q in enumerate(p1.data.polygons): q.material_index=1 if (i//8)%5==0 else 0
    K.anim(p1,seq)
    if shot=='T':      # soapy cotton bud comes down to the middle, touches, stays
        d=np.array([.42,.25,1.]); d/=np.linalg.norm(d); w=K.M; L=[K.tube('bud_stick',[tuple(d*(.35+u*7)) for u in np.linspace(0,1,6)],.055,st,14)]; u=np.linspace(0,1,14); b=K.lathe('bud_tip',[(0,0)]+[(.125*math.sin(math.pi*min(1,x**.55*.93))**.8+.01,x*.62) for x in u[1:-1]]+[(0,.62)],ct); from mathutils import Vector; qd=Vector((0,0,1)).rotation_difference(Vector(d)); b.data.transform(qd.to_matrix().to_4x4()); g=K.lathe('bud_soap',[(0,-.035)]+[(.137*math.sin(math.pi*min(1,x**.55*.93))**.8+.004,x*.62-.022) for x in u[1:7]]+[(0,.20)],so); g.data.transform(qd.to_matrix().to_4x4()); L+=[b,g]
        for o in L: K.key(o,lambda f:((0,0,ZW+.02+2.6*(1-sm(4,T0,f))+.02*math.sin(f*.11)),(0,0,0)))
def faces(G,shot):
    face,eyes,blink=G['face'],G['eyes'],G['blink']; w=lambda *a:list(a); T=shot=='T'
    face('Bob',dict(browInnerUp=w((1,.3),(T0,.4),(T0+8,1 if T else .5),(108,.6)),eyeWide=w((1,.1),(T0,.2),(T0+6,.9 if T else .3),(108,.3)),jawOpen=w((1,.02),(T0,.03),(T0+8,.34 if T else .05),(100,.10)),mouthSmile=w((1,.2),(T0+30,.4),(120,.8)),eyeBlink=blink([22,74,108])))
    face('Luna',dict(browInnerUp=w((1,.2),(T0+6,.6 if T else .3),(108,.3)),eyeWide=w((1,.1),(T0+6,.4 if T else .15),(90,.2)),mouthSmile=w((1,.4),(50,.5),(100,.95)),eyeBlink=blink([12,62,98])))
