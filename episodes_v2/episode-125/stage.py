"""Ep 125: two rails that rise and spread apart. A marble in the gutter beside them rolls down; a double cone rolls up the rails, because its middle sinks between them. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; N=330; REL=128; SLOW=2.; X0,X1=-2.35,2.35; Z0=.62; TA,TB=.075,.215; W0=.17; RC,HC=.62,1.36; G_=245.; RM=.13; YG=-1.62; XS,XE=-1.95,1.93      # rails: ends, height, rise and spread per unit; half gap at the start; cone radius and half length; marble, its gutter; cone starts, stops
hr=lambda x:Z0+TA*(x-X0); wr=lambda x:W0+TB*(x-X0); rc=lambda x:RC*(1-wr(x)/HC)      # rail top, half gap, cone radius where it touches
zc=lambda x:hr(x)+rc(x)*math.sqrt(1+(RC/HC)**2)*math.cos(math.atan(RC/HC))      # height of the cone's axis
def solve():
    x,th=XS,0.; xm,vm,tm=XE+.25,0.,0.; O=[]; sub=200; dt=1/30/SLOW/sub; v=0.; HIT=None; b=0.
    for f in range(-39,N+6):
        O.append((x,th,xm,tm))
        if f<REL: continue
        for _ in range(sub):
            r=rc(x); k=1+.3*RC**2/r**2; dz=(zc(x+1e-3)-zc(x-1e-3))/2e-3; dk=(.3*RC**2/rc(x+1e-3)**2-.3*RC**2/rc(x-1e-3)**2)/2e-3; v+=(-G_*dz-.5*dk*v*v-.0025*G_*(1 if v>0 else -1 if v<0 else 0))/k*dt; x+=v*dt; th+=v*dt/r
            if x>XE: x=XE; HIT=HIT or f; v=-.22*v if v>.25 else 0.
            if v<0 and HIT and x<XE-.4: v=0.
            vm+=(-5/7*G_*TA+.004*G_)*dt; xm+=vm*dt
            if xm<X0+.28: xm=X0+.28; vm=-.3*vm if abs(vm)>.3 else 0.
            tm=xm/RM
    return O,HIT
SO,HIT=solve(); s=lambda f:SO[min(max(0,f+39),len(SO)-1)]
who=dict(Bob=('ep005:K',(-2.55,-2.75,0,-50),0),Luna=('ep009:U',(3.0,-1.6,0,-145),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G):
    from mathutils import Matrix as M
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); wd=K.wood('stand',(.40,.22,.10),(.62,.40,.21),axis=0,rough=.5); wz=K.wood('postw',(.40,.22,.10),(.62,.40,.21),axis=2,rough=.5); rl=K.mat('railm',(.76,.76,.78),rough=.2,metal=1); co=[K.mat('conea',(.80,.10,.04),rough=.25,coat=.5),K.mat('coneb',(.94,.82,.55),rough=.3,coat=.4)]; br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); gl=K.mat('marble',(.05,.22,.62),rough=.06,coat=.9); wh=K.mat('swirl',(.92,.92,.90),rough=.1,coat=.9)
    # rails: round bars whose top line is hr(x)
    for d in(-1,1):
        P=[(x,d*wr(x),hr(x)-.045) for x in np.linspace(X0,X1,24)]; K.tube(f'rail{d}',P,.045,rl,14)
        for i,x in enumerate((X0+.10,0.,X1-.10)): z=hr(x)-.08; K.box(f'leg{d}{i}',(.13,.13,z-.12),(x,d*wr(x),.12+(z-.12)/2),wz,.02)
    K.box('base',(5.2,3.9,.12),(0,-.35,.06),wd,.03); K.box('stopc',(.12,.5,.34),(XE+RC*.62+.30,0,hr(XE)+.12),wd,.02); K.box('stopl',(.10,.10,hr(XE)-.12),(XE+RC*.62+.30,0,.12+(hr(XE)-.12)/2),wz,.02)
    # gutter for the marble, same rise
    a=math.atan(TA); xs=np.linspace(X0,X1,40); V=[]; prof=[(-.17,.13),(-.13,.13),(-.10,.045),(0,.0),(.10,.045),(.13,.13),(.17,.13),(.17,-.07),(-.17,-.07)]; n=len(prof)
    for x in xs: V+=[(x,YG+y,hr(x)+z) for y,z in prof]
    K.mesh('gutter',V,[(n*i+j,n*i+(j+1)%n,n*(i+1)+(j+1)%n,n*(i+1)+j) for i in range(39) for j in range(n)]+[tuple(range(n))[::-1],tuple(39*n+j for j in range(n))],wd,False); [K.box(f'gl{i}',(.13,.20,hr(x)-.19),(x,YG,.12+(hr(x)-.19)/2),wz,.02) for i,x in enumerate((X0+.2,0.,X1-.2))]; K.box('gend',(.10,.34,.26),(X0+.10,YG,hr(X0)+.08),wd,.015)
    sp=lambda r:[(r*math.sin(q),-r*math.cos(q)) for q in np.linspace(0,math.pi,48)]; mb=[K.lathe('mball',sp(RM),gl,(0,0,0),56),K.lathe('mring',[(RM*math.cos(q)+.0015,RM*math.sin(q)) for q in np.linspace(-.22,.22,9)],wh,(0,0,0),56)]
    # double cone, sectors in two colours so the turning shows
    B=[]
    for q in range(8):
        aa=np.linspace(q*math.pi/4,(q+1)*math.pi/4,13); R_=[(0,-HC),(.03,-HC+.012),(RC-.03,-.05),(RC,-.012),(RC,.012),(RC-.03,.05),(.03,HC-.012),(0,HC)]; R_=tight(R_); m=len(R_); V=[(r*math.cos(t),y,r*math.sin(t)) for r,y in R_ for t in aa]; o=K.mesh(f'cone{q}',V,[(13*i+j,13*i+j+1,13*(i+1)+j+1,13*(i+1)+j) for i in range(m-1) for j in range(12)],co[q%2],True); B.append(o)
    for d in(-1,1): o=K.cyl(f'tip{d}',.05,.10,(0,0,0),br,bev=.01); o.data.transform(M.Translation((0,d*(HC-.02),0))@M.Rotation(math.pi/2,4,'X')); B.append(o)
    pin=K.box('pinc',(.05,.05,.52),(0,0,0),br,.01); pm=K.box('pinm',(.05,.22,.40),(0,0,0),br,.01)
    for f in TT:
        x,th,xm,tm=s(f)
        for o in B: o.location=(x,0,zc(x)); o.rotation_euler=(0,th,0); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
        for o in mb: o.location=(xm,YG,hr(xm)+RM+.012); o.rotation_euler=(.5,tm,0); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
        u=1-sm(REL-8,REL,f); pin.location=(XS+.36,0,hr(XS)-.34+.36*u); pm.location=(XE+.25-RM-.03,YG,hr(XE)-.32+.38*u); pin.keyframe_insert('location',frame=f); pm.keyframe_insert('location',frame=f)
def faces(G,shot): watch(G,REL+40,True)
if __name__=='__main__':
    print('rails rise',round((hr(XE)-hr(XS))*40,1),'mm; axis of the cone sinks',round((zc(XS)-zc(XE))*40,1),'mm; at the stop in frame',HIT)
    for f in range(120,330,15): print(f,np.round(s(f),2),'axis',round(zc(s(f)[0]),3))
