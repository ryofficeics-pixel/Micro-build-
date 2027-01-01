"""Ep 55: a balloon hangs from a straw on a string. Bob shoves it as hard as he can: it creeps a hand's width and stops. Then he opens its end, and it shoots off all by itself, blowing its air into his face, right into Luna's hands.
Scenes: P (tied shut, Bob pushes), R (Bob lets the air out). Their time runs 14 times slower than ours. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,runpy,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm
BOOKS=[]; DESK_Z=0.; TOP=0.; UP=np.array([0,0,1.]); _H=os.path.dirname(os.path.abspath(__file__)); _S=runpy.run_path(_H+'/solve.py'); NS=dict(P=190,R=190); REL=46; X0=-2.70; Z1=2.25; GAP=.13; XE=5.9
FL=_S['fly'](220); R0=FL[0,1]*25; XEND=X0+FL[-1,0]*25; HIT=int(np.argmax(FL[:,0]>=_S['TRACK']-1e-3)); PU,PD,PV=34,20,.42*25/_S['SLOW']/30; PA=(_S['MUS']*9.81+.09/.0028*.0028)*25/(_S['SLOW']*30)**2      # shove: first frame, how long, speed in units a frame (0.42 m/s), and how fast the rubbing straw slows it
def ball(shot,f):
    """centre x, radius, speed"""
    if shot=='R': x,r,v=FL[max(0,f-REL)]; return X0+x*25,r*25,v
    a=PV/PD; t=f-PU
    if t<=0: return X0,R0,0.
    if t<=PD: return X0+a*t*t/2,R0,1.
    t=min(t-PD,PV/PA); return X0+a*PD*PD/2+PV*t-PA*t*t/2,R0,0.
zc=lambda r:Z1-GAP-r
def shape(r,n=48,m=44,tied=False):
    """balloon round the x axis, neck to the left; r in units"""
    t=np.linspace(0,1,m); x=-np.cos(np.pi*t)*1.14*r; q=r*np.sin(np.pi*t)**.93; nk=.10 if not tied else .07; w=1-sm(.02,.13,t); q=q*(1-w)+np.maximum(q,nk)*w; x=x-w*.24*(1-t/.13).clip(0,1); a=np.linspace(0,2*np.pi,n,endpoint=False); return np.stack([np.repeat(x[:,None],n,1),q[:,None]*np.cos(a),q[:,None]*np.sin(a)],2).reshape(-1,3)
mouth=lambda r:-(1.14*r+.24)
def rim(r,q): return 1.14*r*math.sqrt(max(0,1-(q/r)**2.15))      # how far the skin is from the middle, q off the axis
fl=lambda f,x,y:(0.,UP)
def shove(f,Sm):      # both palms on the back of the balloon
    w=1-sm(PU+PD,PU+PD+16,f); c,r,_=ball('P',min(f,PU+PD)); return {s:(np.array([c-rim(r,.40)-.012,k*.36,zc(r)-.02]),(.15,k*.25,.95),(.90,-k*.40,0),w) for s,k in(('l',1),('r',-1))}
def waits(f,Sm):      # Luna holds out her hands: it never gets there
    w=sm(1,10,f)*(1-sm(128,150,f)); return {s:(Sm+np.array([-.42,-k*.06,-.14]),(-.45,k*.25,.85),(-.9,0,-.1),w) for s,k in(('l',1),('r',-1))}
def nip(f,Sm):      # two fists squeeze the neck shut, then open and come up in front of his chest
    g=.055+.16*sm(REL-1,REL+5,f); m=X0+mouth(R0)+.10; w=1-sm(REL+40,REL+70,f); b=sm(REL+3,REL+18,f); return {s:(np.array([m-.30*b,k*g,zc(R0)+.27*b]),(.75-.5*b,-k*.30*(1-b),.5+.4*b),(.55*b,-k,0),w) for s,k in(('l',1),('r',-1))}
def catch(f,Sm):      # Luna's palms wait for the front of the balloon and keep it
    c,r,_=ball('R',max(f,REL+HIT)); q=.40*r/.6; return {s:(np.array([c+rim(r,q)+.012,-k*q*.95,zc(r)-.14]),(-.25,-k*-.1,.95),(-.90,k*.40,.1)) for s,k in(('l',1),('r',-1))}
yw=lambda K_,a:(lambda f:(K_(f)[0]+a,)+tuple(K_(f)[1:]))      # the clips look 35 degrees aside: turn the head back
TAKES=dict(
 P=dict(N=NS['P'],cast=dict(Bob=dict(clip='shrug2',start=lambda i:12+max(0,i)*.4,x=X0-1.37,y=0,stand=(X0-1.37,0),aim=0,floor=fl,neck=.4,hold=shove,lift=lambda f:3*sm(8,PU,f)*(1-sm(PU,PU+PD,f))-23*sm(PU,PU+PD,f)*(1-sm(PU+PD+6,PU+PD+46,f)),keys=lambda f:(-30*sm(140,158,f),-2+9*sm(70,120,f)-8*sm(140,158,f),0)),
                            Luna=dict(clip='scare2',start=lambda i:150+max(0,i)*.3,x=.62,y=0,stand=(.62,0),aim=180,floor=fl,neck=.4,hold=waits,keys=lambda f:(66*sm(70,125,f),-2+8*sm(90,130,f),0)))),
 R=dict(N=NS['R'],cast=dict(Bob=dict(clip='shrug2',start=lambda i:12+max(0,i)*.3,x=X0-1.66,y=0,stand=(X0-1.66,0),aim=0,floor=fl,neck=.4,curl=(40,56,36),hold=nip,lift=lambda f:-5+25*sm(REL+2,REL+16,f)-17*sm(REL+44,REL+76,f),keys=lambda f:(16*sm(REL+6,REL+18,f)*(1-sm(REL+40,REL+60,f)),4-14*sm(REL+4,REL+18,f)+10*sm(REL+44,REL+70,f),0)),
                            Luna=dict(clip='scare2',start=lambda i:150+max(0,i)*.3,x=XEND+.93,y=0,stand=(XEND+.93,0),aim=180,floor=fl,neck=.4,hold=catch,lift=lambda f:-4+7*sm(REL+HIT,REL+HIT+10,f)-12*sm(REL+HIT+12,REL+HIT+40,f),keys=lambda f:(66*sm(70,125,f),-4-4*sm(REL+HIT,REL+HIT+10,f),0)))))
for T_ in TAKES.values():
    for c in T_['cast'].values(): c['keys']=yw(c['keys'],33)
bn=((-1.2,-6.4,4.2),(0,-.2,1.6),300)
SHOTS={s:dict(N=NS[s],who=['Bob','Luna'],bounce=bn) for s in TAKES}
def set_(G):
    K=Kit(G); shot=G['shot']; K.park(); TT=range(K.F0,K.F0+K.T); ra=K.mat('balloonA',(.85,.06,.04),rough=.16,coat=.6,sss=.15,sssr=(.3,.05,.03)); sw=K.mat('straw',(.93,.92,.88),rough=.35); tp=K.mat('tape',(.82,.76,.58),rough=.4); th=K.mat('thread',(.88,.86,.80),rough=.9); wd=K.wood('post',(.45,.27,.13),(.70,.48,.27),axis=2,rough=.5); wx=K.wood('beam',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); st=K.mat('steel',(.7,.7,.72),rough=.25,metal=1)
    YS=0.
    for i,x in enumerate((-XE,XE)): K.box(f'post{i}',(.30,.30,Z1+.5),(x,0,(Z1+.5)/2),wd,.03); K.box(f'foot{i}',(1.2,1.8,.16),(x,0,.08),wx,.03); K.cyl(f'peg{i}',.05,.5,(x,0,Z1),st,(0,math.pi/2,0))
    K.tube('string',[(-XE,0,Z1),(0,0,Z1-.02),(XE,0,Z1)],.011,th,8)
    n,m=48,44; F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(m-1) for j in range(n)]; fr=[]
    for f in TT:
        x,r,v=ball(shot,f); op=0. if shot=='P' else sm(REL-1,REL+4,f); q=shape(r,tied=True)*(1-op)+shape(r)*op; w=.02*math.sin(f*.9)*min(1,v) if shot=='R' else 0.; fr.append(q+[x,0,zc(r)+w])
    K.anim(K.mesh('balloonA',fr[0],F,ra),fr)
    def straw(nm,x,z,r): o=K.tube(nm+'straw',[(-.75,0,0),(0,0,0),(.75,0,0)],.055,sw,20); o.location=(x,YS,z); T=[o]; [T.append(K.box(f'{nm}tape{i}',(.24,.30,.016),(x+s,YS,z+.062),tp,.004)) for i,s in enumerate((-.42,.42))]; [T.append(K.box(f'{nm}tapes{i}{q}',(.24,.014,.24),(x+s,YS+q*.15,z-.05),tp,.004)) for i,s in enumerate((-.42,.42)) for q in(-1,1)]; return T
    P=straw('balloonA',0.,Z1,R0)
    if shot=='P': P.append(K.lathe('balloonAknot',[(0,-.10),(.07,-.09),(.05,-.03),(.09,.02),(.10,.07),(.05,.10),(0,.09)],ra,(mouth(R0)-.02,0,zc(R0)),32,(0,-math.pi/2,0)))
    L=[(o,np.array(o.location)) for o in P]
    for f in TT:
        x=ball(shot,f)[0]
        for o,l in L: o.location=l+[x,0,0]; o.keyframe_insert('location',frame=f)
def faces(G,shot):
    face,b=G['face'],G['blink']; w=lambda *a:list(a); N=NS[shot]
    if shot=='P':
        face('Bob',dict(mouthPress=w((PU-12,.2),(PU+10,.9),(PU+PD+4,.1)),browDownLeft=w((PU-10,.2),(PU+10,.8),(PU+PD+10,.0)),browDownRight=w((PU-10,.2),(PU+10,.8),(PU+PD+10,.0)),browInnerUp=w((80,.1),(118,.9),(N,.9)),mouthFrown=w((96,.0),(126,.8),(N,.7)),jawOpen=w((70,.0),(84,.25),(118,.1)),eyeBlink=b([16,76,112,160])))
        face('Luna',dict(mouthSmile=w((1,.8),(80,.7),(126,.1),(N,.3)),browInnerUp=w((1,.3),(110,.8),(N,.8)),jawOpen=w((1,.15),(60,.25),(120,.05)),eyeBlink=b([26,90,140])))
    else:
        face('Bob',dict(mouthPress=w((1,.4),(REL,.4),(REL+4,.0)),browInnerUp=w((1,.4),(REL,.8),(REL+50,.5),(N,.9)),eyeSquint=w((REL,.0),(REL+10,1.),(REL+40,.9),(REL+60,.0)),eyeBlink=w((16,0),(18,1),(21,0),(REL+3,0),(REL+9,.75),(REL+38,.75),(REL+50,0),(150,0),(152,1),(155,0)),mouthStretch=w((REL,.0),(REL+10,.8),(REL+40,.6),(REL+56,.0)),mouthSmile=w((REL+48,.0),(REL+76,.8),(N,1.)),jawOpen=w((REL,.0),(REL+10,.25),(REL+50,.5),(REL+90,.3),(N,.2))))
        face('Luna',dict(eyeWide=w((REL,.1),(REL+HIT-20,1.),(REL+HIT+20,.4)),jawOpen=w((REL,.0),(REL+HIT-15,.5),(REL+HIT+14,.6),(N,.25)),mouthSmile=w((1,.4),(REL+HIT,.4),(REL+HIT+20,1.),(N,1.)),browInnerUp=w((1,.3),(REL+HIT-15,.9),(N,.5)),eyeBlink=b([20,REL+HIT+2,146,178])))
if __name__=='__main__': print('shove ends',PU+PD,'stops',round(PU+PD+PV/PA),'went',round(ball('P',190)[0]-X0,2),'flight hits at',REL+HIT,'end x',round(XEND,2),'middle z',round(zc(R0),2),'->',round(zc(FL[-1,1]*25),2),'top speed m/s',FL[:,2].max().round(2))
