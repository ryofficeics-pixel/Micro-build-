import bpy,math,struct,numpy as np
import scipy.sparse as sp, scipy.sparse.linalg as sl
from mathutils import Matrix,Vector,Quaternion
from scipy.ndimage import gaussian_filter1d as gf
S=__import__('os').environ['MB_V2_WORK']+'/'
FPS=30
def rdiff(a,b): return np.array(Vector(a).rotation_difference(Vector(b)).to_matrix())
def rotz(a): c,s=math.cos(a),math.sin(a); return np.array([[c,-s,0],[s,c,0],[0,0,1.]])
def rotv(axis,a): return np.array(Quaternion(Vector(axis),a).to_matrix())
class Plate:
    """Thin orthotropic plate spanning a gap in x, simply supported on the book edges, free long edges.
    m w_tt + c w_t + K w = -p, K from discrete bending energy (natural free-edge BC) + mild membrane tension.  Real paper numbers."""
    def __init__(s,L,W,fold=0.0,nx=91,ny=31,scale=25.,tension=.5):
        E,t,nu,gsm=3e9,1e-4,.3,.08
        s.L,s.W,s.nx,s.ny,s.sc=L,W,nx,ny,scale; l,w=L/scale,W/scale
        s.x=np.linspace(-L/2,L/2,nx); s.y=np.linspace(-W/2,W/2,ny); hx,hy=l/(nx-1),w/(ny-1); s.hx,s.hy=hx,hy
        D=E*t**3/12/(1-nu**2); Dx=D if not fold else E*t*fold**2/12; s.ratio=Dx/D
        d2=lambda n,h: sp.diags([1,-2,1],[0,1,2],shape=(n-2,n))/h**2
        d1=lambda n,h: sp.diags([-1,1],[0,1],shape=(n-1,n))/h
        A=hx*hy; Ix,Iy=sp.identity(nx),sp.identity(ny)
        Kx=sp.kron(d2(nx,hx),Iy); Ky=sp.kron(Ix,d2(ny,hy)); Kxy=sp.kron(d1(nx,hx),d1(ny,hy)); G=sp.kron(d1(nx,hx),Iy)
        T=tension # N/m membrane tension from friction at the supports
        K=A*(Dx*Kx.T@Kx+D*Ky.T@Ky+2*(1-nu)*D*Kxy.T@Kxy+T*G.T@G)
        n=nx*ny; idx=np.arange(n).reshape(nx,ny); s.free=idx[1:-1].ravel(); s.m=gsm*A
        s.dt=1/FPS/4; c=s.m*22.
        Kf=K.tocsr()[s.free][:,s.free]; I=sp.identity(len(s.free))
        # time is dilated by sqrt(scale) so miniature dynamics read at human speed
        s.mm=s.m*scale; s.cc=c*scale**.5; s.lu=sl.splu((Kf+I*(s.mm/s.dt**2+s.cc/s.dt)).tocsc())
        s.u=np.zeros(n); s.v=np.zeros(n)
    def step(s,feet,mass):
        """feet: [(x,y,share)] scene coords; mass scene-scale kg -> miniature weight"""
        F=np.zeros((s.nx,s.ny)); X,Y=np.meshgrid(s.x,s.y,indexing='ij')
        for x,y,f in feet:
            if abs(x)>s.L/2: continue
            g=np.exp(-((X-x)/.13)**2-((Y-y)/.07)**2); F-=g/g.sum()*f*mass/s.sc**3*9.81
        F-=s.m*9.81; F=F.ravel()[s.free]
        for _ in range(4):
            u=s.u[s.free]; v=s.v[s.free]; un=s.lu.solve(F+s.mm/s.dt**2*(u+s.dt*v)+s.cc/s.dt*u); s.v[s.free]=(un-u)/s.dt; s.u[s.free]=un
        return s.u.reshape(s.nx,s.ny)*s.sc
    def at(s,x,y,g=False):
        U=s.u.reshape(s.nx,s.ny)*s.sc
        def e(x,y):
            if abs(x)>=s.L/2: return 0.
            i=(x+s.L/2)/s.L*(s.nx-1); j=min(max((y+s.W/2)/s.W*(s.ny-1),0),s.ny-1.001); a,b=int(i),int(j); a=min(a,s.nx-2); p,q=i-a,j-b
            return (U[a,b]*(1-p)+U[a+1,b]*p)*(1-q)+(U[a,b+1]*(1-p)+U[a+1,b+1]*p)*q
        if g: return e(x,y),(e(x+.06,y)-e(x-.06,y))/.12,(e(x,y+.06)-e(x,y-.06))/.12
        return e(x,y)
