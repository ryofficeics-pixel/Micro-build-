"""vestfix.py cl_X_Name.npz .. [--dry] : keeps the vest outside the shirt. The simulation lets the vest sink under the shirt when the chest moves a lot; here, per frame, each vest point nearer than GAP to the shirt
(or under it) is lifted out along the shirt's surface, spread over its neighbours and over time so it moves like cloth. --dry only measures"""
import os,sys,numpy as np,bpy; from mathutils.bvhtree import BVHTree; from mathutils import Vector
from scipy.ndimage import gaussian_filter1d as gf; import scipy.sparse as sp
V=os.environ['MB_V2_WORK']+'/v3/'; GAP=.011; DEEP=.09
SL=None
def under(A,B,tri,n):
    """signed distance of A's points over surface B (negative: underneath) and the surface direction"""
    t=BVHTree.FromPolygons(B.tolist(),tri); d=np.full(len(A),9.); N=np.zeros((len(A),3))
    for i,p in enumerate(A.tolist()):
        q,no,k,l=t.find_nearest(Vector(p),DEEP)
        if q is None or SL[k]: continue
        s=(Vector(p)-q).dot(no); d[i]=s if abs(s)>.35*l else (l if s>0 else -l); N[i]=no
    return d,N
for p in [a for a in sys.argv[1:] if a.endswith('.npz')]:
    nm=p[:-4].split('_')[-1]; D=dict(np.load(p)); bpy.ops.wm.open_mainfile(filepath=V+nm+'.d.blend'); kv=next(k for k in D if '.vest' in k); ks=next(k for k in D if 'polo' in k); ve,sh=bpy.data.objects[kv],bpy.data.objects[ks]
    m=lambda o:np.array(o.matrix_world); app=lambda M,X:X@M[:3,:3].T+M[:3,3]; Mv,Ms=m(ve),m(sh); ag={g.index for g in sh.vertex_groups if any(k in g.name for k in('upperarm','lowerarm','clavicle_out'))}; aw=np.array([sum(g.weight for g in v.groups if g.group in ag) for v in sh.data.vertices]); tri=[tuple(q.vertices) for q in sh.data.polygons ]; SL=np.array([aw[list(q.vertices)].max()>=.25 for q in sh.data.polygons]);      # sleeves are skipped: an arm that brushes past does not push the vest
    E=np.array([e.vertices[:] for e in ve.data.edges]); n=len(ve.data.vertices)
    assert n==D[kv].shape[1] and len(sh.data.vertices)==D[ks].shape[1],(n,D[kv].shape,len(sh.data.vertices),D[ks].shape)
    A_=sp.coo_matrix((np.ones(2*len(E)),(np.r_[E[:,0],E[:,1]],np.r_[E[:,1],E[:,0]])),shape=(n,n)).tocsr(); W=sp.diags(1/np.maximum(np.asarray(A_.sum(1)).ravel(),1))@A_
    X=np.stack([app(Mv,x) for x in D[kv].astype(float)]); Y=np.stack([app(Ms,y) for y in D[ks].astype(float)]); T=len(X); fr=range(0,T,max(1,T//12)) if '--dry' in sys.argv else range(T)
    if '--dry' not in sys.argv:
        X0=X.copy(); sm=lambda u,k:u if not k else sm(W@u*.5+u*.5,k-1)
        for it in range(5):      # push out, smooth the whole correction over the cloth, push again: no single point is ever pulled out alone
            U=np.zeros_like(X)
            for f in fr: d,N=under(X[f],Y[f],tri,n); u=np.clip(GAP-d,0,DEEP)[:,None]*N; u[d>8]=0; U[f]=u
            C=gf(X+U-X0,1.2 if it<4 else .5,axis=0,mode='nearest'); X=X0+np.stack([sm(c,(8,6,4,2,1)[it]) for c in C])
        X=gf(X,.6,axis=0,mode='nearest'); Mi=np.linalg.inv(Mv); D[kv]=np.stack([app(Mi,x) for x in X]).astype(np.float32)
    b=[under(X[f],Y[f],tri,n)[0] for f in list(fr)[::1 if '--dry' in sys.argv else max(1,T//12)]]; print('VEST',p[-22:],'points under the shirt %.1f %%'%(100*np.mean([(q<0).mean() for q in b])),'deepest %.1f cm'%(-100*min(q.min() for q in b)),'step %.1f cm'%(100*np.linalg.norm(np.diff(X[26:],axis=0),axis=2).max()),flush=True)
    if '--dry' not in sys.argv: np.savez(p,**D)
