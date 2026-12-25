"""Ep 100: a wooden skater turns on a ball-bearing plate, two brass balls far out on her arms. A cord pulls the balls in: she spins four times as fast. The cord is let out again, and she slows down. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; N=320; ZT=.42; ZARM=2.42; ROUT,RIN=1.42,.36; IN=(96,126); OUT=(214,240); MB=26.; IB=5.2; OM0=3.1; DRAG=.035      # plate; height of the arms; balls out and in; grams of one ball; everything else (g units2); spin at the start (rad/s); bearing
r_=lambda f: ROUT-(ROUT-RIN)*(sm(*IN,f)-sm(*OUT,f))
inert=lambda f: IB+2*MB*(r_(f)**2+.4*.2**2)
def solve():
    L=OM0*inert(0); a=.55; O=[]; sub=20; dt=1/30/sub
    for f in range(-39,N+6):
        O.append((a,L/inert(f)))
        for j in range(sub): L*=1-DRAG*dt; a+=L/inert(f+j/sub)*dt
    return O
SO=solve(); at=lambda f:SO[min(max(0,f+39),len(SO)-1)]
who=dict(Bob=('ep005:K',(-1.95,-1.85,0,-50),0),Luna=('ep009:U',(1.95,-1.9,0,-145),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.2),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G_):
    K=Kit(G_); K.park(); TT=range(K.F0,K.F0+K.T); wl=K.wood('dollw',(.66,.45,.25),(.88,.68,.44),axis=2,rough=.42); wd=K.wood('postw',(.18,.09,.04),(.38,.21,.10),axis=0,rough=.45); st=K.mat('steel',(.72,.72,.74),rough=.12,metal=1); br=K.mat('brass',(.80,.56,.20),rough=.14,metal=1); rd=K.mat('dress',(.62,.03,.05),rough=.42,coat=.35); wh=K.mat('white',(.86,.88,.90),rough=.25,coat=.5); hr=K.mat('hairw',(.10,.045,.02),rough=.5,coat=.3); co=K.mat('cord',(.80,.76,.66),rough=.9)
    K.lathe('base',tight([(0,0),(1.15,0),(1.18,.03),(1.15,.16),(.55,.20),(.52,ZT-.10),(0,ZT-.10)]),wd,(0,0,0),96)
    from scipy.interpolate import CubicSpline
    def turned(nm,P,m,n=60,seg=64): Q=np.array(P,float); u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))]; q=CubicSpline(u,Q)(np.linspace(0,u[-1],n)); q[:,0]=np.maximum(q[:,0],0); return K.lathe(nm,[tuple(x) for x in q],m,(0,0,0),seg)
    o=[K.lathe('plate',tight([(0,ZT-.09),(.98,ZT-.09),(1.0,ZT-.07),(1.0,ZT-.02),(.98,ZT),(0,ZT)]),wh,(0,0,0),96)]
    for i in range(3): a=2*math.pi*i/3; q=K.box(f'tick{i}',(.16,.03,.006),(0,0,0),rd if i==0 else st,.002); [setattr(v,'co',v.co+K.V((.86,0,ZT+.003))) for v in q.data.vertices]; q.data.transform(__import__('mathutils').Matrix.Rotation(a,4,'Z')); o.append(q)
    o+=[turned('legs',[(.0,ZT),(.15,ZT),(.16,ZT+.05),(.09,ZT+.16),(.085,ZT+.45),(.12,ZT+.85),(.14,ZT+1.05)],wl),turned('skirt',[(.17,1.98),(.22,1.86),(.36,1.66),(.60,1.48),(.68,1.43),(.66,1.41),(.40,1.52),(.12,1.62)],rd,70,96),turned('body',[(.0,1.60),(.15,1.70),(.155,1.95),(.20,2.20),(.215,2.36),(.17,2.50),(.085,2.58),(.07,2.66)],rd),turned('head',[(.05,2.60),(.12,2.68),(.195,2.80),(.21,2.94),(.17,3.07),(.09,3.13),(.055,3.14)],wl),turned('hair',[(.215,2.90),(.232,2.98),(.20,3.09),(.12,3.165),(.058,3.18)],hr)]
    b=K.lathe('bun',[(0,-.10)]+[(.10*math.cos(t),.10*math.sin(t)) for t in np.linspace(-1.4,1.4,16)]+[(0,.10)],hr,(0,0,0),32); [setattr(v,'co',v.co+K.V((0,.23,2.99))) for v in b.data.vertices]; o.append(b)
    M=__import__('mathutils').Matrix; rod=K.cyl('arms',.035,2*(ROUT+.30),(0,0,0),st,bev=.006); rod.data.transform(M.Translation((0,0,ZARM))@M.Rotation(math.pi/2,4,'Y')); o.append(rod)
    for s in(-1,1):
        q=K.cyl(f'end{s}',.06,.05,(0,0,0),br,bev=.01); q.data.transform(M.Translation((s*(ROUT+.29),0,ZARM))@M.Rotation(math.pi/2,4,'Y')); o.append(q); q=turned(f'sleeve{s}',[(.10,0),(.095,.10),(.075,.17),(.05,.19)],rd,20,32); q.data.transform(M.Translation((s*.14,0,ZARM))@M.Rotation(s*math.pi/2,4,'Y')); o.append(q)
    ba=[]
    for s in(-1,1): q=K.lathe(f'ball{s}',[(.034,-.20)]+[(.21*math.cos(t),.21*math.sin(t)) for t in np.linspace(-1.35,1.35,36)]+[(.034,.20)],br,(0,0,0),64); q.data.transform(M.Rotation(math.pi/2,4,'Y')); ba.append((q,s))
    tu=K.cyl('crown',.05,.16,(0,0,0),br,bev=.01); tu.data.transform(M.Translation((0,0,3.24))); o.append(tu)
    # cords: from each ball over a tiny pulley at the crown, then up; as much goes up as the balls come in
    fr={-1:[],1:[]}; up=[]; ri=K.lathe('swivel',tight([(0,-.05),(.07,-.05),(.085,-.03),(.085,.03),(.07,.05),(0,.05)]),br,(0,0,0),32); hk=K.cyl('pull',.02,4.,(0,0,0),st,bev=.004); ln=lambda r:math.hypot(r-.05,3.33-ZARM-.20)
    for f in TT:
        a,w=at(f); r=r_(f); z=3.62+ln(ROUT)-ln(r)
        for q in o: q.rotation_euler=(0,0,a); q.keyframe_insert('rotation_euler',frame=f)
        for q,s in ba: q.location=(s*r*math.cos(a),s*r*math.sin(a),ZARM); q.rotation_euler=(0,0,a); q.keyframe_insert('location',frame=f); q.keyframe_insert('rotation_euler',frame=f); c=np.array([math.cos(a),math.sin(a),0])*s; fr[s].append(np.array([c*r+[0,0,ZARM+.20],c*.05+[0,0,3.33],[0,0,z]]))
        ri.location=(0,0,z); hk.location=(0,0,z+2.); ri.keyframe_insert('location',frame=f); hk.keyframe_insert('location',frame=f)
    for s in(-1,1): K.tube(f'cord{s}',np.array(fr[s]),.012,co,8)
def faces(G_,shot): watch(G_,IN[0]+8,True)
if __name__=='__main__': print('inertia',round(inert(0),1),round(inert(150),1),[(f,'%.1f rad/s'%at(f)[1]) for f in(0,90,110,126,200,240,300)],'turns',[(f,round(at(f)[0]/6.283,1)) for f in(96,126,214,300)])
