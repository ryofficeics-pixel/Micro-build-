import bpy,sys,os
S=__import__('os').environ['MB_V2_WORK']+'/v2/'; shot,frames,pct,spp,out=sys.argv[-5:]
bpy.ops.wm.open_mainfile(filepath=S+f'shot{shot}.blend'); s=bpy.context.scene; s.render.resolution_percentage=int(pct); s.cycles.samples=int(spp); os.makedirs(S+out,exist_ok=True)
for f in eval(frames):
    p=S+f'{out}/{shot}_{f:04d}.png'
    if os.path.exists(p) and os.path.getsize(p)>5000: continue
    s.frame_set(f); s.render.filepath=p[:-4]+'.tmp.png'; bpy.ops.render.render(write_still=True); os.replace(p[:-4]+'.tmp.png',p); print('FRAME',shot,f,flush=True)
