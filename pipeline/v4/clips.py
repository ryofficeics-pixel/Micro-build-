"""clips.py name=ID ... : fetch CMU captures (e.g. jump=16_01) and store them as $MB_V2_WORK/v3/v2/<name>.npz at 30 fps. Index: dl/cmu/meta.jsonl
Prints travel, hip height range and foot travel so a clip can be judged without rendering."""
import bpy,sys,os,json,urllib.request as u,numpy as np
W=os.environ['MB_V2_WORK']+'/'; M={x['id']:x for x in map(json.loads,open(W+'dl/cmu/meta.jsonl'))}; B='https://huggingface.co/datasets/codepawl/cmu-mocap-glb/resolve/main/'
for a in sys.argv[1:]:
    n,p=a.split('='); i=next(k for k in M if k.startswith(p+'-')); f=M[i]['files']; f=f.get('engine') or f['skeleton']; g=W+f'v3/dl/{n}.glb'; o=W+f'v3/v2/{n}.npz'
    if not os.path.exists(g): open(g,'wb').write(u.urlopen(u.Request(B+f,headers={'User-Agent':'curl/8'}),timeout=100).read())
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; s.render.fps=30; bpy.ops.import_scene.gltf(filepath=g); r=next(x for x in bpy.data.objects if x.type=='ARMATURE')
    for x in list(bpy.data.objects):
        if x is not r: bpy.data.objects.remove(x)
    N=int(bpy.data.actions[0].frame_range[1]); nm=[b.name for b in r.data.bones]; R=np.array([r.matrix_world@b.matrix_local for b in r.data.bones]); P=np.zeros((N,len(nm),4,4),np.float32)
    for q in range(N):
        s.frame_set(q)
        for k,b in enumerate(nm): P[q,k]=r.matrix_world@r.pose.bones[b].matrix
    np.savez_compressed(o,names=nm,rest=R,pose=P); g_=nm.index; T=P[:,:,:3,3]; h=T[:,g_('pelvis')]; lo=np.minimum(T[:,g_('foot_l'),2],T[:,g_('foot_r'),2])
    print('CLIP',n,i,N,'hip',[(int(q),*(h[int(q)]-h[0]).round(2).tolist()) for q in np.linspace(0,N-1,10)],'lowest ankle max',round(float(lo.max()-lo.min()),2),'at',int(lo.argmax()),'feet',{k:(np.ptp(T[:,g_('foot_'+k)],0).round(2)).tolist() for k in 'lr'})
