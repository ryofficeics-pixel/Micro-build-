"""new garments: hi-vis vest cut from the shirt pattern, materials, hat, belt.  vest3.py Name -> Name.d.blend"""
import os,sys; W=os.environ['MB_V2_WORK']+'/'; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,os.path.join(os.path.dirname(H),'v2')]
import sys; 
from gear import *; import glob
V=S+'v3/'; name=sys.argv[-1]; bpy.ops.wm.open_mainfile(filepath=V+f'{name}.b.blend')
arm=bpy.data.objects[name]; O=lambda s:next(o for o in bpy.data.objects if o.name.startswith(name+'.') and s in o.name)
body,shirt,tr,boots,eye=O('body'),O('polo'),O('trousers'),O('boots'),O('high-poly'); hair=O('ponytail') if name=='Luna' else O('short0'); fem=name=='Luna'
P=dict(Luna=('#F0F1ED','#2F78AE','#1B4C70','#C9D0D3','#363E47','#51352D'),Bob=('#F0A010','#3F8A4C','#235A30','#6F6A5C','#474537','#3C2B25'))[name]
J=lambda n:arm.matrix_world@arm.data.bones[n].head_local
def vest3():
    o=shirt.copy(); o.data=shirt.data.copy(); o.name=name+'.vest'; bpy.context.collection.objects.link(o)
    if o.data.shape_keys: o.shape_key_clear()
    bm=bmesh.new(); bm.from_mesh(o.data); W=o.matrix_world.copy(); bm.transform(W); sh,nk,pel=J('upperarm_l'),J('neck_01'),J('pelvis'); ax=abs(sh.x)
    # keep only the outer shell (drops collar underside, buttons)
    seen=set(); isl=[]
    for v in bm.verts:
        if v in seen: continue
        st=[v]; seen.add(v); I=[]
        while st:
            q=st.pop(); I.append(q)
            for e in q.link_edges:
                w=e.other_vert(q)
                if w not in seen: seen.add(w); st.append(w)
        isl.append(I)
    isl.sort(key=len); [bmesh.ops.delete(bm,geom=I,context='VERTS') for I in isl[:-1]]
    bmesh.ops.subdivide_edges(bm,edges=bm.edges,cuts=1,use_grid_fill=True,smooth=.4)
    cut=lambda co,no:bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=co,plane_no=no,clear_outer=True)
    for s in(1,-1): cut((s*(ax-.012),0,sh.z),(s,0,.10))
    zn=nk.z-.015; cut((0,0,zn+.012),(0,-.35,1))                      # below the collar
    top=max(v.co.z for v in bm.verts); zb=sh.z-.17; hw=.075
    for s in(1,-1): bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(0,0,zb),plane_no=Vector((s*(top-zb),0,-hw)))
    cy=(nk.y+J('spine_03').y)/2
    kill=[f for f in bm.faces if (lambda c:c.y<cy and c.z>zb and abs(c.x)*(top-zb)<(c.z-zb)*hw)(f.calc_center_median())]; bmesh.ops.delete(bm,geom=kill,context='FACES')
    bmesh.ops.delete(bm,geom=[v for v in bm.verts if not v.link_faces],context='VERTS')
    for it in range(2 if fem else 5): bmesh.ops.smooth_vert(bm,verts=[v for v in bm.verts if not v.is_boundary],factor=.5,use_axis_x=True,use_axis_y=True,use_axis_z=True)
    for it in range(3): # clean cut edges: slide boundary verts along the boundary
        mv={v:sum((e.other_vert(v).co for e in v.link_edges if e.is_boundary),Vector())/2 for v in bm.verts if v.is_boundary and sum(e.is_boundary for e in v.link_edges)==2}
        for v,c in mv.items(): v.co=v.co.lerp(c,.5)
    bm.normal_update()
    zl=min(v.co.z for v in bm.verts)
    for v in bm.verts: k=np.clip((sh.z-.05-v.co.z)/(sh.z-.05-zl),0,1); v.co+=v.normal*(.009+.016*k)     # boxy, wider at the hem
    bm.transform(W.inverted()); bm.to_mesh(o.data); bm.free(); rest(o,W)
    for m in list(o.modifiers):
        if m.type=='SUBSURF': o.modifiers.remove(m)
    ss=o.modifiers.new('ss','SUBSURF'); ss.levels=0; ss.render_levels=1; so=o.modifiers.new('so','SOLIDIFY'); so.thickness=.0028; so.offset=1; so.material_offset_rim=1
    h=sh.z-pel.z; setmat(o,fabric(name+'.vestmat',P[1],'rough_linen',16,.75,strips=dict(z=(pel.z+.10,pel.z+.10+h*.36),x=ax*.60),dirt=.28)); o.data.materials.append(fabric(name+'.vesttrim',P[2],'rough_linen',16,.8)); print('vest verts',len(o.data.vertices)); return o
