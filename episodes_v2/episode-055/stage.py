"""Ep 55: two equal balloons hang from straws on two strings and are let go together. The one that is open shoots its air backwards and flies forwards; the tied one stays. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,runpy,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,clips
BOOKS=[]; DESK_Z=0.; TOP=0.; _H=os.path.dirname(os.path.abspath(__file__)); _S=runpy.run_path(_H+'/solve.py'); REL=34; N=190; X0=-2.25; Z1,Z2=4.15,6.65; YS=.55; XL,XR=-4.75,4.05
who=dict(Bob=('ep005:K',(.10,-1.45,0,160),0),Luna=('ep009:U',(2.35,-1.35,0,-145),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
FL=_S['fly'](N+10); GAP=.13
def shape(r,n=48,m=44,tied=False):
    """balloon round the x axis, neck to the left; r in units"""
    t=np.linspace(0,1,m); x=-np.cos(np.pi*t)*1.14*r; q=r*np.sin(np.pi*t)**.93; nk=.10 if not tied else .07; w=1-sm(.02,.13,t); q=q*(1-w)+np.maximum(q,nk)*w; x=x-w*.24*(1-t/.13).clip(0,1); a=np.linspace(0,2*np.pi,n,endpoint=False); return np.stack([np.repeat(x[:,None],n,1),q[:,None]*np.cos(a),q[:,None]*np.sin(a)],2).reshape(-1,3)
mouth=lambda r:-(1.14*r+.24)
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); ra=K.mat('balloonA',(.85,.06,.04),rough=.16,coat=.6,sss=.15,sssr=(.3,.05,.03)); rb=K.mat('balloonB',(.03,.28,.62),rough=.16,coat=.6,sss=.12,sssr=(.05,.1,.3)); sw=K.mat('straw',(.93,.92,.88),rough=.35); tp=K.mat('tape',(.82,.76,.58),rough=.4); th=K.mat('thread',(.88,.86,.80),rough=.9); wd=K.wood('post',(.45,.27,.13),(.70,.48,.27),axis=2,rough=.5); wx=K.wood('beam',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); st=K.mat('steel',(.7,.7,.72),rough=.25,metal=1); fm=K.mat('foam',(.95,.50,.08),rough=.7)
    for i,x in enumerate((XL,XR)): K.box(f'post{i}',(.34,.34,7.4),(x,YS,3.7),wd,.03); K.box(f'foot{i}',(1.3,2.0,.16),(x,YS,.08),wx,.03); [K.cyl(f'peg{i}{j}',.06,.5,(x,YS,z),st,(0,math.pi/2,0)) for j,z in enumerate((Z1,Z2))]
    for j,z in enumerate((Z1,Z2)): K.tube(f'string{j}',[(XL,YS,z),(0,YS,z-.02),(XR,YS,z)],.012,th,8)
    n,m=48,44; F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(m-1) for j in range(n)]; r0=FL[0,1]*25; frA=[]; frT=[]
    band=lambda r,x:np.array([[(x+dx),(r+.012)*math.sin(a)*1.0,(r+.012)*math.cos(a)] for dx in(-.10,.10) for a in np.linspace(-.75,.75,13)])
    for f in TT:
        x,r,v=FL[max(0,f-REL)]; r*=25; c=X0+x*25; z=Z1-GAP-r; w=.0 if f<REL else .02*math.sin(f*.9)*min(1,v); frA.append(shape(r)+[c,YS,z+w])
    A=K.mesh('balloonA',frA[0],F,ra); K.anim(A,frA)
    B=K.mesh('balloonB',shape(r0,tied=True)+[X0,YS,Z2-GAP-r0],F,rb); K.lathe('knot',[(0,-.10),(.07,-.09),(.05,-.03),(.09,.02),(.10,.07),(.05,.10),(0,.09)],rb,(X0+mouth(r0)-.02,YS,Z2-GAP-r0),32,(0,-math.pi/2,0))
    def straw(nm,x,z,r): o=K.tube(nm+'straw',[(-.75,0,0),(0,0,0),(.75,0,0)],.055,sw,20); o.location=(x,YS,z); T=[o]; [T.append(K.box(f'{nm}tape{i}',(.24,.30,.016),(x+s,YS,z+.062),tp,.004)) for i,s in enumerate((-.42,.42))]; [T.append(K.box(f'{nm}tapes{i}{q}',(.24,.014,.24),(x+s,YS+q*.15,z-.05),tp,.004)) for i,s in enumerate((-.42,.42)) for q in(-1,1)]; return T
    P=straw('balloonA',X0,Z1,r0); straw('balloonB',X0,Z2,r0); L=[(o,np.array(o.location)) for o in P]
    for f in TT:
        x=FL[max(0,f-REL),0]*25
        for o,l in L: o.location=l+[x,0,0]; o.keyframe_insert('location',frame=f)
    # shelf with foam beads just behind the open neck
    xm=X0+mouth(r0); zm=Z1-GAP-r0; bd=_S['beads'](N+10,np.c_[FL[:,0],FL[:,1],FL[:,2]],0)*25; q=K.lathe('b',[(0,-1),(.5,-.866),(.866,-.5),(1,0),(.866,.5),(.5,.866),(0,1)],fm,(0,0,-9),14); U=np.array([v.co[:] for v in q.data.vertices])*.0375*1.25; F0=[tuple(p.vertices) for p in q.data.polygons]; K.bpy.data.objects.remove(q); nv=len(U)
    fr=[np.concatenate([U+p+[xm,YS,zm] for p in np.where(bd[max(0,f-REL)][:,2:]<.035-zm,np.c_[bd[max(0,f-REL)][:,:2],np.full(bd.shape[1],.035-zm)],bd[max(0,f-REL)])]) for f in TT]; o=K.mesh('beads',fr[0],[tuple(v+nv*j for v in g) for j in range(bd.shape[1]) for g in F0],fm); K.anim(o,fr)
    zs=zm-.10-.0469; K.box('shelf',(1.30,1.10,.10),(xm-.65,YS,zs-.05),wx,.015); K.box('shelfleg',(.16,.16,zs-.1),(xm-1.0,YS+.35,(zs-.1)/2),wd,.01)
    # one clip per neck, opening together
    for j,(z,g) in enumerate(((Z1,.10),(Z2,.07))): clips(K,f'c{j}',(xm+.16,YS,z-GAP-r0),z-GAP-r0+.62,REL,g); K.tube(f'cbar{j}',[(xm+.16,YS,z-GAP-r0+.58),(xm+.16,YS+.5,z-GAP-r0+.60),(XL+.1,YS+.5,z-GAP-r0+.60)],.03,st,10); K.box(f'cbarend{j}',(.2,.5,.12),(XL,YS+.35,z-GAP-r0+.60),st,.02)
def faces(G,shot): watch(G,REL+6,True)
