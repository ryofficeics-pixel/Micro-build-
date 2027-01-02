"""python cam.py shots.py SHOT frames pct spp outdir : opens shots.SHOTS[SHOT]=dict(blend, N, cam(f,u)->(loc,at,lens,focus_point,fstop) or None to keep the scene camera)
lock=(first,last): camera stands still at cam(middle). One full plate is rendered, then per frame only the box in which anything moves (movers: names starting Bob/Luna plus lock_objs) is
rendered and blended in: 2-4x faster. pad=(left,top,right,bottom) in pixels leaves room for shadows. The push-in is added in finish.py. Dust is hidden.
spp in the lists is the old count: 40 % of it is rendered (SPP_K), with a new random pattern per frame; finish.py takes the noise out with temporal.py. Half the time, same look."""
import bpy,sys,os,re,math,time,runpy; from mathutils import Vector
cfg,v,frames,pct,spp,out=sys.argv[-6:]; C=runpy.run_path(cfg)['SHOTS'][v]; N=C['N']
if os.environ.get('QUICK'): C.pop('lock',0); C['blend']=re.sub(r'/w(\w+\.blend)',r'/q\1',C['blend'])      # props-only test scene
bpy.ops.wm.open_mainfile(filepath=os.environ['MB_V2_WORK']+'/'+C['blend']); s=bpy.context.scene; co=s.camera; c=co.data
r=s.render; r.resolution_percentage=int(pct); SPP=max(4,round(int(spp)*float(os.environ.get('SPP_K','.4')))); s.cycles.samples=SPP; r.threads_mode='FIXED'; r.threads=int(os.environ.get('TH',2)); os.makedirs(out,exist_ok=True)
hb=lambda f,a:Vector((math.sin(f*.11)*.6+math.sin(f*.27+1)*.4,math.sin(f*.09+2)*.6+math.sin(f*.31)*.4,math.sin(f*.13+4)*.7+math.sin(f*.23)*.3))*a
if C.get('cam'):
    co.animation_data_clear(); c.animation_data_clear(); co.rotation_mode='QUATERNION'
    for f in range(1,N+1):
        if C.get('lock'): f_=sum(C['lock'])//2; loc,at,lens,foc,fs=C['cam'](f_,(f_-1)/(N-1)); loc=Vector(loc)
        else: loc,at,lens,foc,fs=C['cam'](f,(f-1)/(N-1)); loc=Vector(loc)+hb(f,C.get('shake',.012)); 
        co.location=loc; co.rotation_quaternion=(Vector(at)-loc).to_track_quat('-Z','Y'); c.lens=lens; c.dof.focus_distance=(Vector(foc)-loc).length; c.dof.aperture_fstop=fs
        for d,p in((co,'location'),(co,'rotation_quaternion'),(c,'lens'),(c.dof,'focus_distance'),(c.dof,'aperture_fstop')): d.keyframe_insert(p,frame=f)
if C.get('tweak'): C['tweak'](bpy)
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import mbgpu; mbgpu.on(bpy)      # only with MB_GPU set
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
def dense(d_,P):
    """points along the long edges of a simple mesh: a pencil has corners only at its two ends, and one of them can be far outside the picture"""
    if len(d_.vertices)>1500 or not len(d_.edges): return P[:0]
    E=np.empty(len(d_.edges)*2,np.int32); d_.edges.foreach_get('vertices',E); E=E.reshape(-1,2); A,B=P[E[:,0]],P[E[:,1]]; E=np.linalg.norm(A-B,axis=1)>1.; A,B=A[E][:400],B[E][:400]
    return np.concatenate([A+(B-A)*u for u in np.linspace(0,1,61)]) if len(A) else P[:0]
LOCK=C.get('lock'); STILL=bool(LOCK); HALF=os.environ.get('HALF') and STILL and not C.get('every')      # HALF: every second frame of a shot with a standing camera (between.py makes the others, or asks for them)
def moves(o):
    """animated itself, by a parent, in its material or shape"""
    q=o
    while q:
        if q.animation_data and (q.animation_data.action or q.animation_data.drivers): return True
        q=q.parent
    return any(m.type=='MESH_CACHE' for m in o.modifiers) or any(x and x.animation_data and x.animation_data.action for g in o.material_slots if g.material for x in(g.material,g.material.node_tree)) or bool(getattr(o.data,'shape_keys',None))
