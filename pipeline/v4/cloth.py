"""stage 2: simulated clothes. cloth.py epNNN take Name -> cl_<shot>_<Name>.npz (trousers, polo, vest vertex caches, object space)"""
import os,sys; W=os.environ['MB_V2_WORK']+'/'; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,os.path.join(os.path.dirname(H),'v2'),os.path.join(os.path.dirname(H),'v3')]
import sys,time; 
from mv import *; from motion import apply,pc2,cache; import bmesh
ED=W+f'v4/{sys.argv[-3]}/'; shot,nm=sys.argv[-2:]; Dn=np.load(ED+f'perf_{shot}.npz',allow_pickle=True); names=list(Dn[nm+'_names']); PO=Dn[nm+'_pose'].astype(float); T=int(os.environ.get('TMAX',len(PO))); PO=PO[:T]; pi_=names.index('pelvis'); DRIFT=PO[:,pi_,:3,3]*[1,1,0]; DRIFT=np.stack([gf(DRIFT[:,k],3,mode='nearest') for k in range(3)],1); PO=PO.copy(); nr_=[i for i,n in enumerate(names) if n.lower()!='root']; TR_=PO[:,:,:3,3].copy(); TR_[:,nr_]-=DRIFT[:,None]; PO[:,:,:3,3]=TR_
bpy.ops.wm.open_mainfile(filepath=V+f'{nm}.d.blend'); s=bpy.context.scene; s.render.fps=30; arm=bpy.data.objects[nm]; O=lambda k:next(o for o in bpy.data.objects if o.name.startswith(nm+'.') and k in o.name); body,shirt,tr,vest,boots=O('body'),O('polo'),O('trousers'),O('vest'),O('boots')
apply(arm,[{n:M for n,M in zip(names,F)} for F in PO],1); s.frame_start,s.frame_end=1,T
def evalv(o,f=None):
    e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()); a=np.zeros(len(e.data.vertices)*3,np.float32); e.data.vertices.foreach_get('co',a); return a.reshape(-1,3).copy()
# collision body: skin only (no helper cage), light mesh
col=body.copy(); col.data=body.data.copy(); col.name='col'; s.collection.objects.link(col); [col.modifiers.remove(m) for m in list(col.modifiers) if m.type!='ARMATURE']
if col.data.shape_keys:
    mix=[]; e=body.evaluated_get(bpy.context.evaluated_depsgraph_get()); kb=col.data.shape_keys.key_blocks; base=np.array([v.co[:] for v in kb[0].data]); tot=base.copy()
    for k in kb[1:]:
        if abs(k.value)>1e-6: tot+=(np.array([v.co[:] for v in k.data])-np.array([v.co[:] for v in k.relative_key.data]))*k.value
    col.shape_key_clear(); col.data.vertices.foreach_set('co',tot.astype(np.float32).ravel())
