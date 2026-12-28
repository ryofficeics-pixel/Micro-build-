"""Ep 104: a spring plunger. When it snaps to the right it knocks the red ball off sideways, and at the same moment slips out of the blue ball, which drops straight down. Both land together. Second time the red ball gets twice the speed: still together. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; N=310; SLOW=6.; G=245.; R=.17; ZT=4.25; Z0=.12+R; XA,XB=-1.28,-2.20; E=.62; XW=2.62; ST=.24      # start height of both middles; floor of the tray; red, blue; bounce; end wall
RUN=[(-40,165,36,8.5),(165,400,182,17.)]      # first, last frame, release, sideways speed (units/s)
def solve():
    O={}
    for a,b,rel,vx in RUN:
        p=np.array([[XA,ZT],[XB,ZT]]); v=np.array([[vx,0.],[0.,0.]]); sub=100; dt=1/30/SLOW/sub
        for f in range(a,b):
            T=2*ST/vx*30*SLOW; k=min(1.,max(0.,(f-rel+T)/T)); q=p.copy(); q[0,0]-=ST*(1-k*k); O[f]=(q,-ST*(1-k*k)+.03*(1-math.exp(-max(0,f-rel)*vx/30/SLOW/.03)))
            if f<rel: continue
            for _ in range(sub):
                v[:,1]-=G*dt; p=p+v*dt
                for i in(0,1):
                    if p[i,1]<Z0: p[i,1]=Z0; v[i,1]*=-(E if v[i,1]<-3 else 0); v[i,0]*=.93 if abs(v[i,1])>0 else 1-.6*dt
                    if p[i,0]>XW-R: p[i,0]=XW-R; v[i,0]*=-.25
    return O
SO=solve(); at=lambda f:SO[min(max(-39,f),399)]
who=dict(Bob=('ep005:K',(-3.05,-1.5,0,-40),0),Luna=('ep009:U',(3.15,-1.5,0,-150),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.4),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G_):
    K=Kit(G_); K.park(); from mathutils import Matrix as M; TT=range(K.F0,K.F0+K.T); wd=K.wood('postw',(.18,.09,.04),(.38,.21,.10),axis=0,rough=.45); wz=K.wood('postz',(.18,.09,.04),(.38,.21,.10),axis=2,rough=.45); st=K.mat('steel',(.75,.75,.77),rough=.12,metal=1); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); wh=K.mat('board',(.84,.84,.81),rough=.65); ln=K.mat('line',(.16,.24,.36),rough=.7); sl=K.mat('slate',(.05,.055,.06),rough=.45); rd=K.mat('redm',(.74,.03,.02),rough=.22,coat=.5); bl=K.mat('bluem',(.03,.15,.60),rough=.22,coat=.5); fe=K.mat('felt',(.045,.10,.075),rough=.95)
    K.box('tray',(5.6,1.5,.12),(.02,0,.06),sl,.015); K.box('wall',(.10,1.488,.50),(XW+.05,0,.25),fe,.02); K.box('board',(5.5,.08,4.9),(.0,.82,2.45),wh,.015); K.box('btop',(5.6,.14,.12),(0,.82,4.94),wd,.02); [K.box(f'bs{s}',(.10,.14,4.95),(s*2.76,.82,2.47),wz,.02) for s in(-1,1)]
    for i in range(1,10): K.box(f'ln{i}',(5.40,.006,.018),(0,.778,.12+.46*i),ln,.001)
    # launcher: bracket on the board, a sleeve, and the plunger that runs through the blue ball's hole
    zt=ZT; K.box('brk',(.46,.50,.13),(-1.74,.54,zt+.36),wd,.02); K.box('brk2',(.13,.14,.40),(-1.80,.0,zt+.24),st,.012); K.box('brk3',(.13,.60,.10),(-1.74,.25,zt+.40),st,.012)
    s_=K.cyl('sleeve',.085,.26,(-1.80,0,zt),br,(0,math.pi/2,0),.01)
    RL=(XA-R-.026)-(XB+R+.02); rod=K.cyl('rod',.035,RL,(0,0,0),st,(0,math.pi/2,0),.006); tip=K.cyl('tip',.085,.05,(0,0,0),br,(0,math.pi/2,0),.01); kn=K.lathe('stop',[(0,-.07),(.07,-.05),(.07,.05),(0,.07)],br,(0,0,0),32); kn.rotation_euler=(0,math.pi/2,0)
    K.box('shelf',(.34,.40,.03),(XA-.17,.08,zt-R-.017),st,.006); K.box('shelfa',(.05,.05,.62),(XA-.20,.24,zt+.14),st,.008); K.box('shelfb',(.36,.058,.05),(XA-.36,.24,zt+.42),st,.008)
    a0=math.asin(.042/R); ar=np.linspace(-math.pi/2,math.pi/2,60); red=K.lathe('red',[(R*math.cos(a),R*math.sin(a)) for a in ar],rd,(0,0,0),64); ah=np.linspace(-math.pi/2+a0,math.pi/2-a0,50); blu=K.lathe('blue',tight([(.042,-R*math.cos(a0))]+[(R*math.cos(a),R*math.sin(a)) for a in ah]+[(.042,R*math.cos(a0)),(.042,-R*math.cos(a0))]),bl,(0,0,0),64); blu.data.transform(M.Rotation(math.pi/2,4,'Y'))
    for f in TT:
        (A,B),_=at(f); d=at(f)[1]
        # the tip pushes the red ball over a short stroke; its tail leaves the blue ball just as the red one leaves the shelf
        xt=XA-R-.026+d; tip.location=(xt,0,zt); rod.location=(xt-RL/2,0,zt); kn.location=(xt-.10,0,zt)
        red.location=(A[0],0,A[1]); blu.location=(B[0],0,B[1]); red.rotation_euler=(0,(A[0]-XA)/R*.35,0)
        for o in(tip,rod,kn,red,blu): o.keyframe_insert('location',frame=f)
        red.keyframe_insert('rotation_euler',frame=f)
def faces(G_,shot): watch(G_,60,True)
if __name__=='__main__':
    for rel in(36,182): print('red x z | blue z',[(f,)+tuple(round(float(q),2) for q in(*at(f)[0][0],at(f)[0][1][1])) for f in range(rel,rel+110,8)])
    print('strokes',[(f,round(float(at(f)[0][0,0]),3),round(at(f)[1],3)) for f in range(26,42)],'tail',XB+R+.02-ST,'blue middle',XB)
