"""Ep 68: three drops of blue ink in cold water and in hot water. The flow in both glasses is solved (flow.py). Units: 1 = 4 cm; z 0 = desk."""
import sys,os,math,numpy as np; sys.path[:0]=['pipeline/v4',os.path.dirname(os.path.abspath(__file__))]; from props import Kit,watch,glassware,liquid,tight
import flow
BOOKS=[]; DESK_Z=0.; TOP=0.; N=280; RG,HG=1.35,2.95; FLR=.14; LW=2.2; B=.9; GX=1.52; T0=44; ST=9; OUT=(52,52,44); G_=245/900; TIP=B+FLR+LW+1.15
who=dict(Bob=('ep005:K',(-1.35,-2.75,0,-50),0),Luna=('ep009:U',(1.35,-2.75,0,-145),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn)); W=os.environ.get('MB_V2_WORK','/tmp')+'/v4/ep068'
ink=lambda hot:np.minimum(flow.run(hot,f'{W}/f{hot}.npy').astype(np.float32),.05)
def cloud(K,name,x,hot):
    """ink per cell packed three to a point in a hidden mesh; geometry nodes turn that into a volume"""
    bpy=K.bpy; F=ink(hot); nx,ny,nz=OUT; m=nx*ny*nz; q=-(-m//3); V=np.zeros((K.T,q*3),np.float32)
    for i,f in enumerate(range(K.F0,K.F0+K.T)): V[i,:m]=F[min(max(f,0),N-1)].reshape(-1)
    d=K.mesh(name+'data',V[0].reshape(-1,3).tolist(),[],None); K.anim(d,V.reshape(K.T,q,3)); d.hide_render=True
    o=K.mesh(name,[(0,0,0)],[],None); g=bpy.data.node_groups.new(name,'GeometryNodeTree'); g.interface.new_socket('Geometry',in_out='OUTPUT',socket_type='NodeSocketGeometry'); n=g.nodes; L=g.links.new
    def mt(op,a,b=None,ty='ShaderNodeMath'):
        k=n.new(ty); k.operation=op
        for s,v in zip(k.inputs,(a,b)):
            if v is None: continue
            if isinstance(v,(int,float)): s.default_value=v
            else: L(v,s)
        return k.outputs[0]
    lo=np.array([x-1.3,-1.3,B+FLR]); c=np.array([2.6/nx,2.6/ny,LW/nz]); a=lo+c/2; b=lo+c*(np.array(OUT)-.5); p=n.new('GeometryNodeInputPosition'); s=n.new('ShaderNodeSeparateXYZ'); L(p.outputs[0],s.inputs[0]); I=[mt('ROUND',mt('DIVIDE',mt('SUBTRACT',s.outputs[k],float(a[k])),float(c[k]))) for k in range(3)]
    ix=mt('ADD',mt('MULTIPLY',mt('ADD',mt('MULTIPLY',I[0],float(ny)),I[1]),float(nz)),I[2]); j=mt('FLOOR',mt('DIVIDE',mt('ADD',ix,.25),3.)); r=mt('SUBTRACT',ix,mt('MULTIPLY',j,3.))
    ob=n.new('GeometryNodeObjectInfo'); ob.inputs['Object'].default_value=d; p2=n.new('GeometryNodeInputPosition'); si=n.new('GeometryNodeSampleIndex'); si.data_type='FLOAT_VECTOR'; si.domain='POINT'; L(ob.outputs['Geometry'],si.inputs['Geometry']); L(p2.outputs[0],si.inputs['Value']); L(j,si.inputs['Index']); sp=n.new('ShaderNodeSeparateXYZ'); L(si.outputs[0],sp.inputs[0])
    den=mt('ADD',mt('ADD',mt('MULTIPLY',sp.outputs[0],mt('LESS_THAN',r,.5)),mt('MULTIPLY',sp.outputs[1],mt('MULTIPLY',mt('GREATER_THAN',r,.5),mt('LESS_THAN',r,1.5)))),mt('MULTIPLY',sp.outputs[2],mt('GREATER_THAN',r,1.5)))
    v=n.new('GeometryNodeVolumeCube'); L(den,v.inputs['Density']); v.inputs['Min'].default_value=tuple(a); v.inputs['Max'].default_value=tuple(b)
    for k,z in zip('XYZ',OUT): v.inputs['Resolution '+k].default_value=z
    mat=bpy.data.materials.new(name); mat.use_nodes=True; t=mat.node_tree; t.nodes.clear(); ab=t.nodes.new('ShaderNodeVolumeAbsorption'); ab.inputs['Color'].default_value=(.0,.30,.90,1); at=t.nodes.new('ShaderNodeAttribute'); at.attribute_name='density'; mu=t.nodes.new('ShaderNodeMath'); mu.operation='MULTIPLY'; mu.inputs[1].default_value=1400.; ou=t.nodes.new('ShaderNodeOutputMaterial'); t.links.new(at.outputs['Fac'],mu.inputs[0]); t.links.new(mu.outputs[0],ab.inputs['Density']); t.links.new(ab.outputs[0],ou.inputs['Volume'])
    sm=n.new('GeometryNodeSetMaterial'); sm.inputs['Material'].default_value=mat; go=n.new('NodeGroupOutput'); L(v.outputs[0],sm.inputs['Geometry']); L(sm.outputs[0],go.inputs[0]); md=o.modifiers.new('v','NODES'); md.node_group=g; o.visible_shadow=False; return o
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); wd=K.wood('stand',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); K.box('plank',(6.3,3.1,B),(0,0,B/2),wd,.05); wt=K.mat('water',(.90,.97,.99),rough=0,trans=1,ior=1.333); gl=K.mat('pip',(.97,.99,.985),rough=0,trans=1,ior=1.47); bl=K.mat('inkdrop',(.01,.06,.45),rough=.1,coat=1); ru=K.mat('teat',(.75,.10,.07),rough=.5)
    for hot,x,c in((0,-GX,(.05,.22,.62)),(1,GX,(.75,.07,.05))):
        nm='hot' if hot else 'cold'; K.cyl(nm+'mat',RG+.12,.05,(x,0,B+.025),K.mat(nm+'felt',c,rough=.9)); z0=B+.05
        glassware(K,nm+'glass',(x,0,B),RG,HG); rip=lambda f,r,q:sum(.010*math.exp(-(f-t)/7)*math.sin(9*r-.7*(f-t))*min(1,(f-t)/3) for t in(T0,T0+ST,T0+2*ST) if f>t); liquid(K,nm+'water',(x,0,B),RG,HG,lambda f:LW,wt,wave=rip); cloud(K,nm+'ink',x,hot)
        px=x+.04; K.lathe(nm+'pipette',tight([(0,TIP),(.028,TIP),(.034,TIP+.25),(.11,TIP+.5),(.11,TIP+1.5),(0,TIP+1.5)]),gl,(px,0,0),32); K.lathe(nm+'inkin',[(0,TIP+.06),(.018,TIP+.06),(.022,TIP+.25),(.085,TIP+.5),(.085,TIP+.95),(0,TIP+.95)],bl,(px,0,0),32); K.lathe(nm+'teat',[(.125,TIP+1.42),(.135,TIP+1.5),(.16,TIP+1.7),(.16,TIP+2.1),(.09,TIP+2.35),(0,TIP+2.38)],ru,(px,0,0),32)
        for i in range(3):
            hit=T0+i*ST; zt=B+FLR+LW; h=TIP-.07-zt; rel=hit-math.sqrt(2*h/G_); o=K.lathe(f'{nm}drop{i}',[(0,-.055)]+[(.055*math.cos(t),.055*math.sin(t)) for t in np.linspace(-1.3,1.2,10)]+[(0,.07)],bl,(px,0,0),20)
            for f in TT: s=1e-3 if f<rel-7 or f>hit+1 else min(1,(f-rel+7)/7); z=TIP-.07*s-.5*G_*max(0,f-rel)**2; o.location=(px,0,max(z,zt-.09)); o.scale=(s,)*3; o.keyframe_insert('location',frame=f); o.keyframe_insert('scale',frame=f)
def faces(G,shot): watch(G,150,True)
if __name__=='__main__':
    for h in(0,1): F=ink(h); print('hot' if h else 'cold',F.shape,'share of the glass with visible ink',[round(float((F[f]>2e-4).mean()/.785),2) for f in(80,150,220,279)],'tint when mixed: optical depth %.2f'%(.15/750*1400*2.6))