gi=col.vertex_groups['body'].index if 'body' in col.vertex_groups else None; hd=[col.vertex_groups[g].index for g in('head',) if g in col.vertex_groups]
bm=bmesh.new(); bm.from_mesh(col.data); dl=bm.verts.layers.deform.verify(); hands=[g.index for g in col.vertex_groups if any(k in g.name for k in('lowerarm','hand','index','middle','ring','pinky','thumb','foot','ball'))]
kill=[v for v in bm.verts if (gi is not None and v[dl].get(gi,0)<.5) or sum(v[dl].get(h,0) for h in hd)>.6 or sum(v[dl].get(h,0) for h in hands)>.6]; bmesh.ops.delete(bm,geom=kill,context='VERTS'); bm.to_mesh(col.data); bm.free(); print('collision verts',len(col.data.vertices))
keep={o.name for o in(arm,col)}; allo=[o for o in bpy.data.objects if o.type=='MESH' and o is not col]
for o in allo: o.hide_viewport=True
def collide(o,th): m=o.modifiers.new('coll','COLLISION'); o.collision.thickness_outer=th; o.collision.thickness_inner=float(os.environ.get('INNER','.02')); o.collision.cloth_friction=3; o.collision.damping=.3; o.collision.use_culling=False
os.environ.get('NOCOL') or collide(col,.006)
res={}
def sim(o,pin,ease,hold=1.,quality=8,mass=.22,bend=.6,tens=20,coll=.004,grow=0):
    """o keeps its armature deform as the pin target; everything unpinned is free cloth"""
    t0=time.time(); o.hide_viewport=False
    if o.data.shape_keys: o.shape_key_clear()
    for m in list(o.modifiers):
        if m.type!='ARMATURE': m.show_viewport=False
    loose=None; full=None
    bm=bmesh.new(); bm.from_mesh(o.data); bm.verts.ensure_lookup_table(); lab=np.full(len(bm.verts),-1); k_=0
    for v in bm.verts:
        if lab[v.index]>=0: continue
        st=[v]; lab[v.index]=k_
        while st:
            a_=st.pop()
            for e in a_.link_edges:
                b_=e.other_vert(a_)
                if lab[b_.index]<0: lab[b_.index]=k_; st.append(b_)
        k_+=1
    cnt=np.bincount(lab); mainl=int(cnt.argmax()); big=lab==mainl
    if (~big).any():       # collar, cuffs, buttons, hem band: carried by the simulated fabric next to them
        from scipy.spatial import cKDTree
        co=np.array([v.co[:] for v in bm.verts]); mi=np.where(big)[0]; li=np.where(~big)[0]; full=o.data.copy(); dd,nn=cKDTree(co[mi]).query(co[li],k=8); C0=co[mi]; W_=1/(dd+.004)**2; W_/=W_.sum(1,keepdims=True)
        # one shared rigid fit per loose vertex from its 24 nearest cloth points
        nn2=cKDTree(C0).query(co[li],k=24)[1]
        def loose(A):
            out=np.zeros((len(A),len(co),3),np.float32); out[:,mi]=A; P0=C0[nn2]; c0=P0.mean(1); q0=P0-c0[:,None]
            for f in range(len(A)):
                P1=A[f][nn2]; c1=P1.mean(1); H=np.einsum('nki,nkj->nij',q0,P1-c1[:,None]); u,_,vt=np.linalg.svd(H); d=np.sign(np.linalg.det(np.einsum('nji,nkj->nik',vt,u))); vt[:,2]*=d[:,None]; R=np.einsum('nji,nkj->nik',vt,u); base=(A[f][nn]*W_[...,None]).sum(1); b0=(C0[nn]*W_[...,None]).sum(1); out[f,li]=base+np.einsum('nij,nj->ni',R,co[li]-b0)
            return out
        bmesh.ops.delete(bm,geom=[bm.verts[i] for i in li],context='VERTS'); bm.to_mesh(o.data); print(o.name,'loose trim verts',len(li),'pieces',k_-1)
    bm.free()
    M=o.matrix_world; z=np.array([(M@v.co)[:] for v in o.data.vertices])
    if grow: 
        no=np.array([(M.to_3x3()@v.normal)[:] for v in o.data.vertices]); z2=z+no*(grow(z)[:,None]); Mi=M.inverted(); [setattr(v,'co',Mi@Vector(q)) for v,q in zip(o.data.vertices,z2.tolist())]
    g=o.vertex_groups.new(name='pin'); w=pin(z); [g.add([i],float(x),'REPLACE') for i,x in enumerate(w) if x>0]
    c=o.modifiers.new('cloth','CLOTH'); k=[m.name for m in o.modifiers].index('cloth'); a=[m.type for m in o.modifiers].index('ARMATURE'); o.modifiers.move(k,a+1); q=c.settings
    q.quality=quality; q.mass=mass; q.tension_stiffness=q.compression_stiffness=tens; q.shear_stiffness=tens*.4; q.bending_stiffness=bend; q.tension_damping=q.compression_damping=8; q.shear_damping=6; q.bending_damping=.6; q.air_damping=1.2; q.vertex_group_mass='pin'; q.pin_stiffness=hold; q.shrink_min=-ease
    y=c.collision_settings; y.use_collision=True; y.collision_quality=int(os.environ.get('CQ','4')); y.distance_min=coll; y.use_self_collision=False; y.impulse_clamp=0; c.point_cache.frame_start=1; c.point_cache.frame_end=T
    ix=np.where(w>=1)[0]; DBG=[]
    fr=[]
    for f in range(1,T+1):
        s.frame_set(f); fr.append(evalv(o))
        if os.environ.get('DBG') and f in(1,2,5,20,26,30,40,60,T):
            R0_=arm.matrix_world@arm.data.bones['spine_01'].matrix_local; D_=np.array(arm.matrix_world@arm.pose.bones['spine_01'].matrix@R0_.inverted()); tg=np.c_[z[ix],np.ones(len(ix))]@D_.T[:,:3]; aw=np.array([(o.matrix_world@Vector(q.tolist()))[:] for q in fr[-1][ix]]); DBG.append((f,round(float(np.linalg.norm(aw-tg,axis=1).mean()),3)))
    print('PIN drift',DBG)
    A=np.array(fr)
    if loose is not None: A=loose(A)
    A=gf(A,.55,axis=0,mode='nearest').astype(np.float32)
    step=np.linalg.norm(np.diff(A[26:],axis=0),axis=2); print(f'SIM {o.name} verts {A.shape[1]} {time.time()-t0:.0f}s  max step {step.max()*100:.1f} cm  finite {np.isfinite(A).all()}',flush=True)
    if 'trousers' in o.name:      # a leg that the collision pulled in or tore goes back to the skin-following shape, band by band
        from legcheck import mend
        c.show_viewport=False; K_=[]
        for f in range(1,T+1): s.frame_set(f); K_.append(evalv(o))
        A=mend(A,np.array(K_))
    o.modifiers.remove(c); dv=[]; ok_=big if loose is not None else slice(None)
    for f in np.linspace(30,T,9).astype(int): s.frame_set(int(f)); e_=evalv(o); dv.append(np.linalg.norm(A[f-1][ok_]-e_,axis=1))
    dv=np.array(dv); print(f'FIT {o.name} from skin-following pose, cm: 95% {np.percentile(dv,95)*100:.1f}  max {dv.max()*100:.1f}  by frame {(np.percentile(dv,99,axis=1)*100).round(1).tolist()}',flush=True)
    arm_m=next(m for m in o.modifiers if m.type=='ARMATURE'); o.modifiers.remove(arm_m); 
    if full is not None:
        ms=[(m.type,m.name) for m in o.modifiers]; o.data=full
    p=ED+f'sim_{shot}_{o.name}.pc2'; pc2(p,A,1); cache(o,p,1,True); res[o.name]=A; collide(o,.0025); return A
