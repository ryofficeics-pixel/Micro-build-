"""Ep 76: Bob wants to catch a toy car with his magnet, but the car runs away from it. Luna has a magnet too: they bat the car to and fro without touching it. Then Bob turns his magnet over, and the car jumps on.
Scenes: R (it runs away), G (ping-pong), F (turned over). Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm
BOOKS=[]; DESK_Z=0.; TOP=0.; UP=np.array([0,0,1.]); NS=dict(R=185,G=170,F=250); HB=.90; RWH=.055; LC=.34; ZM=HB+RWH+.085; XB,XL=-1.02,1.02; HX,HY,HZ=.13,.24,.17      # bench top, wheel, car length, height of the magnets, magnet size
MC,MM,MU=.022,.014,.008; KF=3*4e-7*math.pi*MM**2/(2*math.pi)/.04**5/MC; G=245.; SLOW=2.4; TM=.05      # car kg, magnet A m2, rolling drag, push = KF/d^4; slow motion; thickness of the car's magnets
SG,MG=.20,.022; FLIP=(66,98); LIFT=(146,184)
def bobm(shot,f):      # Bob's magnet: place, turn about the axis between his palms
    a=.07*math.sin(f*.11)*0
    if shot=='R': x=-.74+.20*sm(14,40,f)+.14*sm(62,88,f)-.28*sm(118,140,f); return np.array([x,0,ZM+.02+.06*sm(118,140,f)]),0.
    x=-.74; u=sm(20,44,f); q=math.pi*sm(*FLIP,f); w=sm(106,128,f); up=sm(*LIFT,f); z=.15*math.sin(math.pi*sm(FLIP[0]-10,FLIP[1]+12,f)); return np.array([-.74+.14*u*(1-sm(50,64,f))+.30*w-.18*up,0,ZM+.02+z-.02*w+.25*up]),q+math.radians(12)*up
def solve(shot):      # the car, pushed and pulled by the magnets; in G each of them makes a stroke when it comes
    x=dict(R=-.14,G=-.24,F=-.02)[shot]; v=0.; O=[]; stuck=None; t0=dict(b=14 if shot=='G' else -999,l=-999); sub=300; dt=1/30/SLOW/sub
    st=lambda s,f:SG*sm(t0[s],t0[s]+14,f)*(1-sm(t0[s]+18,t0[s]+40,f))
    for f in range(-39,NS[shot]+6):
        if shot=='G': xb,xl,q=-.74+st('b',f),.74-st('l',f),0.
        else: p,q=bobm(shot,f); xb=p[0]; xl=9.
        O.append((x,xb,xl,0. if stuck is None else 1.))
        if f<0: continue
        if shot=='G':
            if v>.12 and x>.03 and f>t0['l']+36: t0['l']=f+1
            if v<-.12 and x<-.03 and f>t0['b']+36: t0['b']=f+1
        if stuck is not None: x=bobm(shot,f+1)[0][0]+HX/2+LC/2; continue
        for _ in range(sub):
            d1=max(.05,(x-LC/2+TM/2)-(xb+HX/4)); d2=max(.05,(xl-HX/4)-(x+LC/2-TM/2)); a=KF/d1**4*math.cos(q)-KF/d2**4; fr=(MG if shot=='G' else MU)*G; a=0. if abs(v)<2e-3 and abs(a)<fr*1.15 else a-fr*(np.sign(v) if abs(v)>=2e-3 else np.sign(a)); nv=v+a*dt; v=0. if nv*v<0 and abs(a)<3*fr else nv; x+=v*dt
            if x-LC/2<=xb+HX/2: stuck=f; break
            if x>.80-LC/2: x=.80-LC/2; v=-.3*abs(v)
    return O,stuck
SO,ST={},{}
for s_ in NS: SO[s_],ST[s_]=solve(s_)
at=lambda shot,f:SO[shot][int(min(max(0,round(f)+39),len(SO[shot])-1))]
def mag(shot,who,f):
    if who=='Luna': return np.array([at('G',f)[2],0,ZM+.02]),0.
    return bobm(shot,f) if shot!='G' else (np.array([at('G',f)[1],0,ZM+.02]),0.)
def hold(shot,who):
    d=1 if who=='Bob' else -1
    def h(f,Sm):
        c,q=mag(shot,who,f); return {s:(c+np.array([-.01*d,k*d*(HY/2+.012),.0]),(d*.95,0,.20),(0,-k*d,0),1.) for s,k in(('l',1),('r',-1))}
    return h
def clap(f,Sm): w=sm(158,172,f); o=.055+.07*(1+math.cos(2*math.pi*(f-172)/15.)); return {s:(Sm+np.array([-.33,k*o,-.16]),(-.55,0,.83),(0,-k,0),w) for s,k in(('l',-1),('r',1))}
f0=lambda f,x,y:(0.,UP)
yw=lambda K_,a:(lambda f:(K_(f)[0]+a,)+tuple(K_(f)[1:]))      # the clips look 35 degrees aside: turn the head back
bob=lambda s,**q:dict(dict(clip='shrug2',start=lambda i:12+max(0,i)*.3,x=XB,y=0,stand=(XB,0),aim=0,floor=f0,neck=.4,curl=(24,30,18),hold=hold(s,'Bob')),**q)
luna=lambda **q:dict(dict(clip='scare2',start=lambda i:150+max(0,i)*.3,x=XL,y=.03,stand=(XL,.03),aim=180,floor=f0,neck=.4),**q)
TAKES=dict(
 R=dict(N=NS['R'],cast=dict(Bob=bob('R',lift=lambda f:-9-5*sm(62,92,f)+10*sm(118,140,f),keys=lambda f:(-52*sm(138,156,f),-2+6*sm(118,140,f),0)),Luna=luna(x=1.16,stand=(1.16,.05),keys=lambda f:(56*sm(70,125,f),-8+4*sm(120,140,f),0)))),
 G=dict(N=NS['G'],cast=dict(Bob=bob('G',lift=-10,keys=lambda f:(0,-2,0)),Luna=luna(curl=(24,30,18),hold=hold('G','Luna'),lift=-9,keys=lambda f:(56*sm(70,125,f),-9+2*sm(70,125,f),0)))),
 F=dict(N=NS['F'],cast=dict(Bob=bob('F',start=lambda i:12+max(0,i)*.25,lift=lambda f:-10+8*sm(*LIFT,f),keys=lambda f:(-50*sm(184,202,f),-2+4*sm(130,150,f),0)),Luna=luna(start=lambda i:150+max(0,i)*.25,x=1.16,stand=(1.16,.05),hold=clap,keys=lambda f:(60*sm(85,145,f),-9+6*sm(*LIFT,f),0)))))
for T_ in TAKES.values():
    for c in T_['cast'].values(): c['keys']=yw(c['keys'],33)
bn=((-1.2,-6.4,4.2),(0,-.2,1.5),300)
SHOTS={s:dict(N=NS[s],who=['Bob','Luna'],bounce=bn) for s in TAKES}
def set_(GG):
    K=Kit(GG); shot=GG['shot']; K.park(); TT=range(K.F0,K.F0+K.T); tr=K.wood('track',(.50,.31,.15),(.74,.52,.30),axis=0,rough=.45); wd=K.wood('stand',(.45,.27,.13),(.70,.48,.27),axis=2,rough=.5); ye=K.mat('caryellow',(.90,.56,.05),rough=.3,coat=.5); st=K.mat('steel',(.75,.75,.77),rough=.2,metal=1); wh=K.mat('wheel',(.06,.06,.065),rough=.45); nR=K.mat('north',(.72,.05,.035),rough=.35,coat=.4); nB=K.mat('south',(.04,.14,.48),rough=.35,coat=.4); gl=K.mat('carglass',(.10,.16,.20),rough=.08,coat=.6)
    K.box('bench',(1.64,.44,.07),(0,0,HB-.035),tr,.014)
    for x in(-.66,.66):
        for y in(-.16,.16): K.box(f'leg{x}{y}',(.08,.08,HB-.07),(x,y,(HB-.07)/2),wd,.01)
    K.box('stretch',(1.26,.05,.07),(0,0,.26),wd,.008); [K.box(f'cross{x}',(.05,.30,.07),(x,0,.26),wd,.008) for x in(-.66,.66)]
    for y in(-.185,.185): K.box(f'rail{y}',(1.64,.03,.035),(0,y,HB+.0175),tr,.005)
    import mathutils as mu; RY=lambda a:mu.Matrix.Rotation(a,4,'Y'); T_=mu.Matrix.Translation
    def put(o,M,f): o.rotation_mode='QUATERNION'; o.location=M.to_translation(); o.rotation_quaternion=M.to_quaternion(); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_quaternion',frame=f)
    for who in(['Bob','Luna'] if shot=='G' else ['Bob']):      # red half towards the car's red end; Luna's blue half towards its blue end
        A=K.box('hm'+who+'a',(HX/2,HY,HZ),(0,0,0),nR,.008); B=K.box('hm'+who+'b',(HX/2,HY,HZ),(0,0,0),nB,.008)
        for f in TT: c,q=mag(shot,who,f); M=T_(tuple(c))@RY(q); put(A,M@T_((HX/4,0,0)),f); put(B,M@T_((-HX/4,0,0)),f)      # both have red to the right: Bob's red faces the car, Luna's blue does
    zc=ZM-HB; P=[(K.box('cbody',(LC-.11,.20,.085),(0,0,0),ye,.018),(0,0,zc)),(K.box('ccab',(.13,.17,.10),(0,0,0),ye,.022),(-.01,0,zc+.085)),(K.box('cwin',(.137,.13,.05),(0,0,0),gl,.008),(-.01,0,zc+.092)),(K.box('cwins',(.09,.177,.05),(0,0,0),gl,.008),(-.01,0,zc+.092)),(K.cyl('cchim',.018,.09,(0,0,0),st,bev=.003),(.085,0,zc+.08))]
    for d,m in((-1,nR),(1,nB)): P+= [(K.box(f'cm{d}',(TM-.012,.15,.12),(0,0,0),st,.005),(d*(LC/2-TM/2-.008),0,zc)),(K.box(f'cf{d}',(.014,.152,.122),(0,0,0),m,.003),(d*(LC/2-.007),0,zc))]
    W=[(K.cyl(f'cw{i}',RWH,.035,(0,0,0),wh,bev=.006),(x,y,RWH)) for i,(x,y) in enumerate((x,y) for x in(-.085,.085) for y in(-.118,.118))]; H=[(K.cyl(f'ch{i}',.022,.039,(0,0,0),st,bev=.003),w) for i,(_,w) in enumerate(W)]; D=[(K.box(f'cd{i}',(.07,.041,.012),(0,0,0),st,.002),w) for i,(_,w) in enumerate(W)]
    for f in TT:
        x,_,_,on=at(shot,f); M=T_((x,0,HB))
        if on: c,q=mag(shot,'Bob',f); tl=q-math.pi; z0=ZM-c[2] if 0 else 0.; M=T_(tuple(c))@RY(tl)@T_((HX/2+LC/2,0,-zc-.02*(1-sm(ST[shot],ST[shot]+3,f))*0))
        if on and f<LIFT[0]: M=T_((x,0,HB))
        elif on: u=sm(LIFT[0],LIFT[0]+6,f); M=M if u>=1 else T_(tuple(np.array(M.to_translation())*u+np.array([x,0,HB])*(1-u)))@RY((mag(shot,'Bob',f)[1]-math.pi)*u)
        for o,off in P: put(o,M@T_(off),f)
        r=at(shot,min(f,LIFT[0]))[0]/RWH
        for L,ax in((W,1),(H,1),(D,0)):
            for o,off in L: put(o,M@T_(off)@RY(r)@(mu.Matrix.Rotation(math.pi/2,4,'X') if ax else mu.Matrix()),f)
def faces(GG,shot):
    face,b=GG['face'],GG['blink']; w=lambda *a:list(a); N=NS[shot]
    if shot=='R':
        face('Bob',dict(mouthSmile=w((1,.4),(30,.5),(50,.1),(N,.1)),browDown=w((40,.0),(58,.6),(100,.8),(122,.1)),mouthPress=w((56,.0),(72,.7),(108,.7),(118,.1)),browInnerUp=w((34,.0),(46,.6),(58,.1),(122,.1),(146,1.),(N,1.)),eyeWide=w((34,.0),(44,.7),(58,.1),(140,.1),(156,.6),(N,.4)),jawOpen=w((34,.0),(44,.3),(58,.0),(122,.0),(146,.4),(N,.25)),eyeBlink=b([20,60,108,136,168]))); face('Luna',dict(mouthSmile=w((1,.3),(60,.6),(110,1.),(N,1.)),browInnerUp=w((60,.1),(110,.6)),eyeBlink=b([30,76,128,164])))
    elif shot=='G':
        face('Bob',dict(mouthSmile=w((1,.3),(50,.9),(N,1.)),eyeWide=w((20,.1),(60,.6),(N,.4)),browInnerUp=w((30,.1),(60,.7),(N,.5)),jawOpen=w((30,.0),(60,.35),(N,.3)),eyeBlink=b([26,82,130]))); face('Luna',dict(mouthSmile=w((1,.5),(50,1.),(N,1.)),jawOpen=w((50,.0),(80,.3),(N,.2)),eyeBlink=b([16,70,118,152])))
    else:
        face('Bob',dict(browDown=w((1,.3),(40,.6),(56,.1)),browInnerUp=w((48,.1),(62,.8),(100,.4),(132,1.),(N,.8)),eyeWide=w((50,.0),(62,.6),(100,.2),(132,.2),(138,1.),(186,.5),(N,.4)),jawOpen=w((120,.0),(134,.2),(140,.55),(176,.3),(N,.35)),mouthPress=w((60,.0),(74,.5),(120,.4),(132,.0)),mouthSmile=w((136,.1),(166,.8),(200,1.),(N,1.)),eyeBlink=b([24,64,104,160,194,226]))); face('Luna',dict(mouthSmile=w((1,.4),(90,.6),(146,1.),(N,1.)),browInnerUp=w((60,.2),(146,.8)),jawOpen=w((140,.0),(160,.3),(N,.25)),eyeBlink=b([40,88,134,188,230])))
if __name__=='__main__':
    print('KF %.3f'%KF,'caught at',ST)
    for s in NS: print(s,[(f,round(at(s,f)[0],2),round(at(s,f)[1],2),round(at(s,f)[2],2)) for f in range(0,NS[s],10)])
