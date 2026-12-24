"""Ep 2 scenes: the Ep 1 performances on a bowl of water. python build.py A|B|C -> $MB_V2_WORK/v4/ep002/w{A,C}.blend
A: Bob's boots break the surface and he sinks (his plate deflection becomes sinking depth). C: both walk on a floating steel mesh."""
import os,sys,math,bpy,numpy as np; from mathutils import Vector,Matrix
W=os.environ['MB_V2_WORK']+'/'; sys.path.insert(0,'/home/user/Micro-build-/pipeline/v2'); sh=sys.argv[-1]; E=W+'v4/ep002/'
bpy.ops.wm.open_mainfile(filepath=W+f'v3/shot{sh}.blend'); s=bpy.context.scene; col=s.collection; N=s.frame_end; PRE=40; T=N+PRE; F0=1-PRE
from motion import pc2,cache
zb=max(v.co.z for v in bpy.data.objects['desk'].data.vertices); bpy.context.view_layer.update()
for o in list(bpy.data.objects):
    if o.name=='paper': bpy.data.objects.remove(o); continue
    if o.name.startswith('book_') and o.matrix_world.translation.y<8: bpy.data.objects.remove(o); continue
    if o.name.startswith('stationery_supplies_') and abs(o.matrix_world.translation.x)<4: o.matrix_world=Matrix.Translation((0,-3.4,0))@o.matrix_world
