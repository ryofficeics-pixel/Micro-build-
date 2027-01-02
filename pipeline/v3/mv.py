"""v3 motion transfer: keep the captured performance, correct only what the ground requires."""
import os,sys; W=os.environ['MB_V2_WORK']+'/'; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,os.path.join(os.path.dirname(H),'v2')]
import bpy,math,os,numpy as np
from mathutils import Matrix,Vector,Quaternion
from scipy.ndimage import gaussian_filter1d as gf
from scipy.spatial.transform import Rotation as Ro
V=W+'v3/'; UP=np.array([0,0,1.])
nz=lambda v:v/(np.linalg.norm(v)+1e-9)
def orth(M):
    u,_,v=np.linalg.svd(M); return u@v
def r2(a,b): return np.array(Vector(a).rotation_difference(Vector(b)).to_matrix())
def rv(ax,a): return Ro.from_rotvec(nz(np.asarray(ax,float))*a).as_matrix()
def frame(d,h): d=nz(d); h=nz(h-d*(h@d)); return np.stack([d,h,np.cross(d,h)],1)
class Clip:
    def __init__(s,n):
        d=np.load(V+f'v2/{n}.npz'); s.i={('head' if b=='Head' else b):k for k,b in enumerate(d['names'])}; P=d['pose'].astype(float); R=d['rest'].astype(float)
        s.R=np.stack([[orth(M[:3,:3]) for M in F] for F in P]); s.T=P[:,:,:3,3]; s.R0=np.stack([orth(M[:3,:3]) for M in R]); s.T0=R[:,:3,3]
CH=dict(thigh='calf',calf='foot',upperarm='lowerarm',lowerarm='hand',clavicle='upperarm',hand='middle_01')
def soles(arm,boots):
    """lowest boot points in foot-bone rest frame (world axes, relative to ankle)"""
    MW=boots.matrix_world; kb=boots.data.shape_keys.key_blocks[0].data if boots.data.shape_keys else boots.data.vertices; w=np.array([(MW@v.co)[:] for v in kb]); o={}
    for s in 'lr':
        a=np.array(arm.matrix_world@arm.data.bones['foot_'+s].head_local); q=w[(w[:,0]*a[0]>0)]; q=q[q[:,2]<q[:,2].min()+.02]; o[s]=q-a
    return o
_UP={}
def upright():
    """forward turn (rad) of pelvis, spine and head against the captures' reference pose while someone just stands there; our models at rest are that standing person"""
    if not _UP and not os.environ.get('OLDSPINE'):
        c=Clip('Neutral_ID'); ac=c.T[:,c.i['upperarm_l']]-c.T[:,c.i['upperarm_r']]; f=np.cross(ac,UP); f/=np.linalg.norm(f,axis=1)[:,None]
        for n in('pelvis','spine_01','spine_02','spine_03','head'): u=np.einsum('tij,kj->tik',c.R[:,c.i[n]],c.R0[c.i[n]])@UP; _UP[n]=float(np.median(np.arctan2((u*f).sum(1),u[:,2])))
    return _UP
