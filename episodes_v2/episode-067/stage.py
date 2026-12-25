"""Ep 67: a loaded copper wire sinks through a block of ice in about an hour, and the ice closes again behind it. Shown in time lapse. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,watch
BOOKS=[]; DESK_Z=0.; TOP=0.; N=300; Z0,H,HL,HW=3.0,1.2,1.9,.6; RW=.0125; IN,OUT=44,210; G_=245/900; DROP=2.95      # block: bottom, height, half length, half width; wire radius (0.5 mm); wire top to weight bottom
who=dict(Bob=('ep005:K',(-2.45,-1.75,0,-50),0),Luna=('ep009:U',(2.45,-1.75,0,-145),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
WR,WH=.80,1.0; MASS=math.pi*(WR*4)**2*WH*4*8.5/1000      # brass, kg
def top(f):      # height of the wire where it crosses the ice
    if f<IN: return Z0+H+RW
    if f<OUT: return Z0+H+RW-H*(f-IN)/(OUT-IN)
    return max(DROP,Z0+RW-.5*G_*(f-OUT)**2)
LAND=next(f for f in range(OUT,N) if top(f)<=DROP)
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); wd=K.wood('stand',(.45,.27,.13),(.70,.48,.27),axis=2,rough=.5)
    for d in(-1,1): K.box(f'post{d}',(.80,1.5,Z0),(d*1.62,0,Z0/2),wd,.03)
    ic=K.mat('ice',(.90,.96,1.),rough=.04,trans=1,ior=1.31,bump=(5.,.12)); K.box('iceblock',(2*HL,2*HW,H),(0,0,Z0+H/2),ic,.10,seg=5)
    # a few small bubbles frozen in, and the faint sheet of tiny ones that the wire leaves behind
    rn=np.random.default_rng(6); FC=((0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5)); D=np.array([(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)],float); bm=K.mat('bub',(.99,.99,.99),rough=0,trans=1,ior=.76)
    F=lambda n:[tuple(6*i+a for a in t) for i in range(n) for t in FC]
    p=np.stack([rn.uniform(-1.5,1.5,110),rn.normal(0,.13,110).clip(-.4,.4),Z0+H/2+rn.normal(0,.16,110).clip(-.42,.42)],1); h=rn.uniform(.006,.018,(110,1,1)); K.mesh('icebubbles',(p[:,None]+D*h*[2.2,1,1]).reshape(-1,3).tolist(),F(110),bm)
    m=150; q=np.stack([rn.normal(0,.006,m),rn.uniform(-HW+.05,HW-.05,m),rn.uniform(Z0+.05,Z0+H-.05,m)],1); r=rn.uniform(.004,.009,m); fr=[]
    for f in TT: k=np.where(top(f)<q[:,2]-.02,1.,.01); fr.append((q[:,None]+D*(r*k)[:,None,None]).reshape(-1,3))
    o=K.mesh('trail',fr[0],F(m),bm); K.anim(o,fr)
    # wire: over the ice, down both sides to a bar; the weight hangs from the bar
    cu=K.mat('copper',(.85,.36,.16),rough=.22,metal=1); st=K.mat('steel',(.72,.72,.74),rough=.25,metal=1); br=K.mat('brass',(.80,.56,.20),rough=.24,metal=1); y=HW+.05; L=1.72
    a=[(0,-y,-L+t*(L-.05)) for t in np.linspace(0,1,14)]; c=[(0,-y+.05*(1-math.cos(t)),-.05+.05*math.sin(t)) for t in np.linspace(.2,math.pi/2,6)]; pts=a+c+[(0,v,0) for v in np.linspace(-y+.12,y-.12,12)]+[(0,-v[1],v[2]) for v in (a+c)[::-1]]
    P=[K.tube('wire',np.array(pts),RW,cu,10),K.cyl('bar',.045,2*y+.24,(0,0,0),st),K.cyl('hook',.03,.26,(0,0,0),st),K.cyl('weight',WR,WH,(0,0,0),br,)]; off=[0,-L,-L-.12,-DROP+WH/2]; P[1].rotation_euler=(math.pi/2,0,0)
    for f in TT:
        for o,d in zip(P,off): o.location=(0,0,top(f)+d); o.keyframe_insert('location',frame=f)
def faces(G,shot): watch(G,OUT-4,True)
if __name__=='__main__':
    F=MASS*9.81; p=F/(2*RW*.04*2*HW*.04); print('weight %.2f kg, pressure %.1f bar, melting point lowered by %.3f C'%(MASS,p/1e5,p/1e5*.0074)); print('lands',LAND,'weight bottom at start',round(top(0)-DROP,2),'loop top after',round(top(N),2),'block bottom',Z0,'bar at start',round(top(0)-1.72,2))
