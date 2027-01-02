"""Ep 120: one marble starts everything. It rolls down three ramps, knocks over ten dominoes, the last one pushes a steel ball off its shelf into a seesaw, the seesaw lifts a brake off a wheel, a weight sinks and turns the wheel, a belt turns a small generator, and a lamp lights up. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; N=310; G=245.; REL=22; RM,RS=.105,.095      # release; marble, steel ball
RAMPS=[(-1.85,4.62,1.72,4.40),(1.95,4.06,-1.62,3.84),(-1.95,3.47,-1.15,3.38)]; ZS=3.38; XS0,XS1=-1.15,1.42      # tops of the ramps, from high to low end; domino shelf
ND,DD,DH,DW,XD=10,.205,.44,.055,-.72      # dominoes: number, spacing, height, thickness, first one's front foot
PX,PZ,AR,AL=.90,2.42,.78,1.25; WX,WZ,WR=PX-AL,PZ-.10-.40,.40; TILT=.20      # seesaw pivot, arms right and left; wheel under the brake shoe; how far it tips
DRUM=.13; ZW0,ZW1=1.40,.42; GX,GZ,GR=.62,.95,.075; LX,LZ=1.62,1.30      # drum; weight from, to; generator pulley; lamp
def track():      # marble: times (frames) and places
    L=[]; t=float(REL); v=0.
    for i,(x0,z0,x1,z1) in enumerate(RAMPS):
        d=math.hypot(x1-x0,z1-z0); al=math.atan2(z0-z1,d); a=5/7*G*math.sin(al); 
        if i==2: d+=XD-DW-RM-XS0
        T=(-v+math.sqrt(v*v+2*a*d))/a; L.append(('roll',t,t+T*30,x0,z0,x1,z1,v,a)); t+=T*30; ve=v+a*T
        if i<2: X0,Z0=RAMPS[i+1][:2]; h=z1-Z0; Tf=math.sqrt(2*h/G); L.append(('fall',t,t+Tf*30,x1,z1,X0,Z0,ve,0)); t+=Tf*30; v=1.4
    return L,t,ve
TRK,THIT,VHIT=track()
def marble(f):
    if f<=REL: x,z=RAMPS[0][:2]; return x,z+RM
    for k,t0,t1,x0,z0,x1,z1,v,a in TRK:
        if t0<=f<t1:
            s=(f-t0)/30
            if k=='fall': u=(f-t0)/(t1-t0); side=1 if x1>0 else -1; lim=abs(x1-x0)+.0; return x0+side*min(v*s,lim) ,z0+RM-.5*G*s*s
            d=v*s+.5*a*s*s; q=math.hypot(x1-x0,z1-z0); u=d/q; x=x0+(x1-x0)*u; return x,(z0+(z1-z0)*min(u,1))+RM
    b=(f-THIT)/30; return XD-DW-RM-.10*(1-math.exp(-b*5)),RAMPS[2][3]+RM
THC=math.asin((DD-DW)/DH); TD=2.7      # angle at which a domino meets the next; frames per domino
def dominoes(f):
    th=np.zeros(ND); q=(f-THIT)/TD
    if q<=0: return th
    k=min(int(q),ND-1); u=q-k; last=k==ND-1
    th[k]=THC*u**1.5 if not last else min(math.pi/2,THC*u**1.5 if u<1 else THC+1.5*THC*(u-1)+.20*(u-1)**2)
    for i in range(k-1,-1,-1):      # each one leans on its neighbor
        s=(DD*math.cos(th[i+1])-DW)/DH; th[i]=th[i+1]+math.asin(max(-1,min(1,s)))
    return np.minimum(th,math.pi/2)
XB0=XD+(ND-1)*DD+DH*math.sin(THC)+RS+.005; TB=THIT+TD*ND; VB=2.6; TE=TB+(XS1-XB0)/VB*30      # steel ball: place, push, over the edge
ZC=PZ+.07+RS; TF=math.sqrt(2*(ZS+RS-ZC)/G); XC=XS1+VB*TF; TC=TE+TF*30      # lands in the cup
def tilt(f): u=max(0,f-TC); return TILT*(1-math.exp(-u/2.2)*math.cos(u*.75)) if u<14 else TILT
def ball2(f):
    if f<=TB: return XB0,ZS+RS
    if f<=TE: return XB0+VB*(f-TB)/30,ZS+RS
    if f<=TC: s=(f-TE)/30; return XS1+VB*s,ZS+RS-.5*G*s*s
    a=tilt(f); r=XC-PX; h=.07+RS; return PX+r*math.cos(a)+h*math.sin(a),PZ-r*math.sin(a)+h*math.cos(a)
T1=TC+3; VW=(ZW0-ZW1)/((302-T1)/30)      # brake off; steady speed of the weight, held back by the generator
def down(f): s=max(0,f-T1)/30; ta=1.1; return min(ZW0-ZW1,VW*(s-ta*(1-math.exp(-s/ta))))
def glow(f): s=max(0,f-T1)/30; return (1-math.exp(-s/1.1))**2*(f<303)
who=dict(Bob=('ep005:K',(-1.75,-1.75,0,-35),0),Luna=('ep009:U',(2.45,-1.9,0,-160),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.4),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G_):
    K=Kit(G_); K.park(); from mathutils import Matrix as M; TT=range(K.F0,K.F0+K.T); hp=math.pi/2; wx=K.wood('rampw',(.45,.27,.13),(.72,.50,.28),axis=0,rough=.42); wz=K.wood('postw',(.18,.09,.04),(.38,.21,.10),axis=2,rough=.45); bd=K.mat('board',(.10,.22,.27),rough=.55); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); st=K.mat('steel',(.76,.76,.78),rough=.10,metal=1); rd=K.mat('redm',(.72,.03,.02),rough=.28,coat=.4); bk=K.mat('blackm',(.02,.02,.022),rough=.45,coat=.2); cu=K.mat('copper',(.72,.30,.13),rough=.25,metal=1); wh=K.mat('whitem',(.86,.85,.81),rough=.3,coat=.3); co=K.mat('cordm',(.80,.74,.60),rough=.8); YB=.34
    sph=lambda r,k=40:[(r*math.sin(q),-r*math.cos(q)) for q in np.linspace(0,math.pi,k)]
    K.box('board',(4.75,.08,4.95),(.08,YB+.04,2.62),bd,.02); K.box('foot',(4.95,1.3,.16),(.08,YB+.05,.08),wz,.03)
    for s in(-1,1): K.box(f'side{s}',(.10,.16,5.02),(.08+s*2.40,YB+.02,2.65),wz,.02)
    # ramps: a shallow channel each; the shelf goes on from the last one
    for i,(x0,z0,x1,z1) in enumerate(RAMPS):
        L=math.hypot(x1-x0,z1-z0); an=math.atan2(z0-z1,x1-x0); xs=-.22 if x1>x0 else .22; X0=x0+xs; Z0=z0-(z1-z0)/(x1-x0)*0-(z1-z0)*(-xs)/(x1-x0)*0+(z1-z0)/(x1-x0)*xs; cx,cz=(X0+x1)/2,(Z0+z1)/2; l=math.hypot(x1-X0,z1-Z0); a_=math.atan2(-(z1-Z0),(x1-X0)) if x1>x0 else math.atan2((z1-Z0),-(x1-X0))
        u,w=math.sin(a_),math.cos(a_); K.box(f'ramp{i}',(l,.34,.055),(cx-.0275*u,0+.02,cz-.0275*w),wx,.012,rot=(0,a_,0))
        for s in(-1,1): K.box(f'lip{i}{s}',(l+.012,.03,.081),(cx-.012*u,.02+s*.159,cz-.012*w),wx,.008,rot=(0,a_,0))
        for q in(.2,.8): K.cyl(f'pin{i}{q}',.022,.20,(X0+(x1-X0)*q,.25,Z0+(z1-Z0)*q-.05),br,(hp,0,0),.004)
        if i<2: s=1 if x1>x0 else -1; K.box(f'stop{i}',(.05,.32,.62),(RAMPS[i+1][0]+s*(RM+.03),.02,(z1+RAMPS[i+1][1])/2+.12),wx,.012)
    K.box('shelf',(XS1-XS0,.34,.06),((XS0+XS1)/2,.02,ZS-.03),wx,.012); [K.cyl(f'spin{i}',.022,.20,(x,.25,ZS-.06),br,(hp,0,0),.004) for i,x in enumerate((-.9,.2,1.25))]
    g=K.box('gate',(.03,.24,.24),(0,0,0),rd,.006); gx,gz=RAMPS[0][0]+RM+.022,RAMPS[0][1]      # the gate slides up in a small wooden frame
    [K.box(f'gatef{s}',(.05,.036,.70),(gx,.02+s*.147,gz+.30),wz,.008) for s in(-1,1)]; K.box('gatet',(.06,.34,.045),(gx,.02,gz+.665),wz,.008)
    for f in TT: g.location=(RAMPS[0][0]+RM+.022,.02,RAMPS[0][1]+.12+.34*sm(REL-3,REL,f)); g.keyframe_insert('location',frame=f)
    m=K.lathe('marble',sph(RM),K.mat('marblem',(.80,.02,.015),rough=.05,coat=.6,noise=(13.,(.95,.90,.82),1.)),(0,0,0),64); tr=0.; px=None
    for f in TT:
        x,z=marble(f); tr+=0 if px is None else (x-px)/RM; px=x; m.location=(x,.02,z); m.rotation_euler=(0,tr,0); m.keyframe_insert('location',frame=f); m.keyframe_insert('rotation_euler',frame=f)
    cols=[K.mat(f'dom{i}',c,rough=.25,coat=.4) for i,c in enumerate(((.75,.05,.03),(.90,.38,.03),(.92,.68,.05),(.10,.42,.14),(.05,.20,.62)))]; D=[]
    for i in range(ND): o=K.box(f'domino{i}',(DW,.24-.006*(i%2),DH),(0,0,0),cols[i%5],.010); o.data.transform(M.Translation((-DW/2,0,DH/2))); o.location=(XD+i*DD,.02,ZS+.001); D.append(o)
    for f in TT:
        for o,q in zip(D,dominoes(f)): o.rotation_euler=(0,float(q),0); o.keyframe_insert('rotation_euler',frame=f)
    b=K.lathe('ball',sph(RS),st,(0,0,0),64)
    for f in TT: x,z=ball2(f); b.location=(x,.02,z); b.keyframe_insert('location',frame=f)
    # seesaw with cup and brake shoe
    P=[K.box('arm',(AL+AR,.10,.07),(0,0,0),wx,.012),K.box('shoe',(.20,.12,.07),(0,0,0),rd,.012),K.lathe('cup',tight([(0,.035),(.10,.035),(.135,.06),(.135,.16),(.120,.16),(.118,.07),(0,.062)]),br,(0,0,0),64),K.cyl('hub',.075,.14,(0,0,0),br,bev=.01)]
    for o,q in zip(P,((AR-AL)/2,-AL,AR-.03,0)): o.data.transform(M.Translation((q,0,-.066 if o.name.startswith('shoe') else 0))@(M.Rotation(hp,4,'X') if o.name.startswith('hub') else M()))
    for f in TT:
        for o in P: o.location=(PX,.02,PZ); o.rotation_euler=(0,tilt(f),0); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
    K.cyl('axle',.03,.44,(PX,.13,PZ),st,(hp,0,0),.005); K.cyl('rest',.03,.40,(PX+.55,.15,PZ-.17),st,(hp,0,0),.005)
    # wheel, drum, weight
    W=[K.lathe('rim',tight([(WR-.06,-.045),(WR,-.045),(WR,.045),(WR-.06,.045),(WR-.06,-.045)]),br,n=128),K.lathe('beltrim',tight([(0,-.17),(.35,-.17),(.35,-.135),(.335,-.12),(.35,-.105),(.35,-.07),(0,-.07)]),wz,n=96),K.lathe('drum',tight([(0,.05),(DRUM+.05,.05),(DRUM+.05,.07),(DRUM,.075),(DRUM,.225),(DRUM+.05,.23),(DRUM+.05,.25),(0,.25)]),wx,n=64)]
    for i in range(5): o=K.box(f'spoke{i}',(.045,WR*.95,.05+.003*i),(0,0,0),br,.008); o.data.transform(M.Rotation(i*2*math.pi/5,4,'Z')@M.Translation((0,WR*.475,0))); W.append(o)
    gen=[K.lathe('gpul',tight([(0,-.17),(GR+.03,-.17),(GR,-.12),(GR+.03,-.07),(0,-.07)]),br,n=48),K.lathe('gfan',tight([(0,.30),(.11,.30),(.11,.33),(0,.33)]),wh,n=48),K.box('gmark',(.17,.035,.012),(0,0,0),rd,.003)]
    for o in W+gen:
        if o.name.startswith('gmark'): o.data.transform(M.Translation((0,0,.337))); o.location=(0,0,0)
        o.data.transform(M.Rotation(hp,4,'X'))
    for f in TT:
        q=-down(f)/DRUM
        for o in W: o.location=(WX,.02,WZ); o.rotation_euler=(0,q,0); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
        for o in gen: o.location=(GX,.02,GZ); o.rotation_euler=(0,q*.338/GR,0); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
    K.cyl('waxle',.03,.60,(WX,.06,WZ),st,(hp,0,0),.005); xw=WX-DRUM-.012; yw=.02-.15; zz=lambda f:ZW0-down(f); K.tube('cord',np.array([[(xw,yw,zz(f)+(WZ-zz(f))*u) for u in np.linspace(0,1,6)] for f in TT]),.013,co,8); w=K.lathe('weight',tight([(0,-.36),(.17,-.36),(.19,-.34),(.19,-.12),(.17,-.10),(.05,-.085),(.04,0),(0,0)]),st,(0,0,0),64)
    for f in TT: w.location=(xw,yw,zz(f)); w.keyframe_insert('location',frame=f)
    # generator, belt, wires, lamp
    K.lathe('gbody',tight([(0,-.05),(.20,-.05),(.21,-.04),(.21,.0),(.185,.01),(.185,.23),(.21,.24),(.21,.28),(.20,.29),(0,.29)]),cu,(GX,.02,GZ),64,(hp,0,0)); [K.lathe(f'gend{i}',tight([(.10,z),(.215,z),(.215,z+.05),(.10,z+.05),(.10,z)]),bk,(GX,.02,GZ),64,(hp,0,0)) for i,z in enumerate((-.06,.245))]; K.box('gfoot',(.34,.10,.10),(GX,.27,GZ-.22),bk,.01)
    r1,r2=.342,GR+.006; c1,c2=np.array([WX,WZ]),np.array([GX,GZ]); d=c2-c1; L=np.linalg.norm(d); ph=math.atan2(d[1],d[0]); be=math.acos((r1-r2)/L); pt=lambda c,r,q:c+r*np.array([math.cos(q),math.sin(q)]); A1=[pt(c1,r1,q) for q in np.linspace(ph+be,ph+2*math.pi-be,40)]; A2=[pt(c2,r2,q) for q in np.linspace(ph-be,ph+be,20)]; C=np.array(A1+A2+A1[:2]); K.tube('belt',[(x,.02+.12,z) for x,z in C],.014,bk,8)
    from scipy.interpolate import CubicSpline
    for i,(c,o_) in enumerate(((rd,0),(bk,.07))): q=CubicSpline([0,.3,.7,1],[(GX+.20,.20,GZ-.02-o_),(GX+.42,.29,GZ-.22-o_),(LX-.35,.29,LZ-.62-o_*.8),(LX-.05+o_,.10,LZ-.44)]); K.tube(f'wire{i}',q(np.linspace(0,1,50)),.014,c,8)
    K.box('lbase',(.44,.44,.08),(LX,.05,LZ-.50),wz,.02); K.box('larm',(.10,.20,.066),(LX,.26,LZ-.50),br,.01); K.lathe('socket',tight([(0,-.46),(.13,-.46),(.13,-.24),(.115,-.20),(0,-.20)]),br,(LX,.02,LZ),64)
    bm,t_,p_=K.nt('bulb'); I=p_.inputs; I['Base Color'].default_value=(.93,.92,.88,1); I['Roughness'].default_value=.12; I['Coat Weight'].default_value=.6; I['Emission Color'].default_value=(1.,.66,.30,1)
    bu=K.lathe('bulb',tight([(.105,-.22),(.12,-.16),(.19,-.07),(.245,.03),(.262,.12),(.245,.22),(.19,.31),(.10,.37),(0,.385)],e=.006),bm,(LX,.02,LZ),96); bu.visible_shadow=False; ld=K.bpy.data.lights.new('lamp','POINT'); ld.color=(1.,.70,.38); ld.shadow_soft_size=.12; lo=K.bpy.data.objects.new('lamp',ld); K.col.objects.link(lo); lo.location=(LX,-.02,LZ+.10)
    for f in TT:
        e=I['Emission Strength']; e.default_value=3.6*glow(f); e.keyframe_insert('default_value',frame=f); ld.energy=85*glow(f)+1e-4; ld.keyframe_insert('energy',frame=f)
def faces(G_,shot): watch(G_,60,True)
if __name__=='__main__':
    print('ramps',[(k,round(a),round(b)) for k,a,b,*_ in TRK],'hits',round(THIT,1),'speed',round(VHIT,1),'| push',round(TB,1),'edge',round(TE,1),'cup at x',round(XC,2),'arm',PX+AR,'frame',round(TC,1),'| weight',round(VW*4,2),'cm/s, wheel turns/s',round(VW/DRUM/6.283,2),'generator',round(VW/DRUM*WR/GR/6.283,2)); print(np.degrees(dominoes(TB+30)).round()); print([(f,)+tuple(round(float(q),2) for q in marble(f)) for f in(20,30,38,42,44,60,66,80,88)])
