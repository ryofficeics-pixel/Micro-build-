"""props.py : shared set-building kit for stage.py files. K=Kit(G) inside set_(G); units: 1 = 4 cm."""
import math,numpy as np
def idle(r,a=150.,c=43.5,A=9.5):
    """clip frame for Luna's calm standing (scare2), r clip frames per film frame. Past clip frame ~205 she turns her head away, so longer takes sway to and fro between 184 and 203"""
    return lambda i:a+(lambda x:x if x<=c else c+A*math.sin((x-c)/A))(max(0,i)*r)
def smooth(a,b,x):
    t=np.clip((np.asarray(x,float)-a)/(b-a),0,1); t=t*t*(3-2*t); return t if t.ndim else float(t)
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
    def key(s,o,fn,near=False):
        """fn(frame) -> (location, euler) keyed on every frame, lead-in included. near=True: each turn is written with the numbers closest to the frame before (needed when they come from a matrix or an
        arc tangent: a jump of 180 or 360 degrees between two frames gives a ghost in the motion blur, Ep 122)"""
        from mathutils import Euler
        q=None; J=[]
        for f in range(s.F0,s.F0+s.T):
            l,r=fn(f); o.location=l; o.keyframe_insert('location',frame=f)
            if r is None: continue
            if q is not None:
                c=Euler(tuple(r),'XYZ').to_matrix().to_euler('XYZ',Euler(tuple(q),'XYZ')); d,e=(max(abs(x-y) for x,y in zip(w,q)) for w in(r,c))
                if near: r=tuple(c)
                elif d>2.6 and e<d-.5: J.append(f)
            o.rotation_euler=r; o.keyframe_insert('rotation_euler',frame=f); q=tuple(r)
        if J: print('JUMP',o.name,len(J),J[:12])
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

def strip(K,name,C,W,H,mat,up=(0,0,1),n=10,p=.55):
    """solid bar along centre points C with width W[i] and height H[i], rounded cross-section"""
    C=np.asarray(C,float); T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; S=np.cross(np.asarray(up,float),T); S/=np.linalg.norm(S,axis=1)[:,None]; U=np.cross(T,S); a=np.linspace(0,2*np.pi,n,endpoint=False)+np.pi/n; c=np.sign(np.cos(a))*np.abs(np.cos(a))**p; s=np.sign(np.sin(a))*np.abs(np.sin(a))**p; W=np.broadcast_to(W,len(C)); H=np.broadcast_to(H,len(C))
    V=(C[:,None]+S[:,None]*(W[:,None]/2*c)[...,None]+U[:,None]*(H[:,None]/2*s)[...,None]).reshape(-1,3); m=len(C); F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(m-1) for j in range(n)]+[tuple(range(n))[::-1],tuple((m-1)*n+j for j in range(n))]; return K.mesh(name,V,F,mat)
def rot(P,ax,a):
    """4x4 turn by a about axis ax through point P"""
    x,y,z=np.asarray(ax,float)/np.linalg.norm(ax); c,s=math.cos(a),math.sin(a); q=1-c; m=np.eye(4); m[:3,:3]=[[c+x*x*q,x*y*q-z*s,x*z*q+y*s],[y*x*q+z*s,c+y*y*q,y*z*q-x*s],[z*x*q-y*s,z*y*q+x*s,c+z*z*q]]; m[:3,3]=np.asarray(P,float)-m[:3,:3]@np.asarray(P,float); return m
def ride(K,objs,fn):
    """objects built in world space follow a 4x4 per frame"""
    r=K.bpy.data.objects.new(objs[0].name+'_root',None); K.col.objects.link(r); r.rotation_mode='QUATERNION'
    for o in objs: o.parent=r
    p=None
    for f in range(K.F0,K.F0+K.T):
        from mathutils import Matrix; m=Matrix(np.asarray(fn(f)).tolist()); q=m.to_quaternion()
        if p and p.dot(q)<0: q.negate()
        p=q.copy(); r.rotation_quaternion=q; r.location=m.to_translation(); r.keyframe_insert('rotation_quaternion',frame=f); r.keyframe_insert('location',frame=f)
    return r