J=lambda n:np.array(arm.matrix_world@arm.data.bones[n].head_local); sh,pel,nk=J('upperarm_l'),J('pelvis'),J('neck_01'); ramp=lambda a,b,x:np.clip((x-a)/(b-a),0,1)
zt=np.array([(tr.matrix_world@v.co).z for v in tr.data.vertices]); zw=zt.max()
which=os.environ.get('ONLY','tsv'); LIM=dict()
HD=float(os.environ.get('HOLD','9')); QL=int(os.environ.get('QL','8'))      # hard knee bends: INNER=.045 CQ=8 QL=16 HOLD=16
if 't' in which: sim(tr,lambda z:np.where(z[:,2]>zw-.035,1,np.maximum(.16,ramp(zw-.10,zw-.035,z[:,2])*.35)),.03,quality=QL,hold=HD,mass=.32,bend=1.2,coll=.004,grow=lambda z:.004*ramp(zw-.1,zw-.4,z[:,2]))
if 's' in which: sim(shirt,lambda z:np.where((z[:,2]>sh[2]-.01)&(np.abs(z[:,0])<sh[0]),1,np.where(np.abs(z[:,0])>=sh[0],.8,.25+.45*ramp(sh[2]-.38,sh[2]-.12,z[:,2]))),.02,hold=45.,mass=.18,bend=.35,coll=.003,grow=lambda z:.004+.007*ramp(sh[2]-.05,sh[2]-.35,z[:,2]))
if 'v' in which: sim(vest,lambda z:np.where(z[:,2]>sh[2]+.005,1,.12),.0,hold=8.,mass=.25,bend=1.0,coll=.004)
if which!='tsv' and os.path.exists(ED+f'cl_{shot}_{nm}.npz'): old=np.load(ED+f'cl_{shot}_{nm}.npz'); res={**{k:old[k] for k in old.files if k!='DRIFT'},**res}      # ONLY=t: new trousers, the rest stays
np.savez(ED+f'cl_{shot}_{nm}.npz',DRIFT=DRIFT,**res); print('SAVED cloth',shot,nm,flush=True)
if os.environ.get('DBG'): sys.exit()
# quick look
gm=bpy.data.materials.new('grey'); gm.use_nodes=True; next(n for n in gm.node_tree.nodes if n.type=='BSDF_PRINCIPLED').inputs['Base Color'].default_value=(.4,.4,.42,1); body.data.materials.clear(); body.data.materials.append(gm)
[setattr(o,'hide_viewport',False) for o in allo]; col.hide_render=True; w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; bg=next(n for n in w.node_tree.nodes if n.type=='BACKGROUND'); bg.inputs[0].default_value=(.55,.6,.68,1); bg.inputs[1].default_value=.55
l=bpy.data.lights.new('k','SUN'); l.energy=4; l.angle=.05; lo=bpy.data.objects.new('k',l); s.collection.objects.link(lo); lo.rotation_euler=(.75,.35,.3)
s.render.engine='CYCLES'; s.cycles.samples=10; s.cycles.use_denoising=True; s.render.resolution_x,s.render.resolution_y=360,640; s.render.threads_mode='FIXED'; s.render.threads=1; s.render.use_persistent_data=True; s.view_settings.view_transform='AgX'; cd=bpy.data.cameras.new('c'); cam=bpy.data.objects.new('c',cd); s.collection.objects.link(cam); s.camera=cam; cd.lens=62
az=float(os.environ.get('AZ','-60'))*math.pi/180
for q,f in enumerate(np.linspace(42 if T>60 else T*.5,T,5).astype(int)):
    s.frame_set(int(f)); p=PO[f-1][names.index('pelvis')][:3,3]; loc=Vector((p[0]+3.6*math.cos(az),p[1]+3.6*math.sin(az),p[2]+.25)); cam.location=loc; cam.rotation_euler=(Vector((p[0],p[1],p[2]-.03))-loc).to_track_quat('-Z','Y').to_euler(); s.render.filepath=ED+f'cl_{shot}_{nm}_{q}.png'; bpy.ops.render.render(write_still=True)
