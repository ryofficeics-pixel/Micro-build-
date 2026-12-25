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
OLD=os.environ.get('PATCH')      # folder with finished frames: only the area around Bob's old and new head is rendered and blended into them
if OLD:
    import numpy as np,shutil; from PIL import Image,ImageFilter; NK=np.load(os.environ['MB_V2_WORK']+'/'+C['blend'][:-6]+'.neck.npz'); r.film_transparent=False
def area(f):
    """pixel box round the head and neck, or None when they are out of the picture"""
    i=f-int(NK['f0']); M=np.array(co.matrix_world.inverted()); asp=r.resolution_x/r.resolution_y; w_=r.resolution_x*r.resolution_percentage//100; h_=r.resolution_y*r.resolution_percentage//100; k=c.lens/c.sensor_width*max(w_,h_); bx=[]
    for j in(0,1):
        for g in(-1,0,1):
            i_=min(max(i+g,0),NK['head'].shape[1]-1); H=NK['head'][j,i_]; up=H[:3,1]/np.linalg.norm(H[:3,1])
            for q,rad in((H[:3,3]+up*.09,.23),(NK['neck'][j,i_][:3,3],.17)):
                p=M@np.array([*q,1]); d=-p[2]
                if d>.2: bx.append((w_/2+k*p[0]/d-k*rad/d,h_/2-k*p[1]/d-k*rad/d,w_/2+k*p[0]/d+k*rad/d,h_/2-k*p[1]/d+k*rad/d))
    if not bx: return None
    b=np.array(bx); m=26; x0,y0,x1,y1=int(b[:,0].min())-m,int(b[:,1].min())-m,int(b[:,2].max())+m,int(b[:,3].max())+m; x0,y0,x1,y1=max(x0,0),max(y0,0),min(x1,w_),min(y1,h_)
    return (x0,y0,x1,y1,w_,h_) if x1-x0>30 and y1-y0>30 else None
for f in eval(frames):
    p=f'{out}/{v}_{f:04d}.png'
    if os.path.exists(p) and os.path.getsize(p)>5000: continue
    t=time.time(); s.frame_set(f); r.filepath=p[:-4]+'.tmp.png'
    if OLD:
        old=f'{OLD}/{v}_{f:04d}.png'; b=area(f) if os.path.exists(old) else 0      # frame never finished: render all of it
        if b is None: shutil.copy(old,p); print('KEPT',v,f,flush=True); continue
        r.use_border=bool(b)
        if b: x0,y0,x1,y1,w_,h_=b; r.use_crop_to_border=False; r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=x0/w_,x1/w_,1-y1/h_,1-y0/h_
    bpy.ops.render.render(write_still=True)
    if OLD and b:
        n_=Image.open(r.filepath).convert('RGB'); o_=Image.open(old).convert('RGB'); assert n_.size==o_.size==(w_,h_),(n_.size,o_.size); g=16; m=Image.new('L',(w_,h_)); m.paste(255,(x0+g if x0 else 0,y0+g if y0 else 0,x1-g if x1<w_ else w_,y1-g if y1<h_ else h_)); m=m.filter(ImageFilter.GaussianBlur(5)); q=np.zeros((h_,w_),np.uint8); q[y0+2 if y0 else 0:y1-2 if y1<h_ else h_,x0+2 if x0 else 0:x1-2 if x1<w_ else w_]=1; m=Image.fromarray(np.asarray(m)*q); o_.paste(n_,(0,0),m); o_.save(r.filepath)
    os.replace(p[:-4]+'.tmp.png',p); print('FRAME',v,f,round(time.time()-t,1),flush=True)