def tight(P,e=.012,mn=.06):
    """support points close to both ends of every long profile segment, so smooth shading does not bend light along straight walls"""
    P=[np.array(q,float) for q in P]; o=[P[0]]
    for a,b in zip(P,P[1:]):
        L=np.linalg.norm(b-a)
        if L>mn: o+=[a+(b-a)*e/L,b-(b-a)*e/L]
        o.append(b)
    return [tuple(q) for q in o]
def glassware(K,name,at,R,H,m=None,wall=.045,floor=.14):
    """a drinking glass, slightly wider at the rim; lets light through"""
    m=m or K.mat('glass',(.97,.99,.985),rough=0,trans=1,ior=1.47); o=K.lathe(name,tight([(0,.0),(R-.05,0),(R,.05),(R+.03,H-.02),(R+.015,H),(R-.015,H-.01),(R-wall,floor+.06),(R-.09,floor+.01),(0,floor)]),m); o.visible_shadow=False; o.location=at; return o
def liquid(K,name,at,R,H,lv,m,wall=.045,floor=.14,wave=None,seg=72,rings=9):
    """liquid in glassware(R,H): lv(frame) = depth over the glass floor; hidden under the desk while empty. Overlaps the glass by a hair so no air gap shows. wave(frame,r,a) = extra surface height"""
    x0,y0,z0=at; a=np.linspace(0,2*np.pi,seg,endpoint=False); rw=lambda z:R-wall-.002+(wall-.015)*(z-floor-.06)/(H-floor-.06)+.004; fr=[]; b=floor-.005
    for f in range(K.F0,K.F0+K.T):
        d=lv(f); h=b+max(.004,d); zs=[b,b+.02,b+.075]+list(np.linspace(b+.105,h,8) if h>b+.2 else np.linspace(b+.077,max(b+.079,h),8)); zs=[min(z,h) for z in zs]; rs=[R-.088,R-.075,rw(b+.075)]+[rw(z) for z in zs[3:]]; V=[(0*q,0*q,b) for q in a]; V+=[(r*math.cos(q),r*math.sin(q),z) for r,z in zip(rs,zs) for q in a]
        for r in (rw(h)-.05)*np.linspace(1,0,rings): V+=[(r*math.cos(q),r*math.sin(q),h-.022+(wave(f,r,q) if wave else 0)) for q in a]
        V=np.array(V)+[x0,y0,z0]; V[:,2]-=0 if d>.004 else 9; fr.append(V)
    k=len(fr[0])//seg; o=K.mesh(name,fr[0],[(i*seg+j,i*seg+(j+1)%seg,(i+1)*seg+(j+1)%seg,(i+1)*seg+j) for i in range(k-1) for j in range(seg)],m); o.visible_shadow=False; K.anim(o,fr); return o
def curve(P,n=120,sm_=13):
    """smooth, evenly spaced points along a rough polyline"""
    P=np.asarray(P,float); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; u=np.linspace(0,d[-1],n); Q=np.stack([np.interp(u,d,P[:,i]) for i in range(P.shape[1])],1); k=np.hanning(sm_+2)[1:-1]; k/=k.sum(); h=sm_//2; Q=np.stack([np.convolve(np.pad(Q[:,i],h,mode='reflect',reflect_type='odd'),k,'valid') for i in range(Q.shape[1])],1); return Q
def watch(G,t=40,big=True):
    """faces of two people watching something happen at frame t: Bob is amazed, Luna is pleased"""
    face,b=G['face'],G['blink']; w=lambda *a:list(a); q=1. if big else .35
    face('Bob',dict(browInnerUp=w((1,.35),(t,.85*q),(t+68,.5)),eyeWide=w((1,.1),(t,.7*q),(t+60,.25)),jawOpen=w((1,.02),(t+4,.26*q),(t+55,.05)),mouthSmile=w((1,.3),(t+8,.12),(t+75,.6)),eyeBlink=b([10,t+34,t+68,t+98])))
    face('Luna',dict(browInnerUp=w((1,.2),(t+6,.45*q),(t+68,.3)),eyeWide=w((1,.1),(t+6,.25*q),(t+50,.15)),mouthSmile=w((1,.3),(t+12,.6),(t+60,1.)),eyeBlink=b([12,t+22,t+58,t+93])))
