"""Ep 106: a card lies on a glass, a coin on the card. Bob pulls the card away slowly: the coin comes along. Luna jerks it away: the coin stays where it is and drops into the glass.
Scenes: P (slow pull, real time), J (jerk, shown 4 times slower). Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,idle,smooth as sm,tight,coin
BOOKS=[]; DESK_Z=0.; TOP=0.; UP=np.array([0,0,1.]); NS=dict(P=150,J=190); TZ=.70; RG,HG,FL,WL=.125,.44,.026,.010; CW,CT=.36,.004; RC,CH=.060,.010; ZC=TZ+HG+CT; MU=.18; G=9.8
P0,P1,DX=26,112,.37      # slow pull: first and last frame, how far
REL,V,SLOW=66,3.6,4.     # the jerk: frame, speed (m/s), times slowed
def solve():
    O={}; x=vx=xc=vc=vz=0.; z=ZC; sub=80; dt=1/30/SLOW/sub; log={}
    for f in range(-39,NS['J']+8):
        O[f]=(xc,x,z,0. if 'land' not in log else (f-log['land'])/30/SLOW)
        if f<REL: continue
        for _ in range(sub):
            stop=.46; a=V/.012; vc=min(V,vc+a*dt) if xc<stop-.5*vc*vc/60 else max(0.,vc-60*dt); xc+=vc*dt
            if xc-CW/2<x and z>=ZC-1e-9: vx=min(vc,vx+MU*G*dt)
            else:
                if 'off' not in log: log['off']=(f,round(x,4),round(vx,3))
                vz-=G*dt; z+=vz*dt
                if z<TZ+FL: z=TZ+FL; log.setdefault('land',f); vz=-.26*vz if vz<-.5 else 0.; vx*=.3
                r=RG-WL-RC-.004
                if abs(x)>r and z<ZC-.03: x=math.copysign(r,x); vx*=-.3
            x+=vx*dt
            if 'land' in log: vx*=1-30*dt
    return O,log
SO,LOG=solve()
def at(shot,f):      # card, coin, height of the coin, time since it landed
    if shot=='P': u=min(1,max(0,(f-P0)/(P1-P0))); x=DX*(u*u*u*(10-15*u+6*u*u)); return x,x,ZC,0.
    return SO[int(min(max(-39,f),NS['J']+7))]
def hands(shot):
    def h(f,Sm): xc=at(shot,f)[0]; e=.010*sm(6,20,f); return {'l':(np.array([xc+CW/2-.012,.045,ZC+.020]),(-.10,-.99,-.05),(0,0,-1),1.),'r':(np.array([-RG-.022,.020,TZ+.24]),(.25,-.96,0),(1,.1,0),1.)}
    return h
f0=lambda f,x,y:(0.,UP)
yw=lambda K_,a:(lambda f:(K_(f)[0]+a,)+tuple(K_(f)[1:]))      # the clips look 35 degrees aside: turn the head back
bob=lambda **q:dict(dict(clip='shrug2',start=lambda i:12+max(0,i)*.28,floor=f0,neck=.4),**q)
luna=lambda **q:dict(dict(clip='scare2',start=idle(.23),floor=f0,neck=.4),**q)
LAND=LOG['land']
def hey(f,Sm): w=sm(LAND+10,LAND+26,f); return {s:(Sm+np.array([k*.30+.05,-.20,-.06]),(k*.55,-.75,.35),(0,-.3,.95),w) for s,k in(('l',1),('r',-1))}
TAKES=dict(
 P=dict(N=NS['P'],cast=dict(Bob=bob(x=.10,y=.40,stand=(.10,.40),aim=-88,hold=hands('P'),curl=(26,34,26),lift=-5,keys=lambda f:(-8+16*sm(P0,P1,f)-34*sm(P1+8,P1+26,f),-12+4*sm(60,100,f)+12*sm(P1+6,P1+24,f),0)),Luna=luna(x=-.60,y=.28,stand=(-.60,.28),aim=-48,keys=lambda f:(56*sm(85,145,f),-6+12*sm(P1,P1+18,f),0)))),
 J=dict(N=NS['J'],cast=dict(Luna=luna(x=.10,y=.33,stand=(.10,.33),aim=-88,hold=hands('J'),curl=(26,34,26),lift=-6,keys=lambda f:(60*sm(85,145,f)-6-34*sm(LAND+16,LAND+34,f),-10+14*sm(LAND+8,LAND+28,f),0)),Bob=bob(square=-72,x=-.62,y=.30,stand=(-.62,.30),aim=-50,hold=hey,curl=(12,18,14),start=lambda i:12+max(0,i)*.25,lift=-4,keys=lambda f:(0,-6-8*sm(REL,LAND,f)+4*sm(60,100,f)+12*sm(LAND+8,LAND+26,f),0)))))
for T_ in TAKES.values():
    for c in T_['cast'].values(): c['keys']=yw(c['keys'],33)
bn=((-1.2,-6.4,4.2),(-.1,-.2,1.5),300)
SHOTS={s:dict(N=NS[s],who=['Bob','Luna'],bounce=bn) for s in TAKES}
def set_(G_):
    K=Kit(G_); shot=G_['shot']; K.park(); from mathutils import Matrix as M; TT=range(K.F0,K.F0+K.T); tp=K.wood('tablew',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); tl=K.wood('tablel',(.45,.27,.13),(.70,.48,.27),axis=2,rough=.5); go=K.mat('gold',(.90,.62,.22),rough=.22,metal=1); ca=K.mat('card',(.62,.05,.04),rough=.55,coat=.15); cw=K.mat('cardw',(.88,.86,.80),rough=.6); gl=K.mat('glass',(.97,.99,.985),rough=0,trans=1,ior=1.47)
    K.box('tab',(1.30,.40,.045),(.05,0,TZ-.0225),tp,.006); K.box('apron',(1.20,.025,.07),(.05,-.16,TZ-.08),tp,.004); [K.box(f'leg{sx}{sy}',(.05,.05,TZ-.045),(.05+sx*.59,sy*.15,(TZ-.045)/2),tl,.006) for sx in(-1,1) for sy in(-1,1)]
    R,H=RG,HG; g=K.lathe('glass',tight([(0,0),(R-.012,0),(R-.002,.010),(R+.004,H-.006),(R+.001,H),(R-.005,H-.002),(R-WL,FL+.014),(R-.022,FL+.001),(0,FL)],mn=.02),gl,(0,0,0),128); g.location=(0,0,TZ+.0004); g.visible_shadow=False
    b=CW/2-.016; parts=[K.box('card',(CW,CW,CT-.0006),(0,0,TZ+HG+CT/2),ca,.0008)]; fi=[(p*(1-.006/b),q*(1-.006/b)) for p,q in((-b,-b),(b,-b),(b,b),(-b,b))]; o=K.mesh('frame',[(p,q,0) for p,q in((-b,-b),(b,-b),(b,b),(-b,b))]+[(p,q,0) for p,q in fi],[(i,(i+1)%4,4+(i+1)%4,4+i) for i in range(4)],cw,False); o.location=(0,0,ZC+.0001); parts.append(o)
    c=coin(K,'coin',RC,CH,go); c.rotation_mode='QUATERNION'
    for f in TT:
        xc,x,z,tl_=at(shot,f)
        lf=.012*sm(0,.05,(xc-.10)) if shot=='J' else 0.      # off the glass the card is held a hair higher
        for o in parts: o.location.x=xc; o.keyframe_insert('location',frame=f)
        drop=max(0.,ZC-z)
        if tl_>0: a=.16*math.exp(-tl_/.14); ph=2*math.pi*8*tl_*(1+tl_*3); q=M.Rotation(a,3,(math.sin(ph),math.cos(ph),0)).to_quaternion(); up=RC*math.sin(a)
        else: a=.16*sm(0,HG*.8,drop); q=M.Rotation(a,3,(0,1,0)).to_quaternion(); up=RC*math.sin(a) if drop>HG-.06 else 0.
        c.rotation_quaternion=q; c.location=(x,0,z+up+.0003); c.keyframe_insert('location',frame=f); c.keyframe_insert('rotation_quaternion',frame=f)
def faces(G_,shot):
    face,b=G_['face'],G_['blink']; w=lambda *a:list(a); N=NS[shot]
    if shot=='P':
        face('Bob',dict(mouthPress=w((10,.2),(40,.6),(P1-6,.6),(P1+8,.0)),browInnerUp=w((P1-10,.1),(P1+10,1.),(N,.8)),mouthFrown=w((P1-4,.0),(P1+14,.7),(N,.5)),eyeBlink=b([18,56,92,P1+18]))); face('Luna',dict(mouthSmile=w((1,.3),(P1,.4),(P1+18,1.),(N,1.)),browInnerUp=w((P1-6,.1),(P1+14,.8)),eyeBlink=b([30,74,118,140])))
    else:
        face('Luna',dict(mouthPress=w((20,.1),(REL-4,.7),(REL+8,.0)),browDown=w((20,.0),(REL-4,.5),(REL+6,.0)),eyeWide=w((REL,.0),(REL+10,.6),(LAND+20,.1)),mouthSmile=w((LAND-4,.0),(LAND+14,1.),(N,1.)),jawOpen=w((REL,.0),(REL+12,.3),(LAND+14,.3),(N,.15)),eyeBlink=b([24,54,LAND+24,LAND+62]))); face('Bob',dict(eyeWide=w((REL,.1),(REL+10,1.),(LAND+40,.6),(N,.2)),browInnerUp=w((REL,.1),(REL+12,1.),(N,.8)),jawOpen=w((REL,.0),(REL+14,.7),(LAND+30,.4),(N,.25)),mouthSmile=w((LAND+6,.0),(LAND+34,.9),(N,1.)),eyeBlink=b([20,58,LAND+18,LAND+58])))
if __name__=='__main__': print(LOG,'| slow pull: most push needed',round(DX*5.77/((P1-P0)/30)**2,2),'rubbing can give',round(MU*G,2)); print([(f,)+tuple(round(float(q),3) for q in SO[f]) for f in range(64,130,4)])