def move(arm,boots,clip,start,N,x0=0,y0=0,heading=0.,speed=1.,floor=None,curl=(22,32,16),add=None,ridge=None,bob=1.,hands=None,sway=None,air=False):
    """-> poses [ {bone:4x4 world} ], info.  floor(f,x,y)->z,normal ; add(f,name)->extra world rotation
    bob: share of the captured up-down body motion that is kept; sway: N x 3 extra body shift (feet unaffected by both); air: nobody touches the ground, feet stay as captured; start may be a function of the frame index; hands(f)->{'l':(palm point, finger dir, palm normal)} plants the palms"""
    c=clip; MW=arm.matrix_world; B=arm.data.bones; R0={b.name:orth(np.array(MW@b.matrix_local)[:3,:3]) for b in B}; T0={b.name:np.array(MW@b.head_local) for b in B}; nm=[b.name for b in B if b.name in c.i and b.name!='root']; SO=soles(arm,boots)
    si=np.array([start(i) for i in range(N)],float) if callable(start) else start+np.arange(N)*speed; ia=np.clip(np.floor(si).astype(int),0,len(c.T)-2); fr=(si-ia)[:,None,None]
    ln=lambda T,g:np.linalg.norm(T[g('thigh_l')]-T[g('calf_l')])+np.linalg.norm(T[g('calf_l')]-T[g('foot_l')]); k=ln(T0,lambda n:n)/ln(c.T0,lambda n:c.i[n])
    T=c.T[ia]*(1-fr)+c.T[ia+1]*fr
    def rot(n):
        j=c.i[n]; a=Ro.from_matrix(c.R[ia,j]); b=Ro.from_matrix(c.R[ia+1,j]); return (a*Ro.from_rotvec((a.inv()*b).as_rotvec()*(si-ia)[:,None])).as_matrix()
    d=T[-1,c.i['pelvis']]-T[0,c.i['pelvis']]; Q=Ro.from_euler('z',heading-math.atan2(d[1],d[0])).as_matrix(); o=T[0,c.i['pelvis']]*[1,1,0]; W=lambda p:(p-o)@Q.T*k+np.array([x0,y0,0])
    # rest-pose difference: same limb direction, same palm / toe facing
    A={}; f0=np.array([0,-1.,0])
    for n in nm:
        b,s=(n[:-2],n[-2:]) if n[-2:] in('_l','_r') else(n,''); A[n]=np.eye(3)
        if b in CH:
            m=CH[b]+s; u=T0[m]-T0[n]; v=c.T0[c.i[m]]-c.T0[c.i[n]]
            if b in('hand','lowerarm'):
                pa=T0['index_01'+s]-T0['pinky_01'+s]; pb=c.T0[c.i['index_01'+s]]-c.T0[c.i['pinky_01'+s]]; A[n]=frame(v,pb)@frame(u,pa).T
                if b=='lowerarm': A[n]=.5*A[n]+.5*r2(u,v); A[n]=orth(A[n])
            else: A[n]=r2(u,v)
        elif b[:-3] in('index','middle','ring','pinky','thumb'): A[n]=None
    sp_=r2(T0['neck_01']-(T0['thigh_l']+T0['thigh_r'])/2,c.T0[c.i['neck_01']]-(c.T0[c.i['thigh_l']]+c.T0[c.i['thigh_r']])/2)
    for n in('spine_01','spine_02','spine_03'): A[n]=sp_
    for n,t_ in upright().items(): A[n]=rv(np.cross(UP,f0),-t_)      # the captures' reference pose has an arched chest, tipped pelvis and dropped head: count every turn from a relaxed standing person instead
    G={n:np.einsum('ij,tjk,kl->til',Q,rot(n),c.R0[c.i[n]].T) for n in nm}       # world rotation relative to source rest
    pel=W(T[:,c.i['pelvis']]); dz=(bob-1)*(gf(pel[:,2],1.)-gf(pel[:,2],1.).mean()); sh_=np.zeros((N,3)) if sway is None else np.array(sway,float); sh_[:,2]+=dz; pel=pel+sh_
    # contacts from the capture itself
    con={};off={};flat={}
    for s in 'lr':
        ba=W(T[:,c.i['ball_'+s]]); an=W(T[:,c.i['foot_'+s]]); sp=np.linalg.norm(np.gradient(gf(ba,1,axis=0),axis=0),axis=1)*30/speed; h=ba[:,2]-np.percentile(ba[:,2],4); hh=an[:,2]-np.percentile(an[:,2],4)
        w=np.clip(1.6-sp/.22,0,1)*np.clip(1.8-h/.022,0,1); con[s]=gf(w,.8)*(not air); fl=(con[s]>.8)&(hh<.012); flat[s]=fl if fl.sum()>3 else hh<np.percentile(hh,15)
        # foot reference = average stance orientation, so a planted sole is level
        M=orth(G['foot_'+s][flat[s]].mean(0)); yaw=nz((M@f0)*[1,1,0]); A['foot_'+s]=M.T@Ro.from_euler('z',math.atan2(yaw[1],yaw[0])+math.pi/2).as_matrix(); A['ball_'+s]=A['foot_'+s]
        # hold each stance at one spot; the correction is carried smoothly between stances
        on=con[s]>.6; ix=np.where(on)[0]; K=[];U=[]
        for g in (np.split(ix,np.where(np.diff(ix)>1)[0]+1) if len(ix) else []):
            if len(g)<3: continue
            m=np.median(ba[g,:2],0)
            if ridge: m[1]=round((m[1]-ridge/2)/ridge)*ridge+ridge/2
            K+=list(g); U+=[m-ba[t,:2] for t in g]
        off[s]=gf(np.stack([np.interp(np.arange(N),K,np.array(U)[:,q]) for q in(0,1)],1),.7,axis=0) if K else np.zeros((N,2))
    names=[b.name for b in B]
    def fk(f,z):
        P={}
        for b in B:
            n=b.name; p=b.parent.name if b.parent else None; M=np.eye(4)
            if n not in G or (A.get(n) is None):
                if p is None: M[:3,:3]=R0[n]; M[:3,3]=T0[n]; P[n]=M; continue
                Rp=P[p][:3,:3]@R0[p].T; b_,s=n[:-2],n[-2:]
                for i,fi in enumerate(('_01','_02','_03')):
                    if b_.endswith(fi) and b_[:-3] in('index','middle','ring','pinky'):
                        u=T0['middle_01'+s]-T0['hand'+s]; pa=T0['index_01'+s]-T0['pinky_01'+s]; ax=Rp@nz(pa)*(1 if s=='_r' else -1); sg=PALM[s]; ex=dict(index=.7,middle=.95,ring=1.1,pinky=1.2)[b_[:-3]]
                        Rp=rv(ax,math.radians((curl[s[1]] if isinstance(curl,dict) else curl)[i]*ex)*sg)@Rp
                if n in ADD: Rp=Rp@ADD[n]
                M[:3,:3]=Rp@R0[n]; M[:3,3]=P[p][:3,3]+(P[p][:3,:3]@R0[p].T)@(T0[n]-T0[p]); P[n]=M; continue
            R=G[n][f]@A[n]
            if add is not None:
                e=add(f,n)
                if e is not None: R=e@R
            M[:3,:3]=R@R0[n]; M[:3,3]=(pel[f]+[0,0,z]) if n=='pelvis' else P[p][:3,3]+(P[p][:3,:3]@R0[p].T)@(T0[n]-T0[p]); P[n]=M
        return P
    # which way do fingers bend toward the palm?  palm side = side of the thumb tip relative to the knuckle plane
    PALM={}
    for s in('_l','_r'):
        u=nz(T0['middle_01'+s]-T0['hand'+s]); pa=nz(T0['index_01'+s]-T0['pinky_01'+s]); n_=np.cross(u,pa); th=T0['thumb_03'+s]-T0['index_01'+s]; pl=n_*np.sign(n_@th); ax=pa*(1 if s=='_r' else -1); PALM[s]=np.sign(np.cross(ax,u)@pl)
    ADD={}
    for s in('_l','_r'):
        mid=T0['middle_02'+s]-T0['middle_01'+s]; nn_=np.cross(T0['middle_01'+s]-T0['hand'+s],T0['index_01'+s]-T0['pinky_01'+s])
        for fi,am in(('index',.65),('ring',.65),('pinky',.7),('thumb',.42)):
            u=T0[fi+'_02'+s]-T0[fi+'_01'+s]; q=Ro.from_matrix(r2(u,mid)).as_rotvec(); ADD[fi+'_01'+s]=Ro.from_rotvec((nz(nn_)*(q@nz(nn_)) if fi!='thumb' else q)*am).as_matrix()
    fl=floor or (lambda f,x,y:(0.,UP)); L1=np.linalg.norm(T0['calf_l']-T0['thigh_l']); L2=np.linalg.norm(T0['foot_l']-T0['calf_l'])
    # one vertical offset for the whole take: planted soles meet the floor
    low=[]
    for f in range(N):
        P=fk(f,-sh_[f,2])
        for s in 'lr':
            if con[s][f]>.8: pt=SO[s]@(P['foot_'+s][:3,:3]@R0['foot_'+s].T).T+P['foot_'+s][:3,3]; low.append(pt[:,2].min())
    z0=-float(np.median(low)) if low else 0.; out=[]; fix=[]; body=np.zeros(N); fz=np.zeros((N,2))
    for f in range(N):
        fz[f]=[fl(f,*(W(T[:,c.i['ball_'+s]])[f,:2]))[0] for s in 'lr']
    ws=np.stack([con['l'],con['r']],1)+.05; body=gf((fz*ws).sum(1)/ws.sum(1),2.0); need=np.zeros(N); short=[0.]
    for ps in(0,1):
        if ps: body=body-gf(need,2.)
        out=[];fix=[];short=[0.]
        for f in range(N):
            P=fk(f,z0+body[f])
            for s in 'lr':
                t,ca,fo,bl=(q+'_'+s for q in('thigh','calf','foot','ball')); H=P[t][:3,3]; K=P[ca][:3,3].copy(); an=P[fo][:3,3].copy(); w=con[s][f]; Rf=P[fo][:3,:3]@R0[fo].T
                tg=an+np.append(off[s][f],0)-sh_[f]; zf,nn=fl(f,tg[0],tg[1]); Rn=r2(UP,nn)@Rf; Rf=orth(Rf*(1-w)+Rn*w)
                pt=SO[s]@Rf.T+tg; zz=np.array([fl(f,p[0],p[1])[0] for p in pt[::max(1,len(pt)//14)]]); gap=(pt[::max(1,len(pt)//14),2]-zz).min(); tg[2]-=0 if air else gap*w if gap>0 else gap
                d=tg-H; L=np.linalg.norm(d); Lm=(L1+L2)*.997
                if L>Lm: need[f]=max(need[f],L-Lm); d=d/L*Lm; tg=H+d; L=Lm
                e=d/L; pole=K-H; pole=pole-e*(pole@e); fw=nz(Rf@f0*[1,1,0]); fw=fw-e*(fw@e); pole=nz(nz(pole)*min(1,np.linalg.norm(pole)/.04)+fw*.35); cs=(L1**2+L*L-L2**2)/(2*L1*L); Kn=H+L1*(e*cs+pole*math.sqrt(max(0,1-cs*cs)))
                ax_=lambda a,b,c_:np.cross(nz(b-a),nz(c_-b))
                P[t][:3,:3]=r2(K-H,Kn-H)@P[t][:3,:3]; old=an-K; P[ca][:3,:3]=r2(old,tg-Kn)@P[ca][:3,:3]; P[ca][:3,3]=Kn; P[fo][:3,3]=tg; P[fo][:3,:3]=Rf@R0[fo]; fix.append(np.linalg.norm(tg-an))
                Rb=P[bl][:3,:3]; P[bl][:3,3]=tg+Rf@(T0[bl]-T0[fo])
                if w>.5: # toes stay on the ground while the heel rises
                    pass
                for b in B[bl].children_recursive: P[b.name]=P[b.parent.name]@np.linalg.inv(mat(R0,T0,b.parent.name))@mat(R0,T0,b.name)
            hh=hands(f) if hands else {}
            if hh: plant(P,hh,PALM,R0,T0,B,short)
            clear(P,hh,R0,T0,B)
            out.append(P)
    still_elbows(out,B)
    if hands: print('  hands: farthest from their mark %.1f cm'%(max(short)*100))
    pit=[math.degrees(math.asin(np.clip((P['ball_'+s][:3,3]-P['foot_'+s][:3,3])@UP/np.linalg.norm(T0['ball_'+s]-T0['foot_'+s]),-1,1))-math.asin((T0['ball_'+s]-T0['foot_'+s])[2]/np.linalg.norm(T0['ball_'+s]-T0['foot_'+s]))) for f,P in enumerate(out) for s in 'lr' if flat[s][f]]; print('  planted sole pitch: median %.1f deg, 90%% within %.1f'%(np.median(pit),np.percentile(np.abs(pit),90)))
    print('  correction to captured feet: median %.1f cm, max %.1f cm; hips lowered max %.1f cm'%(np.median(fix)*100,max(fix)*100,need.max()*100)); return out,dict(con=con,k=k,pel=pel)
def around(P,s,p0,p1,w):
    """the way of a hand to its mark (e.g. from the hip up to the ears) leads round the shoulder in front, not through it: right at the shoulder the elbow would have to snap over"""
    a=P['upperarm_'+s][:3,3]; d=p1-p0; t=min(1.,max(0.,(a-p0)@d/(d@d+1e-9))); m=np.linalg.norm(p0+d*t-a); lat=nz((P['upperarm_l'][:3,3]-P['upperarm_r'][:3,3])*[1,1,0]); fw=np.cross(lat,UP); return p0+d*w+nz(fw*.85+lat*(.5 if s=='l' else -.5))*max(0.,.32-m)*4*w*(1-w)
def plant(P,tgt,PALM,R0,T0,B,short):
    """two-bone arm solve: palm flat on a surface point, elbow stays on its captured side; fingers keep their curl"""
    for s,(pt,fin,nor,*wt) in tgt.items():      # 4th value 0..1: how firmly the palm is on its mark (0: the captured arm)
        out=wt[1] if len(wt)>1 else .5; wt=wt[0] if wt else 1.      # 5th value: how strongly the elbow points away from the body
        if wt<=.001: continue
        u,l,h=('upperarm_'+s,'lowerarm_'+s,'hand_'+s); sub=[b.name for b in B[u].children_recursive]; loc={n:np.linalg.inv(P[B[n].parent.name])@P[n] for n in sub}
        m0=nz(T0['middle_01_'+s]-T0[h]); pa=nz(T0['index_01_'+s]-T0['pinky_01_'+s]); n0=nz(np.cross(m0,pa)); th=T0['thumb_03_'+s]-T0['index_01_'+s]; n0=n0*np.sign(n0@th)       # palm side at rest
        Rh=frame(np.asarray(fin,float),np.asarray(nor,float))@frame(m0,n0).T; tg=np.asarray(pt,float)-Rh@m0*.55*np.linalg.norm(T0['middle_01_'+s]-T0[h])-nz(nor)*.022
        if wt<1: c0=Ro.from_matrix(orth(P[h][:3,:3]@R0[h].T)); Rh=(c0*Ro.from_rotvec((c0.inv()*Ro.from_matrix(orth(Rh))).as_rotvec()*wt)).as_matrix(); tg=around(P,s,P[h][:3,3].copy(),tg,wt)
        a=P[u][:3,3]; k=P[l][:3,3].copy(); w=P[h][:3,3].copy(); L1=np.linalg.norm(T0[l]-T0[u]); L2=np.linalg.norm(T0[h]-T0[l]); d=tg-a; L=np.linalg.norm(d); Lm=(L1+L2)*.995; short.append(max(0,L-Lm)*(wt>.9))
        if L>Lm: d=d/L*Lm; L=Lm; tg=a+d
        e=d/L; pole=k-a; pole=pole-e*(pole@e); pole=nz(nz(pole)*min(1,np.linalg.norm(pole)/.04)+np.array([0,0,-.6])+nz(np.cross(e,UP))*(out if s=='r' else -out)); pole=nz(pole-e*(pole@e)); cs=(L1**2+L*L-L2**2)/(2*L1*L); kn=a+L1*(e*cs+pole*math.sqrt(max(0,1-cs*cs)))
        P[u][:3,:3]=r2(k-a,kn-a)@P[u][:3,:3]; new={l:(r2(w-k,tg-kn)@P[l][:3,:3],kn),h:(Rh@R0[h],tg)}
        for n in sub:
            if n in new: P[n]=np.eye(4); P[n][:3,:3],P[n][:3,3]=new[n]
            else: P[n]=P[B[n].parent.name]@loc[n]
CLEAR=True; HALF=(.20,.125,.13,.055)      # trunk + sleeve + half a forearm, for a 50 cm back: half width, half depth front and back, how far its middle lies before the spine
def clear(P,tgt,R0,T0,B):
    """arms that hold nothing stay outside the trunk: the captured person was slimmer and wore no vest. Elbows go sideways, hands forward (a hand that holds something only lets its elbow swing out); lengths are kept, hands keep their turn"""
    if not CLEAR: return
    sp=np.array([P[n][:3,3] for n in('pelvis','spine_01','spine_02','spine_03','neck_01')]); up=sp[-1]-sp[0]; H=np.linalg.norm(up); up=up/H; z_=(sp-sp[0])@up; lat=P['upperarm_l'][:3,3]-P['upperarm_r'][:3,3]; lat=nz(lat-up*(lat@up)); fw=np.cross(lat,up); k=H/.50; st=lambda a,b,x:(lambda t:t*t*(3-2*t))(min(1.,max(0.,(x-a)/(b-a))))
    for s,sg in(('l',1.),('r',-1.)):
        w=1.; 
        if s in tgt: w=1-(tgt[s][3] if len(tgt[s])>3 else 1.)
        u,l,h=('upperarm_'+s,'lowerarm_'+s,'hand_'+s); a=P[u][:3,3]; k0,w0=P[l][:3,3].copy(),P[h][:3,3].copy(); L1=np.linalg.norm(k0-a); L2=np.linalg.norm(w0-k0); e,q=k0.copy(),w0.copy(); tip=(P['middle_02_'+s][:3,3]-w0); moved=0.
        for it in range(14):
            de,dq=np.zeros(3),np.zeros(3); big=0.
            for t in(0.,.25,.5,.75,1.,1.25):
                p=e+(q-e)*t if t<=1 else q+tip*.8; r=p-sp[0]; z=r@up; c=np.array([np.interp(z,z_,(sp-sp[0])@v) for v in(lat,fw)]); x,y=(r@lat-c[0])/(HALF[0]*k),(r@fw-c[1]-HALF[3]*k); y=y/(HALF[1]*k if y>0 else HALF[2]*k); g=st(-.02,.12,z/H)*(1-st(.86,1.,z/H)); R=math.hypot(x,y)
                if R>=1 or g<=0: continue
                out_=(1-R)*g; fr=st(.1,.8,t); d=lat*sg*(1-fr)*HALF[0]*k+fw*fr*(HALF[1]*k) if y>-.5 or t<.5 else lat*sg*HALF[0]*k; d=d*out_; big=max(big,out_); te=max(0.,1-t); de+=d*te*.45; dq+=d*min(1.,t)*.45*w; de+=d*min(1.,t)*.30*(1-w)      # a held hand stays on its mark: only the elbow swings out
            if big<.01: break
            e,q=e+de,q+dq; d=q-a; L=np.linalg.norm(d); Lm=(L1+L2)*.995; Li=abs(L1-L2)*1.05+.02; L_=min(Lm,max(Li,L)); q=a+d/L*L_; x_=(q-a)/L_; pole=e-a; pole=nz(pole-x_*(pole@x_)); cs=min(1.,max(-1.,(L1**2+L_**2-L2**2)/(2*L1*L_))); e=a+L1*(x_*cs+pole*math.sqrt(max(0.,1-cs*cs))); moved=1.
        if not moved: continue
        sub=[b.name for b in B[u].children_recursive]; loc={n:np.linalg.inv(P[B[n].parent.name])@P[n] for n in sub}; Rh=P[h][:3,:3].copy(); P[u][:3,:3]=r2(k0-a,e-a)@P[u][:3,:3]; new={l:(r2(w0-k0,q-e)@P[l][:3,:3],e),h:(Rh,q)}
        for n in sub:
            if n in new: P[n]=np.eye(4); P[n][:3,:3],P[n][:3,3]=new[n]
            else: P[n]=P[B[n].parent.name]@loc[n]
def still_elbows(Ps,B,lim=.05,sg=4.,span=14):
    """an elbow that snaps over within a frame or two (the arm solve changed sides) swings over in about half a second instead; shoulders and hands stay exactly where they are"""
    F=len(Ps)
    if F<30: return
    for s in 'lr':
        u,l,h=('upperarm_'+s,'lowerarm_'+s,'hand_'+s); a,k,w=(np.array([P[n][:3,3] for P in Ps]) for n in(u,l,h))
        for _ in range(3):
            r=k-(a+w)/2; acc=np.zeros(F); acc[1:-1]=np.linalg.norm(r[2:]-2*r[1:-1]+r[:-2],axis=1); hot=acc>lim
            if not hot.any(): break
            m=np.zeros(F)
            for j in np.flatnonzero(hot): m=np.maximum(m,np.clip(1.6-np.abs(np.arange(F)-j)/span*1.6,0,1))
            m=m*m*(3-2*m); x=w-a; L=np.linalg.norm(x,axis=1)[:,None]; x=x/L; c=((k-a)*x).sum(1)[:,None]; pr=k-a-x*c; R=np.linalg.norm(pr,axis=1)[:,None]; q=gf(pr,sg,axis=0); q=q-x*(q*x).sum(1)[:,None]; n=np.linalg.norm(q,axis=1)[:,None]; q=pr/(R+1e-9)*(1-m[:,None])+q/(n+1e-9)*m[:,None]; q=q/(np.linalg.norm(q,axis=1)[:,None]+1e-9); k=a+x*c+q*R
        sub=[b.name for b in B[u].children_recursive]
        for P,k1 in zip(Ps,k):
            k0=P[l][:3,3].copy()
            if np.linalg.norm(k1-k0)<1e-4: continue
            a0,w0=P[u][:3,3],P[h][:3,3].copy(); loc={n:np.linalg.inv(P[B[n].parent.name])@P[n] for n in sub}; Rh=P[h][:3,:3].copy(); P[u][:3,:3]=r2(k0-a0,k1-a0)@P[u][:3,:3]; new={l:(r2(w0-k0,w0-k1)@P[l][:3,:3],k1),h:(Rh,w0)}
            for n in sub:
                if n in new: P[n]=np.eye(4); P[n][:3,:3],P[n][:3,3]=new[n]
                else: P[n]=P[B[n].parent.name]@loc[n]
def mat(R0,T0,n): M=np.eye(4); M[:3,:3]=R0[n]; M[:3,3]=T0[n]; return M
def J(poses): return lambda n:np.array([P[n][:3,3] for P in poses])