class Pour:
    """water falling from a lip at height zl (out of the picture): gravity, slow motion, a stream that thins as it speeds up; the level rises at the rate the water arrives"""
    def __init__(s,zl,slow,f1,f2,LV,v0=.12,rs=.075): s.zl,s.f1,s.f2,s.LV,s.v0,s.rs=zl,f1,f2,LV,v0,rs; s.g=9.81/.04/(30*slow)**2; t=(-v0+math.sqrt(v0*v0+2*s.g*(zl-.2)))/s.g; s.ta,s.tb=f1+t,f2+t
    def level(s,f): return s.LV*min(1,max(0,(f-s.ta)/(s.tb-s.ta)))
    def fall(s,t): return s.v0*t+.5*s.g*t*t if t>0 else 0.
    def wave(s,f,r,q): return .016*math.exp(-1.6*r)*math.sin(10*r-1.1*f)*smooth(s.ta,s.ta+6,f)*(1-smooth(s.tb,s.tb+34,f))
    def stream(s,K,name,m,z0=.14,at=(0,0),n=60,k=20):
        fr=[]
        for f in range(K.F0,K.F0+K.T):
            low=s.zl-(z0+s.level(f)); a=min(s.fall(f-s.f1),low+.02); b=s.fall(f-s.f2); V=[]; on=a>b+.01
            for i in range(n):
                y=b+(a-b)*i/(n-1); r=s.rs*math.sqrt(s.v0*2/math.sqrt(s.v0*s.v0*4+2*s.g*y))*(1+.05*math.sin(y*5-f*1.3)) if on else 0; r*=min(1,i*.5+.02,(n-1-i)*.5+(.6 if a>=low else .02)); V+=[(at[0]+r*math.cos(q),at[1]+r*math.sin(q),s.zl-y if on else -5) for q in np.linspace(0,2*np.pi,k,endpoint=False)]
            fr.append(np.array(V))
        o=K.mesh(name,fr[0],[(i*k+j,(i+1)*k+j,(i+1)*k+(j+1)%k,i*k+(j+1)%k) for i in range(n-1) for j in range(k)],m); K.anim(o,fr); o.visible_shadow=False; return o
def coin(K,name,r,h,m,at=(0,0,0),rot=0.,seg=160,rings=40):
    """a coin with a raised rim, a ring of dots and a gear on its face"""
    a=np.linspace(0,2*np.pi,seg,endpoint=False); V=[(0,0,0)]+[(r*.985*math.cos(q),r*.985*math.sin(q),0) for q in a]; e=lambda q,w:1/(1+math.exp(-q/w))
    for z in(.012*r,.5*h,h-.012*r): V+=[(r*(1-.004*(i%2))*math.cos(q),r*(1-.004*(i%2))*math.sin(q),z) for i,q in enumerate(a)]
    for x in np.linspace(.985,.02,rings):
        for q in a:
            z=0. if x>.90 else -.05*r*e(.90-x,.006); g=.52+.07*np.tanh(6*math.cos(8*q)); z+=.04*r*e(g-x,.008)-.04*r*e(.24-x,.008); u=((q*36/(2*np.pi))%1-.5)*2*np.pi*.79/36; z+=.03*r*e(.018-math.hypot(u,x-.79),.004); V.append((r*x*math.cos(q),r*x*math.sin(q),h+z))
    L=4+rings; F=[(0,1+(j+1)%seg,1+j) for j in range(seg)]+[(1+i*seg+j,1+i*seg+(j+1)%seg,1+(i+1)*seg+(j+1)%seg,1+(i+1)*seg+j) for i in range(L-1) for j in range(seg)]+[tuple(1+(L-1)*seg+j for j in range(seg))]
    o=K.mesh(name,V,F,m); o.location=at; o.rotation_euler=(0,0,rot); return o
