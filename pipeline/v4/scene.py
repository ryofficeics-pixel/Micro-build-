"""scene.py episode_dir SHOT : builds one shot from the episode's stage.py (cast, props, faces) -> $MB_V2_WORK/v4/epNNN/w<SHOT>.blend
stage.py: SHOTS={SHOT:dict(N, who=[names], src='v3'|None, take=<perf name>, bounce=(loc,at,power))}, set_(ns), faces(ns,shot).  Motion: act.py, cloth: cloth.py"""
import os,sys,runpy; W=os.environ['MB_V2_WORK']+'/'; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.path.join(os.path.dirname(H),d) for d in('v3','v2')]
from motion import *; from gear import img,nt,lin,PH,setmat,fabric
import random
epd,shot=sys.argv[-2:]; EP='ep'+epd.rstrip('/')[-3:]; ED=W+f'v4/{EP}/'; ST=runpy.run_path(epd+'/stage.py'); C_=ST['SHOTS'][shot]; N=C_['N']; PRE=40; T=N+PRE; F0=1-PRE; QK=os.environ.get('QUICK'); OUT=ED+('qcache/' if QK else 'cache/'); os.makedirs(OUT,exist_ok=True)
SRC=W+'v3/' if C_.get('src')=='v3' else ED; TAKE=C_.get('take',shot); PF=np.load(SRC+f'perf_{TAKE}.npz',allow_pickle=True) if not C_.get('cast') else {}
# cast={name:('ep007:R' or 'v3:B',(x,y,z,turn deg),first frame)}: reuse any solved take, moved, turned about its own start point and time-shifted. x,y = where the pelvis stands on frame 1
CAST={}
def fill(A):
    """a reused take shorter than the scene eases to a stop and plays back through itself instead of freezing"""
    n=len(A)
    if n>=T: return A[:T]
    i=np.arange(T+24); v=np.abs((i+n-1)%(2*n-2)-(n-1)).astype(float); k=np.exp(-.5*(np.arange(-12,13)/4.5)**2); k/=k.sum(); w=np.convolve(np.pad(v,(12,0),mode='reflect',reflect_type='odd'),k,'valid')[:T]; w[:n-14]=np.arange(n-14); w=np.clip(w,0,n-1); j=np.minimum(w.astype(int),n-2); q=(w-j).reshape(-1,*[1]*(A.ndim-1)); return A[j]*(1-q)+A[j+1]*q
for nm_,(tk_,mv_,o_,*pin_) in C_.get('cast',{}).items():      # 4th value 'grip': the point between his fists stays (nearly) still, the body swings below it
    d_,k_=tk_.split(':'); d_=W+('v3/' if d_=='v3' else f'v4/{d_}/'); q_=np.load(d_+f'perf_{k_}.npz',allow_pickle=True); P_=q_[nm_+'_pose'].astype(float)[o_:]; P_=fill(P_); nn_=list(q_[nm_+'_names']); c_=P_[PRE,nn_.index('pelvis'),:3,3].copy(); a_=math.radians(mv_[3]); G_=np.eye(4); G_[:3,:3]=[[math.cos(a_),-math.sin(a_),0],[math.sin(a_),math.cos(a_),0],[0,0,1]]; c_[2]=0
    if len(mv_)>4: b_=math.radians(mv_[4]); G_[:3,:3]=np.array([[math.cos(b_),0,-math.sin(b_)],[0,1,0],[math.sin(b_),0,math.cos(b_)]])@G_[:3,:3]      # 5th value: uphill tilt along +x
    G_[:3,3]=np.array([mv_[0],mv_[1],mv_[2]])-G_[:3,:3]@c_
    P_=np.array([[M if n_.lower()=='root' else G_@M for n_,M in zip(nn_,F_)] for F_ in P_]); of_=np.zeros((T,3))
    if pin_: g_=lambda k:P_[:,nn_.index(k),:3,3]; m_=sum(.4*g_('hand_'+q)+.6*g_('middle_01_'+q) for q in 'lr')/2; m_[:26]=m_[26]; of_=-(m_-m_[PRE:].mean(0))*.95
    for i_,n_ in enumerate(nn_): P_[:,i_,:3,3]+=of_*(n_.lower()!='root')
    cy_=C_.get('carry',{}).get(nm_); MV_=None      # carry={name: fn(frame)->(dx,dy,dz,turn rad about the world z axis)}: moved along by something (after everything else)
    if cy_:
        MV_=np.zeros((T,4,4))
        for i_ in range(T):
            q_=cy_(F0+i_)
            if len(np.shape(q_))==2: MV_[i_]=np.array(q_); continue      # a full 4x4 is also accepted
            x_,y_,z_,r_=q_; MV_[i_]=[[math.cos(r_),-math.sin(r_),0,x_],[math.sin(r_),math.cos(r_),0,y_],[0,0,1,z_],[0,0,0,1]]
        for i_,n_ in enumerate(nn_):
            if n_.lower()!='root': P_[:,i_]=MV_@P_[:,i_]
        PF[nm_+'_pose']=P_
    PF[nm_+'_names']=np.array(nn_); PF[nm_+'_pose']=P_; CAST[nm_]=(d_+f'cl_{k_}_{nm_}.npz',G_,o_,of_,MV_)
