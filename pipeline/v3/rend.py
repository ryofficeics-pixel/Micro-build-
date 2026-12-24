import os,sys; W=os.environ['MB_V2_WORK']+'/'; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,os.path.join(os.path.dirname(H),'v2')]
import bpy,sys,os
S=W+'v3/'; shot,frames,pct,spp,out=sys.argv[-5:]
bpy.ops.wm.open_mainfile(filepath=S+f'shot{shot}.blend'); s=bpy.context.scene; s.render.resolution_percentage=int(pct); s.cycles.samples=int(spp); s.render.threads_mode='FIXED' if os.environ.get('TH') else 'AUTO'; s.render.threads=int(os.environ.get('TH',4)); os.makedirs(S+out,exist_ok=True)
for f in eval(frames):
    p=S+f'{out}/{shot}_{f:04d}.png'
    if os.path.exists(p) and os.path.getsize(p)>5000: continue
    T0=__import__('time').time(); s.frame_set(f); s.render.filepath=p[:-4]+'.tmp.png'; bpy.ops.render.render(write_still=True); os.replace(p[:-4]+'.tmp.png',p); print('FRAME',shot,f,round(__import__('time').time()-T0,1),flush=True)
