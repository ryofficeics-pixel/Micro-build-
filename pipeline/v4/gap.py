# gap.py EP T Who : smallest distance (cm of a 1.75 m person) from forearm/hand line to the body skin, chest-down; needs about 6 (arm 4 + vest 2)
import sys,os,numpy as np,bpy; from scipy.spatial import cKDTree
S=os.environ['MB_V2_WORK']+'/v4/'; V=os.environ['MB_V2_WORK']+'/v3/'; sys.path[:0]=['pipeline/v4','pipeline/v3','pipeline/v2']
e,t,w=sys.argv[1:4]; z=np.load(S+f'ep{e}/perf_{t}.npz',allow_pickle=True); N=[str(x) for x in z[w+'_names']]; low=[n.lower() for n in N]; I=low.index; M=z[w+'_pose'][int(z['PRE']):].astype(float)
bpy.ops.wm.open_mainfile(filepath=V+f'{w}.d.blend'); a=bpy.data.objects[w]; R={b.name:np.array(a.matrix_world@b.matrix_local) for b in a.data.bones}
body=bpy.data.objects[w+'.body']
g={v.index:v.name for v in body.vertex_groups}; T=('pelvis','spine_01','spine_02','spine_03'); pts=[];bn=[]
for v in body.data.vertices:
    G=[x for x in v.groups if g.get(x.group) in R]
    if not G: continue
    q=max(G,key=lambda x:x.weight); n=g.get(q.group,'')
    if n.lower() in T and n in R: pts.append(np.linalg.inv(R[n])@np.append(np.array(body.matrix_world@v.co),1)); bn.append(I(n.lower()))
pts=np.array(pts);bn=np.array(bn); H=np.linalg.norm(M[0][I('head')][:3,3]-M[0][I('foot_l')][:3,3]); c=155/H
print(body.name,len(pts))
for k in 'lr':
    o=[]
    for f in np.linspace(0,len(M)-1,14).astype(int):
        X=np.einsum('nij,nj->ni',M[f][bn],pts)[:,:3]; s,h=M[f][I('lowerarm_'+k)][:3,3],M[f][I('hand_'+k)][:3,3]; L=np.array([s+(h-s)*u for u in np.linspace(.15,1.15,12)]); o.append(f'{f+1}:{cKDTree(X).query(L)[0].min()*c:.0f}')
    print(e,t,w,k,' '.join(o))