def dusk(bpy,env=.10,sun=0.,fill=.25):
    """evening: the room's daylight turned down (called from a shot's tweak)"""
    for n in bpy.context.scene.world.node_tree.nodes:
        if n.type=='BACKGROUND':
            i=n.inputs[1]
            for l in list(i.links): bpy.context.scene.world.node_tree.links.remove(l)
            i.default_value=(i.default_value or 1.)*env
    bpy.data.objects['sun'].data.energy*=sun; bpy.data.objects['bounce'].data.energy*=fill
def torch(K,name,path,E,aim,r=.17,size=.022,cone=70,col=(1.,.86,.66),L=1.75):
    """a small flashlight; path(frame)->(x,y,z) of its lamp, aim (x,y,z) or aim(frame), E(frame) its power, L its length. Small lamp = sharp shadows"""
    bpy=K.bpy; al=K.mat(name+'M',(.62,.05,.04),rough=.35,coat=.3); mt=K.mat(name+'R',(.75,.75,.77),rough=.2,metal=1); body=K.lathe(name+'body',[(0,-L),(.10,-L),(.12,-L+.03),(.12,-min(.62,L-.1)),(r*.95,-.30),(r,-.27),(r,.02),(r*.93,.05),(r*.88,.02),(r*.86,-.02),(.05,-.16),(0,-.17)],al,(0,0,0),56); ring=K.lathe(name+'ring',[(r*.99,-.20),(r*1.06,-.18),(r*1.06,-.10),(r*.99,-.08)],mt,(0,0,0),56)
    m,t,p=K.nt(name+'L'); t.nodes.remove(p); e=t.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(*col,1); e.inputs[1].default_value=14.; t.links.new(e.outputs[0],next(x for x in t.nodes if x.type=='OUTPUT_MATERIAL').inputs[0]); disc=K.lathe(name+'disc',[(0,.0),(r*.86,.0),(r*.86,-.01)],m,(0,0,0),40)
    l=bpy.data.lights.new(name,'SPOT'); l.shadow_soft_size=size; l.spot_size=math.radians(cone); l.spot_blend=.35; l.color=col; lo=bpy.data.objects.new(name+'spot',l); K.col.objects.link(lo)
    for f in range(K.F0,K.F0+K.T):
        P=K.V(path(f)); q=(K.V(aim(f) if callable(aim) else aim)-P).normalized(); a=q.to_track_quat('Z','Y'); b=q.to_track_quat('-Z','Y')
        for o in(body,ring,disc): o.rotation_mode='QUATERNION'; o.rotation_quaternion=a; o.location=P; o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_quaternion',frame=f)
        lo.rotation_mode='QUATERNION'; lo.rotation_quaternion=b; lo.location=P+q*.07; lo.keyframe_insert('location',frame=f); lo.keyframe_insert('rotation_quaternion',frame=f); l.energy=E(f); l.keyframe_insert('energy',frame=f)
    for o in(body,ring,disc): o.visible_shadow=False
    return body

