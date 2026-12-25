"""neckfix.py scene.blend perf.npz [Bob] : straighten the neck in an already built scene (skeleton keys, hat, face, hair caches). The old scene is kept as *.old.blend, the old take as *.oldneck.npz."""
import os,sys,shutil,struct; W=os.environ['MB_V2_WORK']+'/'; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H]+[os.path.join(os.path.dirname(H),d) for d in('v3','v2')]
from motion import *; import neck
bl,pf=sys.argv[1:3]; who=(sys.argv[3] if len(sys.argv)>3 else 'Bob').split(',')
D=dict(np.load(pf,allow_pickle=True)); bak=pf[:-4]+'.oldneck.npz'
bpy.ops.wm.open_mainfile(filepath=bl); s=bpy.context.scene; s.frame_set(1)
if s.get('neck_ok'): print('already',bl); sys.exit()
if not os.path.exists(bak): np.savez(bak,**D)
O=np.load(bak,allow_pickle=True); f0=-39
for nm in who:
    a=bpy.data.objects[nm]; n=list(O[nm+'_names']); old=O[nm+'_pose'].astype(float); new=neck.fix(a,n,old); print('NECK',os.path.basename(bl),nm,neck.fix.note); h=n.index('head')
    bpy.context.view_layer.update(); chk=np.array(a.matrix_world@a.pose.bones['head'].matrix); print('  scene matches take:',round(float(np.abs(chk[:3,3]-old[1-f0,h][:3,3]).max()),4)); assert np.abs(chk[:3,3]-old[1-f0,h][:3,3]).max()<.02
    apply(a,[dict(zip(n,F)) for F in new],f0); R=new[:,h]@np.linalg.inv(old[:,h])
    k=n.index('neck_01'); np.savez(bl[:-6]+'.neck.npz',f0=f0,head=np.stack([old[:,h],new[:,h]]),neck=np.stack([old[:,k],new[:,k]]))
    for part in('groom','strands'):
        o=bpy.data.objects[f'{nm}.{part}.pts']; m=o.modifiers['cache']; p=bpy.path.abspath(m.filepath); b=open(p,'rb').read(); _,_,nv,st,_,ns=struct.unpack('<12siiffi',b[:32]); A=np.frombuffer(b,np.float32,offset=32).reshape(ns,nv,3).astype(float); assert ns==len(R),(ns,len(R))
        A=np.einsum('fij,fvj->fvi',R[:,:3,:3],A)+R[:,None,:3,3]; q=p[:-4]+'_neck.pc2'; pc2(q,A.astype(np.float32),int(st)); m.filepath=q
    D[nm+'_pose']=new.astype(np.float32)
s['neck_ok']=1; D['neck_ok']=1; np.savez(pf,**D)
if not os.path.exists(bl[:-6]+'.old.blend'): shutil.move(bl,bl[:-6]+'.old.blend')
bpy.ops.wm.save_as_mainfile(filepath=bl); print('SAVED',bl)
