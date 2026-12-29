"""Ep 144: a glass pipe, wide, narrow and wide again, with three open tubes standing on it. With the tap shut all three stand level. The tap opens, the water runs, and the middle tube (over the narrow part) drops. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,tight,tank,pool
BOOKS=[]; DESK_Z=0.; TOP=0.; N=512; SLOW=8.; DT=1/(30*SLOW); G_=245.; R1,R2,ZP=.23,.115,1.15; X0,XA,XB,XC,XD,X1=-2.35,-.80,-.42,.42,.80,1.72; TX=(-1.55,0.,1.22); RT=.115; HT=2.35; H0=1.95; OPEN=118; TAU=.075; V1=5.5      # shown 8 times slower; wide and narrow inside radius, height of the pipe; ends of its parts; places, inside radius and height of the tubes; level with the tap shut; tap opens; time the flow needs to start; speed in the wide part
rad=lambda x:R1-(R1-R2)*(sm(XA,XB,x)-sm(XC,XD,x))
def flow(f): t=max(0.,(f-OPEN)*DT); return 1-math.exp(-(t/TAU)**1.6) if t>0 else 0.
LOSS=(.10,.17,.34)      # what friction eats up to each tube
def lev(i,f):
    v=V1*flow(f); u=v*(R1/rad(TX[i]))**2; h=H0-(u*u)/(2*G_)-LOSS[i]*(v/V1)**2; w=.035*math.exp(-max(0,f-OPEN-40)/70)*sm(OPEN+22,OPEN+48,f)*math.sin(.17*(f-OPEN)+i); return h+w
who=dict(Bob=('ep005:K',(-2.35,-1.85,0,-30),0),Luna=('ep009:U',(2.75,-1.75,0,-150),0)); bn=((-1.2,-6.4,4.2),(0,-.2,1.4),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
OX,OZ=X1+.52,ZP-.36; TUB=(2.12,.10,0.); VO=V1*(R1/.15)**2*.75
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); wa=K.mat('water',(.07,.42,.95),rough=.0,trans=.72,ior=1.33); w2=K.mat('water2',(.06,.42,.95),rough=.02,trans=.5,ior=1.33,coat=.3); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); re=K.mat('handle',(.80,.06,.04),rough=.35,coat=.4); gl=K.mat('glass',(.97,.99,.985),rough=0,trans=1,ior=1.33); ye=K.mat('float',(1.,.42,.03),rough=.35,coat=.4); be=K.mat('bead',(1.,.93,.55),rough=.4,emit=((1.,.9,.5),.35)); wd=K.wood('base',(.36,.20,.09),(.58,.37,.19),axis=0,rough=.5); wz=K.wood('postw',(.36,.20,.09),(.58,.37,.19),axis=2,rough=.5); cu=K.mat('tub',(.86,.84,.78),rough=.35,coat=.5); ho=K.mat('hose',(.10,.30,.16),rough=.5,coat=.2)
    rx=(0,math.pi/2,0); xs=np.unique(np.r_[np.linspace(X0,XA,14),np.linspace(XA,XB,16),np.linspace(XB,XC,8),np.linspace(XC,XD,16),np.linspace(XD,X1,10)])
    w=.045; g=K.lathe('pipe',[(rad(x),x) for x in xs]+[(rad(x)+w,x) for x in xs[::-1]],gl,(0,0,ZP),72,rx); g.visible_shadow=False
    o=K.lathe('pipewater',[(0,X0)]+[(rad(x)+.003,x) for x in xs]+[(0,X1)],wa,(0,0,ZP),72,rx); o.visible_shadow=False
    # three tubes and the water standing in them
    q=np.linspace(0,2*math.pi,40,endpoint=False); k=40
    for i,x in enumerate(TX):
        z0=ZP+rad(x)*.93; t=K.lathe(f'tube{i}',tight([(RT,0),(RT+.035,0),(RT+.035,HT),(RT+.017,HT+.012),(RT,HT),(RT,0)]),gl,(x,0,z0),48); t.visible_shadow=False; K.lathe(f'cuff{i}',[(RT+.03,.0),(RT+.075,.0),(RT+.075,.10),(RT+.03,.12)],br,(x,0,z0+.03),48)
        fr=[]
        for f in TT:
            h=ZP+R1+lev(i,f); L=[(.0005,ZP+.02),(RT+.003,ZP+.02)]+[(RT+.003,z) for z in np.linspace(z0+.05,h-.05,8)]+[(RT+.003,h+.02),(RT-.03,h+.004),(.0005,h)]; fr.append(np.concatenate([np.c_[x+r*np.cos(q),r*np.sin(q),np.full(k,z)] for r,z in L]))
        n=len(fr[0])//k; o=K.mesh(f'col{i}',fr[0],[(a*k+j,a*k+(j+1)%k,(a+1)*k+(j+1)%k,(a+1)*k+j) for a in range(n-1) for j in range(k)],wa); o.visible_shadow=False; K.anim(o,fr)
        b=K.lathe(f'float{i}',[(.088*math.sin(t),-.088*math.cos(t)) for t in np.linspace(0,math.pi,24)],ye,(0,0,0),40); K.key(b,lambda f,i=i,x=x:((x,0,ZP+R1+lev(i,f)+.03),None))
    # beads carried by the water: one enters every few moments, each moves at the speed of the water where it is
    gx=np.linspace(X0+.05,X1-.05,500); tt=np.r_[0,np.cumsum(np.diff(gx)/(V1*(R1/np.array([rad(x) for x in gx[1:]]))**2))]; run=np.cumsum([flow(f)*DT for f in range(-60,N+61)]); NB=16; per=tt[-1]/NB; g_=np.random.default_rng(5); H=g_.uniform(-.55,.55,400)
    for b in range(NB):
        o=K.lathe(f'bead{b}',[(.034*math.sin(t),-.034*math.cos(t)) for t in np.linspace(0,math.pi,12)],be,(0,0,0),20)
        def pos(f,b=b):
            c=run[f+60]+b*per; n=int(c//tt[-1]); x=float(np.interp(c-n*tt[-1],tt,gx)); r=rad(x); e=.5+.5*math.sin(b*2.4+n*1.7); hz=.62*math.sin(b*1.9+n*2.3); return x,-r*.66*math.sqrt(1-hz*hz),ZP+hz*r*.8
        last=None
        for f in TT:
            p=pos(f); jump=last is not None and p[0]<last-.5; o.location=p; o.keyframe_insert('location',frame=f); last=p[0]
            s=min(1.,max(.01,(p[0]-X0-.05)/.12),max(.01,(X1-.05-p[0])/.12)); s=.01 if jump else s; o.scale=(s,)*3; o.keyframe_insert('scale',frame=f)
    # inlet: brass collar and a green hose going back; outlet: tap and a bent pipe down into the tub
    K.lathe('incol',[(0,X0-.22),(R1+.09,X0-.22),(R1+.11,X0-.20),(R1+.11,X0+.10),(R1+.09,X0+.12),(R1+.045,X0+.12)],br,(0,0,ZP),64,rx); K.tube('hose',[(X0-.16-.55*math.sin(t),.55-.55*math.cos(t),ZP) for t in np.linspace(0,math.pi/2,14)]+[(X0-.71,.55+.22*i,ZP-min(1.,.03*i*i*.5)*(ZP-.20)) for i in range(1,30)],.19,ho,24)
    K.lathe('outcol',[(R1+.045,X1-.12),(R1+.09,X1-.12),(R1+.11,X1-.10),(R1+.11,X1+.16),(R1+.03,X1+.22),(0,X1+.22)],br,(0,0,ZP),64,rx); K.cyl('valve',.16,.34,(X1+.06,0,ZP+R1+.12),br,None,.03,40); o=K.box('lever',(.72,.13,.07),(0,0,0),re,.03)
    for v in o.data.vertices: v.co.x+=.22
    K.key(o,lambda f:((X1+.06,0,ZP+R1+.33),(0,0,math.pi/2*(1-sm(OPEN-10,OPEN+4,f))+math.pi)))
    K.tube('bend',[(X1+.10+.42*math.sin(t),0,ZP-.42+.42*math.cos(t)) for t in np.linspace(0,math.pi/2,18)]+[(OX,0,ZP-.42-.02*i) for i in range(1,4)],.19,br,32)
    lv=lambda f:.16+.16*sm(OPEN+30,N+120,f); tank(K,'tub',.62,.72,.44,TUB,.06,.08,cu).visible_shadow=True; pool(K,'pool',.62,.72,lv,w2,TUB,.08,None,lambda f,x,y:(.016*math.exp(-1.2*math.hypot(x-OX+TUB[0],y+.1))*math.sin(9*math.hypot(x-OX+TUB[0],y+.1)-.35*f))*sm(OPEN+22,OPEN+50,f))
    n,k=40,24; q=np.linspace(0,2*math.pi,k,endpoint=False); fr=[]; zt=ZP-.44
    for f in TT:
        V=[]; low=zt-lv(f)+.03; t=max(0.,(f-OPEN)*DT); v0=max(.05,VO*flow(f)); reach=min(low,sum(VO*flow(OPEN+a)*DT+G_*DT*DT*a for a in range(max(0,f-OPEN)))) if f>OPEN else 0.
        for d in np.linspace(0,reach,n): v=math.sqrt(v0*v0+2*G_*d); r=.15*math.sqrt(v0/v)*(1+.03*math.sin(7*d-.5*f)); V.append(np.c_[OX+r*np.cos(q),r*np.sin(q),np.full(k,zt-d)])
        fr.append(np.concatenate(V) if reach>.02 else np.tile([OX,0,zt+.1],(n*k,1)))
    o=K.mesh('stream',fr[-1],[(a*k+j,a*k+(j+1)%k,(a+1)*k+(j+1)%k,(a+1)*k+j) for a in range(n-1) for j in range(k)]+[tuple((n-1)*k+j for j in range(k))],w2); o.visible_shadow=False; K.anim(o,fr)
    # cradles and a white card with lines behind the tubes
    for x in(-2.0,-1.02,1.02): r=R1+w; K.box(f'cr{x}',(.13,.52,ZP-r*.86),(x,0,(ZP-r*.86)/2),wz,.02)
    K.box('rail',(3.6,.62,.10),(-.45,0,.05),wd,.025)
    ca=K.mat('card',(.90,.88,.82),rough=.8); ln=K.mat('cline',(.40,.55,.68),rough=.8); K.box('card',(3.55,.04,2.62),(-.17,.62,ZP+R1+1.14),ca,.012); [K.box(f'cl{i}',(3.35,.012,.018 if i%4 else .036),(-.17,.597,ZP+R1+.25*i),ln,.002) for i in range(1,10)]
    for x in(-1.75,1.40): K.box(f'cp{x}',(.12,.12,ZP+R1+2.2),(x,.71,(ZP+R1+2.2)/2),wz,.015); K.box(f'cf{x}',(.5,.7,.09),(x,.80,.045),wd,.02)
def faces(G,shot): watch(G,OPEN+45,True)
if __name__=='__main__':
    print('levels shut',[round(lev(i,1),2) for i in range(3)],'running',[round(lev(i,N),2) for i in range(3)],'tube top',HT,'speed narrow cm/s',round(V1*4*(R1/R2)**2),'wide',V1*4,'ml/s',round(V1*math.pi*R1**2*64)); print('levels at 70,85,100,120',[[round(lev(i,f),2) for i in range(3)] for f in(70,85,100,120)],'pipe crossing frames',round(sum(1 for _ in(0,))*0+np.sum(np.diff(np.linspace(X0,X1,400))/(V1*(R1/np.array([rad(x) for x in np.linspace(X0,X1,400)[1:]]))**2))/DT))
