"""props.py : shared set-building kit for stage.py files. K=Kit(G) inside set_(G); units: 1 = 4 cm."""
import math,numpy as np
smooth=lambda a,b,x:(lambda t:t*t*(3-2*t))(min(1,max(0,(x-a)/(b-a))))
class Kit:
    def __init__(s,G): s.G=G; s.bpy,s.V,s.M,s.col,s.nt=(G[k] for k in('bpy','Vector','Matrix','col','nt')); s.F0,s.T=G['F0'],G['T']
    def mat(s,name,c,rough=.5,coat=0,spec=None,metal=0,trans=0,ior=1.45,sss=0,sssr=(.1,.05,.03),emit=None,noise=None,bump=None,alpha=None):
        """noise=(scale, second colour, detail) blends two colours; bump=(scale, strength)"""
        m,t,p=s.nt(name); I=p.inputs; I['Base Color'].default_value=(*c,1); I['Roughness'].default_value=rough; I['Coat Weight'].default_value=coat; I['Coat Roughness'].default_value=.08; I['Metallic'].default_value=metal; I['Transmission Weight'].default_value=trans; I['IOR'].default_value=ior
        if spec is not None: I['Specular IOR Level'].default_value=spec
        if sss: I['Subsurface Weight'].default_value=sss; I['Subsurface Radius'].default_value=sssr; I['Subsurface Scale'].default_value=1.
        if emit: I['Emission Color'].default_value=(*emit[0],1); I['Emission Strength'].default_value=emit[1]
        if alpha is not None: I['Alpha'].default_value=alpha
        n=t.nodes.new; L=t.links.new; tc=n('ShaderNodeTexCoord') if noise or bump else None
        if noise:
            q=n('ShaderNodeTexNoise'); q.inputs['Scale'].default_value=noise[0]; q.inputs['Detail'].default_value=noise[2] if len(noise)>2 else 6; L(tc.outputs['Object'],q.inputs['Vector']); r=n('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.35; e[0].color=(*c,1); e[1].position=.68; e[1].color=(*noise[1],1); L(q.outputs[0],r.inputs[0]); L(r.outputs[0],I['Base Color'])
        if bump:
            q=n('ShaderNodeTexNoise'); q.inputs['Scale'].default_value=bump[0]; q.inputs['Detail'].default_value=6; L(tc.outputs['Object'],q.inputs['Vector']); b=n('ShaderNodeBump'); b.inputs['Strength'].default_value=bump[1]; b.inputs['Distance'].default_value=.02; L(q.outputs[0],b.inputs['Height']); L(b.outputs[0],I['Normal'])
        return m
    def bands(s,name,cols,edges,rough=.2,coat=.8,axis=0,mirror=True):
        """painted bands across an object axis: cols[i] from edges[i] on (edges in units, first 0)"""
        m,t,p=s.nt(name); n=t.nodes.new; L=t.links.new; tc=n('ShaderNodeTexCoord'); sx=n('ShaderNodeSeparateXYZ'); L(tc.outputs['Object'],sx.inputs[0]); v=sx.outputs[axis]
        if mirror: a=n('ShaderNodeMath'); a.operation='ABSOLUTE'; L(v,a.inputs[0]); v=a.outputs[0]
        r=n('ShaderNodeValToRGB'); r.color_ramp.interpolation='CONSTANT'; e=r.color_ramp.elements
        while len(e)<len(cols): e.new(.5)
        for i,(c,x) in enumerate(zip(cols,edges)): e[i].position=x; e[i].color=(*c,1)
        L(v,r.inputs[0]); L(r.outputs[0],p.inputs['Base Color']); p.inputs['Roughness'].default_value=rough; p.inputs['Coat Weight'].default_value=coat; p.inputs['Coat Roughness'].default_value=.08; return m
    def wood(s,name,a=(.40,.215,.09),b=(.70,.46,.245),axis=0,rough=.52,scale=1.):
        m,t,p=s.nt(name); n=t.nodes.new; L=t.links.new; tc=n('ShaderNodeTexCoord'); mp=n('ShaderNodeMapping'); v=[5.5*scale]*3; v[axis]=.5*scale; mp.inputs['Scale'].default_value=v; L(tc.outputs['Object'],mp.inputs[0]); w=n('ShaderNodeTexNoise'); w.inputs['Scale'].default_value=2.2; w.inputs['Detail'].default_value=9; w.inputs['Distortion'].default_value=.5; L(mp.outputs[0],w.inputs[0]); r=n('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.3; e[0].color=(*a,1); e[1].position=.68; e[1].color=(*b,1); L(w.outputs[0],r.inputs[0]); L(r.outputs[0],p.inputs['Base Color']); p.inputs['Roughness'].default_value=rough; bu=n('ShaderNodeBump'); bu.inputs['Strength'].default_value=.15; bu.inputs['Distance'].default_value=.01; L(w.outputs[0],bu.inputs['Height']); L(bu.outputs[0],p.inputs['Normal']); return m
    def mesh(s,name,V,F,m=None,sm=True,at=(0,0,0)):
        me=s.bpy.data.meshes.new(name); me.from_pydata([tuple(map(float,v)) for v in V],[],[tuple(map(int,f)) for f in F]); me.validate(); o=s.bpy.data.objects.new(name,me); s.col.objects.link(o); o.location=at; me.polygons.foreach_set('use_smooth',[sm]*len(me.polygons))
        if m: me.materials.append(m)
        return o
    def lathe(s,name,P,m=None,at=(0,0,0),n=96,rot=None):
        P=[(max(r,1e-4),z) for r,z in P]; V=[(r*math.cos(a),r*math.sin(a),z) for r,z in P for a in np.linspace(0,2*math.pi,n,endpoint=False)]; F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(P)-1) for j in range(n)]; o=s.mesh(name,V,F,m,True,at)
        if rot: o.rotation_euler=rot
        return o
    def box(s,name,dim,at,m=None,bevel=.03,rot=(0,0,0),seg=3):
        x,y,z=[d/2 for d in dim]; o=s.mesh(name,[(a*x,b*y,c*z) for c in(-1,1) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m,True,at); o.rotation_euler=rot
        if bevel: b=o.modifiers.new('b','BEVEL'); b.width=bevel; b.segments=seg; b.limit_method='NONE'; o.modifiers.new('n','WEIGHTED_NORMAL')
        else: o.data.polygons.foreach_set('use_smooth',[False]*6)
        return o
    def cyl(s,name,r,h,at,m=None,rot=(0,0,0),bev=.02,n=64): return s.lathe(name,[(0,-h/2),(r-bev,-h/2),(r-bev*.3,-h/2+bev*.3),(r,-h/2+bev),(r,h/2-bev),(r-bev*.3,h/2-bev*.3),(r-bev,h/2),(0,h/2)],m,at,n,rot)
    def tube(s,name,P,r,m,k=8):
        """P: m x 3 (still) or T x m x 3 (moving, cached) polyline"""
        P=np.asarray(P,float); still=P.ndim==2; Q=P[None] if still else P; a=np.linspace(0,2*np.pi,k,endpoint=False); t=np.gradient(Q,axis=1); t/=np.linalg.norm(t,axis=-1)[...,None]+1e-9; u=np.cross(t,[.3,1,.1]); u/=np.linalg.norm(u,axis=-1)[...,None]+1e-9; w=np.cross(t,u); V=(Q[...,None,:]+r*(np.cos(a)[:,None]*u[...,None,:]+np.sin(a)[:,None]*w[...,None,:])).reshape(len(Q),-1,3); m_=Q.shape[1]; o=s.mesh(name,V[0],[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(m_-1) for j in range(k)],m)
        if not still: s.anim(o,V)
        return o
    def anim(s,o,V): G=s.G; p=G['OUT']+f"{G['shot']}_{o.name}.pc2"; G['pc2'](p,[v for v in np.asarray(V,np.float32)],s.F0); G['cache'](o,p,s.F0)
    def key(s,o,fn):
        """fn(frame) -> (location, euler) keyed on every frame, lead-in included"""
        for f in range(s.F0,s.F0+s.T):
            l,r=fn(f); o.location=l; o.keyframe_insert('location',frame=f)
            if r is not None: o.rotation_euler=r; o.keyframe_insert('rotation_euler',frame=f)
    def joint(s,who,j):
        """T x 3 path of a joint of someone in this shot; index 0 = frame F0"""
        PF=s.G['PF']; n=list(PF[who+'_names']); return np.asarray(PF[who+'_pose'],float)[:s.T,n.index(j),:3,3]
    def fist(s,who,h): return .4*s.joint(who,'hand_'+h)+.6*s.joint(who,'middle_01_'+h)
    def park(s,names=('eraser','pencil_new_a','pencil_used','pen_fancy','tape','cup')):
        """moves the standard desk clutter out of the action"""
        st,ts,pl=s.G['st'],s.G['ts'],s.G['place']; pl(st['eraser'],5.6,-2.2,rz=.5); pl(st['pencil_new_a'],-7.4,3.6,rz=1.3); pl(st['pencil_used'],7.8,3.2,rz=1.1); pl(st['pen_fancy'],-5.9,5.2,rz=1.2)
        for k in('saucer_circular_03','cup_small_01'): pl(ts[k],7.6,6.8,rz=-.6,z=None if k[0]=='s' else s.G['zb']+.22)
        s.bpy.data.objects['tea'].location=(2.6,12.4,0)
    def closeup(s,dx=4.3):
        """Luna close-up (take v3:B): slides everything but her aside"""
        T=s.M.Translation((dx,0,0)); s.bpy.context.view_layer.update()
        for o in s.bpy.data.objects:
            if o.parent is None and not o.name.startswith('Luna'): o.matrix_world=T@o.matrix_world
B=dict(N=60,who=['Luna'],src='v3',close=1,bounce=((.3,-3.2,2.0),(2.7,.1,1.35),165))      # the standard Luna close-up
