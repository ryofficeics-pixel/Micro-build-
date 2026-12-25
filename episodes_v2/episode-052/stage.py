"""Ep 52: a strip of paper hangs over an edge. A dryer blows along its TOP, slightly downward, and the paper climbs. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,runpy,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,dryer
BOOKS=[]; DESK_Z=0.; TOP=0.; _H=os.path.dirname(os.path.abspath(__file__)); _S=runpy.run_path(_H+'/solve.py'); ZR,XR=3.95,-.95; TILT=math.radians(21); W=1.25; N=300
who=dict(Bob=('ep005:K',(1.05,-1.55,0,150),0),Luna=('ep009:U',(2.45,-.75,0,-150),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); SO=_S['solve'](N+45)/.04; wd=K.wood('block',(.45,.27,.13),(.70,.48,.27),axis=2,rough=.5); w2=K.wood('plank',(.55,.36,.18),(.78,.57,.33),axis=0,rough=.5); st=K.mat('steel',(.7,.7,.72),rough=.25,metal=1); pa=K.mat('paper',(.93,.90,.84),rough=.85); rd=K.mat('paperred',(.78,.06,.05),rough=.8)
    K.box('post1',(1.0,2.2,ZR-.22),(-1.75,0,(ZR-.22)/2),wd,.03); K.box('post2',(1.0,2.2,ZR-.22),(-4.45,0,(ZR-.22)/2),wd,.03); K.box('deck',(4.6,2.4,.20),(XR-2.3,0,ZR-.12),w2,.025)
    # strip with a steel bar holding its end; painted bands show how it bends
    r=np.arange(33); fr=[]; e=.004
    for f in TT:
        c=SO[min(f+39,len(SO)-1)]; t=np.gradient(c,axis=0); t/=np.linalg.norm(t,axis=1,keepdims=True); n=np.stack([-t[:,1],t[:,0]],1); tw=.05*(r/32)**2*math.sin(f*.33)*_S['wind'](f); L=[]
        for q in(e,-e):
            for y in(-W/2,W/2): p=c+q*n; L.append(np.stack([XR+p[:,0],np.full(33,y),ZR+p[:,1]+tw*y],1))
        fr.append(np.concatenate(L))
    a,b,c,d=0,33,66,99; F=[]; B=[]
    for i in range(32): F+=[(a+i,a+i+1,b+i+1,b+i),(c+i,d+i,d+i+1,c+i+1),(a+i,c+i,c+i+1,a+i+1),(b+i,b+i+1,d+i+1,d+i)]; B+=[1 if (i//4)%2 else 0]*4
    F.append((32,98,131,65)); B.append(1); o=K.mesh('strip',fr[0],F,pa); o.data.materials.append(rd); o.data.polygons.foreach_set('material_index',B); K.anim(o,fr)
    K.box('tail',(1.3,W,.008),(XR-.64,0,ZR+.004),pa,0); K.box('bar',(.20,W+.55,.07),(XR-.12,0,ZR+.05),st,.015); [K.cyl(f'screw{i}',.07,.06,(XR-.12,s*(W/2+.16),ZR+.11),st) for i,s in enumerate((-1,1))]
    # dryer: mouth just behind and above the bar, looking along the paper and a little down
    ax=np.array([math.cos(TILT),0,-math.sin(TILT)]); m=np.array([XR-.42,0,ZR+.50]); z0=m-3.*ax; X_=-np.array([math.sin(TILT),0,math.cos(TILT)]); Y_=np.cross(ax,X_); dryer(K,[(X_[i],Y_[i],ax[i],z0[i]) for i in range(3)]+[(0,0,0,1)],_S['ON'])
    K.box('wedge',(1.1,1.5,.42),(XR-3.0,0,ZR+.19),wd,.03)
def faces(G,shot): watch(G,96,True)
