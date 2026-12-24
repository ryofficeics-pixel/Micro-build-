# dump 100STYLE glb -> npz of world rest & pose matrices per bone at 30fps
import bpy,sys,numpy as np
S=__import__('os').environ['MB_V2_WORK']+'/'
n=sys.argv[-1]; bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; s.render.fps=30
bpy.ops.import_scene.gltf(filepath=S+f'dl/mocap/{n}.glb')
a=next(o for o in bpy.data.objects if o.type=='ARMATURE')
for o in list(bpy.data.objects):
    if o is not a: bpy.data.objects.remove(o)
names=[b.name for b in a.data.bones]; rest=np.array([a.matrix_world@b.matrix_local for b in a.data.bones])
r=bpy.data.actions[0].frame_range; N=min(int(r[1]),3600); P=np.zeros((N,len(names),4,4),np.float32)
for f in range(N):
    s.frame_set(f); 
    for i,b in enumerate(names): P[f,i]=a.matrix_world@a.pose.bones[b].matrix
np.savez_compressed(S+f'v2/{n}.npz',names=names,rest=rest,pose=P); 
h=P[:,names.index('pelvis'),:3,3]; v=np.gradient(h[:,:2],axis=0)*30; sp=np.hypot(*v.T); W=115; best=[]
if n.endswith('FW'):
    for i in range(0,N-W,5):
        d=h[i+W,:2]-h[i,:2]; L=np.hypot(*d); path=sp[i:i+W].sum()/30
        nrm=np.array([-d[1],d[0]])/(L+1e-6); dev=np.abs((h[i:i+W,:2]-h[i,:2])@nrm).max(); best.append((dev/(L+.1),i,round(float(L),2),round(float(dev),3)))
    best.sort(); print(n,N,best[:6])
