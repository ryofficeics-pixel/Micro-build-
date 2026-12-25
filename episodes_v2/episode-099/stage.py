"""Ep 99: two equal wheels, each hung by a string at one end of its axle and propped level at the other. The left one stands still, the right one spins. The props are drawn away: the left one flops down, the right one stays up and walks round in a circle. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; N=300; SLOW=3.; G=245.; RW=.92; D=.52; ZP=3.35; XL,XR_=-1.38,1.38; REL=36; OM=48.; ZT=5.35      # wheel radius; string to wheel; height of the string's end; places; release; spin (rad/s); crossbar
I3=.90*RW**2; I1=.5*I3+D*D+.01      # per gram: about the axle, across it at the string's end
def solve(om):
    n=np.array([0.,-1.,0.]); R=np.array([[1.,0,0],[0,0,-1],[0,1,0]]).T; L=I3*om*n; O=[]; sub=120; dt=1/30/SLOW/sub; g=np.array([0,0,-G])      # R's third column = axle
    R=np.stack([np.array([1.,0,0]),np.array([0,0,1.]),n],1); R[:,1]=np.cross(R[:,2],R[:,0]); low=9.
    for f in range(-39,N+6):
        O.append(R.copy()); 
        for _ in range(sub):
            n=R[:,2]; l=L@n; wp=(L-l*n)/I1; 
            if f>=REL: L=L+(np.cross(D*n,g)-wp*I1*1.5-n*l*.03)*dt; l=L@n; wp=(L-l*n)/I1
            w=wp+l/I3*n; a=np.linalg.norm(w)*dt
            if a>1e-12: k=w/np.linalg.norm(w); X=np.array([[0,-k[2],k[1]],[k[2],0,-k[0]],[-k[1],k[0],0]]); R=R+math.sin(a)*X@R+(1-math.cos(a))*X@X@R
        q,_=np.linalg.qr(R); R=q*np.sign(np.sum(q*R,0))
    return O
SL,SR=solve(0.),solve(OM); at=lambda S_,f:S_[min(max(0,f+39),len(S_)-1)]
who=dict(Bob=('ep005:K',(-2.35,-2.1,0,-40),0),Luna=('ep009:U',(2.40,-2.15,0,-150),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.4),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G_):
    K=Kit(G_); K.park(); from mathutils import Matrix; TT=range(K.F0,K.F0+K.T); wd=K.wood('postw',(.18,.09,.04),(.38,.21,.10),axis=2,rough=.45); wx=K.wood('dstand',(.18,.09,.04),(.38,.21,.10),axis=0,rough=.45); st=K.mat('steel',(.72,.72,.74),rough=.14,metal=1); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); ti=K.mat('tire',(.018,.018,.02),rough=.6); rd=K.mat('redm',(.72,.03,.02),rough=.3,coat=.4); co=K.mat('cord',(.80,.76,.66),rough=.9)
    for x in(-2.95,2.95): K.box(f'post{x}',(.20,.20,ZT+.1),(x,.62,(ZT+.1)/2),wd,.03); K.box(f'pfoot{x}',(.42,1.5,.12),(x,.55,.06),wx,.03); K.box(f'arm{x}',(.14,.76,.14),(x,.30,ZT+.02),wd,.02)
    K.box('cross',(6.2,.18,.18),(0,0,ZT+.02),wx,.03)
    for nm,x0,S_ in(('L',XL,SL),('R',XR_,SR)):
        K.tube('cord'+nm,[(x0,0,ZT-.07),(x0,0,ZP+.09)],.020,co,10); K.lathe('eye'+nm,[(0,-.07)]+[(.07*math.cos(t),.07*math.sin(t)) for t in np.linspace(-1.4,1.4,16)]+[(0,.07)],br,(x0,0,ZP+.04),32)
        # built with the axle along z from the string's end (0) to 2 D
        tr=.075; o=[K.lathe('tire'+nm,[(RW+tr*math.cos(t)-tr*.35,D+tr*math.sin(t)) for t in np.linspace(0,2*math.pi,29)],ti,(0,0,0),96),K.lathe('rim'+nm,[(RW-.135+.05*math.cos(t),D+.055*math.sin(t)) for t in np.linspace(0,2*math.pi,17)],st,(0,0,0),96),K.cyl('ax'+nm,.032,2*D+.16,(0,0,0),st,bev=.006),K.cyl('hub'+nm,.085,.24,(0,0,0),br,bev=.015)]
        o[2].data.transform(Matrix.Translation((0,0,D+.06))); o[3].data.transform(Matrix.Translation((0,0,D)))
        for i in range(5):
            a=2*math.pi*i/5; s_=K.cyl(f'sp{nm}{i}',.026,RW-.20,(0,0,0),rd if i==0 else st,bev=.002,n=10); s_.data.transform(Matrix.Rotation(a,4,'Z')@Matrix.Translation((RW/2-.05,0,D))@Matrix.Rotation(math.pi/2,4,'Y')); o.append(s_)
        prev=None
        for q in o: q.rotation_mode='QUATERNION'; q.location=(x0,0,ZP)
        for f in TT:
            e=Matrix(at(S_,f).tolist()).to_quaternion()
            if prev is not None and prev.dot(e)<0: e.negate()
            prev=e.copy()
            for q in o: q.rotation_quaternion=e; q.keyframe_insert('rotation_quaternion',frame=f)
        yb=-2*D-.09; pr=[K.cyl('prop'+nm,.045,ZP-.12,(0,0,0),st,bev=.008),K.box('fork'+nm,(.16,.07,.05),(0,0,0),br,.01),K.cyl('pf'+nm,.26,.06,(0,0,0),wd,bev=.015)]
        for f in TT:
            d=(ZP-.62)*sm(REL-1,REL+6,f)
            for q,z in zip(pr,((ZP-.12)/2+.04,ZP-.062,.03)): q.location=(x0,yb,z-(d if z>.04 else 0)); q.keyframe_insert('location',frame=f)
def faces(G_,shot): watch(G_,REL+10,True)
if __name__=='__main__':
    print('precession expected rad/s',round(G*D/(I3*OM),2),'spin per frame deg',round(math.degrees(OM/30/SLOW)))
    for nm,S_ in(('still',SL),('spinning',SR)): print(nm,[(f,round(math.degrees(math.asin(max(-1,min(1,at(S_,f)[2,2]))))),round(math.degrees(math.atan2(at(S_,f)[1,2],at(S_,f)[0,2])))) for f in list(range(36,70,5))+list(range(75,300,20))])
