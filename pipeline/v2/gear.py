import bpy,bmesh,sys,math
import numpy as np
from mathutils import Vector,Matrix
S=__import__('os').environ['MB_V2_WORK']+'/'; PH=S+'dl/ph/'
def lin(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in(0,2,4)]
    return tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c)+(1,)
def nt(name):
    m=bpy.data.materials.new(name); m.use_nodes=True; t=m.node_tree
    p=next(n for n in t.nodes if n.type=='BSDF_PRINCIPLED'); return m,t,p
def img(path,nc=False):
    i=bpy.data.images.load(path,check_existing=True)
    if nc: i.colorspace_settings.name='Non-Color'
    return i
def fabric(name,col,tex='rough_linen',scale=14,rough=.85,strips=None,strip_z=(),dirt=.25):
    """tileable woven fabric over rest coordinates (attribute 'rest')"""
    m,t,p=nt(name); N=t.nodes.new; L=t.links.new
    a=N('ShaderNodeAttribute'); a.attribute_name='rest'
    mp=N('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(scale,)*3; L(a.outputs['Vector'],mp.inputs[0])
    d=N('ShaderNodeTexImage'); d.image=img(PH+tex+'/Diffuse.jpg'); d.projection='BOX'; d.projection_blend=.3
    n=N('ShaderNodeTexImage'); n.image=img(PH+tex+'/Displacement.jpg',True); n.projection='BOX'; n.projection_blend=.3
    L(mp.outputs[0],d.inputs[0]); L(mp.outputs[0],n.inputs[0])
    bw=N('ShaderNodeRGBToBW'); L(d.outputs[0],bw.inputs[0])
    r=N('ShaderNodeMapRange'); r.inputs[1].default_value=.0; r.inputs[2].default_value=.7; r.inputs[3].default_value=.55; r.inputs[4].default_value=1.2; L(bw.outputs[0],r.inputs[0])
    ns=N('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value=7; ns.inputs['Detail'].default_value=8; L(a.outputs['Vector'],ns.inputs['Vector'])
    r2=N('ShaderNodeMapRange'); r2.inputs[1].default_value=.35; r2.inputs[2].default_value=.7; r2.inputs[3].default_value=1; r2.inputs[4].default_value=1-dirt; L(ns.outputs[0],r2.inputs[0])
    mu=N('ShaderNodeMath'); mu.operation='MULTIPLY'; L(r.outputs[0],mu.inputs[0]); L(r2.outputs[0],mu.inputs[1])
    mx=N('ShaderNodeVectorMath'); mx.operation='SCALE'; mx.inputs[0].default_value=lin(col)[:3]; L(mu.outputs[0],mx.inputs['Scale'])
    out=mx.outputs[0]
    b=N('ShaderNodeBump'); b.inputs['Strength'].default_value=.35; b.inputs['Distance'].default_value=.002; L(n.outputs[0],b.inputs['Height'])
    wr=N('ShaderNodeTexNoise'); wr.inputs['Scale'].default_value=11; wr.inputs['Detail'].default_value=3; wr.inputs['Distortion'].default_value=1.4; L(a.outputs['Vector'],wr.inputs['Vector'])
    b2=N('ShaderNodeBump'); b2.inputs['Strength'].default_value=.55; b2.inputs['Distance'].default_value=.018; L(wr.outputs[0],b2.inputs['Height']); L(b2.outputs[0],b.inputs['Normal'])
    L(b.outputs[0],p.inputs['Normal']); p.inputs['Roughness'].default_value=rough
    p.inputs['Sheen Weight'].default_value=.25; p.inputs['Sheen Roughness'].default_value=.5
    if strips:
        s=N('ShaderNodeSeparateXYZ'); L(a.outputs['Vector'],s.inputs[0]); tot=None
        def band(sock,c,w):
            c1=N('ShaderNodeMath'); c1.operation='COMPARE'; L(sock,c1.inputs[0]); c1.inputs[1].default_value=c; c1.inputs[2].default_value=w; return c1.outputs[0]
        ab=N('ShaderNodeMath'); ab.operation='ABSOLUTE'; L(s.outputs[0],ab.inputs[0])
        socks=[band(s.outputs[2],z,.024) for z in strips['z']]+[band(ab.outputs[0],strips['x'],.022)]
        for k in socks:
            if tot is None: tot=k
            else:
                q=N('ShaderNodeMath'); q.operation='MAXIMUM'; L(tot,q.inputs[0]); L(k,q.inputs[1]); tot=q.outputs[0]
        mc=N('ShaderNodeMix'); mc.data_type='RGBA'; L(tot,mc.inputs[0]); L(out,mc.inputs[6]); mc.inputs[7].default_value=(.62,.64,.66,1); out=mc.outputs[2]
        mr=N('ShaderNodeMapRange'); mr.inputs[3].default_value=rough; mr.inputs[4].default_value=.32; L(tot,mr.inputs[0]); L(mr.outputs[0],p.inputs['Roughness'])
        me=N('ShaderNodeMath'); me.operation='MULTIPLY'; me.inputs[1].default_value=.55; L(tot,me.inputs[0]); L(me.outputs[0],p.inputs['Metallic'])
    L(out,p.inputs['Base Color']); return m
def leather(name,col):
    m,t,p=nt(name); N=t.nodes.new; L=t.links.new
    c=N('ShaderNodeTexCoord'); v=N('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=260; L(c.outputs['Object'],v.inputs['Vector'])
    n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=14; n.inputs['Detail'].default_value=9; L(c.outputs['Object'],n.inputs['Vector'])
    r=N('ShaderNodeValToRGB'); b=lin(col); e=r.color_ramp.elements; e[0].position=.35; e[0].color=tuple(x*.55 for x in b[:3])+(1,); e[1].position=.68; e[1].color=tuple(min(1,x*1.7+.02) for x in b[:3])+(1,); L(n.outputs[0],r.inputs[0]); L(r.outputs[0],p.inputs['Base Color'])
    mr=N('ShaderNodeMapRange'); mr.inputs[3].default_value=.35; mr.inputs[4].default_value=.75; L(n.outputs[0],mr.inputs[0]); L(mr.outputs[0],p.inputs['Roughness'])
    bu=N('ShaderNodeBump'); bu.inputs['Strength'].default_value=.3; bu.inputs['Distance'].default_value=.001; L(v.outputs[0],bu.inputs['Height']); L(bu.outputs[0],p.inputs['Normal']); return m
def skin(name,d,tint):
    import glob
    f=[x for x in glob.glob(d+'*.png')+glob.glob(d+'*.jpg') if 'thumb' not in x and 'nor' not in x.lower() and 'bump' not in x.lower()]; print('skin',f)
    m,t,p=nt(name); N=t.nodes.new; L=t.links.new
    i=N('ShaderNodeTexImage'); i.image=img(sorted(f)[0]); c=N('ShaderNodeTexCoord')
    # break up flat colour: blood-flow mottling + tint
    n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=22; n.inputs['Detail'].default_value=7; L(c.outputs['Object'],n.inputs['Vector'])
    r=N('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.3; e[0].color=(1.0*tint[0],.80*tint[1],.74*tint[2],1); e[1].position=.68; e[1].color=(tint[0],tint[1],tint[2],1); L(n.outputs[0],r.inputs[0])
    mx=N('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; L(i.outputs[0],mx.inputs[6]); L(r.outputs[0],mx.inputs[7])
    hs=N('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value=1.12 if tint[0]==1 else .98; hs.inputs['Value'].default_value=.86; L(mx.outputs[2],hs.inputs['Color'])
    # freckle / pigment specks
    f2=N('ShaderNodeTexNoise'); f2.inputs['Scale'].default_value=190; f2.inputs['Detail'].default_value=2; L(c.outputs['Object'],f2.inputs['Vector']); fr=N('ShaderNodeMapRange'); fr.inputs[1].default_value=.66; fr.inputs[2].default_value=.76; fr.inputs[4].default_value=.30; L(f2.outputs[0],fr.inputs[0])
    m2=N('ShaderNodeMix'); m2.data_type='RGBA'; L(fr.outputs[0],m2.inputs[0]); L(hs.outputs[0],m2.inputs[6]); m2.inputs[7].default_value=(.32,.13,.07,1); L(m2.outputs[2],p.inputs['Base Color'])
    p.inputs['Subsurface Weight'].default_value=.55; p.inputs['Subsurface Radius'].default_value=(.012,.0045,.0022); p.inputs['Subsurface Scale'].default_value=1
    v=N('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=620; L(c.outputs['Object'],v.inputs['Vector'])
    v2=N('ShaderNodeTexNoise'); v2.inputs['Scale'].default_value=330; v2.inputs['Detail'].default_value=4; L(c.outputs['Object'],v2.inputs['Vector'])
    ad=N('ShaderNodeMath'); L(v.outputs[0],ad.inputs[0]); L(v2.outputs[0],ad.inputs[1])
    b=N('ShaderNodeBump'); b.inputs['Strength'].default_value=.32; b.inputs['Distance'].default_value=.0009; L(ad.outputs[0],b.inputs['Height']); L(b.outputs[0],p.inputs['Normal'])
    mr=N('ShaderNodeMapRange'); mr.inputs[1].default_value=.3; mr.inputs[2].default_value=.7; mr.inputs[3].default_value=.38; mr.inputs[4].default_value=.60; L(n.outputs[0],mr.inputs[0]); L(mr.outputs[0],p.inputs['Roughness']); p.inputs['Specular IOR Level'].default_value=.45
    return m
def eyemat(name,im,tint):
    m,t,p=nt(name); N=t.nodes.new; L=t.links.new; i=N('ShaderNodeTexImage'); i.image=im
    mx=N('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; L(i.outputs[0],mx.inputs[6]); mx.inputs[7].default_value=tint+(1,); L(mx.outputs[2],p.inputs['Base Color'])
    p.inputs['Roughness'].default_value=.12; p.inputs['Coat Weight'].default_value=1; p.inputs['Coat Roughness'].default_value=.02; p.inputs['Subsurface Weight'].default_value=.1; p.inputs['Subsurface Radius'].default_value=(.004,.002,.001)
    tr=N('ShaderNodeBsdfTransparent'); ms=N('ShaderNodeMixShader'); o=next(n for n in t.nodes if n.type=='OUTPUT_MATERIAL'); L(i.outputs[1],ms.inputs[0]); L(tr.outputs[0],ms.inputs[1]); L(p.outputs[0],ms.inputs[2]); L(ms.outputs[0],o.inputs[0]); return m
def haircol(o,col,gain=1.0):
    ims=[]
    def walk(t):
        for n in t.nodes:
            if n.type=='TEX_IMAGE' and n.image: ims.append(n.image)
            if n.type=='GROUP' and n.node_tree: walk(n.node_tree)
    walk(o.data.materials[0].node_tree); ims.sort(key=lambda i:any(k in i.name.lower() for k in('norm','bump','spec'))); im=ims[0]; print('hair',o.name,[i.name for i in ims])
    m,t,p=nt(o.name+'.m'); N=t.nodes.new; L=t.links.new; i=N('ShaderNodeTexImage'); i.image=im
    px=np.array(im.pixels[:]).reshape(-1,4); al=px[:,3]>.5; q=px[al][:,:3].mean(1) if al.any() else px[:,:3].mean(1); a,b=np.percentile(q,(3,97)); 
    bw=N('ShaderNodeRGBToBW'); L(i.outputs[0],bw.inputs[0])
    g=lambda x:x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4
    r=N('ShaderNodeMapRange'); r.inputs[1].default_value=g(a); r.inputs[2].default_value=max(g(b),g(a)+.02); L(bw.outputs[0],r.inputs[0])
    c=lin(col); cr=N('ShaderNodeValToRGB'); e=cr.color_ramp.elements; e[0].color=tuple(x*.18*gain for x in c[:3])+(1,); e[1].color=tuple(x*1.9*gain for x in c[:3])+(1,); L(r.outputs[0],cr.inputs[0]); L(cr.outputs[0],p.inputs['Base Color'])
    p.inputs['Roughness'].default_value=.42; p.inputs['Anisotropic'].default_value=.6; p.inputs['Specular IOR Level'].default_value=.4
    bu=N('ShaderNodeBump'); bu.inputs['Strength'].default_value=.5; bu.inputs['Distance'].default_value=.001; L(bw.outputs[0],bu.inputs['Height']); L(bu.outputs[0],p.inputs['Normal'])
    tr=N('ShaderNodeBsdfTransparent'); ms=N('ShaderNodeMixShader'); ou=next(n for n in t.nodes if n.type=='OUTPUT_MATERIAL'); L(i.outputs[1],ms.inputs[0]); L(tr.outputs[0],ms.inputs[1]); L(p.outputs[0],ms.inputs[2]); L(ms.outputs[0],ou.inputs[0]); setmat(o,m)
def rest(o,M):
    me=o.data; a=me.attributes.get('rest') or me.attributes.new('rest','FLOAT_VECTOR','POINT')
    kb=me.shape_keys.key_blocks[0].data if me.shape_keys else me.vertices
    a.data.foreach_set('vector',[c for v in kb for c in (M@v.co)])
def setmat(o,m): o.data.materials.clear(); o.data.materials.append(m)
def world(o): 
    kb=o.data.shape_keys.key_blocks[0].data if o.data.shape_keys else o.data.vertices
    return np.array([tuple(o.matrix_world@v.co) for v in kb])
def bone_parent(o,arm,b):
    mw=o.matrix_world.copy(); o.parent=arm; o.parent_type='BONE'; o.parent_bone=b
    bpy.context.view_layer.update(); o.matrix_world=mw
def hat(arm,body,hair,name,col,tilt=0):
    g=body.vertex_groups['head'].index
    dg=bpy.context.evaluated_depsgraph_get(); ev=body.evaluated_get(dg); me=ev.to_mesh()
    eye=np.array([tuple(body.parent.matrix_world@v.co) for v in bpy.data.objects[name+'.high-poly'].data.vertices]); ez=eye[:,2].mean()
    pts=np.array([tuple(ev.matrix_world@v.co) for v in me.vertices]); hd=pts[(pts[:,2]>ez+.03)]
    top=hd[:,2].max(); c=(hd.max(0)+hd.min(0))/2; hw=(hd[:,0].max()-hd[:,0].min())/2; hl=(hd[:,1].max()-hd[:,1].min())/2
    print(name,'head',c,hw,hl,top,ez)
    A=hw+.026; B=hl+.024; z0=ez+.045; H=top-z0+.032; cy=c[1]
    nu,nv=128,36; bm=bmesh.new(); rings=[]
    for j in range(nv+1):
        ph=math.pi/2*(1-j/nv); ring=[]
        for i in range(nu):
            th=2*math.pi*i/nu; r=math.cos(ph)**.86; h=math.sin(ph)
            x=A*r*math.sin(th); y=-B*r*math.cos(th); z=H*h
            ax=abs(x)/A
            rib=.0055*math.exp(-((abs(x)-.0)/.012)**4)+.004*math.exp(-((abs(x)-.04)/.008)**4)
            rib*=min(1,max(0,(h-.12)/.25)); z+=rib*h; y+=rib*(y/B)*.6
            ring.append(bm.verts.new((x,y,z)))
        rings.append(ring)
    for k,(e,dz) in enumerate([(.004,-.003),(.5,0),(1,0),(1.03,-.004)]):
        ring=[]
        for i in range(nu):
            th=2*math.pi*i/nu; f=max(0,math.cos(th))**1.5; w=(.009+.042*f)*e; x=(A+w)*math.sin(th); y=-(B+w)*math.cos(th); z=dz-.012*f*e*e-.002
            ring.append(bm.verts.new((x,y,z)))
        rings.append(ring)
    for a,b in zip(rings,rings[1:]):
        for i in range(nu): bm.faces.new((a[i],a[(i+1)%nu],b[(i+1)%nu],b[i]))
    bmesh.ops.remove_doubles(bm,verts=rings[0],dist=1e-4); bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    me=bpy.data.meshes.new(name+'.hat'); bm.to_mesh(me); o=bpy.data.objects.new(name+'.hat',me); bpy.context.collection.objects.link(o)
    for p in me.polygons: p.use_smooth=True
    so=o.modifiers.new('s','SOLIDIFY'); so.thickness=.003; so.offset=-1
    m,t,p=nt(name+'.hatmat'); N=t.nodes.new; L=t.links.new
    co=N('ShaderNodeTexCoord'); n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=16; n.inputs['Detail'].default_value=10; n.inputs['Roughness'].default_value=.7; L(co.outputs['Object'],n.inputs['Vector'])
    r=N('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.36; r.color_ramp.elements[0].color=tuple(x*.5 for x in lin(col)[:3])+(1,); r.color_ramp.elements[1].position=.5; r.color_ramp.elements[1].color=lin(col); L(n.outputs[0],r.inputs[0]); L(r.outputs[0],p.inputs['Base Color'])
    w=N('ShaderNodeTexNoise'); w.inputs['Scale'].default_value=60; w.inputs['Detail'].default_value=6; L(co.outputs['Object'],w.inputs['Vector']); mr=N('ShaderNodeMapRange'); mr.inputs[3].default_value=.2; mr.inputs[4].default_value=.55; L(w.outputs[0],mr.inputs[0]); L(mr.outputs[0],p.inputs['Roughness'])
    b=N('ShaderNodeBump'); b.inputs['Strength'].default_value=.08; b.inputs['Distance'].default_value=.001; L(w.outputs[0],b.inputs['Height']); L(b.outputs[0],p.inputs['Normal'])
    p.inputs['Subsurface Weight'].default_value=.08; p.inputs['Subsurface Radius'].default_value=(.01,.008,.004)
    setmat(o,m)
    M=Matrix.Translation((0,cy,z0))@Matrix.Rotation(math.radians(-5+tilt),4,'X'); o.matrix_world=M; bpy.context.view_layer.update()
    o['A'],o['B'],o['H'],o['z0'],o['cy'],o['ez'],o['hw'],o['hl']=map(float,(A,B,H,z0,cy,ez,hw,hl))
    # squash hair under the shell
    Mi=M.inverted(); W=hair.matrix_world; Wi=W.inverted()
    def fix(co):
        q=Mi@(W@co)
        if q.z>-.012:
            zc=max(q.z,0); k=math.sqrt((q.x/(A-.008))**2+(q.y/(B-.008))**2+(zc/(H-.008))**2)
            if k>.95: q=Vector((q.x/k*.95,q.y/k*.95,q.z/k*.95 if q.z>0 else q.z))
        return Wi@(M@q)
    if hair.data.shape_keys:
        for kb in hair.data.shape_keys.key_blocks:
            for v in kb.data: v.co=fix(v.co)
    for v in hair.data.vertices: v.co=fix(v.co)
    bone_parent(o,arm,'head'); return o
def vest(arm,shirt,name,col,trim,offs=.011,fem=False):
    o=shirt.copy(); o.data=shirt.data.copy(); o.name=name+'.vest'; bpy.context.collection.objects.link(o)
    if o.data.shape_keys: o.shape_key_clear()
    bm=bmesh.new(); bm.from_mesh(o.data); W=o.matrix_world.copy(); bm.transform(W)
    pb=arm.data.bones; sh=arm.matrix_world@pb['upperarm_l'].head_local; pel=arm.matrix_world@pb['pelvis'].head_local; nk=arm.matrix_world@pb['neck_01'].head_local
    bmesh.ops.subdivide_edges(bm,edges=bm.edges,cuts=1,use_grid_fill=True,smooth=.6)
    def cut(co,no): bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=co,plane_no=no,clear_outer=True)
    ax=abs(sh.x)
    for s in(1,-1): cut((s*(ax-.005),0,sh.z),(s*1,0,.12))
    cut((0,0,pel.z-.02),(0,0,-1)); 
    # V neck at front
    zb=sh.z-.16
    for s in(1,-1):
        bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(0,0,zb),plane_no=Vector((s*.9,0,-.42)))
    kill=[f for f in bm.faces if (lambda c:c.y<nk.y-.0 and c.z>zb and abs(c.x)*.9<(c.z-zb)*.42)(f.calc_center_median())]
    bmesh.ops.delete(bm,geom=kill,context='FACES')
    bm.normal_update()
    for it in range(4): bmesh.ops.smooth_vert(bm,verts=[v for v in bm.verts if not v.is_boundary],factor=.5,use_axis_x=True,use_axis_y=True,use_axis_z=True)
    bm.normal_update()
    for v in bm.verts: v.co+=v.normal*(offs+.006*max(0,1-(v.co.z-pel.z)/.25))
    bm.transform(W.inverted()); bm.to_mesh(o.data); bm.free()
    rest(o,W)
    for m in list(o.modifiers):
        if m.type=='SUBSURF': o.modifiers.remove(m)
    ss=o.modifiers.new('ss','SUBSURF'); ss.levels=1; ss.render_levels=2
    so=o.modifiers.new('so','SOLIDIFY'); so.thickness=.0045; so.offset=1; so.material_offset_rim=1; so.use_rim=True
    h=sh.z-pel.z
    setmat(o,fabric(name+'.vestmat',col,'rough_linen',10,.7,strips=dict(z=(pel.z+.07,pel.z+.07+h*.32),x=ax*.62),dirt=.3))
    o.data.materials.append(fabric(name+'.vesttrim',trim,'rough_linen',10,.8))
    return o
def belt(arm,name,trousers,col):
    pel=(arm.matrix_world@arm.data.bones['pelvis'].head_local); w=world(trousers); z=w[:,2].max()-.035
    r=w[abs(w[:,2]-z)<.03]; c=(r.max(0)+r.min(0))/2; a=(r[:,0].max()-r[:,0].min())/2+.022; b=(r[:,1].max()-r[:,1].min())/2+.022
    bm=bmesh.new(); n=72; R=[[bm.verts.new((c[0]+(a+e)*math.sin(2*math.pi*i/n),c[1]+(b+e)*math.cos(2*math.pi*i/n),z+dz)) for i in range(n)] for dz,e in((-.022,0),(.022,0))]
    for i in range(n): bm.faces.new((R[0][i],R[0][(i+1)%n],R[1][(i+1)%n],R[1][i]))
    def blob(M,sx,sy,sz,pw=5.,taper=.0,sag=.0):
        """soft leather volume: rounded box, narrower at the mouth, belly sagging with the load"""
        b2=bmesh.new(); bmesh.ops.create_cube(b2,size=2); bmesh.ops.subdivide_edges(b2,edges=b2.edges[:],cuts=9,use_grid_fill=True)
        for v in b2.verts:
            p=v.co.copy(); n_=(abs(p.x)**pw+abs(p.y)**pw+abs(p.z)**pw)**(1/pw); p=p/n_; h_=(p.z+1)/2
            k=1-taper*h_; bel=1+sag*math.sin(math.pi*min(1,max(0,1-h_))**.8)
            w_=.02*math.sin(p.x*5+p.z*4)+.015*math.sin(p.z*9-p.x*3)
            v.co=M@Vector((p.x*sx/2*k,(p.y*bel+(w_ if p.y>0 else 0))*sy/2,p.z*sz/2))
        t_=bpy.data.meshes.new('t'); b2.to_mesh(t_); b2.free(); bm.from_mesh(t_); bpy.data.meshes.remove(t_)
    def box(ang,w_,h_,d_,zz):
        M=Matrix.Translation((c[0]+(a+d_/2)*math.sin(ang),c[1]+(b+d_/2)*math.cos(ang),z+zz))@Matrix.Rotation(-ang,4,'Z')
        if h_<.06: blob(M,w_,d_,h_,9.); return
        blob(M,w_,d_,h_,4.5,.10,.30)
        blob(M@Matrix.Translation((0,.006,h_*.27)),w_*1.05,d_*1.12,h_*.52,5.,.02,.10)          # flap
        blob(M@Matrix.Translation((0,d_*.62,h_*.06)),.016,.008,.016,2.)                          # stud
    for ang,w_,h_,d_,zz in((math.pi*.5,.12,.15,.05,-.07),(-math.pi*.5,.12,.15,.05,-.07),(math.pi*.78,.09,.11,.04,-.045),(math.pi,.05,.05,.012,0)): box(ang,w_,h_,d_,zz)
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    me=bpy.data.meshes.new(name+'.belt'); bm.to_mesh(me); o=bpy.data.objects.new(name+'.belt',me); bpy.context.collection.objects.link(o)
    so=o.modifiers.new('so','SOLIDIFY'); so.thickness=.006; so.offset=1
    bv=o.modifiers.new('bv','BEVEL'); bv.width=.003; bv.segments=2; bv.limit_method='ANGLE'; bv.angle_limit=.9
    [setattr(p_,'use_smooth',True) for p_ in me.polygons]
    rest(o,Matrix()); setmat(o,leather(name+'.beltm',col)); bone_parent(o,arm,'pelvis'); return o
def dress(name):
    arm=bpy.data.objects[name]; O=lambda s:next(o for o in bpy.data.objects if o.name.startswith(name+'.') and s in o.name)
    body=O('body'); hair=O('ponytail') if name=='Luna' else O('short0'); shirt=O('t-shirt'); tr=O('trousers'); boots=O('boots')
    P=dict(Luna=('#F0F1ED','#347FB7','#20577F','#D9E0E3','#414B55','#51352D'),Bob=('#F0A010','#4C9B58','#2D6D3B','#46513A','#59604B','#3C2B25'))[name]
    # boot shaft hidden inside the trouser leg is removed; cuffs get room to hang over the boot
    wt=world(tr); cz=wt[:,2].min(); bw=world(boots); bb=bmesh.new(); bb.from_mesh(boots.data); bb.verts.ensure_lookup_table(); bmesh.ops.delete(bb,geom=[bb.verts[i] for i in np.where(bw[:,2]>cz+.035)[0]],context='VERTS'); boots.data.shape_keys and boots.shape_key_clear(); bb.to_mesh(boots.data); bb.free()
    Wi=tr.matrix_world.inverted(); 
    for sg in(1,-1):
        ix=np.where((wt[:,0]*sg>0)&(wt[:,2]<cz+.16))[0]; ce=wt[ix][:,:2].mean(0)
        for i in ix:
            k=.013*(1-(wt[i,2]-cz)/.16); d=wt[i,:2]-ce; d=d/(np.linalg.norm(d)+1e-6); tr.data.vertices[int(i)].co=Wi@Vector((wt[i,0]+d[0]*k,wt[i,1]+d[1]*k,wt[i,2]))
    print('cuff',cz)
    for o in(shirt,tr): rest(o,o.matrix_world)
    v=vest(arm,shirt,name,P[1],P[2])
    setmat(shirt,fabric(name+'.shirtmat',P[3],'rough_linen',9,.9)); setmat(tr,fabric(name+'.troumat',P[4],'denim_fabric',5,.9,dirt=.4))
    U='/root/.config/blender/5.3/extensions/.user/user_default/mpfb/data/'
    fem=name=='Luna'
    setmat(body,skin(name+'.skin',U+('skins/young_caucasian_female/' if fem else 'skins/young_caucasian_male/'),(1.0,.93,.86) if fem else (.90,.86,.80)))
    eye=O('high-poly')
    im=img(U+'eyes/materials/'+('brown_eye.png' if fem else 'green_eye.png')); setmat(eye,eyemat(name+'.eye',im,(1,.9,.8) if fem else (1.2,.88,.6)))
    haircol(hair,P[5]); haircol(O('eyebrow'),P[5],.7); 
    setmat(boots,leather(name+'.boot','#39434B' if fem else '#49362D'))
    h=hat(arm,body,hair,name,P[0])
    if name=='Bob': belt(arm,name,tr,'#6B4934')
    for o in(shirt,tr,v): 
        for p in o.data.polygons: p.use_smooth=True
    for o in bpy.data.objects: o['mb_status']='PROTOTYPE-NOT-APPROVED'
def studio(cams,out,res=(540,960),spp=48):
    s=bpy.context.scene; w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; t=w.node_tree; e=t.nodes.new('ShaderNodeTexEnvironment'); e.image=img(PH+'lythwood_room.hdr'); bg=next(n for n in t.nodes if n.type=='BACKGROUND'); t.links.new(e.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=.7
    l=bpy.data.lights.new('sun','AREA'); l.energy=130; l.size=.6; l.color=(1,.72,.45); lo=bpy.data.objects.new('sun',l); s.collection.objects.link(lo); lo.location=(2.2,-1.6,2.6); lo.rotation_euler=(Vector((0,0,1.3))-lo.location).to_track_quat('-Z','Y').to_euler()
    s.render.engine='CYCLES'; s.cycles.samples=spp; s.cycles.use_denoising=True; s.render.resolution_x,s.render.resolution_y=res; s.view_settings.view_transform='AgX'
    c=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',c); s.collection.objects.link(co); s.camera=co
    for i,(loc,at,lens) in enumerate(cams):
        c.lens=lens; co.location=loc; co.rotation_euler=(Vector(at)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); s.render.filepath=f'{out}_{i}.png'; bpy.ops.render.render(write_still=True)
if __name__=='__main__':
    n=sys.argv[-1]; bpy.ops.wm.open_mainfile(filepath=S+f'v2/{n}_raw.blend'); dress(n)
    bpy.ops.wm.save_as_mainfile(filepath=S+f'v2/{n}.blend')
    e=bpy.data.objects[n+'.high-poly']; z=world(e)[:,2].mean()
    studio([((.35,-1.0,z+.03),(0,-.05,z),70),((1.0,-3.4,1.3),(0,0,.85),50)],S+f'v2/t_{n}')
