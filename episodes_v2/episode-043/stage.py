"""Ep 43: a giant stands behind Bob: his own shadow. Luna holds the flashlight, steps back (the giant shrinks), comes close again (it grows), and Bob plays giant. The shadow is really cast by the small lamp in Luna's hands.
Scenes: H (Bob is scared), T (Luna walks back and forth), G (Bob flexes). Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,torch
BOOKS=[]; DESK_Z=0.; TOP=0.; TH=math.radians(60); D=np.array([math.cos(TH),math.sin(TH),0]); E_=np.array([-D[1],D[0],0]); UP=np.array([0,0,1.]); YW=1.85; HB=1.72; ZL=.78; NEAR=1.0; ARM=.46; RG=.30; WALK=1.9      # light direction (Luna -> Bob -> card), its left; card behind Bob; lamp height, nearest lamp, shoulders to lamp, lamp to hands, way she walks
NS=dict(H=150,T=215,G=150); fl=lambda f,x,y:(0.,np.array([0,0,1.])); B1,B2,F1,F2=12,98,118,204
way=lambda f:sm(B1,B2,f)*(1-sm(F1,F2,f))      # 0 near, 1 far
def lamp(f,Sm):      # both hands on the flashlight; it goes where her shoulders go
    p=Sm*[1,1,0]+D*(ARM-RG)+UP*(ZL-.02); return {s:(p+E_*k*.13-D*.07*(k>0),tuple(D+UP*.1),tuple(-E_*k),1.) for s,k in(('l',1),('r',-1))}
FB=math.radians(-116); FBd=np.array([math.cos(FB),math.sin(FB),0]); FBl=np.array([-FBd[1],FBd[0],0])
def muscles(f,Sm):
    k=.5-.5*math.cos(max(0,f-30)*2*math.pi/40) if f>30 else 0.; w=sm(6,28,f); return {h:(Sm+FBl*s*(.49-.06*k)+FBd*.06+UP*(.25+.06*k),tuple(-FBl*s*.45+UP),tuple(-FBl*s+FBd*-.25-UP*.35),w) for h,s in(('l',1),('r',-1))}
LN=-D*(NEAR+ARM+.10); luna=dict(x=LN[0],y=LN[1],aim=60,floor=fl,neck=.4,hold=lamp,curl=(48,62,40))
bob=dict(x=0,y=0,stand=(0,0),floor=fl,neck=.4)
TAKES=dict(
 H=dict(N=NS['H'],cast=dict(Luna=dict(clip='shrug2',start=lambda i:12+max(0,i)*.5,stand=(LN[0],LN[1]),**luna),
                            Bob=dict(clip='scare2',start=lambda i:196+max(0,i)*.75,aim=-38,keys=lambda f:(52-6*math.sin(f*.5),-14,0),lift=lambda f:3*sm(4,18,f),**bob))),
 T=dict(N=NS['T'],cast=dict(Luna=dict(clip='back1',start=lambda i:22+84*way(max(1,i)),heading=math.radians(196),face=tuple(D),**{k:v for k,v in luna.items() if k!='aim'}),
                            Bob=dict(clip='scare2',start=lambda i:150+max(0,i)*.4,aim=-38,keys=lambda f:(50,-12+8*way(f),0),**bob))),
 G=dict(N=NS['G'],cast=dict(Luna=dict(clip='shrug2',start=lambda i:12+max(0,i)*.5,stand=(LN[0],LN[1]),**luna),
                            Bob=dict(clip='shrug2',start=lambda i:12+max(0,i)*.5,aim=-116,hold=muscles,curl=(70,80,58),keys=lambda f:(0,-4,0),**bob))))
bn=((-1.2,-6.4,4.2),(0,-.2,1.2),300)
SHOTS={s:dict(N=NS[s],who=['Bob','Luna'],bounce=bn) for s in TAKES}
def pos(shot):      # lamp, from Luna's solved hands, smoothed
    q=np.load(os.environ['MB_V2_WORK']+f'/v4/ep043/perf_{shot}.npz'); p=.5*(q['Luna_palm_l']+q['Luna_palm_r']); k=np.hanning(9)[1:-1]; k/=k.sum(); p=np.stack([np.convolve(np.pad(p[:,i],3,mode='edge'),k,'valid') for i in range(3)],1); return lambda f:p[min(max(int(f)-1,0),len(p)-1)]+D*RG
def height(P,z=ZL): a=-float(np.dot(P,D)); return z+(HB-z)*(YW+a)/a      # top of Bob's shadow on the card
def set_(G):
    K=Kit(G); shot=G['shot']; K.park(); wh=K.mat('card',(.80,.77,.72),rough=.9); wd=K.wood('foot',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); L=[K.box('whitecard',(4.6,.06,4.7),(0,0,2.35),wh,.01),K.box('cardfoot',(2.2,.6,.14),(0,.32,.07),wd,.02)]; M=K.Matrix if hasattr(K,'Matrix') else __import__('mathutils').Matrix
    c=D*YW+[.0,0,0]
    for o in L: o.matrix_world=M.Translation(tuple(c))@M.Rotation(TH-math.pi/2,4,'Z')@o.matrix_world
    P=pos(shot); aim=lambda f:P(f)*[1,1,0]+D*3+UP*(ZL+.62); d=lambda f:YW-float(np.dot(P(f),D)); torch(K,'torch',P,lambda f:58*d(f)**2,aim,cone=84,L=.62)      # turned down as it comes closer, so the card stays equally bright
def faces(G,shot):
    face,b=G['face'],G['blink']; w=lambda *a:list(a); N=NS[shot]
    if shot=='H':
        face('Bob',dict(browInnerUp=w((1,.8),(20,1.),(N,.9)),eyeWide=w((1,.6),(14,1.),(N,.7)),jawOpen=w((1,.15),(14,.6),(50,.3),(80,.45),(N,.25)),mouthFrown=w((1,.3),(N,.5)),eyeBlink=b([48,92,130])))
        face('Luna',dict(mouthSmile=w((1,.7),(N,1.)),eyeBlink=b([30,90])))
    elif shot=='T':
        face('Bob',dict(browInnerUp=w((1,.8),(B2,.5),(F2,.9)),eyeWide=w((1,.6),(B2,.1),(F1,.1),(F2-20,.8)),jawOpen=w((1,.25),(B2,.0),(F1+20,.1),(F2-10,.45)),mouthSmile=w((30,.0),(B2,.5),(F1+30,.0)),eyeBlink=b([26,70,112,150,196])))
        face('Luna',dict(mouthSmile=w((1,.7),(N,1.)),eyeBlink=b([30,90,150])))
    else:
        face('Bob',dict(browDownLeft=w((1,.2),(40,.6),(90,.1)),browDownRight=w((1,.2),(40,.6),(90,.1)),mouthSmile=w((1,.3),(70,.8),(N,1.)),jawOpen=w((30,.0),(44,.5),(70,.1),(86,.5),(110,.1)),eyeBlink=b([22,64,116])))
        face('Luna',dict(mouthSmile=w((1,.7),(N,1.)),eyeBlink=b([30,90])))
if __name__=='__main__': print('shadow top near/far',[round(height(-D*q),2) for q in(NEAR,NEAR+WALK)],'times',[round(height(-D*q)/HB,2) for q in(NEAR,NEAR+WALK)])
