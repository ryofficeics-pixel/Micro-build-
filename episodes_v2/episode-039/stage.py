"""Ep 39: Bob's gold coin lies under a glass. Luna has water poured in, and it is gone; he accuses her, she tells him to look from above. Nothing is hidden: the picture is traced ray by ray through glass, water and the thin air gap under the glass.
Scenes: P (pour), H (Bob searches), Q (he accuses Luna), U (he looks in from above). Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,glassware,liquid,Pour,coin
BOOKS=[]; DESK_Z=0.; TOP=0.; RJ,HJ=.66,1.12; HC=.045; RC=.30; LV=.80; P=Pour(6.5,2.2,22,92,LV,rs=.060); NS=dict(P=185,H=150,Q=160,U=165); fl=lambda f,x,y:(0.,np.array([0,0,1.]))
up=lambda a,b,c,d,f:sm(a,b,f)*(1-sm(c,d,f))
def tap(f,Sm):      # Bob pats the glass side: it was here
    return {'r':((RJ+.02,.02,.72),(-.15,.5,.9),(-1.,0,0),up(0,14,60,82,f))}
def rim(f,Sm):      # both palms on the rim, then up in joy
    h=.20*(1-sm(8,26,f)); w=1-sm(86,104,f); o={s:((k*.46,.50,HC+HJ+.015+h),(-k*.15,-1.,-.1),(0,0,-1),w) for s,k in(('l',1),('r',-1))}
    if f>96: o={s:(Sm+np.array([k*.42,-.14,.36+.05*math.sin(f*.3)]),(k*.1,-.1,1.),(0,-1.,0),sm(96,116,f)) for s,k in(('l',1),('r',-1))}
    return o
def me(f,Sm):      # Luna: both palms shown, not me!
    return {s:(Sm+np.array([k*.34,-.30,-.14]),(k*.5,-.7,.35),(0,-.35,-1.) if 0 else (0,.3,-1.),up(34,50,108,126,f)) for s,k in(('l',1),('r',-1))}
TAKES=dict(
 P=dict(N=NS['P'],cast=dict(Luna=dict(clip='dir2',start=lambda i:84+max(0,i)*.62,x=-1.28,y=.30,stand=(-1.28,.30),aim=-70,floor=fl,neck=.4,keys=lambda f:(26*sm(70,90,f),-4,0)),
                            Bob=dict(clip='shrug2',start=lambda i:12+max(0,i)*.5,x=1.22,y=.10,stand=(1.22,.10),aim=-165,floor=fl,neck=.4,lift=lambda f:-10-8*up(70,92,150,170,f),keys=lambda f:(0,-4-4*sm(96,116,f),0)))),
 H=dict(N=NS['H'],cast=dict(Bob=dict(clip='look2',start=lambda i:30+max(0,i)*.8,x=1.02,y=.30,stand=(1.02,.30),aim=-140,lift=12,floor=fl,neck=.4),
                            Luna=dict(clip='scare2',start=lambda i:150+max(0,i)*.5,x=-1.25,y=.40,stand=(-1.25,.40),aim=-60,floor=fl,neck=.4))),
 Q=dict(N=NS['Q'],cast=dict(Bob=dict(clip='quarrel2',start=lambda i:20+max(0,i)*.8,x=1.05,y=.25,stand=(1.05,.25),aim=-165,floor=fl,neck=.4),
                            Luna=dict(clip='shrug2',start=lambda i:12+max(0,i)*.5,x=-1.22,y=.20,stand=(-1.22,.20),aim=-30,floor=fl,neck=.4,keys=lambda f:(14*math.sin(max(0,f-34)*.28)*up(34,50,96,112,f),-4+16*sm(118,136,f),0),hold=me))),
 U=dict(N=NS['U'],cast=dict(Bob=dict(clip='shrug2',start=lambda i:12+max(0,i)*.5,x=0,y=.86,stand=(0,.86),aim=-90,floor=fl,neck=.4,lift=lambda f:-26+34*sm(84,108,f),keys=lambda f:(-14*up(20,34,46,60,f),2-26*sm(66,82,f),0),hold=rim))))
bn=((-1.2,-6.4,4.0),(0,-.2,1.0),300)
SHOTS={s:dict(N=NS[s],who=list(TAKES[s]['cast']),bounce=bn) for s in TAKES}
def set_(G):
    K=Kit(G); shot=G['shot']; K.park(); wt=K.mat('water',(.86,.95,.98),rough=0,trans=1,ior=1.333); glassware(K,'jar',(0,0,HC),RJ,HJ)
    liquid(K,'waterJ',(0,0,HC),RJ,HJ,P.level if shot=='P' else lambda f:LV,wt,wave=P.wave if shot=='P' else None)
    if shot=='P': P.stream(K,'stream',wt,.14+HC)
    coin(K,'coin',RC,HC,K.mat('gold',(.86,.60,.22),rough=.24,metal=1),(0,0,0),.4)
def faces(G,shot):
    face,b=G['face'],G['blink']; w=lambda *a:list(a); N=NS[shot]
    if shot=='P':
        face('Luna',dict(mouthSmile=w((1,.5),(80,.8),(N,1.)),browOuterUpLeft=w((60,.1),(90,.5)),eyeBlink=b([20,70,122,160])))
        face('Bob',dict(mouthSmile=w((1,.7),(60,.5),(84,.0)),browInnerUp=w((66,.1),(92,.9),(N,.8)),eyeWide=w((66,.0),(92,.9),(150,.4)),jawOpen=w((76,.0),(96,.5),(140,.2)),eyeBlink=b([26,64,118,158])))
    elif shot=='H':
        face('Bob',dict(browInnerUp=w((1,.6),(N,.8)),eyeWide=w((1,.4),(40,.6),(N,.3)),mouthFrown=w((1,.4),(90,.7)),jawOpen=w((1,.1),(50,.22),(100,.05)),eyeBlink=b([24,80,126])))
        face('Luna',dict(mouthSmile=w((1,.5),(80,.9),(N,1.)),eyeSquint=w((1,.1),(80,.45)),eyeBlink=b([40,96,134])))
    elif shot=='Q':
        face('Bob',dict(browDownLeft=w((1,.6),(40,.9),(N,.5)),browDownRight=w((1,.6),(40,.9),(N,.5)),mouthFrown=w((1,.4),(50,.7)),jawOpen=w((10,.0),(24,.4),(34,.1),(46,.4),(58,.1),(72,.35),(88,.0)),eyeSquint=w((1,.2),(40,.5)),eyeBlink=b([32,90,140])))
        face('Luna',dict(browInnerUp=w((1,.3),(44,.8),(120,.3)),mouthSmile=w((40,.0),(70,.35),(124,.8)),jawOpen=w((44,.0),(56,.2),(74,.05),(118,.0),(130,.25)),eyeBlink=b([20,66,112,146])))
    else:
        face('Bob',dict(browInnerUp=w((1,.4),(40,.6),(70,1.),(N,.6)),eyeWide=w((1,.1),(66,.3),(78,.8),(130,.2)),jawOpen=w((60,.0),(78,.5),(110,.3),(N,.35)),mouthSmile=w((60,.1),(96,.9),(N,1.)),eyeBlink=b([22,56,112,146])))
if __name__=='__main__': print('arrives',P.ta,P.tb,'critical angle water-air',round(math.degrees(math.asin(1/1.333)),1),[round(P.level(f),2) for f in(30,60,100,140)])
