"""Ep 32: who swings faster, heavy Bob or light Luna? On ropes of the same length it is a tie; on a rope a quarter as long Luna swings twice as fast.
Takes: B Bob shows his muscles, D both hang from a bar. Scenes: B boast, Q two swings started at different times (the question), R started together, T Luna's short rope.
Each swing is a solved pendulum (any weight: the same), shown SLOW times slower; the whole person turns about the ring in the beam. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm
BOOKS=[]; DESK_Z=0.; TOP=0.; SLOW=3.; PZ=5.45; L1=4.0; L2=L1/4; XB,XL=.95,-.95; A0=.40      # height of the rings, pendulum lengths (ring to the middle of the body), sides, largest angle
NS=dict(B=130,D=230); N3=dict(Q=130,R=215,T=230); pi=math.pi; fl=lambda f,x,y:(0.,np.array([0,0,1.]))
def swing(L,f0,a=A0,n=420):
    """pendulum from rest at angle a on frame f0 (may be before the scene starts); angle on frames -60.."""
    q,w=a,0.; Q=[]; l=L*.04; dt=1/30/SLOW/20
    for f in range(f0,f0+n):
        Q.append(q)
        for _ in range(20): w+=-9.81/l*math.sin(q)*dt; q+=w*dt
    return lambda f:Q[int(f)-f0]
START=dict(Q=(-96,-96-27),R=(-76,-76),T=(-76,-76))
ang={s:(swing(L1,a),swing(L2 if s=='T' else L1,b)) for s,(a,b) in START.items()}              # Bob, Luna
def muscles(f,Sm):      # both arms up, fists beside the head; he pumps them twice
    k=.5-.5*math.cos(max(0,f-26)*2*pi/36) if f>26 else 0.; w=sm(4,24,f)
    return {h:(Sm+np.array([s*(.47-.05*k),-.06,.25+.05*k]),(-s*.45,.05,1.),(-s,.25,-.35),w) for h,s in(('l',1),('r',-1))}
TAKES=dict(
 B=dict(N=NS['B'],cast=dict(Bob=dict(clip='shrug2',start=lambda i:12+max(0,i)*.8,x=.55,y=-1.5,stand=(.55,-1.5),aim=-96,floor=fl,neck=.4,curl=(70,80,58),hold=muscles,keys=lambda f:(-34*(sm(56,70,f)-sm(104,118,f)),2,0)),
                            Luna=dict(clip='hat1',start=lambda i:46+max(0,i)*.72,x=-1.05,y=-1.05,stand=(-1.05,-1.05),aim=-58,floor=fl,neck=.3,keys=lambda f:(18,0,0)))),
 D=dict(N=NS['D'],cast=dict(Bob=dict(clip='hang1',start=lambda i:893+27*(1-math.cos(max(0,i)*2*pi/128)),x=0,y=0,air=1,at=(0,0,1.05),aim=-90,neck=.35,curl=(74,84,62),grip=(.05,.21,.44,(1,0,0)),keys=lambda f:(-38*(sm(30,46,f)-sm(92,106,f)+sm(150,164,f)),4,0)),
                            Luna=dict(clip='hang2',start=lambda i:300+30*(1-math.cos(max(0,i)*2*pi/112)),x=0,y=0,air=1,at=(0,0,1.0),aim=-90,neck=.35,curl=(74,84,62),grip=(.05,.19,.42,(1,0,0)),keys=lambda f:(36*(sm(12,28,f)-sm(70,84,f)+sm(120,134,f)),4,0)))))
bn=((-1.4,-6.6,4.6),(0,-.2,2.4),330)
def carry(shot,who):
    g=ang[shot][0 if who=='Bob' else 1]
    def f_(f):      # turn about the x axis through the ring
        q=g(f); c,s=math.cos(q),math.sin(q); M=np.eye(4); M[1:3,1:3]=[[c,-s],[s,c]]; p=np.array([0,0,PZ,1.]); M[:3,3]=p[:3]-(M@np.array([0,0,PZ,0]))[:3]; return M
    return f_
def hang(nm):       # height of the middle of the fists and of the body in the take
    d=np.load(os.environ['MB_V2_WORK']+'/v4/ep032/perf_D.npz',allow_pickle=True); n=list(d[nm+'_names']); P=d[nm+'_pose'][int(d['PRE']):]; g=lambda k:P[:,n.index(k),:3,3]
    return sum(.4*g('hand_'+q)+.6*g('middle_01_'+q) for q in 'lr').mean(0)/2,g('pelvis').mean(0)+[0,0,.12]
def place(nm,L): h,c=hang(nm); return PZ-L-c[2],h[2]-c[2]                                     # how much the take is lifted, fists above the middle of the body
SHOTS=dict(B=dict(N=NS['B'],who=['Bob','Luna'],bounce=bn))
try:
    for s in N3:
        zb,zl=place('Bob',L1)[0],place('Luna',L2 if s=='T' else L1)[0]; o=dict(Q=60,R=0,T=0)[s]
        SHOTS[s]=dict(N=N3[s],who=['Bob','Luna'],bounce=bn,cast=dict(Bob=('ep032:D',(XB,0,zb,0),o,'grip'),Luna=('ep032:D',(XL,0,zl,0),o,'grip')),carry=dict(Bob=carry(s,'Bob'),Luna=carry(s,'Luna')))
except FileNotFoundError: pass
def set_(G):
    K=Kit(G); K.park(); shot=G['shot']; F0,T=K.F0,K.T
    w1=K.wood('beech',(.50,.29,.13),(.76,.52,.29),axis=2); w2=K.wood('beechx',(.50,.29,.13),(.76,.52,.29),axis=0); wd=K.wood('walnut',(.16,.075,.035),(.33,.17,.08)); st=K.mat('steel',(.66,.67,.69),rough=.2,metal=1); cord=K.mat('cord',(.80,.74,.62),rough=.9,bump=(60,.4))
    K.cyl('beam',.14,4.9,(0,0,PZ+.26),w2,(0,pi/2,0),.03)
    for x in(-2.25,2.25):
        K.box(f'post{x:.0f}',(.24,.24,PZ+.26),(x,0,(PZ+.26)/2),w1,.03); K.box(f'foot{x:.0f}',(.34,2.3,.14),(x,0,.07),wd,.03)
        for s in(-1,1): K.box(f'brace{x:.0f}{s}',(.10,.12,1.2),(x,s*.40,.55),w1,.02,rot=(s*.62,0,0))
    for nm,x in(('Bob',XB),('Luna',XL)):
        L=L2 if (shot=='T' and nm=='Luna') else L1; h,c=hang(nm); zf=PZ-L+(h[2]-c[2]) if shot!='B' else PZ-L+.72; hw=.36 if nm=='Bob' else .33
        g=ang[shot][0 if nm=='Bob' else 1] if shot!='B' else (lambda f:0.)
        for s in(-1,1): K.cyl(f'eye{nm}{s}',.05,.10,(x+s*hw,0,PZ+.10),st,None,.01,20)
        fy=(h[1]-c[1]) if shot!='B' else 0.
        o=[K.cyl('bar'+nm,.030,2*hw+.16,(0,0,0),wd,(0,pi/2,0),.01,24)]+[K.cyl(f'cord{nm}{s}',.016,PZ-zf+.06,(0,0,0),cord,None,.002,12) for s in(-1,1)]
        for i,b in enumerate(o):
            def pos(f,i=i,g=g,zf=zf,x=x,hw=hw):
                q=g(f); r=PZ-zf; d=r if i==0 else r/2; X=x+(0 if i==0 else (-hw if i==1 else hw)); return (X,d*math.sin(q),PZ-d*math.cos(q)),((q,pi/2,0) if i==0 else (q,0,0))
            K.key(b,pos)
        print('SWING',shot,nm,'fists z',round(zf,2),'feet about',round(PZ-L-.95,2))
def faces(G,shot):
    face,b=G['face'],G['blink']; w=lambda *a:list(a); N=NS['B'] if shot=='B' else N3[shot]
    if shot=='B':
        face('Bob',dict(mouthSmile=w((1,.7),(60,1.),(N,.9)),jawOpen=w((1,.05),(40,.18),(70,.04)),browOuterUpLeft=w((1,.5),(N,.8)),browOuterUpRight=w((1,.3),(N,.5)),eyeSquint=w((1,.3),(N,.45)),cheekPuff=w((30,.0),(60,.25),(90,.0)),eyeBlink=b([18,71,112])))
        face('Luna',dict(mouthSmile=w((1,.3),(60,.8),(N,.9)),browInnerUp=w((1,.3),(50,.5)),eyeSquint=w((1,.1),(60,.4)),jawOpen=w((50,.0),(66,.15),(90,.03)),eyeBlink=b([30,84,120])))
    elif shot=='Q':
        face('Bob',dict(mouthSmile=w((1,.8),(N,.9)),jawOpen=w((1,.15),(50,.3),(90,.1)),browOuterUpLeft=w((1,.4),(N,.4)),eyeBlink=b([22,80])))
        face('Luna',dict(mouthSmile=w((1,.8),(N,1.)),jawOpen=w((1,.1),(40,.3),(80,.12)),eyeBlink=b([35,92])))
    elif shot=='R':
        face('Bob',dict(mouthSmile=w((1,.8),(40,.6),(64,.0)),browInnerUp=w((40,.1),(66,.9),(N,.8)),eyeWide=w((40,.0),(62,.6),(120,.3),(165,.6),(N,.3)),jawOpen=w((40,.05),(62,.38),(100,.12),(150,.1),(168,.34),(200,.1)),mouthFrown=w((64,.0),(90,.5),(N,.6)),eyeBlink=b([20,58,110,150,190])))
        face('Luna',dict(mouthSmile=w((1,.7),(60,1.),(N,1.)),jawOpen=w((1,.1),(50,.3),(90,.1),(140,.35),(180,.12)),eyeSquint=w((1,.2),(60,.5)),eyeBlink=b([28,74,133,181])))
    else:
        face('Bob',dict(mouthSmile=w((1,.0),(120,.1),(190,.8),(N,.9)),browInnerUp=w((1,.6),(N,.7)),eyeWide=w((1,.4),(60,.6),(N,.2)),jawOpen=w((1,.1),(50,.4),(90,.15),(200,.35)),eyeBlink=b([16,70,124,188])))
        face('Luna',dict(mouthSmile=w((1,1.),(N,1.)),jawOpen=w((1,.3),(30,.5),(60,.25),(110,.5),(160,.3),(N,.45)),eyeSquint=w((1,.5),(N,.5)),eyeBlink=b([25,66,112,170,214])))
if __name__=='__main__':
    for L in(L1,L2): print('length cm',L*4,'real s per swing',round(2*pi*math.sqrt(L*.04/9.81),2),'frames',round(2*pi*math.sqrt(L*.04/9.81)*30*SLOW,1))