def dryer(K,M,led=None):
    """hair dryer; its axis is z of M (4x4), back at 0, mouth (radius .25) at z 3. led: frames when it runs, as (first, last) pairs -> small lamp. Returns its parts"""
    bd=K.mat('dryer',(.03,.28,.30),rough=.28,coat=.6); dk=K.mat('dryerdark',(.03,.03,.033),rough=.5); st=K.mat('dryersteel',(.7,.7,.72),rough=.22,metal=1); O=[]
    O+=[K.lathe('dryer',[(0,.10),(.80,.10),(.94,.14),(1.0,.26),(1.02,.55),(1.0,1.15),(.88,1.75),(.66,2.10),(.60,2.16),(0,2.16)],bd),K.lathe('dryerfoot',[(0,0),(.88,0),(.92,.03),(.92,.10),(.80,.12)],dk),K.lathe('dryerring',[(.60,2.14),(.64,2.15),(.64,2.24),(.58,2.26)],st),K.lathe('dryernozzle',[(.57,2.24),(.52,2.45),(.36,2.72),(.29,2.90),(.285,3.),(.25,3.),(.25,2.85),(.30,2.6),(0,2.5)],dk)]
    O+=[K.box('dryerhandle',(.62,2.5,.62),(0,1.75,.95),bd,.22,(.10,0,0),6),K.box('dryerswitch',(.22,.34,.10),(0,1.55,1.29),dk,.03,(.10,0,0))]
    if led:
        lm=K.mat('dryerlamp',(.05,.4,.08),rough=.3,emit=((.2,1.,.3),1.)); l=K.lathe('dryerlamp',[(0,.05),(.05,.035),(.07,0)],lm,(0,-1.01,.8),24,(math.pi/2,0,0)); O.append(l); i=next(n for n in lm.node_tree.nodes if n.type=='BSDF_PRINCIPLED').inputs['Emission Strength']
        for f in range(K.F0,K.F0+K.T): i.default_value=4. if any(a<=f<=b for a,b in led) else 0.; i.keyframe_insert('default_value',frame=f)
    K.bpy.context.view_layer.update()
    for o in O: o.matrix_world=K.M(M)@o.matrix_world
    return O
def clips(K,name,at,top,rel,grip=.03,ax=1,lift=0):
    """two small steel jaws on a rod hanging from height top; they hold a thing at point at and open at frame rel. ax: 1 = open along y, 0 = along x. lift: how far the whole clip rises out of the way after letting go"""
    st=K.mat('clipsteel',(.7,.7,.72),rough=.25,metal=1); x,y,z=at; h=z+.30; rd=K.cyl(name+'rod',.03,top-h,(x,y,(top+h)/2),st); yk=K.box(name+'yoke',(.12,.12,.10),(x,y,h),st,.02); up=lambda f:lift*smooth(rel+2,rel+34,f)
    if lift: [K.key(o,lambda f,o=o,c=c:((x,y,c+up(f)),None)) for o,c in((rd,(top+h)/2),(yk,h))]
    for d in(-1,1):
        g=K.box(f'{name}jaw{d}',(.12,.05,.36) if ax else (.05,.12,.36),(0,0,0),st,.012)
        for v in g.data.vertices: v.co.z-=.15
        for f in range(K.F0,K.F0+K.T):
            o=smooth(rel-2,rel+1,f)*.5+.04; g.location=(x+(0 if ax else d*grip),y+(d*grip if ax else 0),h+up(f)); g.rotation_euler=(d*o,0,0) if ax else (0,-d*o,0); g.keyframe_insert('rotation_euler',frame=f); g.keyframe_insert('location',frame=f)
def rrect(hx,hy,r,n=96):
    """n points round a rectangle with rounded corners, evenly matched between sizes"""
    r=min(r,hx*.999,hy*.999); q=n//4; P=[]
    for i,(sx,sy) in enumerate(((1,1),(-1,1),(-1,-1),(1,-1))):
        for j in range(q): a=(i+j/(q-1))*math.pi/2; P.append((sx*(hx-r)+r*math.cos(a),sy*(hy-r)+r*math.sin(a)))
    return np.array(P)
def loft(K,name,L,m,caps=(True,True)):
    """skin through closed loops (each n x 3)"""
    n=len(L[0]); V=np.concatenate(L); F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(L)-1) for j in range(n)]
    if caps[0]: F.append(tuple(range(n))[::-1])
    if caps[1]: F.append(tuple((len(L)-1)*n+j for j in range(n)))
    return K.mesh(name,V,F,m)
