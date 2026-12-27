"""Ep 126: three slides with the same start and the same finish: straight, steep-then-flat, and a cycloid. The curve wins. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; N=310; REL=124; SLOW=7.; W,H=4.30,2.20; XL,ZE=-2.15,.40; G_=245.*5/7; RM=.15; EX=.42; YS=dict(steep=-.80,curve=0.,straight=.80)      # run, drop, start x, finish height; rolling ball; flat bit at the end
def cycloid():      # through (0,0) and (W,-H), flat or rising at the end as it comes
    a,b=.5,2*math.pi-.01
    for _ in range(80): m=(a+b)/2; a,b=(m,b) if (m-math.sin(m))/(1-math.cos(m))<W/H else (a,m)
    t=np.linspace(0,a,400); r=H/(1-math.cos(a)); return np.c_[r*(t-np.sin(t)),-r*(1-np.cos(t))]
def steep():      # nearly straight down, a round corner, then flat
    r=.75; x0=.30; t=np.linspace(0,1,120)[:,None]; A=np.array([[0.,0.]]); B=np.array([[x0,-H+r]]); q=np.linspace(math.pi,1.5*math.pi,120); C=np.c_[x0+r+r*np.cos(q),-H+r+r*np.sin(q)]; return np.r_[A+(B-A)*t,C[1:],np.c_[np.linspace(x0+r,W,120)[1:],np.full(119,-H)]]
def dense(P):
    d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; s=np.linspace(0,d[-1],900); return np.c_[np.interp(s,d,P[:,0]),np.interp(s,d,P[:,1])],s
T0=np.c_[np.linspace(0,W,200),-H*np.linspace(0,1,200)]; TR={k:dense(p) for k,p in(('straight',T0),('steep',steep()),('curve',cycloid()))}
def run(P,s):      # time to reach every point, from energy; first bit from the slope
    d=np.maximum(-P[:,1],1e-9); v=np.sqrt(2*G_*d); i0=6; a=G_*(-P[i0,1])/s[i0]; t=np.zeros(len(s)); t[:i0+1]=np.sqrt(2*s[:i0+1]/a); t[i0+1:]=t[i0]+np.cumsum(2*np.diff(s)[i0:]/(v[i0+1:]+v[i0:-1])); return t
TI={k:run(*TR[k]) for k in TR}; TE={k:TI[k][-1] for k in TR}
def ball(k,f):
    """distance rolled along the slide, then on the flat end until the stop"""
    t=max(0,(f-REL)/30/SLOW); P,s=TR[k]
    if t<TE[k]: return float(np.interp(t,TI[k],s))
    v=math.sqrt(2*G_*H); return float(s[-1]+min(EX,(t-TE[k])*v))
who=dict(Bob=('ep005:K',(-2.80,-1.70,0,-50),0),Luna=('ep009:U',(3.22,-.95,0,-145),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); wd=K.wood('stand',(.40,.22,.10),(.62,.40,.21),axis=0,rough=.5); wz=K.wood('postw',(.40,.22,.10),(.62,.40,.21),axis=2,rough=.5); wh=K.mat('white',(.86,.86,.83),rough=.35,coat=.3); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1)
    col=dict(steep=((.93,.58,.04),),curve=((.75,.04,.03),),straight=((.04,.22,.62),)); K.box('base',(5.5,2.9,.12),(.12,0,.06),wd,.03); K.box('finish',(.12,2.75,.012),(XL+W,0,.127),wh,0)
    sp=lambda r:[(r*math.sin(q),-r*math.cos(q)) for q in np.linspace(0,math.pi,48)]
    sec=[(-.23,.17),(-.175,.17),(-.135,.05),(-.06,.008),(.06,.008),(.135,.05),(.175,.17),(.23,.17),(.23,-.045),(-.23,-.045)]; n=len(sec)
    for k,y in YS.items():
        P,s=TR[k]; m=K.mat('sl'+k,col[k][0],rough=.28,coat=.5); Q=np.r_[P[::9],P[-1:],np.c_[np.linspace(W,W+EX+RM,8)[1:],np.full(7,-H)]]; d=np.gradient(Q,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]; nn=np.c_[-d[:,1],d[:,0]]; V=[(XL+q[0]+u[0]*h,y+a,ZE+H+q[1]+u[1]*h) for q,u in zip(Q,nn) for a,h in sec]; c=len(Q)
        K.mesh('slide'+k,V,[(n*i+j,n*i+(j+1)%n,n*(i+1)+(j+1)%n,n*(i+1)+j) for i in range(c-1) for j in range(n)]+[tuple(range(n))[::-1],tuple((c-1)*n+j for j in range(n))],m,False)
        for i,u in enumerate((.02,.33,.66,.985)):
            x=u*W; z=ZE+H+float(np.interp(x,P[:,0],P[:,1])) if k!='steep' or i else ZE+H-.12; K.box(f'leg{k}{i}',(.10,.12,z-.10),(XL+x,y,.10+(z-.10)/2),wz,.015)
        K.box('end'+k,(.08,.46,.34),(XL+W+EX+RM+.05,y,ZE+.12),wz,.015); B=[K.lathe('ball'+k,sp(RM),wh,(0,0,0),56),K.lathe('ring'+k,[(RM*math.cos(q)+.0015,RM*math.sin(q)) for q in np.linspace(-.34,.34,9)],m,(0,0,0),56)]
        gate=K.box('gate'+k,(.035,.30,.30),(0,0,0),br,.008); d0=P[8]-P[0]; d0/=np.linalg.norm(d0); n0=np.array([-d0[1],d0[0]]); gp=d0*(RM+.03)
        g0,g1=gp+n0*.0,gp+n0*.80; K.tube('gr'+k,[(XL+q[0],y+.19,ZE+H+q[1]) for q in(g0,(g0+g1)/2,g1)],.018,br,10)
        L=np.r_[P,np.c_[W+np.linspace(.01,EX+.02,20),np.full(20,-H)]]; sl=np.r_[0,np.cumsum(np.linalg.norm(np.diff(L,axis=0),axis=1))]
        for f in TT:
            e=ball(k,f); a=lambda q:np.array([np.interp(q,sl,L[:,0]),np.interp(q,sl,L[:,1])]); p=a(e); t=a(min(e+.02,sl[-1]))-a(max(0,e-.02)); t/=np.linalg.norm(t); c_=p+np.array([-t[1],t[0]])*(RM+.008)
            for o in B: o.location=(XL+c_[0],y,ZE+H+c_[1]); o.rotation_euler=(.5,e/RM,0); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
            u=sm(REL-6,REL,f); q=gp+n0*(.17+.42*u); gate.location=(XL+q[0],y,ZE+H+q[1]); gate.rotation_euler=(0,-math.atan2(d0[1],d0[0]),0); gate.keyframe_insert('location',frame=f)
def faces(G,shot): watch(G,REL+36,True)
if __name__=='__main__': print({k:(round(v,3),'s, at frame',round(REL+v*30*SLOW)) for k,v in TE.items()},'length',{k:round(float(TR[k][1][-1]),2) for k in TR},'curve is %.0f %% faster than straight'%(100*(1-TE['curve']/TE['straight'])),'lowest point',round(float(TR['curve'][0][:,1].min())+ZE+H,2))
