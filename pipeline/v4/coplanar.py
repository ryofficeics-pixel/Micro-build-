"""coplanar.py scene.blend frame,frame,.. : pairs of objects with faces lying in the same plane and facing the same way. The renderer picks one or the other by chance, so the surface flickers when something moves (Ep 92's books)."""
import bpy,sys,numpy as np
from mathutils import Vector
bpy.ops.wm.open_mainfile(filepath=sys.argv[1]); sc=bpy.context.scene; EPS=4e-4; hits={}
for f in map(int,sys.argv[2].split(',')):
    sc.frame_set(f); dg=bpy.context.evaluated_depsgraph_get(); L=[]
    for o in sc.objects:
        if o.type!='MESH' or o.hide_render: continue
        e=o.evaluated_get(dg); m=e.to_mesh()
        if not m or not 0<len(m.polygons)<=6000: continue
        M=np.array(o.matrix_world); n=len(m.vertices); v=np.empty(n*3); m.vertices.foreach_get('co',v); v=v.reshape(-1,3)@M[:3,:3].T+M[:3,3]
        P=[]
        for p in m.polygons:
            q=v[list(p.vertices)]; c=q.mean(0); a=np.cross(q[1:-1]-q[0],q[2:]-q[0]).sum(0)/2; A=np.linalg.norm(a)
            if A>.0025: P.append((a/A,c,q))
        lo,hi=v.min(0),v.max(0); e.to_mesh_clear()
        if P: L.append((o.name,lo,hi,P,np.array([p[0] for p in P]),np.array([p[1] for p in P])))
    for i,A in enumerate(L):
        for B in L[i+1:]:
            if (A[1]>B[2]+EPS).any() or (B[1]>A[2]+EPS).any(): continue
            dot=A[4]@B[4].T; dist=np.abs((A[5]*A[4]).sum(1)[:,None]-A[4]@B[5].T); I,J=np.nonzero((dot>.99999)&(dist<EPS))
            for a,b in list(zip(I,J))[:400]:
                na,ca,qa=A[3][a]; nb,cb,qb=B[3][b]; ok=False
                for (n_,c_,q_),(m_,d_,r_) in (((na,ca,qa),(nb,cb,qb)),((nb,cb,qb),(na,ca,qa))):
                    for s in [c_]+[c_+(w-c_)*.9 for w in q_]:
                        e_=np.roll(r_,-1,0)-r_
                        if (np.cross(e_,s-r_)@m_>1e-7).all(): ok=True; break
                    if ok: break
                if ok: hits.setdefault((A[0],B[0]),set()).add(f); break
for k,v in sorted(hits.items()): print('SAME PLANE',k[0],k[1],'at',sorted(v))
print('coplanar pairs',len(hits),flush=True)
