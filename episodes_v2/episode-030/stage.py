"""Ep 30: two toothpick frames with soft joints. Bob stands on plain squares, Luna on squares with one diagonal each. His folds. Solved as a leaning linkage, shown SLOW times slower. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); import props; from props import Kit,smooth as sm,rot
BOOKS=[]; DESK_Z=0.; TOP=0.; LS=1.50; RJ=.115; X0=1.42; SLOW=5.; T0=16; ROOF=.05; HS=LS+2*RJ      # stick between joint centres 6 cm
def solve():
    """lean angle q of the uprights: q'' = (g/h) sin q - joint friction - damping; stops when the roof meets the desk joints"""
    h=LS*.04; g=9.81; q=math.radians(1.5); w=0.; A=[]; dt=1/30/SLOW; end=math.acos(2*RJ/LS)
    for f in range(-39,200):
        A.append(q)
        if f<T0: continue
        for _ in range(40):
            a=g/h*math.sin(q)-2.2*w-.6*(1 if w>0 else 0); w+=a*dt/40; q+=w*dt/40
            if q>=end: q=end; w=-.12*w if abs(w)>.6 else 0.
    return np.array(A),end
Q_,END=solve(); ang=lambda s,f:float(Q_[0]) if s=='H' else (END if s=='E' else float(Q_[int(min(max(f+39,0),len(Q_)-1))])); FALL=int(np.argmax(Q_>=END*.999))-39
def top(s,f): q=ang(s,f); return LS*math.sin(q),LS*(math.cos(q)-1)
who=dict(Bob=('ep005:K',(X0-.05,.0,HS+ROOF,-35),0),Luna=('ep009:U',(-X0,.0,HS+ROOF,30),0)); bn=((-1.2,-6.4,3.8),(0,-.2,1.6),300)
def ca(s):
    b=top(s,-39) if s!='H' else top('H',0)
    return lambda f:(top(s,f)[0],0,top(s,f)[1],0)
SHOTS={s:dict(N=n,who=['Bob','Luna'],cast=who,carry=dict(Bob=ca(s)),bounce=bn) for s,n in(('H',130),('T',150),('E',130))}
def stick(m=16,n=40):
    z=np.linspace(-1,1,n); r=.036*np.minimum(1,(1-np.abs(z))*9+.22); a=np.linspace(0,2*np.pi,m,endpoint=False); V=np.array([(R*math.cos(q),R*math.sin(q),t) for t,R in zip(z,r) for q in a]); F=[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(n-1) for j in range(m)]+[tuple(range(m))[::-1],tuple(range((n-1)*m,n*m))]; return V,F
def set_(G):
    K=Kit(G); bpy=K.bpy; shot=G['shot']; K.park(); wd=K.wood('toothpick',(.66,.44,.22),(.82,.63,.38),axis=2,rough=.6,scale=2.); ma=K.mat('marshmallow',(.86,.82,.80),rough=.8,sss=.35,sssr=(.12,.09,.08),bump=(16,.10)); dg=K.mat('diagonal',(.55,.05,.03),rough=.55); cd=K.mat('card',(.72,.66,.52),rough=.8)
    SV,SF=stick(); D=.62
    def link(name,A,B,m):
        """stick between two moving joint centres"""
        fr=[]
        for f in range(K.F0,K.F0+K.T):
            a,b=np.array(A(f)),np.array(B(f)); d=b-a; L=np.linalg.norm(d); u=d/L; v=np.cross(u,[0,1,0] if abs(u[1])<.9 else [1,0,0]); v/=np.linalg.norm(v); w=np.cross(u,v); fr.append((a+b)/2+SV[:,:1]*v+SV[:,1:2]*w+SV[:,2:]*u*(L/2+.05))
        o=K.mesh(name,fr[0],SF,m); K.anim(o,fr)
    rng=np.random.default_rng(30)
    for tag,sx,mv in(('P',X0,True),('T',-X0,False)):
        S_=lambda f,mv=mv:top(shot,f) if mv else (0.,0.); J={}
        for i in(-1,1):
            for j in(-1,1):
                for k in(0,1): J[i,j,k]=(lambda f,i=i,j=j,k=k,sx=sx,S_=S_:(sx+i*LS/2+k*S_(f)[0],j*D,RJ+k*(LS+S_(f)[1])))
        for (i,j,k),fn in J.items():
            sc=rng.uniform(.95,1.05,3)*[1,1,.92]; o=K.lathe(f'joint{tag}{i}{j}{k}',[(0,-RJ)]+[(RJ*(max(0,1-abs(z)**3.2))**(1/3.2),RJ*z) for z in np.linspace(-.98,.98,18)]+[(0,RJ)],ma,(0,0,0),28); o.scale=sc
            for f in range(K.F0,K.F0+K.T,1 if mv and k and shot=='T' else 400): o.location=fn(f); o.keyframe_insert('location',frame=f)
        for k in(0,1):
            for j in(-1,1): link(f'rail{tag}x{j}{k}',J[-1,j,k],J[1,j,k],wd)
            for i in(-1,1): link(f'rail{tag}y{i}{k}',J[i,-1,k],J[i,1,k],wd)
        for i in(-1,1):
            for j in(-1,1): link(f'post{tag}{i}{j}',J[i,j,0],J[i,j,1],wd)
        if not mv:
            for j in(-1,1): link(f'diag{j}',J[-j,j,0],J[j,j,1],dg)
        o=K.box(f'roof{tag}',(LS+.30,2*D+.30,ROOF),(0,0,0),cd,.008); 
        for f in range(K.F0,K.F0+K.T): a=S_(f); o.location=(sx+a[0],0,HS+ROOF/2+a[1]-.004); o.keyframe_insert('location',frame=f)
    print('FALL real s',round((FALL-T0)/30/SLOW,3),'frame',FALL,'end lean deg',round(math.degrees(END)),'moved',round(top('E',0)[0]*4,1),'cm')
def faces(G,shot):
    face,eyes,blink=G['face'],G['eyes'],G['blink']; w=lambda *a:list(a); T=shot=='T'; e=shot=='E'
    face('Bob',dict(browInnerUp=w((1,.2),(T0+10,.4),(T0+30,1. if T else .3),(130,.7)),eyeWide=w((1,.1),(T0+10,.2),(T0+26,1. if T else .2),(110,.4)),jawOpen=w((1,.02),(T0+12,.05),(T0+30,.45 if T else .05),(110,.10)),mouthSmile=w((1,.4),(T0+16,.0 if T else .4),(110,.0 if T else .4),(140,.4)),eyeBlink=blink([10,100,128])))
    face('Luna',dict(browInnerUp=w((1,.2),(46,.6),(108,.4)),eyeWide=w((1,.1),(46,.4),(90,.2)),mouthSmile=w((1,.4),(50,.5),(100,1.)),eyeBlink=blink([12,62,98,133])))
