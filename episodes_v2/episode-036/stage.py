"""Ep 36: a Cartesian diver. Bob may not touch the little diver in the jar; fed up, he leans on the rubber lid: the air in the diver shrinks, it sinks; he lets go, it rises. Motion solved, shown SLOW times slower. Units: 1 = 4 cm; z 0 = desk.
Scenes: A (Bob tries magic), T (he leans on the lid and lets go)."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); import props; from props import Kit,smooth as sm,glassware,liquid
BOOKS=[]; DESK_Z=0.; TOP=0.; RJ,HJ=.60,1.16; LV=.90; SLOW=3.2; P1,P2,P3=30,42,112; DP=7000.; DH=.42; Q=DH/1.02; DIP=.06      # press starts, is full, ends; pressure added (Pa); diver height, its scale; how deep the lid is pressed
NS=dict(A=150,T=215); pi=math.pi; fl=lambda f,x,y:(0.,np.array([0,0,1.])); HZ=HJ+.02
def lean(f,Sm):      # both palms on the lid
    h=.16*(1-sm(P1-14,P1,f))-DIP*press('T',f)+.20*sm(P3+6,P3+16,f); w=1-sm(P3+8,P3+30,f); o={s:((k*.15,.06,HZ+.012+h),(-k*.25,-1.,-.05),(0,0,-1),w) for s,k in(('l',1),('r',-1))}
    if f>P3+12: v=sm(P3+12,P3+24,f)*(1-sm(P3+52,P3+80,f)); o={s:(Sm+np.array([k*.25,-.32,.04]),(-k*.15,-.1,1.),(0,-1.,-.1),v) for s,k in(('l',1),('r',-1))}
    return o
def magic(f,Sm):      # arms out over the jar, fingers wiggle: sink!
    w=sm(8,26,f)*(1-sm(96,112,f)); q=.05*math.sin(f*.55); return {s:(np.array([k*.28,.22,1.40+k*q]),(-k*.35,-1.,-.1),(-k*.1,0,-1.),w) for s,k in(('l',1),('r',-1))}
Y=.68; LX=-1.25
TAKES=dict(
 A=dict(N=NS['A'],cast=dict(Bob=dict(clip='quarrel2',start=lambda i:96+max(0,i)*.62,x=0,y=Y,stand=(0,Y),aim=-90,floor=fl,neck=.4,lift=lambda f:-16*(1-sm(96,116,f)),keys=lambda f:(-30*sm(120,134,f),-2,0),hold=magic),
                            Luna=dict(clip='laugh2',start=lambda i:60+max(0,i)*.5,x=LX,y=.15,stand=(LX,.15),aim=-60,floor=fl,neck=.4,keys=lambda f:(0,-3,0)))),
 T=dict(N=NS['T'],cast=dict(Bob=dict(clip='shrug2',start=lambda i:12+max(0,i)*.5,x=0,y=Y,stand=(0,Y),aim=-90,floor=fl,neck=.4,lift=lambda f:-20-5*press('T',f)+26*sm(P3+4,P3+20,f),keys=lambda f:(-34*(sm(64,78,f)-sm(98,108,f)),-6-15*sm(54,68,f)+6*sm(P3+6,P3+26,f),0),hold=lean),
                            Luna=dict(clip='scare2',start=lambda i:150+max(0,i)*.5,x=LX,y=.15,stand=(LX,.15),aim=-55,floor=fl,neck=.4,keys=lambda f:(0,-2,0)))))
bn=((-1.2,-6.4,4.0),(0,-.2,1.0),300)
SHOTS={s:dict(N=NS[s],who=['Bob','Luna'],bounce=bn) for s in TAKES}
ZT=.14+LV-.02-DH; ZB=.14+.02      # diver's lowest point when floating at the top / resting on the floor
press=lambda shot,f:0. if shot!='T' else sm(P1,P2,f)*(1-sm(P3,P3+8,f))
def dive(n=260):
    """diver: 1.00 g, solid volume .55 ml + air V. Air follows Boyle's law with depth and the added pressure; drag and carried water included. z of its foot in units; V share"""
    m=1.00e-3; Vs=.55e-6; V0=.47e-6; z=ZT; w=0.; dt=1/30/SLOW/40; O=[]; A=5.0e-5
    for f in range(-39,n-39):
        O.append((z,v if f>-39 else 1.))
        for _ in range(40):
            d=(LV+.14-z-DH*.75)*.04; P=101325+DP*press('T',f)+9810*d; v=101325/P; a=(1000*(Vs+V0*v)*9.81-m*9.81-.5*1000*.9*A*w*abs(w))/(m*1.5); w+=a*dt; z+=w*dt/.04
            if z>ZT: z=ZT; w=min(0,w)
            if z<ZB: z=ZB; w=max(0,-.2*w)
    return np.array(O)
