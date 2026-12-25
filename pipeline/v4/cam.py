"""python cam.py shots.py SHOT frames pct spp outdir : opens shots.SHOTS[SHOT]=dict(blend, N, cam(f,u)->(loc,at,lens,focus_point,fstop) or None to keep the scene camera)
lock=(first,last): camera stands still at cam(middle). One full plate is rendered, then per frame only the box in which anything moves (movers: names starting Bob/Luna plus lock_objs) is
rendered and blended in: 2-4x faster. pad=(left,top,right,bottom) in pixels leaves room for shadows. The push-in is added in finish.py. Dust is hidden."""
import bpy,sys,os,math,time,runpy; from mathutils import Vector
cfg,v,frames,pct,spp,out=sys.argv[-6:]; C=runpy.run_path(cfg)['SHOTS'][v]; N=C['N']; bpy.ops.wm.open_mainfile(filepath=os.environ['MB_V2_WORK']+'/'+C['blend']); s=bpy.context.scene; co=s.camera; c=co.data
r=s.render; r.resolution_percentage=int(pct); s.cycles.samples=int(spp); r.threads_mode='FIXED'; r.threads=int(os.environ.get('TH',2)); os.makedirs(out,exist_ok=True)
hb=lambda f,a:Vector((math.sin(f*.11)*.6+math.sin(f*.27+1)*.4,math.sin(f*.09+2)*.6+math.sin(f*.31)*.4,math.sin(f*.13+4)*.7+math.sin(f*.23)*.3))*a
if C.get('cam'):
    co.animation_data_clear(); c.animation_data_clear(); co.rotation_mode='QUATERNION'
    for f in range(1,N+1):
        if C.get('lock'): f_=sum(C['lock'])//2; loc,at,lens,foc,fs=C['cam'](f_,(f_-1)/(N-1)); loc=Vector(loc)
        else: loc,at,lens,foc,fs=C['cam'](f,(f-1)/(N-1)); loc=Vector(loc)+hb(f,C.get('shake',.012)); 
        co.location=loc; co.rotation_quaternion=(Vector(at)-loc).to_track_quat('-Z','Y'); c.lens=lens; c.dof.focus_distance=(Vector(foc)-loc).length; c.dof.aperture_fstop=fs
        for d,p in((co,'location'),(co,'rotation_quaternion'),(c,'lens'),(c.dof,'focus_distance'),(c.dof,'aperture_fstop')): d.keyframe_insert(p,frame=f)
if C.get('tweak'): C['tweak'](bpy)
OLD=os.environ.get('PATCH')      # folder with finished frames: only the area around Bob's old and new head is rendered and blended into them
if OLD:
    import numpy as np,shutil; from PIL import Image,ImageFilter; PO_=[q for q in os.environ.get('PATCH_OBJS','').split(',') if q]; NK=None if PO_ else np.load(os.environ['MB_V2_WORK']+'/'+C['blend'][:-6]+'.neck.npz'); r.film_transparent=False