rng=np.random.default_rng(7); random.seed(7)
bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; s.render.fps=30; s.frame_start,s.frame_end=1,N; col=s.collection
def append(path,filt=lambda n:True):
    with bpy.data.libraries.load(path) as (a,b): b.objects=[n for n in a.objects if filt(n)]
    r=[o for o in b.objects if o]; [col.objects.link(o) for o in r if o.name not in col.objects]; return r
def smooth(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
# ---------- set
H=0
def lay(o,x,y,z,rz,sc=25):
    o.parent=None; o.matrix_world=Matrix.Identity(4); bpy.context.view_layer.update()
    M=Matrix.Rotation(rz,4,'Z')@Matrix.Rotation(math.radians(90),4,'Y')@Matrix.Scale(sc,4); bb=[M@Vector(c) for c in o.bound_box]; mn=[min(b[i] for b in bb) for i in(0,1,2)]; mx=[max(b[i] for b in bb) for i in(0,1,2)]
    return M,mn,mx
books=append(PH+'decorative_book_set_01/decorative_book_set_01.blend',lambda n:n.startswith('book_')); books=[b for b in books if b.type=='MESH']; 
hc=sorted([b for b in books if .02<b.dimensions.x<.06 and b.dimensions.z>.2],key=lambda b:b.name); random.shuffle(hc); print('books',len(books),len(hc))
def stack(objs,x_edge,side,top,yc):
    z=top
    for i,o in enumerate(objs):
        rz=random.uniform(-.05,.05) if i else 0; M,mn,mx=lay(o,0,0,0,rz); j=0 if i==0 else random.uniform(0,.22)
        dx=(x_edge+j-mn[0]) if side>0 else (x_edge-j-mx[0]); dy=yc+(random.uniform(-.12,.12) if i else 0)-(mn[1]+mx[1])/2; o.matrix_world=Matrix.Translation((dx,dy,z-mx[2]))@M; z-=mx[2]-mn[2]
    return z
TOP=C_.get('top',ST.get('TOP',-.004)); BK=ST['BOOKS']   # [(book name, edge x, side, y)] stacked piles, first = top
zs=[]
for names_,ex,sd,yc in BK: zs.append(stack([next(b for b in books if b.name==n_ or b.name.endswith(n_)) for n_ in names_],ex,sd,TOP,yc))
zb=min(zs) if zs else ST['DESK_Z']; print('desk',zb); inuse={n_ for q in BK for n_ in q[0]}; hc=[b for b in hc if not any(b.name.endswith(n_) for n_ in inuse)]
used=set(hc[10:20])|{b for b in books if any(b.name.endswith(n_) for n_ in inuse)}
def upright(objs,x,y,rz=0):
    for o in objs:
        o.parent=None; o.matrix_world=Matrix.Identity(4); bpy.context.view_layer.update(); bb=[Vector(c)*25 for c in o.bound_box]; w=max(b.x for b in bb)-min(b.x for b in bb)
        o.matrix_world=Matrix.Translation((x-min(b.x for b in bb),y,zb-min(b.z for b in bb)))@Matrix.Scale(25,4); x+=w+.01
upright(hc[10:20],1.2,13.5)
for b in books:
    if b not in used: bpy.data.objects.remove(b)
me=bpy.data.meshes.new('desk'); me.from_pydata([(-45,-30,zb),(45,-30,zb),(45,24,zb),(-45,24,zb),(-45,-30,zb-1.2),(45,-30,zb-1.2)],[],[(0,1,2,3),(4,5,1,0)]); desk=bpy.data.objects.new('desk',me); col.objects.link(desk)
m,t,p=nt('desk'); n=t.nodes.new; L=t.links.new; tc=n('ShaderNodeTexCoord'); mp=n('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1/22,)*3; L(tc.outputs['Object'],mp.inputs[0])
for f,nc in(('Diffuse',0),('Rough',1),('nor_gl',1)):
    i=n('ShaderNodeTexImage'); i.image=img(PH+f'wood_table_worn/{f}.jpg',bool(nc)); L(mp.outputs[0],i.inputs[0])
    if f=='Diffuse': L(i.outputs[0],p.inputs['Base Color'])
    elif f=='Rough': L(i.outputs[0],p.inputs['Roughness'])
    else: q=n('ShaderNodeNormalMap'); q.inputs[0].default_value=1; L(i.outputs[0],q.inputs[1]); L(q.outputs[0],p.inputs['Normal'])
setmat(desk,m)
def place(o,x,y,rx=0,ry=0,rz=0,sc=25,z=None):
    o.parent=None; M=Matrix.Rotation(rz,4,'Z')@Matrix.Rotation(ry,4,'Y')@Matrix.Rotation(rx,4,'X')@Matrix.Scale(sc,4); o.matrix_world=Matrix.Identity(4); bb=[M@Vector(c) for c in o.bound_box]; c=[(min(b[i] for b in bb)+max(b[i] for b in bb))/2 for i in(0,1)]
    o.matrix_world=Matrix.Translation((x-c[0],y-c[1],(zb if z is None else z)-min(b.z for b in bb)))@M
st={o.name.replace('stationery_supplies_',''):o for o in append(PH+'stationery_supplies/stationery_supplies.blend') if o.type=='MESH'}
place(st['pencil_new_a'],1.2,-3.6,rz=.35); place(st['pencil_used'],-1.6,-5.0,rz=-.5); place(st['eraser'],-.5,-3.0,rz=.6); place(st['pen_fancy'],2.6,-6.6,rz=.9); place(st['pencilcup'],16,9)
for i,k in enumerate(('pencil_new_b','pen_blue','pencil_old','pen_red')): place(st[k],16+[.3,-.4,.35,-.2][i],9+[.3,.2,-.35,-.3][i],ry=-math.pi/2+[.12,-.14,.1,-.08][i],rz=i*1.3,z=zb+.3)
tp=[o for o in append(PH+'measuring_tape_01/measuring_tape_01.blend') if o.type=='MESH'][0]; place(tp,-7.2,-4.6,rz=.7)
ts={o.name.replace('tea_set_01_',''):o for o in append(PH+'tea_set_01/tea_set_01.blend') if o.type=='MESH'}
CX,CY=5.0,-5.6
place(ts['saucer_circular_03'],CX,CY); place(ts['cup_small_01'],CX,CY,rz=-.6,z=zb+.22)
for k,o in ts.items():
    if k not in('saucer_circular_03','cup_small_01'): bpy.data.objects.remove(o)
pp=[o for o in append(PH+'potted_plant_04/potted_plant_04.blend') if o.type=='MESH']
for o in pp: o.parent=None; o.matrix_world=Matrix.Translation((-12.5,9,zb))@Matrix.Scale(34,4)
me=bpy.data.meshes.new('tea'); me.from_pydata([(CX+1.2*math.cos(a),CY+1.2*math.sin(a),zb+1.40) for a in np.linspace(0,6.283,48,endpoint=False)],[],[list(range(48))]); tea=bpy.data.objects.new('tea',me); col.objects.link(tea); m,t,p=nt('tea'); p.inputs['Base Color'].default_value=(.09,.025,.006,1); p.inputs['Roughness'].default_value=.02; setmat(tea,m)
def grid_mesh(name,V,nx,ny,arc=None):
    me=bpy.data.meshes.new(name); me.from_pydata(V.tolist(),[],[(a*ny+b,(a+1)*ny+b,(a+1)*ny+b+1,a*ny+b+1) for a in range(nx-1) for b in range(ny-1)]); o=bpy.data.objects.new(name,me); col.objects.link(o); [setattr(p,'use_smooth',True) for p in me.polygons]; at=me.attributes.new('sheet','FLOAT_VECTOR','POINT'); q=V.copy(); q[:,2]=0
    if arc is not None: q[:,1]=np.tile(arc,nx)
    at.data.foreach_set('vector',q.astype(np.float32).ravel()); return o
FP=.07; FD=.2    # pleat half-pitch / depth (scene m) = 4 mm x 8 mm real
# ---------- people
def load(name):
    append(S+f'v3/{name}.d.blend',lambda n:n==name or n.startswith(name+'.')); bpy.context.view_layer.update(); nm=list(PF[name+'_names']); po=[{n:M for n,M in zip(nm,F)} for F in PF[name+'_pose'].astype(float)]; return bpy.data.objects[name],po
def clothes(name):
    """simulated garments: vertex caches from cloth3.py, moved back into the shot"""
    cp_,G_,o_,of_,MV_=CAST.get(name,(SRC+f'cl_{TAKE}_{name}.npz',None,0,None,None)); C=np.load(cp_); D=C['DRIFT']
    for k in C.files:
        if k=='DRIFT': continue
        o=bpy.data.objects[k]; Mi=np.array(o.matrix_world.inverted())[:3,:3]; A=C[k]+(D@Mi.T)[:,None]
        if G_ is not None:
            Mw=np.array(o.matrix_world); A=((A@Mw[:3,:3].T+Mw[:3,3])@G_[:3,:3].T+G_[:3,3]-Mw[:3,3])@Mi.T; A=A[o_:]; A=fill(A)+(of_@Mi.T)[:,None]
            if MV_ is not None: A=(np.einsum('fij,fvj->fvi',MV_[:,:3,:3],A@Mw[:3,:3].T+Mw[:3,3])+MV_[:,None,:3,3]-Mw[:3,3])@Mi.T
        o.shape_key_clear() if o.data.shape_keys else None
        for m in list(o.modifiers):
            if m.type in('ARMATURE','CLOTH','COLLISION','MESH_CACHE'): o.modifiers.remove(m)
        p=OUT+f'{shot}_{k}.pc2'; pc2(p,A.astype(np.float32),F0); cache(o,p,F0,True)
        if 'polo' in k:
            # sleeves: any cloth point that ends up inside the arm is lifted just outside it
            g_=o.vertex_groups; ua={x.index for x in g_ if x.name.startswith(('upperarm','lowerarm'))}; sl=g_.new(name='sleeve'); ix=[v.index for v in o.data.vertices if sum(q.weight for q in v.groups if q.group in ua)>.6]; sl.add(ix,1.,'REPLACE'); w_=o.modifiers.new('sleeve','SHRINKWRAP'); w_.target=bpy.data.objects[name+'.body']; w_.wrap_method='NEAREST_SURFACEPOINT'; w_.wrap_mode='OUTSIDE'; w_.offset=.004; w_.vertex_group='sleeve'; print('sleeve',name,len(ix))
            so=o.modifiers.new('so','SOLIDIFY'); so.thickness=.0018; so.offset=1
        if 'trousers' in k:
            so=o.modifiers.new('so','SOLIDIFY'); so.thickness=.002; so.offset=1
def face(name,keys):
    """keys: {unit:[(frame,val)]} on every mesh carrying the unit"""
    for o in bpy.data.objects:
        if not o.name.startswith(name+'.') or o.type!='MESH' or not o.data.shape_keys: continue
        kb=o.data.shape_keys.key_blocks
        for u,ks in keys.items():
            for v in ([u] if u in kb else [u+'Left',u+'Right']):
                if v in kb:
                    for f,x in ks: kb[v].value=x; kb[v].keyframe_insert('value',frame=f)
def eyes(name,keys):
    o=bpy.data.objects[name+'.high-poly']
    if not o.data.shape_keys: o.shape_key_add(name='Basis')
    bas=[v.co.copy() for v in o.data.shape_keys.key_blocks[0].data]; W=o.matrix_world; wp=[W@v for v in bas]; A=np.array([tuple(v) for v in wp]); Wi=W.inverted()
    for nme,ax in(('gx',(0,0,1)),('gy',(1,0,0))):
        k=o.shape_key_add(name=nme); k.slider_min=-2; k.slider_max=2
        for sg in(1,-1):
            ix=np.where(A[:,0]*sg>0)[0]; c=Vector(((A[ix].max(0)+A[ix].min(0))/2).tolist()); r=(A[ix,0].max()-A[ix,0].min())/2; c.y=A[ix,1].min()+r; R=Matrix.Rotation(math.radians(12),4,ax)
            for i in ix: k.data[i].co=Wi@(c+R@(wp[i]-c))
        for f,x in keys[nme]: k.value=x; k.keyframe_insert('value',frame=f)
def blink(fs): 
    r=[]
    for f in fs: r+=[(f-2,0),(f,1),(f+1,1),(f+5,0)]
    return r
def breathe(name): pass
def hairmat(name,mel,red):
    m=bpy.data.materials.new(name); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); h=t.nodes.new('ShaderNodeBsdfHairPrincipled'); h.parametrization='MELANIN'; h.inputs['Melanin'].default_value=mel; h.inputs['Melanin Redness'].default_value=red; h.inputs['Roughness'].default_value=.32; h.inputs['Radial Roughness'].default_value=.4; h.inputs['Random Color'].default_value=.25; h.inputs['Random Roughness'].default_value=.2; o=t.nodes.new('ShaderNodeOutputMaterial'); t.links.new(h.outputs[0],o.inputs[0]); return m
def wind_fn(gain,phase):
    def w(f,X):
        t=f/30.; g=gain*(.55+.45*math.sin(t*2.3+phase)+.35*math.sin(t*3.7+phase*2)); q=X*5.
        return np.stack([-g*1.0+.35*gain*np.sin(q[...,2]*1.7+t*3.1),-g*.55+.35*gain*np.sin(q[...,0]*2.1+t*3.6),.25*gain*np.sin(q[...,1]*1.9+t*2.7)],-1)
    return w
def hair(name,poses,arm,gain,ph):
    hat=bpy.data.objects[name+'.hat']; A,B,Hh,z0,cy,ez,hw,hl=(hat[k] for k in('A','B','H','z0','cy','ez','hw','hl'))
    R0={b.name:np.array(arm.matrix_world@b.matrix_local) for b in arm.data.bones}; dl=lambda W,b:W[b]@np.linalg.inv(R0[b]); heads=[dl(W,'head') for W in poses]
    nk=R0['neck_01'][:3,3]; sh=R0['upperarm_l'][:3,3]
    loc=[('head',(0,cy,ez+.02),(hw+.002,hl-.004,.13)),('head',(0,cy-.02,ez-.06),(hw*.80,hl*.78,.075)),('neck_01',tuple(nk+[0,-.005,.03]),(.058,.062,.09)),('spine_03',(0,nk[1]+.01,sh[2]-.06),(abs(sh[0])*.95,.115,.13))]
    cols=[[((dl(W,b)@np.array([*c,1]))[:3],np.array(r)) for b,c,r in loc] for W in poses]
    roots=[];dirs=[];ln=[];st=[];tags=[]
    def add(p,d,l,k,tag): roots.append(p);dirs.append(d);ln.append(l);st.append(k);tags.append(tag)
    rim=lambda th,rz,sc=.985:(( hw*sc)*math.sin(th),cy-(hl*sc)*math.cos(th),z0+rz)
    if name=='Luna':
        for i in range(64):    # low ponytail
            a=rng.uniform(0,6.28); r=.014*math.sqrt(rng.uniform()); add((r*math.cos(a),cy+hl+.012,ez-.035+r*math.sin(a)),(.35*r/.014*math.cos(a),1.0,-.25+.3*math.sin(a)),rng.uniform(.20,.25),.010,0)
        for i in range(34):    # face-framing locks at the temples
            sg=1 if i%2 else -1; th=sg*rng.uniform(1.02,1.42); add(rim(th,rng.uniform(-.012,.0),1.0),(sg*.40,-.30,-1),rng.uniform(.09,.17),.022,1)
        for i in range(30):    # fringe
            th=rng.uniform(-.85,.70); add(rim(th,.004,1.0),(.75+.2*rng.normal(),-.55,-.72),rng.uniform(.045,.075),.05,2)
        for i in range(36):    # flyaways, nape
            th=math.pi+rng.uniform(-1.3,1.3); add(rim(th,-.02),(math.sin(th)*.6,-math.cos(th)*.6,-.9),rng.uniform(.05,.13),.012,3)
        mel,red,rad=.80,.62,.00020
    else:
        for i in range(80):
            th=rng.uniform(1.25,2*math.pi-1.25); add(rim(th,rng.uniform(-.045,-.005)-(.0),1.0),(math.sin(th)*.65,-math.cos(th)*.65,-.75),rng.uniform(.022,.045),.42,1)
        for i in range(34):
            th=rng.uniform(-1.0,1.0); add(rim(th,.004,1.0),(math.sin(th)*.4+.35,-.75,-.6),rng.uniform(.025,.042),.4,2)
        mel,red,rad=.88,.5,.00019
    hs=Hair(np.array(roots),np.array(dirs,float),np.array(ln),np.array(st)); G=hs.run(heads,cols,wind_fn(gain,ph)); tags=np.array(tags); print(name,'hair sim',G.shape,'tip travel',float(np.abs(np.diff(G[:,:,-1],axis=0)).max()),np.isfinite(G).all())
    # bangs etc. keep neighbouring guides adjacent for lock interpolation
    parts=[]
    for tg in sorted(set(tags.tolist())):
        ix=np.where(tags==tg)[0]; n,sp_,cl,fz={0:(60,.0055,.35,.004),1:(26,.0045,.55,.004),2:(24,.006,.45,.003),3:(9,.006,.1,.006)}[tg]; parts.append(children(G[:,ix],n if name=='Luna' else 34,sp_,cl,fz,rng))
    A_=np.concatenate(parts,1); print('strands',A_.shape); o=strands_object(name+'.strands',A_,F0,OUT+f'{shot}_{name}_hair.pc2',hairmat(name+'.hairbsdf',mel,red),rad)
    # hair groomed on the scalp: strands traced over the cap surface, held by the hat / tie
    h=next(o for o in bpy.data.objects if o.name.startswith(name+('.ponytail' if name=='Luna' else '.short')))
    import bmesh; from mathutils.bvhtree import BVHTree
    bm=bmesh.new(); bm.from_mesh(h.data); bm.transform(h.matrix_world); bm.normal_update(); bm.verts.ensure_lookup_table(); seen=set(); kill=[]
    for v in bm.verts:
        if v.index in seen: continue
        st_=[v]; isl=[]; seen.add(v.index)
        while st_:
            q=st_.pop(); isl.append(q)
            for e_ in q.link_edges:
                w_=e_.other_vert(q)
                if w_.index not in seen: seen.add(w_.index); st_.append(w_)
        ys=[q.co.y for q in isl]
        if name=='Luna' and max(ys)>cy+hl+.012 and sum(ys)/len(ys)>cy+.55*hl: kill+=isl
    print(name,'cap verts',len(bm.verts),'pony cards cut',len(kill)); ki={v.index for v in kill}
    if kill: 
        import bmesh as _b
        bm2=_b.new(); bm2.from_mesh(h.data); bm2.verts.ensure_lookup_table(); _b.ops.delete(bm2,geom=[bm2.verts[i] for i in ki],context='VERTS'); 
        if h.data.shape_keys: h.shape_key_clear()
        bm2.to_mesh(h.data); bm2.free(); bmesh.ops.delete(bm,geom=kill,context='VERTS')
    bm.faces.ensure_lookup_table(); body=bpy.data.objects[name+'.body']; T_=BVHTree.FromBMesh(bm); fs=[f for f in bm.faces if f.calc_center_median().z<z0+.03]; ar=np.array([f.calc_area() for f in fs]); nst=5200 if name=='Luna' else 5200; pick=rng.choice(len(fs),nst,p=ar/ar.sum()); hc_=Vector((0,cy,ez+.02)); tgt=Vector((0,cy+hl+.008,ez-.03)); S_=[]; K=13
    for i in pick:
        vs=[v.co for v in fs[i].verts]; w_=rng.dirichlet(np.ones(len(vs))); p_=sum((v*float(k_) for v,k_ in zip(vs,w_)),Vector()); L_=float(rng.uniform(.05,.10) if name=='Luna' else rng.uniform(.014,.028)); line=[]; lift=float(rng.uniform(.0004,.0028)); off=Vector(rng.normal(size=3)*.12)
        for k_ in range(K):
            r_=T_.find_nearest(p_)
            if r_[0] is None: break
            nn=(r_[0]-hc_).normalized(); q=r_[0]+nn*(lift*(1 if name=='Luna' else .4+2.4*k_/K)); line.append(q); 
            d_=((tgt-q).normalized() if name=='Luna' else Vector((0,.45,-.9)))+off*.5; d_=(d_-nn*d_.dot(nn)).normalized(); p_=q+d_*(L_/K)
        if len(line)==K: S_.append([tuple(q) for q in line])
    S_=np.array(S_); D=np.array(heads); CA=np.einsum('fij,nkj->fnki',D[:,:3,:3],S_)+D[:,None,None,:3,3]; print(name,'groomed',CA.shape)
    strands_object(name+'.groom',CA,F0,OUT+f'{shot}_{name}_groom.pc2',hairmat(name+'.groombsdf',mel,red),rad*.95); bm.free()
people={}; W1=lambda *a:list(a); GAIN=dict(Bob=(1.1,.3),Luna=(1.2,1.)); objs={}
for n_ in ([] if QK else C_['who']): a_,p_=load(n_); people[n_]=(a_,p_,*GAIN[n_])
ST['set_'](globals())
if QK:      # stand-ins as big as the people, to judge props and cameras
    for n_ in C_['who']:
        for nm_,r_,z0_,z1_,c_ in(('b',.30,-.95,.45,(.05,.25,.08) if n_=='Bob' else (.05,.10,.35)),('h',.20,.45,.85,(.75,.5,.02) if n_=='Bob' else (.85,.85,.85))):
            q_=PF[n_+'_pose']; i_=list(PF[n_+'_names']).index('pelvis'); bpy.ops.mesh.primitive_cylinder_add(radius=r_,depth=z1_-z0_); o_=bpy.context.object; o_.name=n_+nm_; m_,t_,p_=nt(n_+nm_); p_.inputs['Base Color'].default_value=(*c_,1); o_.data.materials.append(m_)
            for f_ in range(0,T,6): o_.location=Vector(q_[f_,i_,:3,3])+Vector((0,0,(z0_+z1_)/2)); o_.keyframe_insert('location',frame=F0+f_)
else: ST['faces'](globals(),shot)
bpy.context.view_layer.update()
for o in list(bpy.data.objects):
    if o.name.startswith('book_') and o.matrix_world.to_scale().x<5: print('rm',o.name); bpy.data.objects.remove(o)
for n,(a,po,g,ph) in people.items(): hair(n,po,a,g,ph)
for n,(a,po,g,ph) in people.items(): apply(a,po,F0)
[clothes(n) for n in people]
for n in people:
    old_=n=='Luna' and bool(C_.get('close'))  # Luna keeps her first skin look
    t_=bpy.data.materials[n+'.skin'].node_tree
    for x in t_.nodes:
        if x.type=='HUE_SAT' and not old_: x.inputs['Saturation'].default_value=.86; x.inputs['Value'].default_value=.90
        if x.type=='BSDF_PRINCIPLED' and not old_: x.inputs['Subsurface Weight'].default_value=.30; x.inputs['Subsurface Radius'].default_value=(.007,.0032,.0018)
    # skin fully covered by clothing is not rendered
    bo=bpy.data.objects[n+'.body']; ar=people[n][0]; J_=lambda q:ar.matrix_world@ar.data.bones[q].head_local; g_=bo.vertex_groups; idx={g_[k].index for k in ('pelvis','spine_01','spine_02','spine_03','thigh_l','thigh_r','calf_l','calf_r') if k in g_}; hid=g_.new(name='covered'); zt_=J_('spine_03').z+.02; me_=bo.data; kb_=me_.shape_keys.key_blocks[0].data if me_.shape_keys else me_.vertices
    ix_=[v.index for v in me_.vertices if (bo.matrix_world@kb_[v.index].co).z<zt_ and (bo.matrix_world@kb_[v.index].co).z>J_('foot_l').z+.16 and sum(q.weight for q in v.groups if q.group in idx)>.93]; hid.add(ix_,1.,'REPLACE'); mk_=bo.modifiers.new('covered','MASK'); mk_.vertex_group='covered'; mk_.invert_vertex_group=True; bo.modifiers.move(len(bo.modifiers)-1,1); print('covered',n,len(ix_))
for o in bpy.data.objects: 
    if o.animation_data and o.animation_data.action: pass
# ---------- dust motes: advected by the same breeze
nd=260; box=np.array([[-3.5,4.5],[-3.2,3],[-1,3.2]]); q=box[:,0]+rng.uniform(size=(nd,3))*(box[:,1]-box[:,0]); sz=.0022+rng.uniform(size=nd)**3*.0045; v0=rng.normal(size=(nd,3))*.08+np.array([-.10,-.05,.02]); ph=rng.uniform(0,6.28,(nd,3))
ico=np.array([(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)],float); fc=[(0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5)]; fr=[]
for f in range(T): t=f/30; c=q+v0*t+.05*np.sin(ph+t*1.7); fr.append((c[:,None]+ico[None]*sz[:,None,None]).reshape(-1,3))
me=bpy.data.meshes.new('dust'); me.from_pydata(fr[0].tolist(),[],[tuple(i*6+k for k in t_) for i in range(nd) for t_ in fc]); d=bpy.data.objects.new('dust',me); col.objects.link(d); m,t,p=nt('dust'); p.inputs['Base Color'].default_value=(.9,.8,.65,1); p.inputs['Emission Color'].default_value=(1,.75,.45,1); p.inputs['Emission Strength'].default_value=.6; setmat(d,m); pc2(OUT+f'{shot}_dust.pc2',fr,F0); cache(d,OUT+f'{shot}_dust.pc2',F0)
# ---------- light
w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; t=w.node_tree; n=t.nodes.new; L=t.links.new; e=n('ShaderNodeTexEnvironment'); e.image=img(PH+'artist_workshop.hdr'); bg=next(x for x in t.nodes if x.type=='BACKGROUND'); tc=n('ShaderNodeTexCoord'); mp=n('ShaderNodeMapping'); mp.inputs['Rotation'].default_value=(0,0,math.radians(WROT:=float(os.environ.get('WROT','240')))); L(tc.outputs['Generated'],mp.inputs[0]); L(mp.outputs[0],e.inputs[0]); mx=n('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; mx.inputs[7].default_value=(1,.80,.60,1); L(e.outputs[0],mx.inputs[6]); L(mx.outputs[2],bg.inputs[0]); bg.inputs[1].default_value=.8
l=bpy.data.lights.new('sun','SUN'); l.energy=6.5; l.angle=math.radians(1.6); l.color=(1,.68,.42); lo=bpy.data.objects.new('sun',l); col.objects.link(lo); lo.rotation_euler=(-Vector((-.62,.78,.40))).to_track_quat('-Z','Y').to_euler()
fl=bpy.data.lights.new('bounce','AREA'); fl.size=3.2; fl.color=(1,.80,.62); fl.energy=C_['bounce'][2]; fo=bpy.data.objects.new('bounce',fl); col.objects.link(fo); fo.location=C_['bounce'][0]; fo.rotation_euler=(Vector(C_['bounce'][1])-fo.location).to_track_quat('-Z','Y').to_euler(); fo.visible_camera=False
# ---------- camera (moves come from shots.py through cam.py)
c=bpy.data.cameras.new('cam'); co=bpy.data.objects.new('cam',c); col.objects.link(co); s.camera=co; c.dof.use_dof=True; c.clip_end=500
# ---------- render
r=s.render; r.engine='CYCLES'; cy=s.cycles; cy.use_denoising=True; cy.denoiser='OPENIMAGEDENOISE'; cy.denoising_input_passes='RGB_ALBEDO_NORMAL'; cy.max_bounces=6; cy.diffuse_bounces=3; cy.glossy_bounces=3; cy.transmission_bounces=4; cy.transparent_max_bounces=24; cy.sample_clamp_indirect=6; cy.caustics_reflective=cy.caustics_refractive=False; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.03
s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; s.view_settings.exposure=.15; r.use_motion_blur=True; r.motion_blur_shutter=.45; r.use_persistent_data=True; r.resolution_x,r.resolution_y=1080,1920
import unwrap; q_=unwrap.fix(bpy); print('UNWRAP',len(q_),q_[:4]) if q_ else None
bpy.ops.wm.save_as_mainfile(filepath=ED+('q' if QK else 'w')+f'{shot}.blend'); print('SAVED',shot)

