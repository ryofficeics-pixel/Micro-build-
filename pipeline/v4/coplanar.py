"""coplanar.py scene.blend frame,frame,.. : pairs of objects with faces lying in the same plane and facing the same way. The renderer picks one or the other by chance, so the surface flickers or turns black when something moves (Ep 92's books). Undersides are left out: nobody sees them."""
import bpy,sys,numpy as np
from mathutils import Vector
bpy.ops.wm.open_mainfile(filepath=sys.argv[1]); sc=bpy.context.scene; EPS=4e-4; hits={}
def over(A,B,d=2e-3):   # do two convex faces in one plane overlap by more than d? (separating axes, so crossing bars count too)
    n=A[0]
    for q in (A[2],B[2]):
        for e in np.roll(q,-1,0)-q:
            l=np.linalg.norm(e)
            if l<1e-6: continue
            x=np.cross(n,e/l); a,b=A[2]@x,B[2]@x
            if min(a.max(),b.max())-max(a.min(),b.min())<d: return False
    return True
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
            if A>.0025 and a[2]>-.95*A: P.append((a/A,c,q))
        lo,hi=v.min(0),v.max(0); e.to_mesh_clear()
        if P: L.append((o.name,lo,hi,P,np.array([p[0] for p in P]),np.array([p[1] for p in P])))
    for i,A in enumerate(L):
        for B in L[i+1:]:
            if (A[1]>B[2]+EPS).any() or (B[1]>A[2]+EPS).any(): continue
            dot=A[4]@B[4].T; dist=np.abs((A[5]*A[4]).sum(1)[:,None]-A[4]@B[5].T); I,J=np.nonzero((dot>.99999)&(dist<EPS))
            for a,b in list(zip(I,J))[:400]:
                if over(A[3][a],B[3][b]): hits.setdefault((A[0],B[0]),set()).add(f); break
for k,v in sorted(hits.items()): print('SAME PLANE',k[0],k[1],'at',sorted(v))
print('coplanar pairs',len(hits),flush=True)
