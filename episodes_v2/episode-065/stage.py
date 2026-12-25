"""Ep 65: a string lies on a floating ice cube. Pulled up, it comes away alone. With salt on it and a minute's wait the ice melts and freezes again round the string, and the cube comes along. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,watch,glassware,liquid,clips
BOOKS=[]; DESK_Z=0.; TOP=0.; N=310; RG,HG=1.40,2.75; FLR=.14; LW=1.90; WZ=FLR+LW; C=.86; ZT=6.4; RS=.032; LS=.095      # glass, water, cube, rope thickness, link
who=dict(Bob=('ep005:K',(-2.10,-1.40,0,-50),0),Luna=('ep009:U',(2.20,-1.40,0,-145),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn)); e_=lambda f,a,b:(lambda u:u*u*(3-2*u))(min(1,max(0,(f-a)/(b-a))))
SALT=(104,134); FRZ=172; LIFT=(180,226)
hook=lambda f:4.05+1.5*e_(f,24,54)-1.5*e_(f,62,94)+1.75*e_(f,*LIFT)      # height of the ring that carries the string
hx=lambda f:.40*e_(f,34,56)-.70*e_(f,70,97)+.30*e_(f,LIFT[0]-4,LIFT[1])      # and sideways, so that it lies down straight
def solve():
    n=30; M=60.; g=981/4; sub=24; dt=1/30/sub; X=np.zeros((n,3)); zc=WZ-.917*C+C/2; q=np.array([0.,0.,zc]); vq=np.zeros(3); top=q[2]+C/2
    X[:,2]=np.maximum(hook(-39)-np.arange(n)*LS,top+RS); k=np.argmax(X[:,2]<=top+RS); s=np.arange(n-k)*LS; X[k:,0]=-.30+np.minimum(s,.62)*1.; X[k:,2]=top+RS; X[:,1]=.02*np.sin(np.arange(n)*.5); P=X.copy(); O=[]; fz=None
    for f in range(-39,N+6):
        O.append((X.copy(),q.copy()))
        for j in range(sub):
            t=f+j/sub; v=(X-P)/dt*.994; v[:,2]-=g*dt; P=X.copy(); X=X+v*dt; q0=q.copy(); sb=np.clip((WZ-(q[2]-C/2))/C,0,1); aq=np.array([-3*q[0]*(sb>.05),-3*q[1]*(sb>.05),g*(sb/.917-1)])-vq*(5.*sb+.25); vq=vq+aq*dt; q=q+vq*dt
            if t>=FRZ and fz is None: fz=np.where((np.abs(X[:,0]-q[0])<C/2-.05)&(X[:,2]<q[2]+C/2+.09))[0]; off=X[fz]-q; off[:,2]=C/2-.012
            for it in range(40):
                X[0]=(hx(t),0,hook(t))
                if fz is not None: X[fz]=q+off
                D=X[1:]-X[:-1]; l=np.linalg.norm(D,axis=1); w=np.ones(n); w[0]=0
                if fz is not None: w[fz]=1/M
                for par in(0,1):
                    i=np.arange(par,n-1,2); D=X[i+1]-X[i]; l=np.maximum(np.linalg.norm(D,axis=1),1e-9); wa,wb=w[i],w[i+1]; c=((l-LS)/l/np.maximum(wa+wb,1e-9))[:,None]*D; both=(wa<.5)&(wb<.5); c[both]=0; X[i]+=c*wa[:,None]; X[i+1]-=c*wb[:,None]
                if fz is not None: dq=(X[fz]-(q+off)); s_=dq[np.argmax(np.abs(dq).sum(1))]; q=q+s_; X[fz]=q+off
                tp=q[2]+C/2+RS; on=(np.abs(X[:,0]-q[0])<C/2+RS)&(np.abs(X[:,1]-q[1])<C/2)&(X[:,2]<tp)&(X[:,2]>q[2]);
                if fz is not None: on[fz]=False
                X[on,2]=tp; P[on,:2]+=(X[on,:2]-P[on,:2])*.35
            vq=(q-q0)/dt
    return O,fz
SO,FZ=solve(); OUT=next(f for f in range(LIFT[0],N) if SO[f+39][1][2]-C/2>WZ)
GR=np.random.default_rng(4); NG=520; gt=np.sort(GR.uniform(*SALT,NG)); gr=.36*np.sqrt(GR.uniform(0,1,NG)); ga=GR.uniform(0,6.283,NG)
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); s=lambda f:SO[min(max(0,f+39),len(SO)-1)]; wt=K.mat('water',(.80,.94,.98),rough=0,trans=1,ior=1.333)
    rip=lambda f,r,q:sum(a*math.exp(-max(0,f-t)/20)*math.sin(7*r-.5*(f-t))*min(1,(f-t)/4) for t,a in((SALT[0]+6,.008),(OUT-4,.035)) if f>t); glassware(K,'glass',(0,0,0),RG,HG); lv=lambda f:LW-.055*e_(f,OUT-16,OUT); liquid(K,'water',(0,0,0),RG,HG,lv,wt,wave=rip)
    ic=K.mat('ice',(.90,.96,1.),rough=.03,trans=1,ior=1.31,bump=(6.,.12)); ob=K.box('icecube',(C,C,C),(0,0,0),ic,.09,seg=5); core=K.mat('core',(.96,.98,1.),rough=.4,alpha=.35); rn=np.random.default_rng(2); V=[];F=[]
    for i in range(70):      # little bubbles frozen in the middle
        p=rn.normal(size=3)*[.10,.10,.13]; h=rn.uniform(.006,.018); m=len(V); V+=[tuple(p+np.array(d)*h*(1,1,2.2)) for d in((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1))]; F+=[(m+a,m+b,m+c) for a,b,c in((0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5))]
    bu=K.mesh('icebubbles',V,F,K.mat('bub',(.99,.99,.99),rough=0,trans=1,ior=.76)); fc=K.mesh('frostpatch',*(lambda a:([(0,0,.010)]+[(.36*r*(1+.12*math.sin(3*t+1)+.07*math.sin(7*t))*math.cos(t),.36*r*(1+.12*math.sin(3*t+1)+.07*math.sin(7*t))*math.sin(t),.010*(1-r**2)) for r in(.4,.75,1.) for t in a],[(0,1+j,1+(j+1)%40) for j in range(40)]+[(1+40*i+j,1+40*i+(j+1)%40,41+40*i+(j+1)%40,41+40*i+j) for i in(0,1) for j in range(40)]))(np.linspace(0,2*math.pi,40,endpoint=False)),core)
    for f in TT:
        X,q=s(f); w=.05*math.exp(-max(0,f-OUT)/60)*math.sin((f-OUT)*.10)*(f>OUT); bob=.02*math.sin(f*.06)*(1-e_(f,LIFT[0],LIFT[0]+10)); k=e_(f,140,FRZ)
        for o,dz in((ob,0),(bu,0),(fc,C/2+.002)): o.location=(q[0],q[1],q[2]+dz); o.rotation_euler=(bob,bob*.6,.5+w*5); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
        fc.scale=(max(.001,k),)*2+(1,); fc.location.z-=.05*(k<.02); fc.keyframe_insert('scale',frame=f); fc.keyframe_insert('location',frame=f)
    st=K.mat('string',(.82,.10,.08),rough=.85,sss=.1); from props import curve; P=np.array([s(f)[0] for f in TT]); m=220; u=np.linspace(0,1,P.shape[1]); U=np.linspace(0,1,m); from scipy.interpolate import CubicSpline; Q=np.array([CubicSpline(u,p)(U) for p in P]); K.tube('string',Q,RS*.8,st,10)
    # ring and rod that carry it
    me=K.mat('steel',(.72,.72,.74),rough=.22,metal=1); rg=K.tube('ring',np.array([(.13*math.cos(t),0,.13*math.sin(t)) for t in np.linspace(0,2*math.pi,49)]),.022,me,10); rd=K.cyl('rod',.045,5.,(0,0,0),me)
    for f in TT:
        z=hook(f)+.11
        for o,d in((rg,0),(rd,2.62)): o.location=(hx(f),0,z+d); o.keyframe_insert('location',frame=f)
    # salt: falls, bounces a little, lies on the cube and slowly melts in
    B=np.array([(x,y,z) for x in(-1,1) for y in(-1,1) for z in(-1,1)])*.013; FB=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]; fr=[]; ph=rn.uniform(0,3,(NG,1))
    for f in TT:
        q=s(f)[1]; tp=q[2]+C/2+.012; t=np.maximum(0,f-gt)/30; z=np.maximum(tp,6.2-2.-.5*245*t**2*.55-3*t); ld=(z<=tp); inn=(np.abs(gr*np.cos(ga))<C/2-.03)&(np.abs(gr*np.sin(ga))<C/2-.03); z=np.where(f<gt,-1,z); sc=np.where(ld,1-.93*np.clip((f-gt-10-60*(np.arange(NG)%7)/7)/40,0,1),1); sc=np.where(f>FRZ+6,.02,sc); c,s_=np.cos(ph[:,0]),np.sin(ph[:,0]); R_=np.stack([np.stack([c,-s_],1),np.stack([s_,c],1)],1); L=np.concatenate([np.einsum('nij,kj->nki',R_,B[:,:2]),np.repeat(B[None,:,2:],NG,0)],2)*sc[:,None,None]; fr.append((L+np.stack([gr*np.cos(ga)*.95,gr*np.sin(ga)*.95,z],1)[:,None]).reshape(-1,3))
    o=K.mesh('salt',fr[0],[tuple(v+8*i for v in p) for i in range(NG) for p in FB],K.mat('saltm',(.96,.96,.96),rough=.4,trans=.3),False); K.anim(o,fr)
    # drips from the hanging cube
    q_=K.lathe('b',[(0,-1)]+[(math.cos(t),math.sin(t)) for t in np.linspace(-1.35,1.35,9)]+[(0,1)],None,(0,0,-9),18); U_=np.array([v.co[:] for v in q_.data.vertices]); F0=[tuple(p.vertices) for p in q_.data.polygons]; K.bpy.data.objects.remove(q_); dr=[(OUT+3,.10,.06),(OUT+9,-.14,.055),(OUT+17,.05,.05),(OUT+30,-.05,.05),(OUT+48,.12,.048),(OUT+70,-.02,.045)]; fr=[]
    for f in TT:
        L=[]
        for t0,x,r in dr:
            q=s(int(max(t0,min(f,t0))))[1]; b=s(f)[1][2]-C/2; gk=min(1,max(0,(f-t0+14)/14)); t=max(0,f-t0)/30; z=(b-r*.7 if f<=t0 else q[2]-C/2-r*.7-.5*245*t*t); ok=f>t0-14 and z>FLR+lv(f); L.append(U_*r*(gk if ok else .01)*[1,1,1.15]+[x,.05,z if ok else FLR+.3])
        fr.append(np.concatenate(L))
    o=K.mesh('drips',fr[0],[tuple(v+len(U_)*j for v in p) for j in range(len(dr)) for p in F0],wt); K.anim(o,fr)
def faces(G,shot): watch(G,OUT-10,True)
if __name__=='__main__':
    print('links frozen in',len(FZ),'cube leaves water at',OUT)
    for f in range(0,310,20): X,q=SO[f+39]; print(f,'ring',round(hook(f),2),'cube bottom',round(q[2]-C/2,2),'x',round(q[0],2),'string end',X[-1].round(2),'stretch',round(float(np.linalg.norm(np.diff(X,axis=0),axis=1).max()/LS),2))