def lay(P,z): return np.c_[P,np.full(len(P),z)]
def tank(K,name,hx,hy,H,at=(0,0,0),wall=.06,floor=.10,m=None):
    """open glass box; hx, hy = inside half sizes. The extra rings near the rims keep the walls optically flat (smoothed normals)"""
    m=m or K.mat('glass',(.97,.99,.985),rough=0,trans=1,ior=1.47); w=wall; o=loft(K,name,[lay(rrect(hx+w-.03,hy+w-.03,.10),0),lay(rrect(hx+w,hy+w,.12),.03),lay(rrect(hx+w,hy+w,.12),.04),lay(rrect(hx+w,hy+w,.12),H-.025),lay(rrect(hx+w,hy+w,.12),H-.015),lay(rrect(hx+w-.015,hy+w-.015,.11),H),lay(rrect(hx+.015,hy+.015,.08),H),lay(rrect(hx,hy,.07),H-.015),lay(rrect(hx,hy,.07),H-.025),lay(rrect(hx,hy,.07),floor+.04),lay(rrect(hx,hy,.07),floor+.03),lay(rrect(hx-.03,hy-.03,.05),floor)],m); o.visible_shadow=False; o.location=at; return o
def pool(K,name,hx,hy,lv,m,at=(0,0,0),floor=.10,hole=None,wave=None,rings=16):
    """water in tank(hx,hy): lv(f) = surface height above the desk. hole(f) = (x,y,[(hx,hy,z)...]) dent of a floating hull, first = at the surface, last = its bottom. wave(f,x,y) = extra height"""
    fr=[]; e=.004; O_=rrect(hx+e,hy+e,.07)
    for f in range(K.F0,K.F0+K.T):
        h=lv(f); L=[lay(rrect(hx-.03,hy-.03,.05),floor-e),lay(O_,floor+.03),lay(O_,h-.05),lay(O_,h+.022),lay(rrect(hx-.02,hy-.02,.06),h+.006)]
        x,y,D=hole(f) if hole else (0,0,[(.02,.02,h)]); I=rrect(D[0][0],D[0][1],.18)+[x,y]; B=rrect(hx-.05,hy-.05,.06)
        for u in np.linspace(0,1,rings): P=B*(1-u)+I*u; L.append(np.c_[P,h+(np.array([wave(f,a,b) for a,b in P])*min(1,u*6+.15) if wave else 0*P[:,0])])
        for a,b,z in D[1:]: L.append(lay(rrect(a,b,.18)+[x,y],z))
        fr.append(np.concatenate(L)+np.array(at))
    n=96; k=len(fr[0])//n; o=K.mesh(name,fr[0],[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(k-1) for j in range(n)]+[tuple(range(n))[::-1],tuple((k-1)*n+j for j in range(n))],m); o.visible_shadow=False; K.anim(o,fr); return o
def layer(K,name,at,R,H,lo,hi,m,wall=.045,floor=.14,wave=None,seg=72,rings=9):
    """a liquid lying on another one in glassware(R,H): from height lo(f) to hi(f) above the glass floor (both functions); hidden while thinner than a hair. wave(f,r,a) moves its top, wave0 = its underside follows the same wave at 40 %"""
    x0,y0,z0=at; a=np.linspace(0,2*np.pi,seg,endpoint=False); rw=lambda z:R-wall-.002+(wall-.015)*(z-floor-.06)/(H-floor-.06)+.004; fr=[]; c,s=np.cos(a),np.sin(a)
    for f in range(K.F0,K.F0+K.T):
        b,h=floor+lo(f)-.026,floor+hi(f); ok=h-b>.034; h=max(h,b+.034); L=[]; w=(lambda r:np.array([wave(f,r,q) for q in a])) if wave else (lambda r:0*a)
        for r in (rw(b)-.02)*np.linspace(.001,1,rings): L.append(np.c_[r*c,r*s,b+.4*w(r)])
        for u in np.linspace(.12,1,7): z=b+(h-b)*u; L.append(np.c_[rw(z)*c,rw(z)*s,np.full(seg,z)])
        for r in (rw(h)-.05)*np.linspace(1,.001,rings): L.append(np.c_[r*c,r*s,h-.016+w(r)])
        fr.append(np.concatenate(L)+[x0,y0,z0-(0 if ok else 9)])
    k=len(fr[0])//seg; o=K.mesh(name,fr[0],[(i*seg+j,i*seg+(j+1)%seg,(i+1)*seg+(j+1)%seg,(i+1)*seg+j) for i in range(k-1) for j in range(seg)],m); o.visible_shadow=False; K.anim(o,fr); return o
