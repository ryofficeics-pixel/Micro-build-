"""Ep 74: a jar lid is stuck. A string round it, over a wheel to a weight, pulls all the time and cannot turn it. Warm air heats the lid; steel grows more than glass, the grip fades, the lid turns. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,dryer,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; N=370; ON=130; LAPSE=4.; RJ,HJ=1.0,2.55; RL=.86; ZL=2.36; HL=.36; RW=.32; PX=2.25; ZT=ZL+HL*.45; WM=.40; RM=.30; HM=.62
AS,AG=12e-6,9e-6; TAIR,HA=88.,85.; CAP=.22e-3*7850*490+650; TA=22.      # steel, glass; blower air, its heat transfer; lid + rubber ring J/m2K
GRIP0=52e-6; TORQUE=WM*9.81*RL*.04; DROP=1.42      # how much too tight the lid is (diameter, m); weight's pull; how far the weight can go
def solve():
    TL,TG,x=TA,TA,0.; O=[]; need=.65      # share of the first grip that the weight can just overcome
    for f in range(-39,N+6):
        grip=max(0,GRIP0-(AS*(TL-TA)-AG*(TG-TA))*2*RL*.04)/GRIP0; O.append((TL,TG,grip,x)); on=1. if f>=ON else 0.
        for _ in range(40):
            dt=1/30/40; q=on*HA*(TAIR-TL)-14*(TL-TA)-60*(TL-TG); TL+=q/CAP*dt*LAPSE; TG+=(60*(TL-TG)-10*(TG-TA))/(2.6e-3*2500*840)*dt*LAPSE
            if grip<need and x<DROP: x=min(DROP,x+(need-grip)*9.*dt*(1 if x<DROP-.02 else .5))
    return O
SO=solve(); GO=next((f for f in range(N) if SO[f+39][3]>.004),None); END=next((f for f in range(N) if SO[f+39][3]>=DROP-1e-3),None)
who=dict(Bob=('ep005:K',(-2.0,-2.0,0,-50),0),Luna=('ep009:U',(1.45,-2.25,0,-145),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def heap(n=70,r=.185,seed=2):      # sweets dropped into the jar and shaken down
    g=np.random.default_rng(seed); R=RJ-.09; P=np.stack([g.uniform(-.6,.6,n),g.uniform(-.6,.6,n),np.linspace(.3,5.5,n)],1); r_=r*g.uniform(.94,1.0,n)
    for it in range(2600):
        P[:,2]-=.010 if it<2300 else .002
        for _ in range(3):
            D=P[:,None]-P[None]; d=np.linalg.norm(D,axis=2)+np.eye(n)*9; o=np.maximum(0,(r_[:,None]+r_[None])-d); P+=(D/d[:,:,None]*(o*.42)[:,:,None]).sum(1); h=np.hypot(P[:,0],P[:,1]); k=np.minimum(1,(R-r_)/np.maximum(h,1e-6)); P[:,:2]*=k[:,None]; P[:,2]=np.maximum(P[:,2],.14+r_)
    return P,r_
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); s=lambda f:SO[min(max(0,f+39),len(SO)-1)]; wx=K.wood('dstand',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); wd=K.wood('post',(.45,.27,.13),(.70,.48,.27),axis=2,rough=.5); st=K.mat('steel',(.72,.72,.74),rough=.25,metal=1); br=K.mat('brass',(.80,.56,.20),rough=.24,metal=1); sg=K.mat('string',(.86,.82,.72),rough=.9)
    # jar with neck
    gl=K.mat('jarglass',(.97,.99,.985),rough=0,trans=1,ior=1.47); w=.055; K.lathe('jar',tight([(0,0),(RJ-.10,0),(RJ-.02,.03),(RJ,.12),(RJ,1.86),(RJ-.04,2.04),(RL-.05,2.20),(RL-.06,2.28),(RL-.06,HJ),(RL-.09,HJ+.02),(RL-.12,HJ),(RL-.12,2.26),(RJ-.12,2.02),(RJ-w,1.84),(RJ-w,.17),(RJ-.10,.12),(0,.11)]),gl,(0,0,0),96).visible_shadow=False
    P,r_=heap(); cs=[(.75,.04,.05),(.95,.62,.05),(.06,.42,.16),(.92,.90,.86),(.10,.25,.62)]; ms=[K.mat(f'sweet{i}',c,rough=.25,coat=.5,sss=.2,sssr=(.1,.06,.04)) for i,c in enumerate(cs)]
    for i,(p,r) in enumerate(zip(P,r_)):
        if p[2]<2.2-r: K.lathe(f'sw{i}',[(0,-r)]+[(r*math.cos(t),r*math.sin(t)) for t in np.linspace(-1.35,1.35,11)]+[(0,r)],ms[(i*7)%5],tuple(p),24)
    # lid: painted steel, ribbed edge, stripes so that a turn can be seen
    a=np.linspace(0,2*math.pi,241)[:-1]; pr=[(RL-.03,0),(RL,.02),(RL,.07),(RL-.012,.10),(RL-.012,.24),(RL,.27),(RL,HL-.05),(RL-.03,HL),(RL-.14,HL+.015),(RL-.18,HL-.02),(.30,HL-.02),(.01,HL-.02)]; V=[]
    for j,(r,z) in enumerate(pr): q=r+(.010*np.cos(60*a) if 0<j<8 and j not in(3,4) else 0); V.append(np.stack([q*np.cos(a),q*np.sin(a),np.full(240,z)],1))
    rd=K.mat('lidred',(.70,.04,.03),rough=.28,coat=.6); wh=K.mat('lidwhite',(.90,.89,.85),rough=.3,coat=.5); lid=K.mesh('lid',np.concatenate(V).tolist(),[(j*240+i,j*240+(i+1)%240,(j+1)*240+(i+1)%240,(j+1)*240+i) for j in range(len(pr)-1) for i in range(240)],rd); lid.data.materials.append(wh); lid.data.polygons.foreach_set('material_index',[1 if (i//15)%2 and j>=8 else 0 for j in range(len(pr)-1) for i in range(240)])
    pn=K.box('lidmark',(.05,.012,HL-.10),(0,-RL-.004,HL/2),wh,.003)
    # string: turns round the lid with it, leaves at the front, runs to the wheel and down to the weight
    RS=RL+.018; wr=K.tube('wrap',np.array([(RS*math.cos(t),RS*math.sin(t),.15+.030*(t/(2*math.pi))) for t in np.linspace(-math.pi/2-2.5*2*math.pi,-math.pi/2,275)]),.014,sg,6); fr=[]; z0=ZT; wg=K.cyl('weight',RM,HM,(0,0,0),br); hk=K.cyl('weighthook',.03,.16,(0,0,0),st); yw=-RS
    wh_=K.lathe('wheel',[(.05,-.05),(RW+.05,-.055),(RW+.05,-.035),(RW-.015,-.012),(RW-.015,.012),(RW+.05,.035),(RW+.05,.055),(.05,.05)],K.mat('wheelm',(.80,.60,.22),rough=.35,metal=1),(PX,yw,ZT-RW),64,(math.pi/2,0,0)); dots=[K.cyl(f'wdot{i}',.045,.125,(0,0,0),st) for i in range(3)]
    K.box('wpost',(.20,.20,ZT-RW+.10),(PX,yw+.26,(ZT-RW+.10)/2),wd,.02); K.box('wfoot',(.95,.95,.12),(PX,yw+.35,.06),wx,.03); K.cyl('axle',.045,.42,(PX,yw+.10,ZT-RW),st,(math.pi/2,0,0)); zw0=1.52+.18
    for f in TT:
        TL,TG,gp,x=s(f); th=x/RS; lift=th/(2*math.pi)*.30
        for o in(lid,): o.location=(0,0,ZL+lift); o.rotation_euler=(0,0,th); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
        pn.location=(RL*math.sin(th)*1.004,-RL*math.cos(th)*1.004,ZL+lift+HL/2); pn.rotation_euler=(0,0,th); pn.keyframe_insert('location',frame=f); pn.keyframe_insert('rotation_euler',frame=f); wr.location=(0,0,ZL+lift); wr.rotation_euler=(0,0,0); wr.keyframe_insert('location',frame=f)
        zt=zw0-x; wg.location=(PX+RW,yw,zt-HM/2-.12); hk.location=(PX+RW,yw,zt-.06); [o.keyframe_insert('location',frame=f) for o in(wg,hk)]
        a_=np.linspace(math.pi/2,0,14); fr.append(np.array([(u*PX,yw,ZL+lift+.1425+(ZT+.014-ZL-lift-.1425)*u) for u in np.linspace(0,1,12)[:-1]]+[(PX+(RW+.014)*math.cos(t),yw,ZT-RW+(RW+.014)*math.sin(t)) for t in a_]+[(PX+RW+.014*(1-u),yw,ZT-RW+(zt-ZT+RW)*u) for u in np.linspace(0,1,10)[1:]]))
        for i,o in enumerate(dots): t=-x/RW+i*2*math.pi/3; o.location=(PX+.19*math.cos(t),yw,ZT-RW+.19*math.sin(t)); o.rotation_euler=(math.pi/2,0,0); o.keyframe_insert('location',frame=f)
    K.tube('line',np.array(fr),.014,sg,6)
    zd=ZL+HL/2; K.box('dblock',(2.6,1.7,zd-1.0),(-4.0,.25,(zd-1.0)/2),wx,.05); dryer(K,[(0,0,1,-5.15),(1,0,0,.12),(0,1,0,zd),(0,0,0,1)],[(ON,N+5)])
def faces(G,shot): watch(G,GO+4,True)
if __name__=='__main__':
    print('starts to turn',GO,'weight down',END,'turn of the lid %.0f deg'%math.degrees(DROP/(RL+.018)))
    for f in range(60,290,20): a,b,g,x=SO[f+39]; print(f,'lid %.0f C glass %.0f C grip %.2f weight %.2f'%(a,b,g,x))