LA=[o.name for o in bpy.data.objects if o.type=='LIGHT' and (moves(o) or o.data.animation_data and o.data.animation_data.action)]
if LOCK and C.get('full'): print('FULL',LA); LOCK=None; [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name=='dust']      # the light changes everywhere: standing camera, whole picture
elif LOCK and LA: print('WARNING changing light in a locked shot',LA)
if LOCK:
    import numpy as np; from PIL import Image,ImageFilter; a_,b_=LOCK; OLD=None
    w_=r.resolution_x*r.resolution_percentage//100; h_=r.resolution_y*r.resolution_percentage//100; k=c.lens/c.sensor_width*max(w_,h_); bx=[]
    if 'dust' in bpy.data.objects: bpy.data.objects['dust'].hide_render=True
    mv=[o for o in bpy.data.objects if o.type in('MESH','CURVES','CURVE') and not o.hide_render and (o.name.startswith(('Bob','Luna')) or o.name in C.get('lock_objs',()) or any(o.name.startswith(q[:-1]) for q in C.get('lock_objs',()) if q[-1]=='*'))]
    # anything else that moves in this shot, listed or not
    ot=[o for o in bpy.data.objects if o.type in('MESH','CURVES','CURVE') and not o.hide_render and o not in mv and o.name!='dust']; ps_={}
    for f in np.linspace(a_,b_,7).astype(int):
        s.frame_set(int(f))
        for o in ot: ps_.setdefault(o.name,[]).append(np.array(o.matrix_world))
    ex=[o for o in ot if np.ptp(np.array(ps_[o.name]),0).max()>2e-4 or moves(o)]; mv+=ex; print('ALSO MOVES',[o.name for o in ex])
    for f in sorted({*range(a_,b_+1,6),b_}):
        s.frame_set(f); dg=bpy.context.evaluated_depsgraph_get(); M=np.array(co.matrix_world.inverted())
        for o in mv:
            e=o.evaluated_get(dg); d_=e.data; n_=len(d_.vertices) if o.type=='MESH' else 0
            if n_: P_=np.empty(n_*3,np.float32); d_.vertices.foreach_get('co',P_); P_=P_.reshape(-1,3); P_=P_[np.random.RandomState(7).permutation(n_)[:60000]] if n_>1500 else P_
            else: P_=np.array([tuple(q) for q in e.bound_box])
            P_=P_@np.array(e.matrix_world)[:3,:3].T+np.array(e.matrix_world)[:3,3]; P_=np.concatenate([P_,dense(d_,P_)]) if n_ and n_<=1500 else P_; Q_=P_@M[:3,:3].T+M[:3,3]; ok=-Q_[:,2]>.15
            if ok.any(): z_=-Q_[ok,2]; x_=w_/2+k*Q_[ok,0]/z_; y_=h_/2-k*Q_[ok,1]/z_; bx.append((x_.min(),y_.min(),x_.max(),y_.max()))
    b=np.array(bx); pd=C.get('pad',(60,40,60,60)); LB=(max(0,int(b[:,0].min())-pd[0]),max(0,int(b[:,1].min())-pd[1]),min(w_,int(b[:,2].max())+pd[2]),min(h_,int(b[:,3].max())+pd[3])); print('LOCK',v,'box',LB,'share',round((LB[2]-LB[0])*(LB[3]-LB[1])/w_/h_,2),flush=True)
    def lens(o):
        """clear or mirror-like things close by: what is seen through or in them changes with the people, so they stay in the background picture and are always redrawn whole"""
        if o.type!='MESH' or o.hide_render or o.name.startswith(('Bob','Luna')) or max(o.dimensions)>12: return False
        c_=o.matrix_world@(sum((Vector(q) for q in o.bound_box),Vector())/8)
        if c_.length>9: return False
        for q in o.material_slots:
            for n in(q.material.node_tree.nodes if q.material and q.material.node_tree else ()):
                if n.type in('BSDF_GLASS','BSDF_REFRACTION') or n.type=='BSDF_PRINCIPLED' and (n.inputs['Transmission Weight'].default_value>.5 or n.inputs['Metallic'].default_value>.5 and n.inputs['Roughness'].default_value<.22 and not n.inputs['Metallic'].is_linked): return True
        return False
    s.frame_set((a_+b_)//2); LE=[o for o in bpy.data.objects if lens(o)]; print('CLEAR',[o.name for o in LE][:14])
    PL=f'{out}/plate0_{v}.png'      # the room without anything that moves (an older moving thing must never stay behind in it)
    if not os.path.exists(PL):
        s.frame_set((a_+b_)//2); q_=PL[:-4]+f'.{os.getpid()}.tmp.png'; r.filepath=q_; r.use_border=False
        for o in mv: o.hide_render=o not in LE
        s.cycles.samples=40; bpy.ops.render.render(write_still=True); s.cycles.samples=SPP
        for o in mv: o.hide_render=False
        os.replace(q_,PL) if not os.path.exists(PL) else os.remove(q_)
    PL=Image.open(PL).convert('RGB'); x0,y0,x1,y1=LB; r.use_border=LB!=(0,0,w_,h_); r.use_crop_to_border=False; r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=x0/w_,x1/w_,1-y1/h_,1-y0/h_
    g=16; MK=Image.new('L',(w_,h_)); MK.paste(255,(x0+g if x0 else 0,y0+g if y0 else 0,x1-g if x1<w_ else w_,y1-g if y1<h_ else h_)); MK=MK.filter(ImageFilter.GaussianBlur(5)); q=np.zeros((h_,w_),np.uint8); q[y0+2 if y0 else 0:y1-2 if y1<h_ else h_,x0+2 if x0 else 0:x1-2 if x1<w_ else w_]=1; MK=Image.fromarray(np.asarray(MK)*q)
    # MASK: per frame only the outlines of moving things and of the shadows they throw are rendered. A black card near the lens, with holes cut for them, covers the rest (a ray that meets it costs nothing)
    from PIL import ImageDraw; from mathutils.geometry import convex_hull_2d; Mi=np.array(co.matrix_world.inverted()); Mw=co.matrix_world.copy(); MV=set(mv); MN={o.name for o in mv}; LN={o.name for o in LE}; HU={}; CL=8; GRW=float(C.get('grow',26))
    sun=next((o for o in bpy.data.objects if o.type=='LIGHT' and o.data.type=='SUN' and not o.hide_render),None); SD=(sun.matrix_world.to_3x3()@Vector((0,0,-1))).normalized() if sun else None
    foc_=c.dof.focus_distance; CD=1.2; cb=c.lens/1000/(2*c.dof.aperture_fstop)*(1/CD-1/foc_)*k if c.dof.use_dof else 0; blur=lambda z:c.lens/1000/(2*c.dof.aperture_fstop)*abs(1/z-1/foc_)*k if c.dof.use_dof else 0
    if cb/2+18>GRW: print(f'mask margin {GRW:.0f} -> {cb/2+18:.0f} px (lens blur of the card {cb:.0f} px)',flush=True); GRW=cb/2+18      # else the soft edge eats thin things: a matchstick lost its middle (Ep 46)
    cm=bpy.data.materials.new('mask'); cm.use_nodes=True; nt_=cm.node_tree; nt_.nodes.clear(); em=nt_.nodes.new('ShaderNodeEmission'); em.inputs[1].default_value=0; ou=nt_.nodes.new('ShaderNodeOutputMaterial'); nt_.links.new(em.outputs[0],ou.inputs[0]); card=bpy.data.objects.new('maskcard',bpy.data.meshes.new('maskcard')); s.collection.objects.link(card); card.data.materials.append(cm); card.matrix_world=Mw
    for q_ in('diffuse','glossy','transmission','shadow','volume_scatter'): setattr(card,'visible_'+q_,False)
    ALW=[]
    def faces_(d_,W_,mx=700):
        """points spread over the big faces of a simple mesh: with the corners alone, a shadow that partly runs off the desk lost the part on the desk (Ep 13)"""
        o_=[]; s_=float(np.abs(np.linalg.det(W_[:3,:3])))**(1/3) or 1.
        for q in sorted(d_.polygons,key=lambda q:-q.area)[:60]:
            c=np.array([d_.vertices[i].co[:] for i in q.vertices]); e=c.mean(0); L=float(np.linalg.norm(c-e,axis=1).max())*s_; n=int(min(8,L/.12))
            if n<2: break
            for a_,b_ in zip(c,np.roll(c,-1,0)): o_+=[e+(a_+(b_-a_)*v-e)*u for u in np.linspace(.2,1.,n) for v in np.linspace(0,1,n,endpoint=False)]
        if not o_: return np.zeros((0,3))
        o_=np.array(o_); o_=o_[::max(1,len(o_)//mx)]; return o_@W_[:3,:3].T+W_[:3,3]
    DIR=np.stack([np.cos(np.arange(96)*np.pi/48),np.sin(np.arange(96)*np.pi/48)])      # outermost points in 96 directions. Every few-th point of a paper strip was always one on its inner edge, so the outer edge was cut (Ep 14)
    D3=np.random.RandomState(3).normal(0,1,(3,120)); D3=np.concatenate([D3,np.array([(x,y,-z) for x in(-1,0,1) for y in(-1,0,1) for z in(.05,.3,1)]).T],1)      # directions for the outermost points: of a dense mesh the random ones all lay on its top, so the shadow of its foot was lost (Ep 108)
    def hulls(f,only=None):
        """pixel outlines (with blur margin) of every moving part and of its sun shadow on whatever stands still"""
        if f in HU and only is None: return HU[f]
        s.frame_set(f); dg=bpy.context.evaluated_depsgraph_get(); out_=[]; card.hide_viewport=True
        def px(P): Q=P@Mi[:3,:3].T+Mi[:3,3]; ok=-Q[:,2]>.15; Q=Q[ok]; return (np.stack([w_/2+k*Q[:,0]/-Q[:,2],h_/2-k*Q[:,1]/-Q[:,2]],1),-Q[:,2]) if len(Q) else (np.zeros((0,2)),np.zeros(0))
        def add(P,m):
            p,z=px(P)
            if len(p)<1: return
            p=np.clip(p,-300,max(w_,h_)+300); m=m+float(blur(z.mean())); p=p[np.unique((p@DIR).argmax(0))] if len(p)>200 else p; q=[tuple(map(float,a)) for a in p]; h=[q[i] for i in convex_hull_2d(q)] if len(q)>2 else q; out_.append((h,m))
        for o in(only if only is not None else mv):
            e=o.evaluated_get(dg); d_=e.data; n_=len(d_.vertices) if o.type=='MESH' else 0
            if n_: P_=np.empty(n_*3,np.float32); d_.vertices.foreach_get('co',P_); P_=P_.reshape(-1,3); P_=P_[np.random.RandomState(7).permutation(n_)[:60000]] if n_>1500 else P_
            else: P_=np.array([tuple(q) for q in e.bound_box])
            W_=np.array(e.matrix_world); P_=P_@W_[:3,:3].T+W_[:3,3]
            if P_[:,2].max()<-.5: continue
            add(P_,GRW)
            if n_ and n_<=1500 and (X_:=dense(d_,P_)).size:
                q_,z_=px(X_); i_=(q_[:,0]>-200)&(q_[:,0]<w_+200)&(q_[:,1]>-200)&(q_[:,1]<h_+200)
                if i_.any():
                    h=[tuple(map(float,q)) for q in q_[i_]]; out_.append(([h[i] for i in convex_hull_2d(h)],GRW+float(blur(z_[i_].min()))))
            if SD is None or not o.visible_shadow or o.name.endswith(('strands','groom')): continue
            G_=[]
            for p in np.concatenate([P_[::max(1,len(P_)//160)],faces_(d_,W_)] if n_ and n_<=1500 else [P_[::max(1,len(P_)//160)],P_[np.unique((P_@D3).argmax(0))]]):
                a=Vector(p)+SD*.004
                for _ in range(16):
                    hit,loc,nr,ix,ob,mt=s.ray_cast(dg,a,SD,distance=14)
                    if not hit: break
                    if ob.name in MN or not ob.visible_shadow and ob.name not in MN: a=loc+SD*.004; continue
                    G_.append(tuple(loc))
                    if ob.name in LN: a=loc+SD*.004; continue      # sunlight goes on through glass: the shadow of snow in a glass tray lies on the desk behind it (Ep 108)
                    break
            if G_: 
                G_=np.array(G_)      # split by height so a shadow that climbs a block does not become one huge outline
                for lo in np.unique(np.round(G_[:,2]*2)): add(G_[np.round(G_[:,2]*2)==lo],GRW+6)
        card.hide_viewport=False
        if only is not None: return out_
        HU[f]=out_; return out_
    ALW+=hulls((a_+b_)//2,LE)      # always redraw them where the background picture shows them; where they are now comes from hulls(f)
    def mask(f):
        im=Image.new('L',(w_//CL+1,h_//CL+1)); D=ImageDraw.Draw(im)
        for g_ in(f-1,f,f+1):
            for h,m in hulls(min(max(g_,1),N))+(ALW if g_==f else []):
                q=[(x/CL,y/CL) for x,y in h]; r_=m/CL
                if len(q)>2: D.polygon(q,fill=255)
                D.line(q+q[:1],fill=255,width=max(1,int(round(2*r_)))) if len(q)>1 else None
                for x,y in q: D.ellipse((x-r_,y-r_,x+r_,y+r_),fill=255)
        for g_ in [q for q in HU if q<f-1 or q>f+1]: del HU[g_]
        return np.asarray(im)>127
    def spots(f):
        """between.py guessed this frame and marked the spots where it was unsure: (guess, spots widened for the soft edge) or None"""
        q=f'{out.rstrip("/")}_mid/{v}_{f:04d}'
        if HALF or not os.path.exists(q+'.png'): return None
        g=np.asarray(Image.open(q+'.m.png'))>127; n=int(math.ceil((cb+22)/CL)); g=np.asarray(Image.fromarray((g*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(2*n+1)))>127; return Image.open(q+'.png').convert('RGB'),g
    def cut(f,sp=None):
        """set the card and the render border for frame f; returns the blend mask"""
        m=mask(f) if sp is None else sp; s.frame_set(f); V=[];F=[]; X_=lambda x:(x*CL-w_/2)/k*CD; Y_=lambda y:(h_/2-y*CL)/k*CD
        for y in range(m.shape[0]):
            r_=np.r_[True,m[y],True]; e=np.flatnonzero(np.diff(r_.astype(int)))
            for a,b in zip(e[::2],e[1::2]): n=len(V); V+=[(X_(a),Y_(y+1),-CD),(X_(b),Y_(y+1),-CD),(X_(b),Y_(y),-CD),(X_(a),Y_(y),-CD)]; F.append((n,n+1,n+2,n+3))
        me=card.data; me.clear_geometry(); me.from_pydata(V,[],F); me.update(); ys,xs=np.nonzero(m); a0,a1,b0,b1=max(0,xs.min()*CL),min(w_,(xs.max()+1)*CL),max(0,ys.min()*CL),min(h_,(ys.max()+1)*CL)
        r.use_border=True; r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=a0/w_,a1/w_,1-b1/h_,1-b0/h_
        im=Image.fromarray((m*255).astype(np.uint8)).resize((m.shape[1]*CL,m.shape[0]*CL),0).crop((0,0,w_,h_)); er=int(cb+8)|1
        a=np.asarray(im.filter(ImageFilter.BoxBlur(er)),float)      # fully inside only
        a=Image.fromarray((np.clip((a-250)*51,0,255)).astype(np.uint8)).filter(ImageFilter.GaussianBlur(3)); return a,float(m.mean())
FS_=list(eval(frames))
for f in FS_:
    if HALF and f%2==0 and f not in(min(FS_),max(FS_)): continue
    p=f'{out}/{v}_{f:04d}.png'
    if os.path.exists(p) and os.path.getsize(p)>5000: continue
    t=time.time(); s.cycles.seed=f*7919%100003; s.frame_set(f); sh=0
    if LOCK: SPT=spots(f); MK,sh=cut(f,SPT and SPT[1])
    r.filepath=p[:-4]+f'.{os.getpid()}.tmp.png'
    if OLD:
        old=f'{OLD}/{v}_{f:04d}.png'; b=area(f) if os.path.exists(old) else 0      # frame never finished: render all of it
        if b is None: shutil.copy(old,p); print('KEPT',v,f,flush=True); continue
        r.use_border=bool(b)
        if b: x0,y0,x1,y1,w_,h_=b; r.use_crop_to_border=False; r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=x0/w_,x1/w_,1-y1/h_,1-y0/h_
    bpy.ops.render.render(write_still=True)
    if LOCK and r.use_border: o_=(SPT[0] if SPT else PL).copy(); o_.paste(Image.open(r.filepath).convert('RGB'),(0,0),MK); o_.save(r.filepath)
    if OLD and b:
        n_=Image.open(r.filepath).convert('RGB'); o_=Image.open(old).convert('RGB'); assert n_.size==o_.size==(w_,h_),(n_.size,o_.size); g=16; m=Image.new('L',(w_,h_)); m.paste(255,(x0+g if x0 else 0,y0+g if y0 else 0,x1-g if x1<w_ else w_,y1-g if y1<h_ else h_)); m=m.filter(ImageFilter.GaussianBlur(5)); q=np.zeros((h_,w_),np.uint8); q[y0+2 if y0 else 0:y1-2 if y1<h_ else h_,x0+2 if x0 else 0:x1-2 if x1<w_ else w_]=1; m=Image.fromarray(np.asarray(m)*q); o_.paste(n_,(0,0),m); o_.save(r.filepath)
    os.replace(p[:-4]+f'.{os.getpid()}.tmp.png',p); print('FRAME',v,f,round(time.time()-t,1),f'share {sh:.2f}'+(' spots' if SPT else '') if LOCK else '',flush=True)
    if LOCK and SPT: [os.remove(f'{out.rstrip("/")}_mid/{v}_{f:04d}{q}') for q in('.png','.m.png')]