for o in(shirt,tr): rest(o,o.matrix_world)
v=vest3()
def restyle(o,col,rough,val=1.):
    """keep the garment's own stitched texture and normal map, recolour it"""
    ims=[]
    def walk(t):
        for n in t.nodes:
            if n.type=='TEX_IMAGE' and n.image and n.image not in ims: ims.append(n.image)
            if n.type=='GROUP' and n.node_tree: walk(n.node_tree)
    walk(o.data.materials[0].node_tree); nor=[i for i in ims if any(k in i.name.lower() for k in('norm','nor.','_n.','bump'))]; dif=[i for i in ims if i not in nor]; print(o.name,[i.name for i in ims])
    m,t,p=nt(o.name+'.m3'); N=t.nodes.new; L=t.links.new; i=N('ShaderNodeTexImage'); i.image=dif[0]; bw=N('ShaderNodeRGBToBW'); L(i.outputs[0],bw.inputs[0])
    px=np.array(dif[0].pixels[:]).reshape(-1,dif[0].channels)[:,:3].mean(1); px=px[px>.004]; a,b=np.percentile(px,(8,92)); g=lambda x:x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4
    r=N('ShaderNodeMapRange'); r.inputs[1].default_value=g(a)*.8; r.inputs[2].default_value=max(g(b),g(a)*1.6+.004); r.inputs[3].default_value=.5; r.inputs[4].default_value=1.2; L(bw.outputs[0],r.inputs[0])
    at=N('ShaderNodeAttribute'); at.attribute_name='rest'; ns=N('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value=6; ns.inputs['Detail'].default_value=8; L(at.outputs['Vector'],ns.inputs['Vector']); r2=N('ShaderNodeMapRange'); r2.inputs[1].default_value=.35; r2.inputs[2].default_value=.7; r2.inputs[3].default_value=1.05; r2.inputs[4].default_value=.72; L(ns.outputs[0],r2.inputs[0])
    mu=N('ShaderNodeMath'); mu.operation='MULTIPLY'; L(r.outputs[0],mu.inputs[0]); L(r2.outputs[0],mu.inputs[1]); sc=N('ShaderNodeVectorMath'); sc.operation='SCALE'; sc.inputs[0].default_value=lin(col)[:3]; L(mu.outputs[0],sc.inputs['Scale']); L(sc.outputs[0],p.inputs['Base Color'])
    mp=N('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(16,)*3; L(at.outputs['Vector'],mp.inputs[0]); w=N('ShaderNodeTexImage'); w.image=img(PH+'denim_fabric/Displacement.jpg',True); w.projection='BOX'; w.projection_blend=.3; L(mp.outputs[0],w.inputs[0]); bu=N('ShaderNodeBump'); bu.inputs['Strength'].default_value=.3; bu.inputs['Distance'].default_value=.0012; L(w.outputs[0],bu.inputs['Height'])
    if nor: nor[0].colorspace_settings.name='Non-Color'; ni=N('ShaderNodeTexImage'); ni.image=nor[0]; nm=N('ShaderNodeNormalMap'); nm.inputs[0].default_value=1.; L(ni.outputs[0],nm.inputs[1]); L(nm.outputs[0],bu.inputs['Normal'])
    L(bu.outputs[0],p.inputs['Normal']); p.inputs['Roughness'].default_value=rough; p.inputs['Sheen Weight'].default_value=.15; setmat(o,m)
restyle(shirt,P[3],.9); restyle(tr,P[4],.88)
U='/root/.config/blender/5.3/extensions/.user/user_default/mpfb/data/'
setmat(body,skin(name+'.skin',U+('skins/young_caucasian_female/' if fem else 'skins/young_caucasian_male/'),(1.0,.93,.86) if fem else (.93,.88,.82)))
setmat(eye,eyemat(name+'.eye',img(U+'eyes/materials/'+('brown_eye.png' if fem else 'green_eye.png')),(1,.9,.8) if fem else (1.55,.60,.30)))
haircol(hair,P[5]); haircol(O('eyebrow'),P[5],.7); setmat(boots,leather(name+'.boot','#39434B' if fem else '#49362D')); hat(arm,body,hair,name,P[0])
if not fem:
    be=belt(arm,name,tr,'#6B4934'); mw=be.matrix_world.copy(); wz=J('pelvis').z   # belt sits on the trousers under the vest; pouches hang below its hem
    DEL=[]; me=be.data; Mi=mw.inverted(); vz=world(v)[:,2].min(); bz=np.array([(mw@q.co).z for q in me.vertices]); 
    bm=bmesh.new(); bm.from_mesh(me); seen=set()
    for q0 in bm.verts:
        if q0 in seen: continue
        st=[q0]; seen.add(q0); I=[]
        while st:
            q=st.pop(); I.append(q)
            for e_ in q.link_edges:
                w_=e_.other_vert(q)
                if w_ not in seen: seen.add(w_); st.append(w_)
        W_=[mw@q.co for q in I]; zc=sum(p.z for p in W_)/len(W_)
        if len(I)==144: DEL+=I; continue
        if abs(sum(p.x for p in W_)/len(W_))<.05 or len(I)<0: DEL+=I; continue
        for q,p in zip(I,W_): q.co=Mi@Vector((p.x*.97,p.y*.97,p.z+(vz+.012-(bz.max()-.02))*1.0))
    bmesh.ops.delete(bm,geom=DEL,context='VERTS'); bm.to_mesh(me); bm.free()
for o in(shirt,tr,v):
    for p in o.data.polygons: p.use_smooth=True
for o in bpy.data.objects: o['mb_status']='PROTOTYPE-NOT-APPROVED'
for o in list(bpy.data.objects):
    if o.type in('CAMERA','LIGHT'): bpy.data.objects.remove(o)
bpy.ops.file.pack_all(); bpy.ops.wm.save_as_mainfile(filepath=V+f'{name}.d.blend')
e=world(eye)[:,2].mean(); studio([((1.1,-3.2,1.2),(0,0,.82),55),((.35,-1.0,e+.03),(0,-.05,e-.03),60)],V+f't_{name}_d',res=(420,760),spp=20)
