"""Ep 189: a metal ring on a coil with an iron rod leaps up when the current is switched on; a ring with a gap does not. Units: 1 = 4 cm; z 0 = desk."""
import sys,os,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,curve
BOOKS=[]; DESK_Z=0.; TOP=0.; N=590; ON1,ON2,ON3,ON4=174,266,400,542; SLOW=8.; XR=-.75; ZC=1.46; HJ=2.1; GF=245/900.; V=math.sqrt(2*GF*HJ); TF=2*V/GF; XS=1.35        # switched on: real time, slow, with the gap ring, real time again; rod; top of the coil; jump; switch
def hop(t):
    """height of the ring t (real) frames after the switch, with two small bounces"""
    if t<0: return 0.
    for v in(V,.25*V,.09*V):
        d=2*v/GF
        if t<d: return v*t-.5*GF*t*t
        t-=d
    return 0.
def ring(f):
    if f<232: return hop(f-ON1)
    if f<358: return hop((f-ON2)/SLOW)
    if f<480: t=f-ON3; return .035*math.sin(math.pi*t/3) if 0<=t<3 else 0.
    return hop(f-ON4)
def lever(f):
    """0 = open, 1 = closed"""
    for a,on,b in((-99,ON1,232),(232,ON2,358),(358,ON3,480),(480,ON4,9999)):
        if a<=f<b: return max(0.,min(1.,(f-on+5)/5.))**2
who=dict(Bob=('ep005:K',(-2.65,-1.55,0,-32),0),Luna=('ep009:U',(2.70,-1.60,0,-150),0)); bn=((-1.2,-6.4,5.2),(0,-.2,1.6),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); wd=K.wood('base',axis=0); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); cu=K.mat('copper',(.82,.30,.12),rough=.30,metal=1); fe=K.mat('iron',(.20,.20,.21),rough=.38,metal=.9); al=K.mat('alu',(.86,.87,.89),rough=.20,metal=1); bk=K.mat('blackm',(.03,.03,.035),rough=.4,coat=.4); red=K.mat('redm',(.72,.03,.02),rough=.35,coat=.4)
    K.box('board',(4.1,1.7,.16),(.10,0,.08),wd,.03); K.lathe('rod',[(0,.10),(.24,.10),(.24,4.05),(.21,4.10),(0,4.10)],fe,(XR,0,0),64)
    for nm,z in(('fl0',.21),('fl1',ZC-.05)): K.cyl(nm,.80,.10,(XR,0,z),bk,None,.02,72)
    P=[(.30,.262)]; m=18; h=(ZC-.10-.262)/m
    for i in range(m): P+=[(.66+h*.5*math.sin(a)*1.1,.262+h*(i+.5)-h*.5*math.cos(a)) for a in np.linspace(.12,math.pi-.12,7)]
    K.lathe('coil',P+[(.30,ZC-.10)],cu,(XR,0,0),96)
    # rings: whole, and with a gap
    a0=.30; b0=.46; hr=.30; R1=K.lathe('ring',[(a0,.02),(a0+.02,0),(b0-.02,0),(b0,.02),(b0,hr-.02),(b0-.02,hr),(a0+.02,hr),(a0,hr-.02),(a0,.02)],al,(0,0,0),96)
    n=90; an=np.linspace(math.radians(-90+11),math.radians(270-11),n); pr=[(a0,0),(b0,0),(b0,hr),(a0,hr)]; Vv=[(r*math.cos(a),r*math.sin(a),z) for a in an for r,z in pr]; F=[(i*4+j,(i+1)*4+j,(i+1)*4+(j+1)%4,i*4+(j+1)%4) for i in range(n-1) for j in range(4)]+[(0,1,2,3),((n-1)*4+3,(n-1)*4+2,(n-1)*4+1,(n-1)*4)]; R2=K.mesh('ringgap',Vv,F,al,False); md=R2.modifiers.new('b','BEVEL'); md.width=.012; md.segments=2; md.limit_method='ANGLE'
    for o,gap in((R1,False),(R2,True)):
        K.key(o,lambda f:((XR,0,ZC+.004+ring(f)),(0,0,0)))
        for f in TT: o.hide_render=(358<=f<480)!=gap; o.keyframe_insert('hide_render',frame=f)
    # knife switch and battery
    K.box('swb',(1.10,.50,.10),(XS,-.35,.21),bk,.02); xh=XS-.38; xk=XS+.30; zq=.46
    for x,nm in((xh,'h'),(xk,'k')):
        for y in(-.07,.07): K.box(f'jaw{nm}{y}',(.12,.028,.30),(x,-.35+y,.40),br,.006)
    K.cyl('pin',.03,.24,(xh,-.35,zq),br,(math.pi/2,0,0),.006,20); bl=K.box('blade',(.86,.07,.10),(.37,0,0),br,.006); hd=K.lathe('knob',[(0,.76),(.05,.76),(.09,.82),(.10,.98),(.07,1.06),(0,1.07)],red,(0,0,0),40)
    for v in bl.data.vertices: v.co.x+=.37
    for f in TT:
        a=math.radians(58*(1-lever(f)))
        bl.location=(xh,-.35,zq); bl.rotation_euler=(0,-a,0); bl.keyframe_insert('location',frame=f); bl.keyframe_insert('rotation_euler',frame=f); hd.location=(xh,-.35,zq); hd.rotation_euler=(0,math.pi/2-a,0); hd.keyframe_insert('location',frame=f); hd.keyframe_insert('rotation_euler',frame=f)
    K.cyl('bat',.27,1.05,(XS,.42,.44),K.mat('batm',(.05,.16,.42),rough=.35,coat=.5),(0,math.pi/2,0),.03,56); K.cyl('batc',.272,.26,(XS+.40,.42,.44),br,(0,math.pi/2,0),.01,56); K.cyl('batn',.09,.08,(XS+.56,.42,.44),br,(0,math.pi/2,0),.01,32); [K.box(f'cr{s}',(.14,.60,.16),(XS+s*.30,.42,.22),wd,.02) for s in(-1,1)]
    K.tube('w1',curve([(xh-.02,-.35,.30),(xh-.30,-.42,.24),(.30,-.55,.20),(XR+.85,-.45,.24),(XR+.62,-.20,.34)],70,9),.028,red); K.tube('w2',curve([(xk,-.35,.30),(xk+.35,-.30,.24),(XS+.80,.05,.24),(XS+.78,.36,.36),(XS+.58,.42,.44)],70,9),.028,red); K.tube('w3',curve([(XS-.53,.42,.44),(XS-.75,.45,.32),(.30,.50,.20),(XR+.75,.45,.24),(XR+.62,.20,.34)],70,9),.028,bk)
def faces(G,shot): watch(G,ON1+3,True)
if __name__=='__main__': print('flight',round(TF,1),[(f,round(ring(f),2),round(lever(f),2)) for f in(1,170,174,176,178,181,184,234,264,280,298,320,330,345,398,401,500,545,550)])
