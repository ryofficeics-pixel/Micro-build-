"""Ep 128: a ball swings on a thread above a turntable. The table and the stand turn, the swing keeps its direction. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; N=450; TS=140; SLOW=1.6; G_=245.; L,A,RB=2.55,1.12,.20; ZD=.42; ZP=ZD+.36+L; RD=2.10; RP=1.72; W=math.pi/190; RW=.34; AW=math.radians(38); AP=math.radians(55)      # thread, swing to each side, ball; table top, hook, table radius, posts; table speed per frame; drive wheel and where it stands; angle of the stand to the red line (so no post hides the ball at the start)
PER=2*math.pi*math.sqrt(L/G_)*(1+math.asin(A/L)**2/16)*30*SLOW
sw=lambda f:math.asin(A/L)*math.cos(2*math.pi*(f-1)/PER)      # angle of the swing, always along x
def turn(f):
    """angle of the table: starts softly over 30 frames"""
    t=max(0,f-TS); return W*(t*t/60 if t<30 else t-15)
who=dict(Bob=('ep005:K',(-2.55,-2.35,0,-50),0),Luna=('ep009:U',(2.75,-2.05,0,-145),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G):
    from mathutils import Matrix as M
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); wd=K.wood('disc',(.50,.30,.15),(.74,.52,.30),axis=0,rough=.45); wz=K.wood('postw',(.40,.22,.10),(.62,.40,.21),axis=2,rough=.5); dk=K.wood('foot',(.22,.11,.05),(.36,.20,.10),axis=0,rough=.5); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); rd=K.mat('redp',(.78,.05,.03),rough=.45); wh=K.mat('whitep',(.90,.88,.82),rough=.6); th=K.mat('thread',(.92,.90,.84),rough=.7); rb=K.mat('rubber',(.03,.03,.035),rough=.6); bl=K.mat('ballb',(.03,.22,.66),rough=.12,coat=.8)
    K.cyl('turnbase',1.1,.20,(0,0,.10),dk,bev=.03,n=120); T=[K.cyl('table',RD,.20,(0,0,ZD-.10),wd,bev=.035,n=200)]
    # red line across the table, white ticks round the edge
    T.append(K.box('redline',(2*RD-.34,.11,.012),(0,0,ZD+.005),rd,.004))
    for i in range(24):
        a=i*math.pi/12
        if i%12: T.append(K.box(f'tick{i}',(.18 if i%6 else .30,.035,.010),((RD-.20)*math.cos(a),(RD-.20)*math.sin(a),ZD+.004),wh,.003,(0,0,a)))
    T+=[K.box(f'post{d}',(.16,.16,ZP-ZD+.12),(d*RP*math.cos(AP),d*RP*math.sin(AP),ZD+(ZP-ZD+.12)/2),wz,.025,(0,0,AP)) for d in(-1,1)]; T.append(K.box('beam',(2*RP+.34,.18,.18),(0,0,ZP+.15),wz,.03,(0,0,AP))); T+=[K.cyl('hook',.05,.14,(0,0,ZP+.02),br,bev=.012,n=32)]
    for o in T: o.data.transform(M.LocRotScale(o.location,o.rotation_euler,None)); o.location=(0,0,0); o.rotation_euler=(0,0,0)
    # hand wheel that drives the rim
    P=((RD+RW)*math.cos(AW),(RD+RW)*math.sin(AW)); w=[K.cyl('drive',RW,.16,(0,0,ZD-.10),br,bev=.02,n=72),K.cyl('tyre',RW+.004,.09,(0,0,ZD-.10),rb,bev=.02,n=72),K.cyl('knob',.055,.30,(RW*.62,0,ZD+.12),wz,bev=.015,n=32)]; K.cyl('axle',.06,ZD+.16,(P[0],P[1],(ZD+.16)/2),br,bev=.012,n=32)
    for o in w: o.data.transform(M.Translation(o.location))
    sp=[(RB*math.sin(q),-RB*math.cos(q)) for q in np.linspace(0,math.pi,56)]; b=K.lathe('ball',sp,bl,(0,0,0),72); cp=K.cyl('cap',.05,.07,(0,0,0),br,bev=.012,n=32); cp.data.transform(M.Translation((0,0,RB+.02)))
    q=lambda f:(L*math.sin(sw(f)),0,ZP-L*math.cos(sw(f)))
    for f in TT:
        for o in T: o.rotation_euler=(0,0,turn(f)); o.keyframe_insert('rotation_euler',frame=f)
        for o in w: o.location=(P[0],P[1],0); o.rotation_euler=(0,0,-turn(f)*RD/RW); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
        for o in(b,cp): o.location=q(f); o.rotation_euler=(0,-sw(f),0); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
    K.tube('string',np.array([[(0,0,ZP),tuple(np.array(q(f))*.5+np.array((0,0,ZP))*.5),q(f)] for f in TT]),.012,th,6)
def faces(G,shot): watch(G,TS+60,True)
if __name__=='__main__':
    print('swing time',round(PER,1),'frames; top',round(ZP+.24,2)); print([(f,round(math.degrees(turn(f)))) for f in range(140,451,20)]); print('Paris: degrees per hour',round(15*math.sin(math.radians(48.85)),1),'full turn h',round(24*.99727/math.sin(math.radians(48.85)),1))
