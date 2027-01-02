"""Ep 57: Bob's quail egg lies at the bottom of a glass of water, and his arm is far too short. Luna tips in a bucket of salt, Bob stirs, and the egg comes up to him all by itself.
Scenes: A (Bob reaches and fails), B (salt, stirring, the egg rises, Bob hugs it). Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,idle,smooth as sm,glassware,liquid
BOOKS=[]; DESK_Z=0.; TOP=0.; UP=np.array([0,0,1.]); SLOW=1.5; RG,HG=.86,1.34; FLR=.14; B0=1.16; EA,EB=.38,.29; HB=.32; NS=dict(A=150,B=250); LV=FLR+B0-.022      # glass, water depth, half length and half width of the egg, height of the blocks they stand on
VE=4/3*math.pi*EA*EB*EB*64; VW=math.pi*(RG-.05)**2*B0*64-VE; DE=1.070; SALT=20.; RHO=(VW+SALT)/(VW+SALT/2.16*.55)      # cm3, g/cm3; grams of salt Luna tips in; brine in the end (dissolved salt takes up a good half of its own space)
S0,S1=46,140; dens=lambda f:1+(RHO-1)*sm(S0,S1,f)
EX=.28
def solve(n=NS['B']+45,sub=40):
    z=FLR*4+EB*4; v=0.; dt=1/30/SLOW/sub; O=[]; m=DE*VE; top=LV*4
    for f in range(0,n):
        O.append(z/4)
        for _ in range(sub):
            hh=(EB+.08*sm(0,.8,z/4-FLR-EB))*4; s=min(1,max(0,(top-z+hh)/(2*hh))); s=s*s*(3-2*s); rh=dens(f); F=(rh*s*VE-m)*981-.5*rh*.55*math.pi*EA*EB*16*v*abs(v)*max(s,.1)-16*v; v+=F/(m+.6*rh*VE*s)*dt; z+=v*dt
            if z<(FLR+EB)*4+.02: z=(FLR+EB)*4+.02; v=max(0,-.1*v)
    return np.array(O)
SO=solve(); LIFT=int(np.argmax(SO>SO[0]+.05)); UPF=int(np.argmax(SO>SO.max()-.06)); GRAB=max(UPF+4,186)
fl=lambda f,x,y:(HB,UP); HL=.62; fu=lambda f,x,y:(HL,UP); XB,XL=-1.09,1.16
def egg(shot,f):
    """middle and tilt"""
    if shot=='A': return np.array([EX,.02,SO[0]]),math.pi/2,.3
    f=int(max(0,min(f,len(SO)-1))); u=sm(0,.7,SO[f]-SO[0]); q=sm(GRAB-26,GRAB-2,f); h=sm(GRAB+8,GRAB+34,f); return np.array([EX*(1-q)-.40*q,.02+.05*u*(1-q)*math.sin(f*.09),SO[f]-.05*math.sin(h*math.pi)]),math.pi/2-.35*u*(1-q)-.75*q,.3+.9*u*(1-q)+(-.3)*q
def grab(f,Sm):      # left hand on the rim, the right arm goes down as far as it can, twice
    d=.30*sm(8,26,f)-.14*sm(40,50,f)+.16*sm(56,70,f)-.10*sm(84,92,f)+.10*sm(98,108,f); w=1-sm(118,138,f); return {'l':(np.array([-RG+.02,.30,HG+.035]),(.9,-.15,-.1),(0,0,-1.),w),'r':(np.array([-.64,-.10,1.40-d]),(.50,.05,-.85),(.75,0,.5),w)}
def stick(f):
    """two points of the stirring stick: in his hands, and its lower end"""
    a=2*math.pi*max(0,f-44)/34.; k=sm(40,54,f)*(1-sm(148,160,f)); e=sm(154,176,f); h=np.array([-.60+.06*k*math.cos(a),.06*k*math.sin(a),1.74]); b=np.array([-.36+.20*k*math.cos(a),.22*k*math.sin(a),.20]); return h*(1-e)+np.array([-.50,.62,1.72])*e,b*(1-e)+np.array([-.10,.52,.19])*e
def stir(f,Sm):      # both fists round the stick, later round the egg
    h,b=stick(f); d=(h-b)/np.linalg.norm(h-b); w1=sm(1,8,f)*(1-sm(154,168,f)); w2=sm(GRAB-18,GRAB,f); c,_,_=egg('B',f); O={}
    for s,k in(('l',1),('r',-1)):
        p1=h+d*(.04 if s=='l' else -.17)+np.array([-.02,k*.030,0]); p2=c+np.array([-.04,k*.185,.235]); w=max(w1,w2); t=w2/(w1+w2+1e-9); O[s]=(p1*(1-t)+p2*t,tuple(np.array([.8,-k*.5,.1])*(1-t)+np.array([.85,-k*.15,-.35])*t),tuple(np.array([.5,-k*.8,0])*(1-t)+np.array([.15,-k*.55,-.8])*t),w)
    return O
RK,HK=.36,.70; T0,T1=14,70      # bucket; pours from .. to
def bucket(f):
    """middle, tilt towards the glass"""
    up=1.; q=1.95*sm(8,34,f)*(1-sm(T1+4,T1+26,f)); e=sm(T1+14,T1+40,f); return np.array([.86+.16*e,0,1.60+.34*up-.30*e+.02*math.sin(f*.8)*(T0+14<f<T1)]),q
def pail(f,Sm):
    c,q=bucket(f); w=1-sm(150,172,f); return {s:(c+np.array([0,k*(RK+.012),-.02]),(-math.cos(q*.35),0,math.sin(q*.35)+.15),(0,-k,0),w) for s,k in(('l',-1),('r',1))}      # she faces -x: her left is -y
yw=lambda K_,a:(lambda f:(K_(f)[0]+a,)+tuple(K_(f)[1:]))      # the clips look 35 degrees aside: turn the head back
TAKES=dict(
 A=dict(N=NS['A'],cast=dict(Bob=dict(clip='shrug2',start=lambda i:12+max(0,i)*.3,x=XB,y=0,stand=(XB,0),aim=0,floor=fl,neck=.4,hold=grab,lift=lambda f:-10-17*sm(8,26,f)+9*sm(40,50,f)-10*sm(56,70,f)+22*sm(112,138,f),keys=lambda f:(-42*sm(116,136,f),8+8*sm(10,30,f)-18*sm(116,136,f),0)),
                            Luna=dict(clip='scare2',start=idle(.3),x=XL,y=.10,stand=(XL,.10),aim=185,floor=fu,neck=.4,keys=lambda f:(50*sm(70,125,f),-8+10*sm(116,136,f),0)))),
 B=dict(N=NS['B'],cast=dict(Bob=dict(clip='shrug2',start=lambda i:12+max(0,i)*.25,x=XB,y=0,stand=(XB,0),aim=0,floor=fl,neck=.4,curl=(40,56,36),hold=stir,lift=lambda f:-9-28*sm(GRAB-24,GRAB-4,f)+6*sm(GRAB+8,GRAB+34,f)+1.5*math.sin(2*math.pi*(f-44)/34)*sm(40,54,f)*(1-sm(148,160,f)),keys=lambda f:(0,2+9*sm(30,46,f)-12*sm(GRAB+10,GRAB+34,f),0)),
                            Luna=dict(clip='scare2',start=idle(.2),x=XL,y=.05,stand=(XL,.05),aim=180,floor=fu,neck=.4,hold=pail,lift=lambda f:-4*sm(6,30,f)*(1-sm(T1+10,T1+40,f)),keys=lambda f:(56*sm(110,190,f),6+4*sm(100,130,f)-8*sm(GRAB+10,GRAB+34,f),0)))))
for T_ in TAKES.values():
    for c in T_['cast'].values(): c['keys']=yw(c['keys'],33)
bn=((-1.2,-6.4,4.2),(0,-.2,1.5),300)
SHOTS={s:dict(N=NS[s],who=['Bob','Luna'],bounce=bn) for s in TAKES}
def set_(G):
    K=Kit(G); shot=G['shot']; B=shot=='B'; K.park(); TT=range(K.F0,K.F0+K.T); wt=K.mat('water',(.86,.96,.985),rough=0,trans=1,ior=1.333); sh=K.mat('eggshell',(.82,.70,.52),rough=.5,sss=.12,sssr=(.3,.16,.08),noise=(9.,(.16,.09,.05),1.5)); sa=K.mat('salt',(.94,.94,.94),rough=.6)
    wd=K.wood('block',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); [K.box(f'block{s}',(.84,1.0,h),(s*1.325,.04,h/2),wd,.03) for s,h in((-1,HB),(1,HL))]
    def wave(f,r,a):
        q=.004*math.sin(4*r*math.cos(a)+.12*f)
        if not B:
            for g in(26,70,108): t=f-g; x,y=r*math.cos(a)+.60,r*math.sin(a)+.10; e=math.hypot(x,y); q+=.022*math.exp(-t/16)*math.exp(-1.2*e)*math.sin(11*e-.5*t)*sm(-.3,.3,t*.05-e+.1) if t>0 else 0
        else:
            s=sm(50,80,f)*(1-sm(150,196,f)); w=2*math.pi*(f-44)/34; q+=-.035*s*(1-(r/.8)**2)+.012*s*(r/.8)*math.cos(a-w)+.010*sm(T0+12,T0+20,f)*(1-sm(T1,T1+12,f))*math.exp(-2*math.hypot(r*math.cos(a)-.45,r*math.sin(a)))*math.sin(14*r-.9*f)
        return q
    glassware(K,'glass',(0,0,0),RG,HG); liquid(K,'water',(0,0,0),RG,HG,lambda f:B0,wt,wave=wave)
    q=np.linspace(0,math.pi,64); P=[(EB*math.sin(t)*(1-.144*math.cos(t)),-EA*math.cos(t)) for t in q]; e=K.lathe('egg',P,sh,(0,0,0),80); e.rotation_mode='XYZ'
    for f in TT: c,a,y=egg(shot,f); e.location=c; e.rotation_euler=(.10,a,y); e.keyframe_insert('location',frame=f); e.keyframe_insert('rotation_euler',frame=f)
    if not B: return
    st=K.wood('skewer',(.62,.42,.22),(.86,.66,.42),axis=2,rough=.55); s=K.cyl('stick',.030,1.85,(0,0,0),st); s.rotation_mode='QUATERNION'
    tin=K.mat('pail',(.70,.045,.03),rough=.3,coat=.5); ti=K.mat('pailin',(.74,.74,.75),rough=.25,metal=1); p=K.lathe('pail',[(0,-HK/2),(RK-.05,-HK/2),(RK-.04,-HK/2+.01),(RK,HK/2-.02),(RK+.018,HK/2-.01),(RK+.010,HK/2),(RK-.016,HK/2-.01),(RK-.056,-HK/2+.03),(0,-HK/2+.03)],tin,(0,0,0),72); p.rotation_mode='XYZ'
    h=K.lathe('heap',[(RK-.030,0),(RK-.06,.03),(.12,.07),(0,.08)],sa,(0,0,0),48); h.rotation_mode='XYZ'
    for f in TT:
        a,b=stick(f); d=(a-b)/np.linalg.norm(a-b); s.location=b+d*.925; s.rotation_quaternion=K.V(d).to_track_quat('Z','Y'); s.keyframe_insert('location',frame=f); s.keyframe_insert('rotation_quaternion',frame=f)
        c,t=bucket(f); R=K.M.Rotation(-t,4,'Y'); p.location=c; p.rotation_euler=(0,-t,0); u=1-sm(T0+10,T1,f); o=np.array(R@K.V((0,0,-HK/2+.05+(HK-.13)*u))); h.location=c+o; h.rotation_euler=(0,-t,0); v=.80+.20*u if u>.02 else .001; h.scale=(v,v,.2+.8*u)
        for o_ in(p,h): o_.keyframe_insert('location',frame=f); o_.keyframe_insert('rotation_euler',frame=f)
        h.keyframe_insert('scale',frame=f)
    # grains: out over the lip, down through the air, then slowly through the water, getting smaller
    g=np.random.default_rng(3); n=1100; tr=T0+13+(T1-T0-13)*np.sort(g.uniform(0,1,n)**.9); G2=9.81/.04/(30*SLOW)**2; C=np.array([(x,y,z) for x in(-1,1) for y in(-1,1) for z in(-1,1)])*.011; FB=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]; oy=g.normal(0,.07,n); vx=-g.uniform(.010,.026,n); ang=g.uniform(0,6.28,(n,2)); dr=g.normal(0,1,(n,2)); vs=g.uniform(.011,.020,n); life=g.uniform(34,70,n); fr=[]
    for f in TT:
        V=np.zeros((n,8,3))
        for i in range(n):
            t=f-tr[i]
            if t<=0: V[i]=[.9,0,-3]; continue
            c,q=bucket(tr[i]); lip=c+np.array([-RK*math.cos(q)-HK/2*math.sin(q),0,-RK*math.sin(q)+HK/2*math.cos(q)]); z=lip[2]-.5*G2*t*t; x=lip[0]+vx[i]*t; y=oy[i]; k=1.
            if z<LV:
                tw=math.sqrt(2*(lip[2]-LV)/G2); w=t-tw; x=lip[0]+vx[i]*tw+.05*dr[i,0]*(1-math.exp(-w/12))*2; y=oy[i]+.06*dr[i,1]*(1-math.exp(-w/12))*2; z=max(FLR+.012,LV-.03-vs[i]*w); k=max(0,1-w/life[i]); r=math.hypot(x,y)
                if r>.74: x*=.74/r; y*=.74/r
                if k<=0: V[i]=[.9,0,-3]; continue
            a=ang[i,0]+.2*t; cs,sn=math.cos(a),math.sin(a); D=C*k**.33; V[i]=np.c_[D[:,0]*cs-D[:,1]*sn,D[:,0]*sn+D[:,1]*cs,D[:,2]]+[x,y,z]
        fr.append(V.reshape(-1,3))
    o=K.mesh('grains',fr[0],[tuple(v+8*i for v in q) for i in range(n) for q in FB],sa,False); K.anim(o,fr)
def faces(G,shot):
    face,b=G['face'],G['blink']; w=lambda *a:list(a); N=NS[shot]
    if shot=='A':
        face('Bob',dict(mouthPress=w((1,.2),(24,.8),(44,.3),(68,.9),(110,.4)),eyeSquint=w((8,.0),(26,.6),(44,.1),(70,.7),(114,.1)),browDownLeft=w((8,.2),(26,.7),(112,.1)),browDownRight=w((8,.2),(26,.7),(112,.1)),browInnerUp=w((108,.0),(130,1.),(N,1.)),mouthFrown=w((108,.0),(130,.8),(N,.8)),eyeBlink=b([48,96,128])))
        face('Luna',dict(mouthSmile=w((1,.2),(90,.3),(126,.8)),browInnerUp=w((1,.5),(80,.7)),eyeBlink=b([30,88,134])))
    else:
        face('Bob',dict(browInnerUp=w((1,.3),(LIFT,.3),(LIFT+16,1.),(N,.7)),eyeWide=w((LIFT,.1),(LIFT+14,.9),(GRAB,.4),(N,.2)),jawOpen=w((LIFT-4,.0),(LIFT+14,.55),(GRAB,.2),(GRAB+24,.4),(N,.2)),mouthSmile=w((1,.3),(LIFT+10,.3),(GRAB,.7),(GRAB+26,1.),(N,1.)),eyeBlink=b([22,64,104,162,GRAB+20,238])))
        face('Luna',dict(mouthSmile=w((1,.4),(LIFT,.4),(LIFT+30,.9),(N,1.)),mouthPress=w((8,.0),(24,.5),(T1,.3),(T1+14,.0)),browInnerUp=w((1,.2),(LIFT+14,.8),(N,.6)),eyeBlink=b([40,92,150,204])))
if __name__=='__main__': print('egg cm3',round(VE,1),'water cm3',round(VW),'brine',round(RHO,3),'egg',DE,'bucket holds g',round(math.pi*(RK-.03)**2*HK*64*1.2,1),'lifts at',LIFT,'up at',UPF,'grab',GRAB,'z',SO[[0,120,140,160,180]].round(2),'surface',round(LV,2))