class Mocap:
    def __init__(s,n): d=np.load(S+f'v2/{n}.npz'); s.i={b:i for i,b in enumerate(d['names'])}; s.rest=d['rest'].astype(float); s.P=d['pose'].astype(float)
SOLE={}; PTS={}; FW0=np.array([0,-1.,0])
CH=dict(thigh='calf',calf='foot',upperarm='lowerarm',lowerarm='hand',clavicle='upperarm')
for f in('index','middle','ring','pinky','thumb'): CH[f+'_01']=f+'_02'; CH[f+'_02']=f+'_03'
def hips(need):
    """pelvis correction: one constant lift/drop so stance legs nearly straighten, plus a smooth dip only where a leg would over-reach"""
    from scipy.ndimage import maximum_filter1d as mf
    need=np.where(need<-1,np.min(need[need>-1]),need); c=float(np.percentile(need,72)); return c+gf(mf(np.clip(need-c,0,None),5),2.0)
def retarget(arm,mc,start,N,x0,y0,heading=None,face=0.,plate=None,mass=75,z0=0,head_add=None,ridge=None,speed=1.,_drop=None,_foot=None,root_shift=None):
    """-> list of {bone:4x4} world pose per frame; feet locked, legs IK'd on the live paper surface"""
    B=arm.data.bones; MW=arm.matrix_world.copy(); nm=[b.name for b in B if (b.name if b.name!='head' else 'Head') in mc.i]
    R0={b.name:np.array((MW@b.matrix_local)) for b in B}; src=lambda n:mc.i['Head' if n=='head' else n]
    si=start+np.arange(N)*speed; ia=np.floor(si).astype(int); fr=si-ia
    P=mc.P[ia]*(1-fr)[:,None,None,None]+mc.P[ia+1]*fr[:,None,None,None]
    leg=lambda R,g:np.linalg.norm(R[g('thigh_l')][:3,3]-R[g('calf_l')][:3,3])+np.linalg.norm(R[g('calf_l')][:3,3]-R[g('foot_l')][:3,3])
    k=leg(R0,lambda n:n)/leg(mc.rest,src); pel=P[:,src('pelvis'),:3,3]
    if heading is None: d=pel[-1]-pel[0]; Rh=rotz(-math.atan2(d[1],d[0]))
    else: Rh=rotz(heading)
    org=pel[0].copy(); org[2]=0
    def tw(p): return (Rh@(p-org).T).T*k+np.array([x0,y0,z0])
    # line up travel to the lane
    pw=tw(pel)
    if heading is None: tr=gf(pw[:,1]-y0,25); 
    else: tr=np.zeros(N)
    pw[:,1]-=tr*.9; ank={}
    zc=R0['foot_l'][2,3]-k*mc.rest[src('foot_l')][2,3]
    share={}; CLR={}; stz={}; Rst={}; sole=SOLE.get(arm.name,0.)
    for sd in 'lr':
        a=tw(P[:,src('foot_'+sd),:3,3]); a[:,1]-=tr*.9; a[:,2]+=zc; bl=tw(P[:,src('ball_'+sd),:3,3]); bl[:,1]-=tr*.9
        sp_=np.hypot(*np.gradient(gf(bl[:,:2],1,axis=0),axis=0).T)*FPS; h=bl[:,2]-np.percentile(bl[:,2],3)
        con=(sp_<.32)&(h<.05*k); 
        off=np.zeros((N,2)); idx=np.where(con)[0]; segs=np.split(idx,np.where(np.diff(idx)>2)[0]+1) if len(idx) else []
        kn=[];vl=[]
        for g in segs:
            if len(g)<3: continue
            md=np.median(bl[g,:2],axis=0)
            if ridge: md[1]=round((md[1]-ridge/2)/ridge)*ridge+ridge/2
            for t in g: kn.append(t); vl.append(md-bl[t,:2])
        st=np.where(con)[0] if con.sum()>5 else np.arange(N); st=st[np.argsort(a[st,2])[:max(4,len(st)*2//3)]]; stz[sd]=float(np.median(a[st,2])); fj=src('foot_'+sd); Q=np.zeros((3,3))
        for t in st: u,_,vt=np.linalg.svd(P[t,fj][:3,:3]); u2,_,v2=np.linalg.svd(mc.rest[fj][:3,:3]); Q+=(u@vt)@(u2@v2).T
        u,_,vt=np.linalg.svd(Q); Rst[sd]=u@vt; a[:,2]+=R0['foot_'+sd][2,3]-sole-stz[sd]; a[:,2]=np.maximum(a[:,2],R0['foot_'+sd][2,3]-sole-.004)
        lb=bl[:,2]-np.percentile(bl[:,2],5); la=a[:,2]-(R0['foot_'+sd][2,3]-sole); cl=np.clip(np.minimum(lb,np.maximum(la,0))-.012,0,None); cl[con]*=.0; CLR[sd]=gf(cl,1.0)
        if kn:
            vl=np.array(vl)
            for c in(0,1): off[:,c]=np.interp(np.arange(N),kn,vl[:,c])
        a[:,:2]+=off; ank[sd]=a
        zmin=np.percentile(bl[:,2],3); share[sd]=np.clip(1-(bl[:,2]-zmin)/(.045*k),.0,1)**2+1e-3; ank[sd][:,2]-=(zmin-(z0+0))*0
    tot=share['l']+share['r']; share={s_:gf(v/tot,1.2) for s_,v in share.items()}
    PL_={s_:np.clip(share[s_]*1.6-.25,0,1)*.85 for s_ in 'lr'}
    acc=np.gradient(np.gradient(gf(pw[:,2],2)))*FPS**2; dyn=np.clip(1+acc/9.81,.5,1.7)
    A={}
    for n in nm:
        b,sd=(n[:-2],n[-2:]) if n[-2:] in('_l','_r') else (n,'')
        if b in CH and (b not in('clavicle',)):
            c=CH[b]+sd; u=R0[c][:3,3]-R0[n][:3,3]; v=mc.rest[src(c)][:3,3]-mc.rest[src(n)][:3,3]; A[n]=rdiff(u,v)
        elif b=='hand': A[n]=A['lowerarm'+sd] if 'lowerarm'+sd in A else rdiff(R0['middle_01'+sd][:3,3]-R0[n][:3,3],mc.rest[src('middle_01'+sd)][:3,3]-mc.rest[src(n)][:3,3])
        elif b.endswith('_03') and sd: A[n]=None
        elif b=='foot':
            Q=rotz(face)@Rh@Rst[sd[1]]; fd=R0['ball'+sd][:3,3]-R0[n][:3,3]; g=Q@fd; yaw=math.atan2(g[1],g[0])-math.atan2(fd[1],fd[0]); A[n]=Q.T@rotz(yaw)
        elif b=='ball': A[n]=A['foot'+sd]
        else: A[n]=np.eye(3)
    for n in nm:
        if A[n] is None: A[n]=A[n.replace('_03','_02')]
    out=[];sag=[];zoff=0.;need=np.full(N,-9.);LIFT={s_:np.zeros(N) for s_ in 'lr'};HEAD={s_:np.zeros((N,3)) for s_ in 'lr'};gap=[];kw=dict(heading=heading,face=face,plate=plate,mass=mass,z0=z0,head_add=head_add,ridge=ridge,speed=speed,root_shift=root_shift)
    if plate is not None: plate.u[:]=0; plate.v[:]=0
    jp=src('pelvis'); FWD=np.zeros(3)
    for f in range(0,N,5):
        u,_,vt=np.linalg.svd(P[f,jp][:3,:3]); u2,_,vt2=np.linalg.svd(mc.rest[jp][:3,:3]); FWD+=rotz(face)@Rh@(u@vt)@(u2@vt2).T@np.array([0,-1.,0])
    FWD[2]=0; FWD/=np.linalg.norm(FWD); print('facing',FWD.round(2))
    for f in range(N):
        W={}; surf={}
        ft=[(ank[s_][f,0]+.06,ank[s_][f,1],share[s_][f]*dyn[f]) for s_ in 'lr']
        if plate is not None: sag.append(plate.step(ft,mass).copy())
        for s_ in 'lr':
            surf[s_]=plate.at(ank[s_][f,0]+.05,ank[s_][f,1],True) if plate is not None else (0,0,0)
        tgt=sum(surf[s_][0]*share[s_][f] for s_ in 'lr'); zoff=tgt if f==0 else zoff+.55*(tgt-zoff)
        for b in B:
            n=b.name; p=b.parent.name if b.parent else None
            if n not in nm or n=='root':
                W[n]=(W[p]@np.linalg.inv(R0[p])@R0[n]) if p else R0[n].copy(); 
                if n in('Root','root'): W[n]=R0[n].copy()
                continue
            j=src(n); D=P[f,j][:3,:3]/np.cbrt(np.linalg.det(P[f,j][:3,:3])); Rs=mc.rest[j][:3,:3]/np.cbrt(np.linalg.det(mc.rest[j][:3,:3]))
            u,_,vt=np.linalg.svd(D@Rs.T); R=rotz(face)@Rh@(u@vt)@A[n]@R0[n][:3,:3]
            if head_add is not None and n in('neck_01','head','spine_03'):
                q=head_add(f); wt=dict(neck_01=.45,head=1.,spine_03=.12)[n]
                R=rotv((0,0,1),q[0]*wt)@rotv(tuple(np.cross(FWD,(0,0,1))),q[1]*wt)@rotv(tuple(FWD),q[2]*wt)@R
            M=np.eye(4); M[:3,:3]=R
            if n=='pelvis': M[:3,3]=pw[f]+np.array([0,0,-(0 if _drop is None else _drop[f])+zoff+(R0['pelvis'][2,3]-k*mc.rest[src('pelvis')][2,3])*.6])+(0 if root_shift is None else np.append(root_shift[f],0))
            else: M[:3,3]=(W[p]@np.linalg.inv(R0[p])@R0[n])[:3,3]
            W[n]=M
        for s_ in 'lr':
            t,c,fo=(x+'_'+s_ for x in('thigh','calf','foot')); H=W[t][:3,3]; sw,gx,gy=surf[s_]
            sl_=rdiff((0,0,1),(-gx,-gy,1)); q=Quaternion().slerp(Matrix(sl_).to_quaternion(),min(1,share[s_][f]*2)); fr0=W[fo][:3,:3].copy()
            Rr=fr0@R0[fo][:3,:3].T; fd=R0['ball_'+s_][:3,3]-R0[fo][:3,3]; g_=Rr@fd; yw=math.atan2(g_[1],g_[0])-math.atan2(fd[1],fd[0]); fl_=Matrix(rotz(yw).tolist()).to_quaternion(); ba=float(np.clip(1-CLR[s_][f]/.05,0,1))*PL_[s_][f]; ba=max(ba,.3)
            Rn=np.array(Matrix(Rr.tolist()).to_quaternion().slerp(fl_,ba).to_matrix()); Rn=np.array(q.to_matrix())@Rn; sp3=PTS[arm.name][s_]@Rn.T; T=ank[s_][f].copy()
            l1=np.linalg.norm(R0[c][:3,3]-R0[t][:3,3]); l2=np.linalg.norm(R0[fo][:3,3]-R0[c][:3,3]); Lm=(l1+l2)*.9985; Lg=(l1+l2)*.986; RnA=Rn.copy(); T0=T.copy(); K0=W[c][:3,3]-H; UP=np.array([0,0,1.]); nz=lambda v:v/(np.linalg.norm(v)+1e-9)
            t0=nz(R0[c][:3,3]-R0[t][:3,3]); v0=nz(R0[fo][:3,3]-R0[c][:3,3]); f0=nz(fd*[1,1,0]); ax0=nz(np.cross(t0,-FW0)); fr_=lambda d_,h_:np.stack([d_,nz(h_-d_*(h_@d_)),np.cross(d_,nz(h_-d_*(h_@d_)))],1)
            if _foot is not None:
                tf=Rn@f0; Rn=rotv(tuple(nz(np.cross(tf,-(Rn@UP)))),float(_foot[0][s_][f]))@Rn
            for it in range(9):
                sp3=PTS[arm.name][s_]@Rn.T; T=T0+((RnA@fd)-(Rn@fd))*[1,1,0]; hs=max((plate.at(T[0]+p_[0],T[1]+p_[1]) if plate is not None else 0.)+z0-p_[2] for p_ in sp3); T[2]=hs+CLR[s_][f]; dz=T[2]; d=T-H; L=np.linalg.norm(d)
                if share[s_][f]>.12 and it==0: need[f]=max(need[f],-d[2]-math.sqrt(max(0,Lg**2-d[0]**2-d[1]**2)))
                over=L-(l1+l2)*.972; behind=-(d@nz(Rr@f0*[1,1,0]))
                if _foot is None and over>.001 and behind>.10 and it<8:      # push-off: heel peels up, foot rolls on the toe
                    tf=Rn@f0
                    if tf[2]>-.86: Rn=rotv(tuple(nz(np.cross(tf,-(Rn@UP)))),min(.10,over*4+.01))@Rn; continue
                Ls=(l1+l2)*.982
                if L>Ls: da=Lm-Ls; L1=Ls+da*(1-math.exp(-(L-Ls)/da)); T=H+d/L*L1; d=T-H; L=L1
                # knee: one-axis hinge that tracks over the toes; kneecap faces the bend
                e=d/L; ff=Rr@f0*[1,1,0]; HEAD[s_][f]=ff*np.linalg.norm(ff); ff=nz(ff if _foot is None else _foot[1][s_][f]); ff=nz(ff-e*(ff@e)); pm=nz(K0-e*(K0@e)); pole=nz(pm*.35+ff*.65); pole=nz(pole-e*(pole@e)); ca=(l1*l1+L*L-l2*l2)/(2*l1*L); K=H+l1*(e*ca+pole*math.sqrt(max(0,1-ca*ca)))
                td=nz(K-H); sd_=nz(T-K); h=nz(np.cross(e,-pole)); Dt=fr_(td,h)@fr_(t0,ax0).T; Dc=fr_(sd_,h)@fr_(v0,ax0).T
                # ankle: when the shin leans past its range the heel lifts
                ex=math.asin(np.clip((Dc.T@(Rn@f0))@UP,-1,1))-math.radians(19)
                if ex<=.004 or _foot is not None: break
                tf=Rn@f0; Rn=rotv(tuple(nz(np.cross(tf,-(Rn@UP)))),ex)@Rn
            if _foot is not None:     # shin-to-foot axial twist is small in a real ankle: soft limit
                J=Dc.T@Rn; qj=Matrix(J.tolist()).to_quaternion(); tw=2*math.atan2(qj.z,qj.w); tw=(tw+math.pi)%(2*math.pi)-math.pi; lo=math.radians(15); g=math.radians(10)
                if abs(tw)>lo: Rn=Dc@J@rotz(math.copysign(lo+g*math.tanh((abs(tw)-lo)/g),tw)-tw)
            LIFT[s_][f]=math.acos(float(np.clip((RnA@f0)@(Rn@f0),-1,1)))
            if share[s_][f]>.4: gap.append(T[2]-dz)
            W[t][:3,:3]=Dt@R0[t][:3,:3]; W[c][:3,:3]=Dc@R0[c][:3,:3]; W[c][:3,3]=K
            W[fo][:3,3]=T; W[fo][:3,:3]=Rn@R0[fo][:3,:3]
            for b in B[fo].children_recursive: W[b.name]=W[b.parent.name]@np.linalg.inv(R0[b.parent.name])@R0[b.name]
        out.append(W)
    if _drop is None:
        from scipy.ndimage import maximum_filter1d as mf
        return retarget(arm,mc,start,N,x0,y0,_drop=hips(need),**kw)
    if _foot is None:
        from scipy.ndimage import maximum_filter1d as mf
        return retarget(arm,mc,start,N,x0,y0,_drop=_drop,_foot=({k_:gf(mf(v,3),1.6) for k_,v in LIFT.items()},{k_:gf(v,3.,axis=0) for k_,v in HEAD.items()}),**kw)
    print(arm.name,'drop max',round(float(_drop.min()),3),round(float(_drop.max()),3),'planted sole gap max',round(float(np.abs(gap).max()),4)); return out,sag
def apply(arm,poses,f0):
    MWi=arm.matrix_world.inverted(); B=arm.data.bones
    act=bpy.data.actions.new(arm.name+'.act'); arm.animation_data_create(); arm.animation_data.action=act
    prev={}
    for i,W in enumerate(poses):
        L={n:MWi@Matrix(M.tolist()) for n,M in W.items()}
        for b in B:
            pb=arm.pose.bones[b.name]; m=L[b.name]
            basis=(L[b.parent.name]@b.parent.matrix_local.inverted()@b.matrix_local).inverted()@m if b.parent else b.matrix_local.inverted()@m
            l,q,_=basis.decompose(); pb.rotation_mode='QUATERNION'
            if b.name in prev and prev[b.name].dot(q)<0: q.negate()
            prev[b.name]=q; pb.rotation_quaternion=q; pb.location=l if b.name in('pelvis','Root') else (0,0,0)
            pb.keyframe_insert('rotation_quaternion',frame=f0+i)
            if b.name=='pelvis': pb.keyframe_insert('location',frame=f0+i)
def pc2(path,frames,f0):
    A=np.asarray(frames,np.float32)
    with open(path,'wb') as h: h.write(struct.pack('<12siiffi',b'POINTCACHE2\0',1,A.shape[1],float(f0),1.0,A.shape[0])); h.write(A.tobytes())
def cache(o,path,f0,first=False):
    m=o.modifiers.new('cache','MESH_CACHE'); m.cache_format='PC2'; m.filepath=path; m.frame_start=f0; m.interpolation='LINEAR'; m.time_mode='FRAME'; m.play_mode='SCENE'; m.deform_mode='OVERWRITE'
    if first: o.modifiers.move(len(o.modifiers)-1,0)
# ---------------------------------------------------------------- hair
class Hair:
    """Position-based strand dynamics. Guides live in head space at rest; integrated in world space with gravity, air drag/wind,
    inextensibility (follow-the-leader + projection), bending memory, head / neck / back collision."""
    def __init__(s,root,dirs,length,stiff,seg=12,curl=.0,rng=None,sag=.6):
        G=len(root); s.G,s.seg=G,seg; s.h=(length/seg)[:,None]; d=dirs/np.linalg.norm(dirs,axis=1)[:,None]; pts=[root]; g=np.array([0,0,-1.])
        for i in range(seg):
            d=d+g*sag*(i+1)/seg*.35; d/=np.linalg.norm(d,axis=1)[:,None]; pts.append(pts[-1]+d*s.h)
        s.rest=np.stack(pts,1); s.st=stiff[:,None,None] if np.ndim(stiff) else stiff; s.X=None
    def run(s,heads,cols,wind,sub=8):
        dt=1/FPS/sub; out=[]; w=np.linspace(0,1,s.seg+1)[None,:,None]; prevM=heads[0]
        tw=lambda M:(s.rest@M[:3,:3].T)+M[:3,3]
        X=tw(heads[0]); V=X.copy()
        for f,M in enumerate(heads):
            for q in range(sub):
                a=(q+1)/sub; Mi=prevM*(1-a)+M*a; T=tw(Mi); vel=(X-V)/dt; Wd=wind(f+a,X); 
                acc=np.array([0,0,-9.81])+(Wd-vel)*(3.2+0*w); V=X.copy(); X=X+vel*dt*.995+acc*dt*dt; X[:,0]=T[:,0]; X[:,1]=T[:,1]
                # bending memory: segment directions relax to head-space rest directions, weaker toward tip
                for it in range(3):
                    for i in range(1,s.seg+1):
                        rd=T[:,i]-T[:,i-1]; kb=np.clip(s.st[:,0]*(1-.75*i/s.seg),0,1) if np.ndim(s.st) else s.st*(1-.75*i/s.seg)
                        if i>1: X[:,i]+=(X[:,i-1]+rd-X[:,i])*kb
                        d=X[:,i]-X[:,i-1]; X[:,i]=X[:,i-1]+d/(np.linalg.norm(d,axis=1)[:,None]+1e-9)*s.h
                    for (cb,r) in cols[f]:
                        c=np.asarray(cb); d=X-c; e=np.sqrt(((d/r)**2).sum(-1,keepdims=True)); hit=(e<1); hit[:,:2]=False; X=np.where(hit,c+d/np.maximum(e,1e-6),X)
            prevM=M; out.append(X.copy())
        return np.array(out)
def children(G,n,spread,clump,frizz,rng,tipvar=.25):
    """G: F x g x s x 3 -> F x (g*n) x s x 3 render strands"""
    F,g,s,_=G.shape; t=np.linspace(0,1,s)[None,None,:,None]; o=rng.normal(size=(g,n,3)); o=o.reshape(g*n,1,3)*spread
    A=np.repeat(G,n,axis=1); k=rng.uniform(.0,1,(1,g*n,1,1)); nb=rng.integers(0,g,g*n); 
    B=G[:,np.clip(np.repeat(np.arange(g),n)+rng.integers(-1,2,g*n),0,g-1)]; A=A*(1-.35*k)+B*.35*k
    ph=rng.uniform(0,6.28,(g*n,1,3)); fq=rng.uniform(2,7,(g*n,1,3)); wob=np.sin(ph+fq*t[0])*frizz*t[0]
    A=A+(o*(1-clump*t[0])+wob)[None]
    L=1-tipvar*rng.uniform(0,1,(g*n,1)); ti=np.linspace(0,1,s)[None]*L*(s-1); a=np.minimum(ti.astype(int),s-2); fr=(ti-a)[None,:,:,None]; r=np.arange(g*n)[:,None]
    return A[:,r,a]*(1-fr)+A[:,r,a+1]*fr
def strands_object(name,A,f0,path,mat,rad):
    """native hair curves whose points follow a point-cached carrier mesh"""
    F,n,s,_=A.shape; me=bpy.data.meshes.new(name+'.pts'); me.from_pydata(A[0].reshape(-1,3).tolist(),[],[]); c=bpy.data.objects.new(name+'.pts',me); bpy.context.collection.objects.link(c); c.hide_render=True
    pc2(path,A.reshape(F,-1,3),f0); cache(c,path,f0)
    hc=bpy.data.hair_curves.new(name); hc.add_curves([s]*n); hc.attributes['position'].data.foreach_set('vector',A[0].astype(np.float32).ravel())
    if 'radius' not in hc.attributes: hc.attributes.new('radius','FLOAT','POINT')
    hc.attributes['radius'].data.foreach_set('value',np.tile(rad*(1-.75*np.linspace(0,1,s)**2),n).astype(np.float32)); hc.materials.append(mat); o=bpy.data.objects.new(name,hc); bpy.context.collection.objects.link(o)
    ng=bpy.data.node_groups.new(name+'.gn','GeometryNodeTree'); ng.interface.new_socket('Geometry',in_out='INPUT',socket_type='NodeSocketGeometry'); ng.interface.new_socket('Geometry',in_out='OUTPUT',socket_type='NodeSocketGeometry')
    N=ng.nodes.new; L=ng.links.new; i,ou=N('NodeGroupInput'),N('NodeGroupOutput'); oi=N('GeometryNodeObjectInfo'); oi.inputs[0].default_value=c; si=N('GeometryNodeSampleIndex'); si.data_type='FLOAT_VECTOR'; si.domain='POINT'; po=N('GeometryNodeInputPosition'); ix=N('GeometryNodeInputIndex'); sp_=N('GeometryNodeSetPosition')
    L(oi.outputs['Geometry'],si.inputs['Geometry']); L(po.outputs[0],next(x for x in si.inputs if x.enabled and x.name=='Value')); L(ix.outputs[0],si.inputs['Index']); L(i.outputs[0],sp_.inputs['Geometry']); L(next(x for x in si.outputs if x.enabled),sp_.inputs['Position']); L(sp_.outputs[0],ou.inputs[0])
    g=o.modifiers.new('gn','NODES'); g.node_group=ng; return o