def area(f):
    """pixel box round the head and neck, or None when they are out of the picture; PATCH_OBJS=prefix,..: the box round those objects instead"""
    if PO_:
        w_=r.resolution_x*r.resolution_percentage//100; h_=r.resolution_y*r.resolution_percentage//100; k=c.lens/c.sensor_width*max(w_,h_); dg=bpy.context.evaluated_depsgraph_get(); M=np.array(co.matrix_world.inverted()); bx=[]
        for o in bpy.data.objects:
            if o.type!='MESH' or o.hide_render or not any(o.name.startswith(q) for q in PO_): continue
            e=o.evaluated_get(dg); n_=len(e.data.vertices); P_=np.empty(n_*3,np.float32); e.data.vertices.foreach_get('co',P_); P_=P_.reshape(-1,3)[::4]@np.array(e.matrix_world)[:3,:3].T+np.array(e.matrix_world)[:3,3]; Q_=P_@M[:3,:3].T+M[:3,3]; ok=-Q_[:,2]>.1
            if ok.any(): z_=-Q_[ok,2]; x_=w_/2+k*Q_[ok,0]/z_; y_=h_/2-k*Q_[ok,1]/z_; bx.append((x_.min(),y_.min(),x_.max(),y_.max()))
        b=np.array(bx); m=44; x0,y0,x1,y1=max(0,int(b[:,0].min())-m),max(0,int(b[:,1].min())-m),min(w_,int(b[:,2].max())+m),min(h_,int(b[:,3].max())+m); return (x0,y0,x1,y1,w_,h_) if x1-x0>30 and y1-y0>30 else None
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
LOCK=C.get('lock')
if LOCK:
    import numpy as np; from PIL import Image,ImageFilter; a_,b_=LOCK; OLD=None
    w_=r.resolution_x*r.resolution_percentage//100; h_=r.resolution_y*r.resolution_percentage//100; k=c.lens/c.sensor_width*max(w_,h_); bx=[]
    if 'dust' in bpy.data.objects: bpy.data.objects['dust'].hide_render=True
    mv=[o for o in bpy.data.objects if o.type in('MESH','CURVES','CURVE') and not o.hide_render and (o.name.startswith(('Bob','Luna')) or o.name in C.get('lock_objs',()) or any(o.name.startswith(q[:-1]) for q in C.get('lock_objs',()) if q[-1]=='*'))]
    for f in sorted({*range(a_,b_+1,6),b_}):
        s.frame_set(f); dg=bpy.context.evaluated_depsgraph_get(); M=np.array(co.matrix_world.inverted())
        for o in mv:
            e=o.evaluated_get(dg); d_=e.data; n_=len(d_.vertices) if o.type=='MESH' else 0
            if n_: P_=np.empty(n_*3,np.float32); d_.vertices.foreach_get('co',P_); P_=P_.reshape(-1,3)[::max(1,n_//1500)]
            else: P_=np.array([tuple(q) for q in e.bound_box])
            P_=P_@np.array(e.matrix_world)[:3,:3].T+np.array(e.matrix_world)[:3,3]; Q_=P_@M[:3,:3].T+M[:3,3]; ok=-Q_[:,2]>.15
            if ok.any(): z_=-Q_[ok,2]; x_=w_/2+k*Q_[ok,0]/z_; y_=h_/2-k*Q_[ok,1]/z_; bx.append((x_.min(),y_.min(),x_.max(),y_.max()))
    b=np.array(bx); pd=C.get('pad',(60,40,60,60)); LB=(max(0,int(b[:,0].min())-pd[0]),max(0,int(b[:,1].min())-pd[1]),min(w_,int(b[:,2].max())+pd[2]),min(h_,int(b[:,3].max())+pd[3])); print('LOCK',v,'box',LB,'share',round((LB[2]-LB[0])*(LB[3]-LB[1])/w_/h_,2),flush=True)
    PL=f'{out}/plate_{v}.png'
    if not os.path.exists(PL):
        s.frame_set((a_+b_)//2); q_=PL[:-4]+f'.{os.getpid()}.tmp.png'; r.filepath=q_; r.use_border=False; bpy.ops.render.render(write_still=True); os.replace(q_,PL) if not os.path.exists(PL) else os.remove(q_)
    PL=Image.open(PL).convert('RGB'); x0,y0,x1,y1=LB; r.use_border=LB!=(0,0,w_,h_); r.use_crop_to_border=False; r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=x0/w_,x1/w_,1-y1/h_,1-y0/h_
    g=16; MK=Image.new('L',(w_,h_)); MK.paste(255,(x0+g if x0 else 0,y0+g if y0 else 0,x1-g if x1<w_ else w_,y1-g if y1<h_ else h_)); MK=MK.filter(ImageFilter.GaussianBlur(5)); q=np.zeros((h_,w_),np.uint8); q[y0+2 if y0 else 0:y1-2 if y1<h_ else h_,x0+2 if x0 else 0:x1-2 if x1<w_ else w_]=1; MK=Image.fromarray(np.asarray(MK)*q)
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
    if LOCK and r.use_border: o_=PL.copy(); o_.paste(Image.open(r.filepath).convert('RGB'),(0,0),MK); o_.save(r.filepath)
    if OLD and b:
        n_=Image.open(r.filepath).convert('RGB'); o_=Image.open(old).convert('RGB'); assert n_.size==o_.size==(w_,h_),(n_.size,o_.size); g=16; m=Image.new('L',(w_,h_)); m.paste(255,(x0+g if x0 else 0,y0+g if y0 else 0,x1-g if x1<w_ else w_,y1-g if y1<h_ else h_)); m=m.filter(ImageFilter.GaussianBlur(5)); q=np.zeros((h_,w_),np.uint8); q[y0+2 if y0 else 0:y1-2 if y1<h_ else h_,x0+2 if x0 else 0:x1-2 if x1<w_ else w_]=1; m=Image.fromarray(np.asarray(m)*q); o_.paste(n_,(0,0),m); o_.save(r.filepath)
    os.replace(p[:-4]+'.tmp.png',p); print('FRAME',v,f,round(time.time()-t,1),flush=True)