def gantry(K,x0,x1,z,xp,y=0.,back=1.8):
    """wooden stand: a beam along x at height z from x0 to x1, on a post behind at x = xp"""
    wd=K.wood('post',(.45,.27,.13),(.70,.48,.27),axis=2,rough=.5); wx=K.wood('beam',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); K.box('beam',(x1-x0,.28,.26),((x0+x1)/2,y,z),wx,.02); K.box('beamb',(.26,back+.2,.24),(xp,y+back/2,z),wd,.02); K.box('post',(.32,.32,z+.108),(xp,y+back,(z+.108)/2),wd,.02); K.box('foot',(1.8,1.8,.16),(xp,y+back,.08),wx,.03)
def lampstand(K,at,aim,E,py,m,base,r=.24,cone=62,col=(1.,.90,.74),size=.05):
    """a flashlight held over the scene by an arm from a post behind it (post at depth py); E(frame) = its power"""
    P,A=np.array(at,float),np.array(aim,float); q=(A-P)/np.linalg.norm(A-P); c=P-q*1.0; torch(K,'torch',lambda f:tuple(P),E,tuple(A),r=r,size=size,cone=cone,col=col); s=math.atan2(q[1],-q[2])
    K.box('lpost',(.20,.20,c[2]+.12),(P[0],py,(c[2]+.12)/2+.08),m,.02); K.cyl('lfoot',.62,.10,(P[0],py,.05),base,None,.02,56); K.box('larm',(.13,abs(py-c[1])+.10,.13),(P[0],(py+c[1])/2,c[2]+.02),m,.02); K.box('lclamp',(.34,.34,.24),tuple(c),m,.03,(s,0,0))
    e=next(n for n in K.bpy.data.materials['torchL'].node_tree.nodes if n.type=='EMISSION').inputs[1]; mx=max(E(f) for f in range(K.F0,K.F0+K.T)) or 1.
    for f in range(K.F0,K.F0+K.T): e.default_value=.1+16*E(f)/mx; e.keyframe_insert('default_value',frame=f)
def candle(K,at,HC,lit,FL=.62,R=.24,power=26.,free=None,tag=''):
    """a wax candle in a brass dish: HC = height of the wax, lit(frame) 0..1 = size of the flame, free(frame) = flame length factor (a thing held in it makes it shorter); lights its surroundings"""
    x,y,z=at; br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1)
    K.lathe('wax'+tag,[(0,.12),(R+.02,.12),(R,.17),(R,HC-.05),(R-.03,HC),(R-.07,HC-.01),(R*.5,HC-.05),(0,HC-.06)],K.mat('waxm',(.90,.84,.70),rough=.35,sss=.5,sssr=(.5,.28,.14),coat=.2),(x,y,z),64); K.lathe('dish'+tag,[(0,0),(.50,0),(.56,.05),(.58,.13),(.54,.13),(.51,.08),(0,.07)],br,(x,y,z),64); K.tube('wick'+tag,[(x,y,z+HC-.08),(x,y,z+HC+.02),(x+.008,y,z+HC+.07),(x+.02,y,z+HC+.10)],.013,K.mat('wickm',(.02,.02,.02),rough=.9),8)
    return flame(K,(x,y,z+HC),lit,FL,power,free,tag)
