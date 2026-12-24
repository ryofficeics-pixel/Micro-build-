import os,sys; W=os.environ['MB_V2_WORK']+'/'; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,os.path.join(os.path.dirname(H),'v2')]
# foot-plant times from the final animation -> steps.json (seconds on the episode timeline)
import bpy,json,numpy as np
S=W+'v3/'; out=[]
for shot,off,N,who in(('A',0,72,['Bob']),('C',132,108,['Bob','Luna'])):
    bpy.ops.wm.open_mainfile(filepath=S+f'shot{shot}.blend'); s=bpy.context.scene
    for o in bpy.data.objects:
        if o.type!='ARMATURE': o.hide_viewport=True
    H={(w,k):[] for w in who for k in 'lr'}
    for f in range(1,N+1):
        s.frame_set(f)
        for w,k in H: a=bpy.data.objects[w]; H[w,k].append(list(a.matrix_world@a.pose.bones['ball_'+k].head))
    for (w,k),v in H.items():
        v=np.array(v); sp=np.r_[9,np.hypot(*np.diff(v[:,:2],axis=0).T)*30]; m=sp<.25
        for i in range(2,N-2):
            if m[i] and not m[i-1] and m[i:i+3].all(): out.append((round((off+i)/30,3),w))
json.dump(sorted(out),open(S+'steps.json','w')); print(sorted(out))
