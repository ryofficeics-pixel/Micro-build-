"""Ep 106: a card lies half on a glass, half on a small table, a coin on the card right over the glass. Pulled slowly, the card takes the coin along. Jerked away, the coin stays where it is and drops into the glass. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,tight,glassware,coin
BOOKS=[]; DESK_Z=0.; TOP=0.; N=300; G=245.; XG,RG,HG,FL=-.98,.66,2.30,.12; CW,CT=1.90,.014; RC,CH=.31,.045; MU=.18; CUT=135; TX0,TX1=-.20,3.15      # glass; card; coin; rubbing; the table
P0,P1,XS=22,104,1.62      # slow pull: start, end, where the card's middle stops
REL,V,SLOW=170,60.,7.      # the jerk: frame, speed (units/s), times slowed; the first pull runs in real time
def solve():
    O={}; x0=XG
    for f in range(-40,CUT): u=min(1,max(0,(f-P0)/(P1-P0))); x=x0+(XS-x0)*(u*u*u*(10-15*u+6*u*u)); O[f]=(x,x,HG+CT,0.,0.)
    acc=max(abs(O[f+1][0]-2*O[f][0]+O[f-1][0])*900 for f in range(P0,P1))
    xc=x0; x=x0; vx=0.; z=HG+CT; vz=0.; th=om=0.; sub=100; dt=1/30/SLOW/sub; stop=TX1-.05-CW/2; t0=None; vc=0.; fall=None; land=None
    for f in range(CUT,400):
        O[f]=(xc,x,z,th,0. if land is None else (f-land)/30/SLOW)
        if f<REL: continue
        for _ in range(sub):
            vc=min(V,vc+V/.0025*dt) if xc<stop else 0.; xc=min(stop,xc+vc*dt); on=xc-CW/2<x-.0
            if on and z>=HG+CT-1e-6: vx=min(vc,vx+MU*G*dt)
            else:
                if fall is None: fall=(f,x-x0,vx)
                if xc-CW/2<x+RC and land is None and z>HG-.05: om-=2.5*dt/.004*.15      # the trailing edge of the card lifts for a moment
                vz-=G*dt; z+=vz*dt; th+=om*dt
                if z<FL+.004: z=FL+.004; land=land or f; vz=-.28*vz if vz<-3 else 0.; om=0.; vx*=.25
                r=RG-.07-RC
                if abs(x-XG)>r and z<HG-.1: x=XG+math.copysign(r,x-XG); vx*=-.3
            x+=vx*dt
            if land is not None: vx*=1-8*dt
    return O,acc,fall,land
SO,ACC,FALL,LAND=solve(); at=lambda f:SO[min(max(-40,f),399)]
who=dict(Bob=('ep005:K',(-2.20,-1.9,0,-40),0),Luna=('ep009:U',(1.75,-2.1,0,-155),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.0),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G_):
    K=Kit(G_); K.park(); from mathutils import Matrix as M,Euler; TT=range(K.F0,K.F0+K.T); wx=K.wood('dstand',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); wz=K.wood('dstandz',(.45,.27,.13),(.70,.48,.27),axis=2,rough=.5); ru=K.mat('rubber',(.03,.03,.032),rough=.6); go=K.mat('gold',(.90,.62,.22),rough=.22,metal=1); ca=K.mat('card',(.62,.05,.04),rough=.55,coat=.15); cw=K.mat('cardw',(.88,.86,.80),rough=.6); co=K.mat('cord',(.80,.76,.66),rough=.9); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1)
    glassware(K,'glass',(XG,0,0),RG,HG,floor=FL); xm=(TX0+TX1)/2; K.box('tab',(TX1-TX0,2.1,.14),(xm,0,HG-.07),wx,.02)
    for sx in(-1,1):
        for sy in(-1,1): K.box(f'leg{sx}{sy}',(.16,.16,HG-.13),(xm+sx*((TX1-TX0)/2-.14),sy*.90,(HG-.13)/2),wz,.02)
    for s in(-1,1): K.box(f'end{s}',(.07,.62,.16),(TX1-.02,s*.62,HG+.08),ru,.015)
    b=CW/2-.10; parts=[K.box('card',(CW,CW,CT-.002),(XG,0,HG+CT/2),ca,.003)]+[K.box(f'edge{i}',q,(XG,0,HG+CT/2+.0012),cw,.001) for i,q in enumerate(())]
    fr=[(-b,-b),(b,-b),(b,b),(-b,b)]; fi=[(p*(1-.035/b),q*(1-.035/b)) for p,q in fr]; o=K.mesh('frame',[(p,q,0) for p,q in fr+fi],[(i,(i+1)%4,4+(i+1)%4,4+i) for i in range(4)],cw,False); o.location=(XG,0,HG+CT+.0006); parts.append(o)
    ey=K.cyl('eyelet',.045,.012,(XG+CW/2-.07,0,HG+CT+.004),br,bev=.003); ln=K.tube('thread',[(0,0,0),(7.,0,0)],.011,co,8); ln.location=(XG+CW/2-.07,0,HG+CT+.012); parts+=[ey,ln]; base={o:o.location.x-XG for o in parts}
    c=coin(K,'coin',RC,CH,go); c.rotation_mode='QUATERNION'
    for f in TT:
        xc,x,z,th,tl=at(f)
        for o in parts: o.location.x=xc+base[o]; o.keyframe_insert('location',frame=f)
        if tl>0: a=abs(th)*math.exp(-tl/.10)*1.0+.10*math.exp(-tl/.12); ph=math.pi/2*0+ (2*math.pi*9)*tl*(1+tl*3); ax=(math.sin(ph),math.cos(ph)); q=M.Rotation(a,3,(ax[0],ax[1],0)).to_quaternion(); up=RC*math.sin(a)
        else: q=M.Rotation(th,3,'Y').to_quaternion(); up=0.
        c.rotation_quaternion=q; c.location=(x,0,z+up); c.keyframe_insert('location',frame=f); c.keyframe_insert('rotation_quaternion',frame=f)
def faces(G_,shot): watch(G_,REL+6,True)
if __name__=='__main__': print('slow pull: most push needed / rubbing can give',round(ACC,1),round(MU*G,1),'| coin leaves card',FALL,'lands',LAND); print([(f,)+tuple(round(float(q),2) for q in at(f)) for f in list(range(168,180))+list(range(180,240,6))])