def flame(K,at,lit,FL=.62,power=26.,free=None,tag=''):
    """a candle or match flame standing on the point at; see candle"""
    bpy=K.bpy; x,y,z=at; free=free or (lambda f:1.); TT=range(K.F0,K.F0+K.T)
    mt,t,pr=K.nt('flame'+tag); n=t.nodes.new; L=t.links.new; ou=next(q for q in t.nodes if q.type=='OUTPUT_MATERIAL'); tc=n('ShaderNodeTexCoord'); sx=n('ShaderNodeSeparateXYZ'); L(tc.outputs['Object'],sx.inputs[0]); mr=n('ShaderNodeMapRange'); mr.inputs[1].default_value=0; mr.inputs[2].default_value=FL; L(sx.outputs[2],mr.inputs[0]); rp=n('ShaderNodeValToRGB'); e=rp.color_ramp.elements; e[0].position=0; e[0].color=(.02,.06,.45,1); e[1].position=1; e[1].color=(1.,.30,.03,1); q=e.new(.18); q.color=(.9,.28,.05,1); q=e.new(.45); q.color=(1.,.62,.18,1); L(mr.outputs[0],rp.inputs[0]); em=n('ShaderNodeEmission'); em.inputs[1].default_value=5.; L(rp.outputs[0],em.inputs[0]); L(em.outputs[0],ou.inputs[0])
    u=np.linspace(0,1,34); a=np.linspace(0,2*np.pi,28,endpoint=False); fr=[]; w=.098*np.sqrt(np.clip(u,0,1))*(1-u)**.62*1.9*FL/.62; P=bpy.data.lights.new('flamel'+tag,'POINT'); P.color=(1.,.62,.28); P.shadow_soft_size=.12; o=bpy.data.objects.new('flamel'+tag,P); K.col.objects.link(o); o.location=(x,y,z+FL*.55); o.visible_camera=False; o.visible_glossy=False; o.visible_transmission=False
    for f in TT:
        k=lit(f); fl=.94+.05*math.sin(f*.31)+.02*math.sin(f*.83); h=FL*fl*k*free(f); cx=.02*math.sin(f*.21)*u**2; V=np.stack([cx[:,None]+w[:,None]*np.cos(a)*(k**.5),w[:,None]*np.sin(a)*(k**.5),np.repeat((h*u)[:,None],28,1)],-1).reshape(-1,3); fr.append(V if k>.02 else np.zeros((34*28,3))+[0,0,-z-.3]); P.energy=power*fl*k; P.keyframe_insert('energy',frame=f)
    m=K.mesh('flame'+tag,fr[0],[(i*28+j,i*28+(j+1)%28,(i+1)*28+(j+1)%28,(i+1)*28+j) for i in range(33) for j in range(28)],mt); K.anim(m,fr); m.location=(x+.012,y,z+.05); m.visible_shadow=False; return m
def puffmat(K,col=(.92,.95,1.),e=.75):
    """soft see-through mist for round shells: thick in the middle, nothing at the rim; the object colour's alpha is the density"""
    pm=K.nt('puffm')[0]; t=pm.node_tree; p=next(n for n in t.nodes if n.type=='BSDF_PRINCIPLED'); t.nodes.remove(p); n=t.nodes.new; out=next(x for x in t.nodes if x.type=='OUTPUT_MATERIAL'); lw=n('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.5; iv=n('ShaderNodeMath'); iv.operation='SUBTRACT'; iv.inputs[0].default_value=1.; t.links.new(lw.outputs['Facing'],iv.inputs[1]); pw=n('ShaderNodeMath'); pw.operation='POWER'; pw.inputs[1].default_value=3.; t.links.new(iv.outputs[0],pw.inputs[0]); oi=n('ShaderNodeObjectInfo'); mu=n('ShaderNodeMath'); mu.operation='MULTIPLY'; t.links.new(pw.outputs[0],mu.inputs[0]); t.links.new(oi.outputs['Alpha'],mu.inputs[1]); tr=n('ShaderNodeBsdfTransparent'); em=n('ShaderNodeEmission'); em.inputs[0].default_value=(*col,1); em.inputs[1].default_value=e; mx=n('ShaderNodeMixShader'); t.links.new(mu.outputs[0],mx.inputs[0]); t.links.new(tr.outputs[0],mx.inputs[1]); t.links.new(em.outputs[0],mx.inputs[2]); t.links.new(mx.outputs[0],out.inputs[0]); return pm