def mat(name): m=bpy.data.materials.new(name); m.use_nodes=True; t=m.node_tree; return m,t,next(n for n in t.nodes if n.type=='BSDF_PRINCIPLED')
def obj(name,V,F,m,smooth=True):
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(map(float,v)) for v in V],[],F); o=bpy.data.objects.new(name,me); col.objects.link(o); me.materials.append(m); me.polygons.foreach_set('use_smooth',[smooth]*len(F)); return o
# ---- bowl (30 cm across, 1 unit = 4 cm)
LEV=.0 if sh=='A' else -.035
P=[(0,zb+.16),(1.6,zb+.18),(2.6,zb+.5)]; hz=-zb; P+=[(2.6+1.35*math.sin(a*math.pi/2)**.9,zb+.5+(hz+.36-.5)*(1-math.cos(a*math.pi/2))) for a in np.linspace(.12,1,14)]
Q=[(4.05,.40),(4.13,.33)]+[(r+.16,z-.03) for r,z in P[:1:-1]]+[(1.75,zb+.12),(1.7,zb),(0,zb)]; prof=P+Q; nA=128; V=[(r*math.cos(a),r*math.sin(a),z) for r,z in prof for a in np.linspace(0,2*math.pi,nA,endpoint=False)]; F=[(i*nA+j,i*nA+(j+1)%nA,(i+1)*nA+(j+1)%nA,(i+1)*nA+j) for i in range(len(prof)-1) for j in range(nA)]
m,t,p=mat('glaze'); n=t.nodes.new; L=t.links.new; tc=n('ShaderNodeTexCoord'); a=n('ShaderNodeTexNoise'); a.inputs['Scale'].default_value=9; a.inputs['Detail'].default_value=8; L(tc.outputs['Object'],a.inputs['Vector']); r=n('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.34; r.color_ramp.elements[0].color=(.10,.24,.27,1); r.color_ramp.elements[1].position=.60; r.color_ramp.elements[1].color=(.30,.52,.53,1); L(a.outputs[0],r.inputs[0]); L(r.outputs[0],p.inputs['Base Color']); p.inputs['Roughness'].default_value=.22; p.inputs['Coat Weight'].default_value=.6; p.inputs['Coat Roughness'].default_value=.05
bowl=obj('bowl',V,F,m)
# ---- water: damped wave equation driven by the boots
PF=np.load(W+f'v3/perf_{sh}.npz',allow_pickle=True); who=dict(A=['Bob'],B=['Luna'],C=['Bob','Luna'])[sh]; feet=[]
for w in who:
    nm=list(PF[w+'_names']); X=PF[w+'_pose'].astype(float)
    for b in('foot_l','ball_l','foot_r','ball_r'): feet.append(X[:,nm.index(b)][:,:3,3])
feet=np.array(feet); print('feet z range',feet[...,2].min(),feet[...,2].max(),'T',feet.shape)
n_=230; R=3.96; ax=np.linspace(-R,R,n_); dx=ax[1]-ax[0]; Xg,Yg=np.meshgrid(ax,ax,indexing='ij'); inside=np.hypot(Xg,Yg)<R-.02; h=np.zeros((n_,n_)); v=h.copy(); c=1.9; sub=6; dt=1/30/sub; Hs=[]; G=lambda x,y,s_:np.exp(-((Xg-x)**2+(Yg-y)**2)/(2*s_*s_))
assert c*dt/dx<.7
for f in range(T):
    i=min(f,feet.shape[1]-1); j=max(0,i-1); src=np.zeros_like(h)
    for k in range(len(feet)):
        q=feet[k,i]; d=(q-feet[k,j])*30; sp=float(np.linalg.norm(d)); wet=float(np.clip((LEV+.16-q[2])/.12,0,1))
        if sp>.05 and wet>0: src+=wet*(.55*d[2]*-1.0*G(q[0],q[1],.09)+.9*min(sp,3)*(G(q[0]+.10*d[0]/(sp+1e-6),q[1]+.10*d[1]/(sp+1e-6),.08)-G(q[0]-.10*d[0]/(sp+1e-6),q[1]-.10*d[1]/(sp+1e-6),.08)))
    if sh!='A': src*=.25
    for _ in range(sub):
        p_=np.pad(h,1,mode='edge'); lap=(p_[2:,1:-1]+p_[:-2,1:-1]+p_[1:-1,2:]+p_[1:-1,:-2]-4*h)/dx**2; v+=dt*(c*c*lap-1.5*v-3*h+src*(5.0 if sh=="A" else 2.2)); pv=np.pad(v,1,mode='edge'); v+=.10*(pv[2:,1:-1]+pv[:-2,1:-1]+pv[1:-1,2:]+pv[1:-1,:-2]-4*v)*.25; h+=dt*v; h[~inside]*=.9
    Hs.append(h.copy())
Hs=np.array(Hs); print('ripple height units max',np.abs(Hs).max(),'rms late',Hs[-30:].std())
men=.055*np.exp(-np.clip(R-.03-np.hypot(Xg,Yg),0,None)/.07)   # meniscus at the wall
idx=-np.ones((n_,n_),int); idx[inside]=np.arange(inside.sum()); F=[(idx[i,j],idx[i+1,j],idx[i+1,j+1],idx[i,j+1]) for i in range(n_-1) for j in range(n_-1) if inside[i,j] and inside[i+1,j] and inside[i+1,j+1] and inside[i,j+1]]
fr=[np.stack([Xg[inside],Yg[inside],(LEV+hh+men)[inside]],1).astype(np.float32) for hh in Hs]
m,t,p=mat('water'); t.nodes.clear(); n=t.nodes.new; L=t.links.new; g=n('ShaderNodeBsdfGlass'); g.inputs['IOR'].default_value=1.333; g.inputs['Roughness'].default_value=0; g.inputs['Color'].default_value=(.93,.985,.98,1); tr=n('ShaderNodeBsdfTransparent'); tr.inputs[0].default_value=(.90,.97,.97,1); lp=n('ShaderNodeLightPath'); mx=n('ShaderNodeMixShader'); mxm=n('ShaderNodeMath'); mxm.operation='MAXIMUM'; L(lp.outputs['Is Shadow Ray'],mxm.inputs[0]); L(lp.outputs['Is Diffuse Ray'],mxm.inputs[1]); L(mxm.outputs[0],mx.inputs[0]); L(g.outputs[0],mx.inputs[1]); L(tr.outputs[0],mx.inputs[2]); o_=n('ShaderNodeOutputMaterial'); L(mx.outputs[0],o_.inputs[0])
wa=obj('water',fr[0],F,m); pc2(E+f'{sh}_water.pc2',fr,F0); cache(wa,E+f'{sh}_water.pc2',F0)
# ---- steel mesh disc: 1.5 mm pitch, 0.25 mm wire, 21 cm across
if sh=='C':
    RM=2.66; pit=.0375*1.0; wr=.0036; V=[];F=[]
    def wire(P0,P1,ph,ax_):
        ln=np.linalg.norm(np.subtract(P1,P0)); k=max(2,int(ln/(pit*1.0))+1); u=np.linspace(0,1,k); b0=len(V)
        for i,q in enumerate(u):
            c_=np.array(P0)*(1-q)+np.array(P1)*q; c_[2]+=wr*.9*(1 if (i+ph)%2 else -1)
            for a in(0,2.094,4.189): o=np.zeros(3); o[ax_]=math.cos(a)*wr; o[2]=math.sin(a)*wr; V.append(c_+o)
        for i in range(k-1):
            for a in range(3): F.append((b0+i*3+a,b0+i*3+(a+1)%3,b0+(i+1)*3+(a+1)%3,b0+(i+1)*3+a))
    q=np.arange(-int(RM/pit),int(RM/pit)+1)*pit; Z=-.012
    for i,y in enumerate(q):
        e=math.sqrt(max(0,RM**2-y*y)); 
        if e>.05: wire((-e,y,Z),(e,y,Z),i,1); wire((y,-e,Z),(y,e,Z),i+1,0)
    m,t,p=mat('steel'); p.inputs['Metallic'].default_value=1; p.inputs['Base Color'].default_value=(.62,.62,.60,1); p.inputs['Roughness'].default_value=.28; obj('mesh',V,F,m); print('mesh verts',len(V))
    bpy.ops.mesh.primitive_torus_add(major_radius=RM,minor_radius=.028,major_segments=160,minor_segments=12,location=(0,0,Z)); o=bpy.context.object; o.name='meshrim'; o.data.materials.append(m); [setattr(f_,'use_smooth',True) for f_ in o.data.polygons]
s.cycles.transmission_bounces=6; s.cycles.max_bounces=8
bpy.ops.wm.save_as_mainfile(filepath=E+f'w{sh}.blend'); print('SAVED',sh)