D_=dive()
def set_(G):
    K=Kit(G); shot=G['shot']; K.park(); wt=K.mat('water',(.80,.94,.98),rough=0,trans=1,ior=1.333); glassware(K,'jar',(0,0,0),RJ,HJ); liquid(K,'waterJ',(0,0,0),RJ,HJ,lambda f:LV,wt)
    rb=K.mat('balloon',(.62,.04,.05),rough=.28,coat=.4,sss=.2,sssr=(.4,.05,.04)); a=np.linspace(0,2*np.pi,72,endpoint=False); rs=[0,.10,.25,.40,.52,.62,.72,.82,.90,.96,1.0]; Ro=RJ+.05; fr=[]
    for f in range(K.F0,K.F0+K.T):
        d=DIP*press(shot,f); V=[]
        for r in rs: q=r*Ro; h=HZ-(d if q<.32 else d*(1-math.log(max(q,.32)/.32)/math.log(Ro/.32))); V+=[(q*math.cos(t),q*math.sin(t),h) for t in a]
        for q,h in((Ro+.022,HJ-.01),(Ro+.026,HJ-.06),(Ro+.022,HJ-.13),(Ro+.028,HJ-.155),(Ro+.022,HJ-.18)): V+=[(q*math.cos(t)*(1+(.004*math.sin(9*t) if h<HJ-.1 else 0)),q*math.sin(t),h+(.018*math.sin(7*t+1) if h<HJ-.14 else 0)) for t in a]
        fr.append(np.array(V))
    n=len(rs)+5; o=K.mesh('membrane',fr[0],[(i*72+j,(i+1)*72+j,(i+1)*72+(j+1)%72,i*72+(j+1)%72) for i in range(n-1) for j in range(72)],rb); K.anim(o,fr); K.tube('bandring',[((Ro+.03)*math.cos(t),(Ro+.03)*math.sin(t),HJ-.09) for t in np.linspace(0,2*np.pi,80)],.028,K.mat('band',(.70,.52,.20),rough=.5),10)
    # diver: rubber bulb on a small glass tube, brass nut as weight; the water inside the tube climbs as the air shrinks
    bulb=K.mat('bulb',(.80,.10,.03),rough=.4,coat=.3); tg=K.mat('tubeglass',(.95,.98,.98),rough=0,trans=1,ior=1.47); br=K.mat('brass',(.78,.56,.20),rough=.25,metal=1); yl=K.mat('stripe',(.90,.72,.05),rough=.5)
    L=[K.lathe('diverbulb',[(0,DH),(.07,DH-.01),(.125,DH-.06),(.145,DH-.14),(.135,DH-.26),(.105,DH-.36),(.12,DH-.38),(.12,DH-.44),(.095,DH-.45)],bulb,(0,0,0),40),K.lathe('divertube',[(.092,DH-.44),(.092,.20),(.05,.06),(.036,.0),(.026,.0),(.040,.07),(.078,.21),(.078,DH-.44)],tg,(0,0,0),40),K.lathe('divernut',[(.095,.22),(.155,.22),(.165,.235),(.165,.335),(.155,.35),(.095,.35)],br,(0,0,0),6),K.lathe('diverstripe',[(.0935,.42),(.0955,.425),(.0955,.475),(.0935,.48)],yl,(0,0,0),40)]
    for q in L: q.visible_shadow=q.name!='divertube'
    for f in range(K.F0,K.F0+K.T):
        z=D_[min(f+39,len(D_)-1),0] if shot=='T' else ZT-.006*(1+math.sin(f*.16))
        for q in L: q.scale=(Q,Q,Q); q.location=(.012*math.sin(f*.09),.01*math.cos(f*.07),z); q.rotation_euler=(.02*math.sin(f*.11),.025*math.sin(f*.083),f*.004); q.keyframe_insert('location',frame=f); q.keyframe_insert('rotation_euler',frame=f)
def faces(G,shot):
    face,b=G['face'],G['blink']; w=lambda *a:list(a); N=NS[shot]
    if shot=='A':
        face('Bob',dict(browDownLeft=w((1,.5),(30,.8),(100,.8),(N,.7)),browDownRight=w((1,.5),(30,.8),(100,.8),(N,.7)),eyeSquint=w((1,.3),(40,.7),(96,.5),(116,.3)),mouthPress=w((1,.5),(90,.7),(104,.0)),jawOpen=w((96,.0),(112,.35),(126,.05),(140,.2)),mouthFrown=w((90,.2),(110,.8)),eyeBlink=b([16,70,104,138])))
        face('Luna',dict(mouthSmile=w((1,.5),(60,.9),(N,1.)),jawOpen=w((40,.0),(64,.25),(90,.08),(120,.3)),eyeSquint=w((1,.1),(70,.45)),eyeBlink=b([22,66,118])))
    else:
        face('Bob',dict(browDownLeft=w((1,.6),(44,.4),(64,.0)),browDownRight=w((1,.6),(44,.4),(64,.0)),mouthPress=w((1,.5),(56,.4),(68,.0)),browInnerUp=w((56,.0),(72,.9),(P3,.8),(P3+14,1.),(N,.5)),eyeWide=w((56,.0),(72,.7),(P3,.3),(P3+14,.7),(P3+70,.1)),jawOpen=w((60,.0),(74,.4),(P3,.12),(P3+14,.5),(P3+44,.1),(P3+80,.3)),mouthSmile=w((P3+36,.0),(P3+74,.95),(N,1.)),eyeBlink=b([20,58,96,P3+36,P3+84])))
        face('Luna',dict(mouthSmile=w((1,.7),(60,.5),(100,.9),(N,1.)),browOuterUpLeft=w((50,.1),(74,.6)),jawOpen=w((60,.0),(80,.2),(110,.05),(P3+40,.3)),eyeBlink=b([30,78,126,176])))
if __name__=='__main__': print([(f,D_[f+39].round(3).tolist()) for f in(30,44,60,80,100,120,140,160,190)],'top',ZT,'floor',ZB)
