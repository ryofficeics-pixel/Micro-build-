"""python cam.py shots.py SHOT frames pct spp outdir : opens shots.SHOTS[SHOT]=dict(blend, N, cam(f,u)->(loc,at,lens,focus_point,fstop) or None to keep the scene camera)"""
import bpy,sys,os,math,time,runpy; from mathutils import Vector
cfg,v,frames,pct,spp,out=sys.argv[-6:]; C=runpy.run_path(cfg)['SHOTS'][v]; N=C['N']; bpy.ops.wm.open_mainfile(filepath=os.environ['MB_V2_WORK']+'/'+C['blend']); s=bpy.context.scene; co=s.camera; c=co.data
r=s.render; r.resolution_percentage=int(pct); s.cycles.samples=int(spp); r.threads_mode='FIXED'; r.threads=int(os.environ.get('TH',2)); os.makedirs(out,exist_ok=True)
hb=lambda f,a:Vector((math.sin(f*.11)*.6+math.sin(f*.27+1)*.4,math.sin(f*.09+2)*.6+math.sin(f*.31)*.4,math.sin(f*.13+4)*.7+math.sin(f*.23)*.3))*a
if C.get('cam'):
    co.animation_data_clear(); c.animation_data_clear(); co.rotation_mode='QUATERNION'
    for f in range(1,N+1):
        loc,at,lens,foc,fs=C['cam'](f,(f-1)/(N-1)); loc=Vector(loc)+hb(f,C.get('shake',.012)); co.location=loc; co.rotation_quaternion=(Vector(at)-loc).to_track_quat('-Z','Y'); c.lens=lens; c.dof.focus_distance=(Vector(foc)-loc).length; c.dof.aperture_fstop=fs
        for d,p in((co,'location'),(co,'rotation_quaternion'),(c,'lens'),(c.dof,'focus_distance'),(c.dof,'aperture_fstop')): d.keyframe_insert(p,frame=f)
if C.get('tweak'): C['tweak'](bpy)
for f in eval(frames):
    p=f'{out}/{v}_{f:04d}.png'
    if os.path.exists(p) and os.path.getsize(p)>5000: continue
    t=time.time(); s.frame_set(f); r.filepath=p[:-4]+'.tmp.png'; bpy.ops.render.render(write_still=True); os.replace(p[:-4]+'.tmp.png',p); print('FRAME',v,f,round(time.time()-t,1),flush=True)
