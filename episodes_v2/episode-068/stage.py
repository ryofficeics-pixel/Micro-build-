"""Ep 68: a race. Bob drips blue ink into cold water, Luna into hot water. Nobody stirs. Bob's ink sinks and lies on the floor; Luna's glass turns blue by itself. Bob walks over, puts both hands on her glass: ouch, it is hot.
Scenes: D (both drip), H (Bob at the hot glass). The flow in both glasses is solved (flow.py). Units: 1 = 4 cm; z 0 = desk."""
import sys,os,math,numpy as np; sys.path[:0]=['pipeline/v4',os.path.dirname(os.path.abspath(__file__))]; from props import Kit,smooth as sm,glassware,liquid,tight
import flow
BOOKS=[]; DESK_Z=0.; TOP=0.; UP=np.array([0,0,1.]); NS=dict(D=200,H=210); N=280; Q=.60; RG,HG=1.35*Q,1.78; FLR=.14; LW=2.2*Q; B=.05; GX=.92; GC=dict(D=-.92,H=-1.62); T0=44; ST=9; OUT=(52,52,44); G_=245/900; TIP=B+FLR+LW+.50; W=os.environ.get('MB_V2_WORK','/tmp')+'/v4/ep068'
CLOCK=dict(D=lambda f:f,H=lambda f:130+.69*max(0,f))      # which frame of the solved flow is shown
ink=lambda hot:np.minimum(flow.run(hot,f'{W}/f{hot}.npy').astype(np.float32),.05)
def mix(F,t): t=min(max(t,0),N-1.001); i=int(t); return F[i]*(1-t+i)+F[i+1]*(t-i)
def cloud(K,name,x,hot,clock):
    """ink per cell packed three to a point in a hidden mesh; geometry nodes turn that into a volume"""
    bpy=K.bpy; F=ink(hot); nx,ny,nz=OUT; m=nx*ny*nz; q=-(-m//3); V=np.zeros((K.T,q*3),np.float32)
    for i,f in enumerate(range(K.F0,K.F0+K.T)): V[i,:m]=mix(F,clock(f)).reshape(-1)
    d=K.mesh(name+'data',V[0].reshape(-1,3).tolist(),[],None); K.anim(d,V.reshape(K.T,q,3)); d.hide_render=True
    o=K.mesh(name,[(0,0,0)],[],None); g=bpy.data.node_groups.new(name,'GeometryNodeTree'); g.interface.new_socket('Geometry',in_out='OUTPUT',socket_type='NodeSocketGeometry'); n=g.nodes; L=g.links.new
    def mt(op,a,b=None,ty='ShaderNodeMath'):
        k=n.new(ty); k.operation=op
        for s,v in zip(k.inputs,(a,b)):
            if v is None: continue
            if isinstance(v,(int,float)): s.default_value=v
            else: L(v,s)
        return k.outputs[0]
    lo=np.array([x-1.3*Q,-1.3*Q,B+FLR]); c=np.array([2.6*Q/nx,2.6*Q/ny,LW/nz]); a=lo+c/2; b=lo+c*(np.array(OUT)-.5); p=n.new('GeometryNodeInputPosition'); s=n.new('ShaderNodeSeparateXYZ'); L(p.outputs[0],s.inputs[0]); I=[mt('ROUND',mt('DIVIDE',mt('SUBTRACT',s.outputs[k],float(a[k])),float(c[k]))) for k in range(3)]
    ix=mt('ADD',mt('MULTIPLY',mt('ADD',mt('MULTIPLY',I[0],float(ny)),I[1]),float(nz)),I[2]); j=mt('FLOOR',mt('DIVIDE',mt('ADD',ix,.25),3.)); r=mt('SUBTRACT',ix,mt('MULTIPLY',j,3.))
    ob=n.new('GeometryNodeObjectInfo'); ob.inputs['Object'].default_value=d; p2=n.new('GeometryNodeInputPosition'); si=n.new('GeometryNodeSampleIndex'); si.data_type='FLOAT_VECTOR'; si.domain='POINT'; L(ob.outputs['Geometry'],si.inputs['Geometry']); L(p2.outputs[0],si.inputs['Value']); L(j,si.inputs['Index']); sp=n.new('ShaderNodeSeparateXYZ'); L(si.outputs[0],sp.inputs[0])
    den=mt('ADD',mt('ADD',mt('MULTIPLY',sp.outputs[0],mt('LESS_THAN',r,.5)),mt('MULTIPLY',sp.outputs[1],mt('MULTIPLY',mt('GREATER_THAN',r,.5),mt('LESS_THAN',r,1.5)))),mt('MULTIPLY',sp.outputs[2],mt('GREATER_THAN',r,1.5)))
    v=n.new('GeometryNodeVolumeCube'); L(den,v.inputs['Density']); v.inputs['Min'].default_value=tuple(a); v.inputs['Max'].default_value=tuple(b)
    for k,z in zip('XYZ',OUT): v.inputs['Resolution '+k].default_value=z
    mat=bpy.data.materials.new(name); mat.use_nodes=True; t=mat.node_tree; t.nodes.clear(); ab=t.nodes.new('ShaderNodeVolumeAbsorption'); ab.inputs['Color'].default_value=(.0,.30,.90,1); at=t.nodes.new('ShaderNodeAttribute'); at.attribute_name='density'; mu=t.nodes.new('ShaderNodeMath'); mu.operation='MULTIPLY'; mu.inputs[1].default_value=1400./Q; ou=t.nodes.new('ShaderNodeOutputMaterial'); t.links.new(at.outputs['Fac'],mu.inputs[0]); t.links.new(mu.outputs[0],ab.inputs['Density']); t.links.new(ab.outputs[0],ou.inputs['Volume'])
    sm=n.new('GeometryNodeSetMaterial'); sm.inputs['Material'].default_value=mat; go=n.new('NodeGroupOutput'); L(v.outputs[0],sm.inputs['Geometry']); L(sm.outputs[0],go.inputs[0]); md=o.modifiers.new('v','NODES'); md.node_group=g; o.visible_shadow=False; return o
PL=.45; DR=np.array([.80,0,.60]); HIT=[T0+i*ST for i in range(3)]; REL=[h-math.sqrt(2*(TIP-.05-(B+FLR+LW))/G_) for h in HIT]; XP,HB=2.09,1.0
side=lambda sd:np.array([sd*DR[0],0,DR[2]]); sq=lambda f:max(sm(r-7,r-1,f)*(1-sm(r+1,r+6,f)) for r in REL)
def tip(sd,f): b=sm(HIT[2]+10,HIT[2]+34,f); return np.array([sd*(GX+.02+.05*b),0,TIP+.05*b+.006*math.sin(f*.13+sd)])
def squeeze(sd):
    def g(f,Sm): c=tip(sd,f)+side(sd)*1.88*PL; return {s:(c+np.array([0,-sd*k*(.072-.020*sq(f)),0]),(-sd*.80,0,.60),(0,sd*k,0)) for s,k in(('l',1),('r',-1))}
    return g
TCH,OW=26,58      # Bob's palms reach the hot glass, and leave it
def ouch(f,Sm):
    a=sm(8,TCH,f); o=sm(OW,OW+7,f); w=(1-sm(186,206,f))*a; sh=.05*math.sin((f-OW)*.95)*sm(OW+8,OW+14,f)*(1-sm(110,126,f)); R_={}
    for s,k in(('l',1),('r',-1)):
        g=np.array([GX-RG-.055,k*.20,1.16]); h=Sm+np.array([.30,k*.15,-.02+k*sh]); R_[s]=(g*(1-o)+h*o,(.18*(1-o)+.25*o,0,.98),(1-o*.999,-k*o*.5,.0),w)
    return R_
fb=lambda f,x,y:(HB,UP); f0=lambda f,x,y:(0.,UP)
yw=lambda K_,a:(lambda f:(K_(f)[0]+a,)+tuple(K_(f)[1:]))      # the clips look 35 degrees aside: turn the head back
TAKES=dict(
 D=dict(N=NS['D'],cast=dict(Bob=dict(clip='shrug2',start=lambda i:12+max(0,i)*.3,x=-XP,y=0,stand=(-XP,0),aim=0,floor=fb,neck=.4,curl=(30,38,24),hold=squeeze(-1),lift=lambda f:-13+7*sm(HIT[2]+10,HIT[2]+34,f)-11*sm(112,136,f),keys=lambda f:(-30*sm(168,184,f),-12-4*sm(112,134,f)*(1-sm(160,176,f))+14*sm(164,182,f),0)),
                            Luna=dict(clip='scare2',start=lambda i:150+max(0,i)*.3,x=XP,y=.04,stand=(XP,.04),aim=180,floor=fb,neck=.4,curl=(30,38,24),hold=squeeze(1),lift=lambda f:-12+5*sm(HIT[2]+10,HIT[2]+34,f),keys=lambda f:(58*sm(70,125,f),-16,0)))),
 H=dict(N=NS['H'],cast=dict(Bob=dict(clip='shrug2',start=lambda i:12+max(0,i)*.3,x=-.43,y=0,stand=(-.43,0),aim=0,floor=f0,neck=.4,curl=(8,10,6),hold=ouch,lift=lambda f:-7*sm(8,TCH,f)*(1-sm(OW,OW+8,f))+9*sm(OW,OW+8,f)*(1-sm(OW+30,OW+56,f)),keys=lambda f:(-52*sm(OW+6,OW+24,f)+18*sm(150,172,f),10*sm(8,24,f)-4*sm(OW,OW+10,f)+10*sm(OW+20,OW+34,f)*(1-sm(140,156,f)),0)),
                            Luna=dict(clip='scare2',start=lambda i:150+max(0,i)*.3,x=XP,y=.04,stand=(XP,.04),aim=180,floor=fb,neck=.4,keys=lambda f:(58*sm(70,125,f),-18,0)))))
for T_ in TAKES.values():
    for c in T_['cast'].values(): c['keys']=yw(c['keys'],33)
bn=((-1.2,-6.4,4.2),(0,-.2,1.8),300)
SHOTS={s:dict(N=NS[s],who=['Bob','Luna'],bounce=bn) for s in TAKES}
def set_(G):
    K=Kit(G); shot=G['shot']; K.park(); TT=range(K.F0,K.F0+K.T); wd=K.wood('stand',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); wt=K.mat('water',(.90,.97,.99),rough=0,trans=1,ior=1.333)
    for s in(-1,1):
        if shot=='D' or s>0: K.box(f'block{s}',(.80,1.0,HB),(s*(GX+RG+.12+.40),.03,HB/2),wd,.03)
    for hot,x,c in((0,GC[shot],(.05,.22,.62)),(1,GX,(.75,.07,.05))):
        nm='hot' if hot else 'cold'; K.cyl(nm+'mat',RG+.07,.05,(x,0,.025),K.mat(nm+'felt',c,rough=.9))
        rip=(lambda f,r,q:sum(.008*math.exp(-(f-t)/7)*math.sin(13*r-.7*(f-t))*min(1,(f-t)/3) for t in HIT if f>t)) if shot=='D' else None
        glassware(K,nm+'glass',(x,0,B),RG,HG); liquid(K,nm+'water',(x,0,B),RG,HG,lambda f:LW,wt,wave=rip); cloud(K,nm+'ink',x,hot,CLOCK[shot])
    if shot!='D': return
    gl=K.mat('pip',(.97,.99,.985),rough=0,trans=1,ior=1.47); bl=K.mat('inkdrop',(.01,.06,.45),rough=.1,coat=1); ru=K.mat('teat',(.75,.10,.07),rough=.5)
    for sd,nm in((-1,'cold'),(1,'hot')):
        p_=lambda L:[(r*PL,z*PL) for r,z in L]; an=math.atan2(sd*DR[0],DR[2])
        P=[K.lathe(nm+'pipette',tight(p_([(0,0),(.034,0),(.040,.25),(.11,.5),(.11,1.5),(0,1.5)])),gl,(0,0,0),32),K.lathe(nm+'inkin',p_([(0,.06),(.020,.06),(.026,.25),(.085,.5),(.085,.95),(0,.95)]),bl,(0,0,0),32),K.lathe(nm+'teat',p_([(.125,1.42),(.135,1.5),(.16,1.7),(.16,2.1),(.09,2.35),(0,2.38)]),ru,(0,0,0),32)]
        for f in TT:
            t=tip(sd,f)
            for o in P: o.location=t; o.rotation_euler=(0,an,0); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
            P[2].scale=(1,1-.26*sq(f),1); P[2].keyframe_insert('scale',frame=f)
        for i,(hit,rel) in enumerate(zip(HIT,REL)):
            o=K.lathe(f'{nm}drop{i}',[(0,-.036)]+[(.036*math.cos(t),.036*math.sin(t)) for t in np.linspace(-1.3,1.2,10)]+[(0,.046)],bl,(0,0,0),20)
            for f in TT: s=1e-3 if f<rel-7 or f>hit+1 else min(1,(f-rel+7)/7); t=tip(sd,min(f,rel)); z=t[2]-.05*s-.5*G_*max(0,f-rel)**2; o.location=(t[0],0,max(z,B+FLR+LW-.06)); o.scale=(s,)*3; o.keyframe_insert('location',frame=f); o.keyframe_insert('scale',frame=f)
def faces(G,shot):
    face,b=G['face'],G['blink']; w=lambda *a:list(a); N=NS[shot]
    if shot=='D':
        face('Bob',dict(mouthPress=w((1,.3),(40,.6),(70,.1)),mouthSmile=w((60,.1),(84,.6),(112,.2)),browDown=w((110,.0),(134,.6),(164,.3),(176,.0)),browInnerUp=w((64,.1),(90,.6),(112,.1),(174,.2),(186,1.),(N,1.)),jawOpen=w((172,.0),(186,.4),(N,.3)),eyeWide=w((172,.0),(186,.7),(N,.5)),eyeBlink=b([18,76,106,150,168]))); face('Luna',dict(mouthSmile=w((1,.3),(80,.6),(130,1.),(N,1.)),mouthPress=w((1,.2),(44,.5),(70,.0)),browInnerUp=w((60,.1),(120,.7)),eyeBlink=b([28,88,138,186])))
    else:
        face('Bob',dict(browInnerUp=w((1,.3),(OW-8,.5),(OW+4,1.),(N,.8)),eyeWide=w((20,.2),(OW-6,.3),(OW+3,1.),(OW+30,.3)),jawOpen=w((OW-4,.05),(OW+4,.8),(OW+18,.35),(OW+26,.1),(160,.05),(176,.25)),mouthFunnel=w((OW+18,.0),(OW+28,.7),(118,.7),(132,.0)),eyeSquint=w((OW+6,.0),(OW+16,.5),(120,.2)),mouthSmile=w((140,.0),(168,.8),(N,1.)),eyeBlink=b([14,40,OW+12,104,140,182])))
        face('Luna',dict(mouthSmile=w((1,.5),(OW,.5),(OW+20,1.),(N,1.)),browInnerUp=w((OW,.2),(OW+8,1.),(N,.5)),jawOpen=w((OW,.0),(OW+8,.45),(OW+50,.2)),eyeBlink=b([30,78,130,176])))
if __name__=='__main__': print('tip',round(TIP,2),'rim',B+HG,'drops hit',HIT,'let go',[round(r) for r in REL],'hands at',(tip(1,1)+side(1)*1.88*PL).round(2))
