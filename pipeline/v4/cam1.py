# camera variants on the Ep 1 scenes: python cam1.py X|Y frames pct spp out
import bpy,sys,os,math,time; from mathutils import Vector
S=os.environ['MB_V2_WORK']+'/'; v,frames,pct,spp,out=sys.argv[-5:]; src,N=dict(X=('A',72),Y=('C',108))[v]
bpy.ops.wm.open_mainfile(filepath=S+f'v3/shot{src}.blend'); s=bpy.context.scene; co=s.camera; c=co.data
co.animation_data_clear(); c.animation_data_clear()
r=s.render; r.resolution_percentage=int(pct); s.cycles.samples=int(spp); r.threads_mode='FIXED'; r.threads=int(os.environ.get('TH',2)); os.makedirs(out,exist_ok=True)
hb=lambda f,a:Vector((math.sin(f*.11)*.6+math.sin(f*.27+1)*.4,math.sin(f*.09+2)*.6+math.sin(f*.31)*.4,math.sin(f*.13+4)*.7+math.sin(f*.23)*.3))*a
for f in range(1,N+1):
    u=(f-1)/(N-1)
    if v=='X': loc=Vector((.9-.5*u,-6.3+.7*u,.62)); at=Vector((-.62+.55*u,0,.40)); lens=43; foc=(Vector((-.6+.5*u,0,.7))-loc).length; fs=.42
    else: x=-1.08+3.35*u; loc=Vector((x+2.55,-2.75,1.05)); at=Vector((x-.42,-.03,.98)); lens=36; foc=(Vector((x,-.3,1.4))-loc).length; fs=.40
    loc+=hb(f,.012); co.location=loc; co.rotation_mode='QUATERNION'; co.rotation_quaternion=(at-loc).to_track_quat('-Z','Y'); c.lens=lens; c.dof.focus_distance=foc; c.dof.aperture_fstop=fs
    for d,p in((co,'location'),(co,'rotation_quaternion'),(c,'lens'),(c.dof,'focus_distance'),(c.dof,'aperture_fstop')): d.keyframe_insert(p,frame=f)
for f in eval(frames):
    p=f'{out}/{v}_{f:04d}.png'
    if os.path.exists(p) and os.path.getsize(p)>5000: continue
    t=time.time(); s.frame_set(f); r.filepath=p[:-4]+'.tmp.png'; bpy.ops.render.render(write_still=True); os.replace(p[:-4]+'.tmp.png',p); print('FRAME',v,f,round(time.time()-t,1),flush=True)
