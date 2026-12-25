"""Ep 15: four strands of thread over cotton-reel wheels; Bob hangs on the free end, sinks, and the door key rises a quarter as fast. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); import props; from props import Kit,smooth as sm
BOOKS=[]; DESK_Z=0.; TOP=0.; N=130; ZB=8.2; ZK0=1.09; BX=2.05; UP0=3.55      # beam height, key hook height on frame 1, Bob's rope, his hips at the start
MB,MK=4.5,16.2; SLOW=3.4; G_=245/900/SLOW**2; ACC=G_*(MB-MK/4)/(MB+MK/16)*1.0      # acceleration of Bob: rope constraint, frictionless
def fall(shot):
    """how far Bob has sunk by frame f (units): held until f=20, then constant acceleration, soft landing"""
    if shot!='L': return lambda f:0.
    lim=2.25; t0=14
    def d(f):
        t=max(0,f-t0); x=.5*ACC*t*t; return x if x<lim-.35 else lim-.35*math.exp(-(x-lim+.35)/.35)
    return d
rc=('ep008:D',(BX,-.02,UP0,-100),0,'grip'); carry=lambda s:(lambda f,d=fall(s):(0.,0.,-d(f),0.))
bn=((-1.6,-6.2,3.6),(.4,0,2.6),300)
SHOTS=dict(H=dict(N=N,who=['Bob','Luna'],cast=dict(Bob=rc,Luna=('ep009:U',(-1.55,-.55,0,8),0)),carry=dict(Bob=carry('H')),bounce=bn),
 L=dict(N=N,who=['Bob','Luna'],cast=dict(Bob=rc,Luna=('ep009:U',(-1.55,-.55,0,8),0)),carry=dict(Bob=carry('L')),bounce=bn),
 K=dict(N=108,who=['Bob','Luna'],cast=dict(Bob=('ep005:K',(1.05,-.5,0,150),0),Luna=('ep009:U',(-1.45,-.4,0,12),0)),bounce=bn))
R=.36; XF=(-.42,.42)      # wheel radius; x of the wheels
def set_(G):
    K=Kit(G); bpy=K.bpy; shot=G['shot']; K.park(); d=fall(shot); up=lambda f:d(f)/4
    oak=K.wood('oak',(.33,.18,.08),(.55,.33,.16),0,rough=.45); reel=K.wood('reel',(.60,.40,.20),(.80,.60,.36),1,rough=.4); st=K.mat('steel',(.62,.63,.66),rough=.25,metal=1); br=K.mat('brass',(.78,.55,.22),rough=.28,metal=1,bump=(30,.10)); red=K.mat('thread',(.62,.05,.05),rough=.85)
    K.box('beam',(6.6,.62,.42),(0,0,ZB),oak,.03)
    for i,x in enumerate((-3.0,3.0)): K.box(f'post{i}',(.5,.55,ZB),(x,0,ZB/2),oak,.03); K.box(f'foot{i}',(.8,2.2,.26),(x,0,.13),oak,.03)
    wh=[(0,1.35,.42),(.34,1.25,.40),(.40,1.0,.36),(.60,1.0,.36),(.66,1.25,.40),(1.,1.35,.42)]
    def wheel(name,x,y,z,mv,sp):
        """grooved reel on a horizontal pin along y; sp = thread speed relative to Bob's fall"""
        prof=[(.05,-.13),(R+.09,-.13),(R+.09,-.09),(R-.012,-.055),(R-.012,.055),(R+.09,.09),(R+.09,.13),(.05,.13)]; a=np.linspace(0,2*np.pi,56,endpoint=False); V=[(r*math.cos(t),h,r*math.sin(t)) for r,h in prof for t in a]; n=56; F=[(i*n+j,i*n+(j+1)%n,((i+1)%8)*n+(j+1)%n,((i+1)%8)*n+j) for i in range(8) for j in range(n)]; o=K.mesh(name,V,F,reel); o.modifiers.new('b','BEVEL').width=.008
        hs=[K.cyl(name+f'_h{k}',.055,.268,(0,0,0),st,bev=.004,n=20) for k in range(1)]; pin=hs[0]; pin.data.transform(K.M.Rotation(math.pi/2,4,'X'))
        for q in(o,pin): K.key(q,lambda f:((x,y,z+(up(f) if mv else 0)),(0,sp*d(f)/R,0)))
        dots=K.cyl(name+'_dot',.045,.275,(0,0,0),K.mat('dot',(.10,.08,.06),rough=.8),bev=0,n=16); dots.data.transform(K.M.Translation((R*.58,0,0))@K.M.Rotation(math.pi/2,4,'X')); K.key(dots,lambda f:((x,y,z+(up(f) if mv else 0)),(0,sp*d(f)/R,0)))
    ZT=ZB-1.0; ZL=ZK0+1.05; wheel('wt0',XF[0],0,ZT,False,.5); wheel('wt1',XF[1]+.0,0,ZT,False,1.); wheel('wl0',XF[0],0,ZL,True,-.25); wheel('wl1',XF[1],0,ZL,True,-.75)
    # frames holding the wheels
    for y in(-.19,.19):
        K.box(f'ft{y}',(1.25,.035,.16),(0,y,ZT),st,.01)
        for x in(-.0,): K.tube(f'hook{y}',[(x,y,ZT),(x,y*.9,ZT+.5),(x,y*.4,ZB-.2)],.035,st,10)
        o=K.box(f'fl{y}',(1.25,.035,.16),(0,0,0),st,.01); K.key(o,lambda f,y=y:((0,y,ZL+up(f)),(0,0,0))); P=[]
        for f in range(K.F0,K.F0+K.T): z=ZL+up(f); P.append([(0,y,z),(0,y*.8,z-.35),(0,y*.2,z-.62)])
        K.tube(f'fk{y}',np.array(P,float),.03,st,10)
    # one long thread: tied to the lower frame? no: beam -> lower wheel 0 -> upper wheel 0 -> lower wheel 1 -> upper wheel 1 -> Bob
    l,r=K.fist('Bob','l'),K.fist('Bob','r')
    if shot=='K': hold=np.repeat(np.array([[BX-.0,.0,.55]]),K.T,0)
    else:
        q=np.arange(K.T)<26; l=np.where(q[:,None],l[26],l); r=np.where(q[:,None],r[26],r); hold=(l+r)/2
    xs=[XF[0]-R,XF[0]+R,XF[1]-R,XF[1]+R]; arc=lambda cx,cz,a0,a1:[(cx+R*math.cos(t),0,cz+R*math.sin(t)) for t in np.linspace(a0,a1,14)]; P=[]
    for i,f in enumerate(range(K.F0,K.F0+K.T)):
        zl=ZL+up(f); h=hold[i]; p=[(xs[0],.0,ZB-.2),(xs[0],0,zl+1)]+arc(XF[0],zl,math.pi,2*math.pi)+arc(XF[0]+.0,ZT,0,0)[:1]
        # up on the right of lower wheel 0, over upper wheel 0 (centred between the wheels), down to lower wheel 1, up, over upper wheel 1, to Bob
        p=p+[]; c=(XF[0]+R+XF[1]-R)/2; p=p[:-1]+[(XF[0]+R,0,(zl+ZT)/2)]
        w=(XF[1]-R-(XF[0]+R))/2; p+=[(c-abs(w)*math.cos(t)*np.sign(w),0,ZT+R*.2+abs(w)*math.sin(t)) for t in np.linspace(0,math.pi,8)]
        p+=[(XF[1]-R,0,(zl+ZT)/2)]+arc(XF[1],zl,math.pi,2*math.pi)+[(XF[1]+R,0,(zl+ZT)/2)]; dx=h[0]-(XF[1]+R*2+.0); p+=[(XF[1]+R+.0,0,ZT-.3)]+[(XF[1]+R+.18-.18*math.cos(t),0,ZT+.18*math.sin(t)) for t in np.linspace(0,math.pi,8)]+[tuple(np.array([XF[1]+R+.36,0,ZT])*(1-s)+h*s) for s in np.linspace(.1,1,10)]; P.append(p)
    K.tube('rope',np.array(P,float),.020,red,8)
    if shot!='K':
        w=K.wood('match',(.62,.42,.22),(.80,.60,.36),0); D=l-r; D/=np.linalg.norm(D,axis=1)[:,None]; u=np.linspace(-.42,.42,10); K.tube('Bob_stick',hold[:,None]+D[:,None]*u[None,:,None],.034,w,8)
    # the key: ring, shank, bit
    parts=[]; t=np.linspace(0,2*np.pi,41); parts.append(K.tube('key_ring',[(.42*math.cos(a),0,-.42+.40*math.sin(a)) for a in t],.085,br,12)); parts.append(K.cyl('key_neck',.13,.16,(0,0,-.98),br,bev=.03,n=32)); parts.append(K.cyl('key_shank',.082,1.55,(0,0,-1.62),br,bev=.03,n=32))
    parts.append(K.cyl('key_col',.12,.07,(0,0,-1.15),br,bev=.02,n=32))
    for i,(h,x,w) in enumerate(((-2.16,.27,.40),(-2.02,.20,.24),(-2.28,.20,.24))): parts.append(K.box(f'key_bit{i}',(w,.075,.13),(x,0,h),br,.012))
    for o in parts:
        b=np.array(o.location)*KS; o.data.transform(K.M.Scale(KS,4)); K.key(o,lambda f,b=b:(tuple(b+np.array([0,0,KZ+up(f)])),(0,0,.12*math.sin(f*.045)*0)))
    print('KEY g',sum(sum(abs((q.data.vertices[p.vertices[0]].co.dot(p.normal))*p.area/3) for p in q.data.polygons) for q in parts)*64*8.5) if 0 else None; print('ACC',ACC,'sunk at',[round(d(f),2) for f in(20,40,60,80,100,130)])
KZ=ZK0+.50; KS=.644      # key 6.2 cm long: 1.9 cm3 of brass = 16.2 g
def faces(G,shot):
    face,eyes,blink=G['face'],G['eyes'],G['blink']; w=lambda *a:list(a); g=.85 if shot!='H' else .3
    face('Bob',dict(browInnerUp=w((1,.5),(60,.6),(130,.4)),browDownLeft=w((1,.4),(40,.2),(80,0)),browDownRight=w((1,.4),(40,.2),(80,0)),eyeWide=w((1,.1),(60,.4),(130,.2)),mouthPress=w((1,.4),(40,.1),(60,0)),mouthSmile=w((1,.05),(60,g*.7),(130,g)),eyeBlink=blink([24,68,104])))
    face('Luna',dict(browInnerUp=w((1,.2),(50,.5),(108,.4)),eyeWide=w((1,.1),(50,.3),(108,.2)),mouthSmile=w((1,.2),(60,g*.7),(108,g)),eyeBlink=blink([16,60,96])))
