"""Ep 6: Luna and Bob on a slab of ice floating in a glass dish. Units: 1 = 4 cm; z 0 = top of the ice at rest with both aboard."""
import math,os,numpy as np
BOOKS=[]; DESK_Z=-1.66; TOP=0.
SX,SY,SH=1.0,.875,1.0                 # slab 8 x 7 x 4 cm = 224 cm3, 205 g; bare it shows 3.3 mm, one person (4.5 g) sinks it 0.8 mm
DIP=.020; WL=SH*(1-.917)-2*DIP; WL=-WL  # water level below the ice top with both aboard
TX,TY,TT,TB=2.15,1.65,.20,-1.56           # dish: inner half size, rim, inner bottom
OFF,LAND=92,104; B0,B1=(.42,.16),(.49,-.24); LN=(-.50,.07)
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(min(1,max(0,(x-a)/(b-a))))
def load(f):                            # force of Bob's boots, in body weights
    if f<76: return 1.
    if f<84: return .6
    if f<OFF: return 2.2
    if f<LAND: return 0.
    if f<LAND+8: return 2.4
    return 1.
def raft(take,N=240,P=60):
    """floating slab: heave and tilt as damped springs (stiffness from the waterline area and the metacentric height)"""
    z=vz=0.; a=np.zeros(2); va=np.zeros(2); out=[]; dt=1/300; L=np.array(LN)
    for i in range(-P*10,N*10):
        f=i/10; F=load(f) if take=='J' else 1.; k=sm(OFF,LAND,f) if take=='J' else 1.; p=np.array(B0)*(1-k)+np.array(B1)*k if take=='J' else np.array((.46,-.20))
        ze=-DIP*(F-1)+(.004*math.sin(f*.07) if take!='J' else 0); ae=-.117*(p*F+L)
        if i==-P*10: a=ae.copy()
        vz+=dt*(-8.2*(z-ze)-2*.16*2.86*vz); z+=dt*vz; va+=dt*(-4.1*(a-ae)-2*.2*2.0*va); a=a+dt*va
        if i%10==0: out.append((z,a[0],a[1]))
    return np.array(out),P
_R={}
def state(f,take):
    if take not in _R: _R[take]=raft(take)
    A,P=_R[take]; return A[int(min(max(round(f)+P,0),len(A)-1))]
def fl(take):
    def g(f,x,y): z,a,b=state(f,take); n=np.array([-a,-b,1.]); return z+a*x+b*y,n/np.linalg.norm(n)
    return g
TAKES=dict(
 J=dict(N=162,cast=dict(Bob=dict(clip='jmp4',start=0,x=B0[0],y=B0[1],aim=-80,stand0=B0,wide=5,neck=0,floor=fl('J'),keys=lambda f:(-24*sm(112,132,f),30,0)),
                        Luna=dict(clip='Neutral_ID',start=60,x=LN[0],y=LN[1],stand=LN,aim=-60,wide=9,floor=fl('J'),keys=lambda f:(26*sm(92,112,f),3,0)))),
 K=dict(N=108,cast=dict(Bob=dict(clip='look',start=60,x=.46,y=-.20,stand=(.46,-.20),aim=-62,neck=0,floor=fl('K'),keys=lambda f:(0,27,0)),
                        Luna=dict(clip='Neutral_ID',start=250,x=LN[0],y=LN[1],stand=LN,aim=-60,wide=9,floor=fl('K'),keys=lambda f:(18*sm(40,62,f),4,0)))))
bn=((1.8,-4.8,2.6),(0,0,.6),300)
SHOTS=dict(J=dict(N=162,who=['Bob','Luna'],bounce=bn),K=dict(N=108,who=['Bob','Luna'],bounce=bn),B=dict(N=60,who=['Luna'],src='v3',close=1,bounce=((.3,-3.2,2.0),(2.7,.1,1.35),165)))
def set_(G):
    bpy,Vector,Matrix,col_,nt,place,st,shot,F0,OUT,pc2,cache,zb,ts,T_=(G[k] for k in('bpy','Vector','Matrix','col','nt','place','st','shot','F0','OUT','pc2','cache','zb','ts','T')); tk='J' if shot=='J' else 'K'; R=np.random.default_rng(4)
    def obj(name,V,F,m,smooth=True):
        me=bpy.data.meshes.new(name); me.from_pydata([tuple(map(float,v)) for v in V],[],F); o=bpy.data.objects.new(name,me); col_.objects.link(o); me.polygons.foreach_set('use_smooth',[smooth]*len(F)); me.materials.append(m); return o
    if shot!='B':
        place(st['eraser'],4.3,-3.5,rz=.5); place(st['pencil_new_a'],-4.9,-1.2,rz=1.3); place(st['pencil_used'],-5.8,-2.6,rz=1.1); place(st['pen_fancy'],6.5,1.5,rz=1.2)
        for k in('saucer_circular_03','cup_small_01'): place(ts[k],6.3,5.2,rz=-.6,z=None if k[0]=='s' else zb+.22)
        t=bpy.data.objects['tea']; t.location=(1.3,10.8,0)
    if shot!='B':      # pale blue card under the dish
        m,t_,p=nt('mat'); p.inputs['Base Color'].default_value=(.36,.60,.72,1); p.inputs['Roughness'].default_value=.8; o=obj('mat',[(x,y,z) for z in(zb+.001,zb+.022) for x,y in((-4.2,-3.0),(4.2,-3.0),(4.2,3.0),(-4.2,3.0))],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m,False); o.rotation_euler=(0,0,.06); zb+=.022
    def dielectric(name,ior,tint,rough=0.,bump=None,body=None):
        m,t,p=nt(name); t.nodes.clear(); n=t.nodes.new; L=t.links.new; g=n('ShaderNodeBsdfGlass'); g.inputs['IOR'].default_value=ior; g.inputs['Roughness'].default_value=rough; g.inputs['Color'].default_value=tint; out=g.outputs[0]
        if bump:
            tc=n('ShaderNodeTexCoord'); a=n('ShaderNodeTexNoise'); a.inputs['Scale'].default_value=bump[0]; a.inputs['Detail'].default_value=3; L(tc.outputs['Object'],a.inputs['Vector']); b=n('ShaderNodeBump'); b.inputs['Strength'].default_value=bump[1]; b.inputs['Distance'].default_value=.02; L(a.outputs[0],b.inputs['Height']); L(b.outputs[0],g.inputs['Normal'])
        if body:      # frosty haze in the ice
            d=n('ShaderNodeBsdfTranslucent'); d.inputs[0].default_value=(.86,.94,1,1); q=n('ShaderNodeBsdfDiffuse'); q.inputs[0].default_value=(.86,.94,1,1); ad=n('ShaderNodeMixShader'); ad.inputs[0].default_value=.5; L(d.outputs[0],ad.inputs[1]); L(q.outputs[0],ad.inputs[2]); c=n('ShaderNodeTexNoise'); c.inputs['Scale'].default_value=2.6; c.inputs['Detail'].default_value=6; L(tc.outputs['Object'],c.inputs['Vector']); mr=n('ShaderNodeMapRange'); mr.inputs[1].default_value=.42; mr.inputs[2].default_value=.75; mr.inputs[3].default_value=body[0]; mr.inputs[4].default_value=body[1]; L(c.outputs[0],mr.inputs[0]); mb=n('ShaderNodeMixShader'); L(mr.outputs[0],mb.inputs[0]); L(out,mb.inputs[1]); L(ad.outputs[0],mb.inputs[2]); out=mb.outputs[0]
        tr=n('ShaderNodeBsdfTransparent'); tr.inputs[0].default_value=(*[.5+.5*q for q in tint[:3]],1); lp=n('ShaderNodeLightPath'); mm=n('ShaderNodeMath'); mm.operation='MAXIMUM'; L(lp.outputs['Is Shadow Ray'],mm.inputs[0]); L(lp.outputs['Is Diffuse Ray'],mm.inputs[1]); k=mm.outputs[0]
        if body: k_=n('ShaderNodeMath'); k_.operation='MULTIPLY'; k_.inputs[1].default_value=.72; L(k,k_.inputs[0]); k=k_.outputs[0]
        mx=n('ShaderNodeMixShader'); L(k,mx.inputs[0]); L(out,mx.inputs[1]); L(tr.outputs[0],mx.inputs[2]); o_=n('ShaderNodeOutputMaterial'); L(mx.outputs[0],o_.inputs[0]); return m
    def rrect(hx,hy,r,n=14): return [(cx+r*math.cos(a),cy+r*math.sin(a)) for cx,cy,a0 in((hx-r,hy-r,0),(-hx+r,hy-r,90),(-hx+r,-hy+r,180),(hx-r,-hy+r,270)) for a in np.radians(np.linspace(a0,a0+90,n))]
    def loft(name,rings,m,caps=True):
        n=len(rings[0]); V=[p for r in rings for p in r]; F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(rings)-1) for j in range(n)]
        if caps: F+=[tuple(range(n))[::-1],tuple(range((len(rings)-1)*n,len(rings)*n))]
        return obj(name,V,F,m)
    ring=lambda hx,hy,r,z:[(x,y,z) for x,y in rrect(hx,hy,r)]
    # dish: one closed glass shell
    w=.09; RS=[ring(TX+w-.05,TY+w-.05,.55,zb+.002),ring(TX+w,TY+w,.6,zb+.06),ring(TX+w,TY+w,.6,TT-.03),ring(TX+w-.02,TY+w-.02,.58,TT),ring(TX+.02,TY+.02,.53,TT),ring(TX,TY,.51,TT-.03),ring(TX,TY,.51,TB+.08),ring(TX-.06,TY-.06,.46,TB)]; in_=lambda q,s:[(x*s,y*s,z) for x,y,z in q]; RS=[in_(RS[0],.985)]+RS+[in_(RS[-1],.985)]; R2=[RS[0]]
    for A_,B_ in zip(RS,RS[1:]):      # support rings near both ends of long walls keep the glass flat
        L_=abs(A_[0][2]-B_[0][2]); mix=lambda e:[tuple(p+(q-p)*e for p,q in zip(a_,b_)) for a_,b_ in zip(A_,B_)]; R2+=([mix(.012/L_),mix(1-.012/L_)] if L_>.2 else [])+[B_]
    loft('dish',R2,dielectric('dishglass',1.47,(.96,.99,.98,1)))
    # water: walls just inside the glass, rippled top with the slab cut out
    g=.012; nx,ny=150,110; xs=np.linspace(-TX+g,TX-g,nx); ys=np.linspace(-TY+g,TY-g,ny); X,Y=np.meshgrid(xs,ys,indexing='ij'); r=.50
    qx,qy=np.abs(X)-(TX-g-r),np.abs(Y)-(TY-g-r); out_=(qx>0)&(qy>0)&(np.hypot(qx,qy)>r); s_=np.where(out_,r/np.maximum(np.hypot(qx,qy),1e-6),1); X=np.where(out_,np.sign(X)*((TX-g-r)+qx*s_),X); Y=np.where(out_,np.sign(Y)*((TY-g-r)+qy*s_),Y)
    ex,ey=np.maximum(np.abs(X)-SX,0),np.maximum(np.abs(Y)-SY,0); D=np.hypot(ex,ey); keep=lambda a,b:not(abs(X[a,b])<SX-.09 and abs(Y[a,b])<SY-.09 and abs(X[a+1,b+1])<SX-.09 and abs(Y[a+1,b+1])<SY-.09)
    F=[(a*ny+b,(a+1)*ny+b,(a+1)*ny+b+1,a*ny+b+1) for a in range(nx-1) for b in range(ny-1) if keep(a,b)]
    edge=[(a,0) for a in range(nx)]+[(nx-1,b) for b in range(1,ny)]+[(a,ny-1) for a in range(nx-2,-1,-1)]+[(0,b) for b in range(ny-2,0,-1)]; e=[a*ny+b for a,b in edge]; K=nx*ny; ne=len(e); low=[(X[a,b]*s_,Y[a,b]*s_,z_) for s_,z_ in((1,WL-.045),(1,TB+.030),(1,TB+.012),(.985,TB+.012)) for a,b in edge]
    F+=[(e[i],K+i,K+(i+1)%ne,e[(i+1)%ne]) for i in range(ne)]+[(K+q_*ne+i,K+(q_+1)*ne+i,K+(q_+1)*ne+(i+1)%ne,K+q_*ne+(i+1)%ne) for q_ in range(3) for i in range(ne)]+[tuple(range(K+3*ne,K+4*ne))[::-1]]
    def wave(f):
        h=.0022*np.sin(3.1*X+2.0*Y+f*.10)+.0018*np.sin(-2.3*X+3.7*Y+f*.085); h+=.010*np.exp(-(D/.055)**1.0)       # small swell, water creeping up the ice
        if tk=='J':
            for t0,A in((OFF-6,.009),(LAND,.017)):
                t=(f-t0)/30.
                if t>0: q=D-1.0*t; h+=A*np.cos(2*math.pi*q/.42)*np.exp(-(q/.42)**2)*min(1,t*4)*math.exp(-t*.55); q=(2*(TX-SX)-D)-1.0*t; h+=.4*A*np.cos(2*math.pi*q/.42)*np.exp(-(q/.42)**2)*math.exp(-t*.55)
        return WL+h
    fr=[np.concatenate([np.stack([X,Y,wave(i+F0)],-1).reshape(-1,3),np.array(low)]).astype(np.float32) for i in range(T_)]; o=obj('water',fr[0],F,dielectric('water',1.33,(.90,.97,.97,1)))
    if shot!='B': pc2(OUT+f'{shot}_water.pc2',fr,F0); cache(o,OUT+f'{shot}_water.pc2',F0)
    # ice slab: melted edges, uneven sides, haze and trapped bubbles
    import bmesh; from mathutils import noise
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); bmesh.ops.scale(bm,verts=bm.verts,vec=(2*SX,2*SY,SH)); bmesh.ops.translate(bm,verts=bm.verts,vec=(0,0,-SH/2)); bmesh.ops.bevel(bm,geom=bm.edges[:],offset=.085,segments=5,affect='EDGES',profile=.5); bmesh.ops.triangulate(bm,faces=[f for f in bm.faces if len(f.verts)>4]); bmesh.ops.subdivide_edges(bm,edges=[e_ for e_ in bm.edges if e_.calc_length()>.3],cuts=22,use_grid_fill=True)
    for v in bm.verts:
        k=noise.noise(v.co*1.5)*.030+noise.noise(v.co*4.)*.008; side=min(1,max(0,-v.co.z/.12)); c=Vector((v.co.x,v.co.y,0)); v.co+=c.normalized()*k*side; v.co.z+=(k*.6 if v.co.z<-.5 else 0)
    me=bpy.data.meshes.new('ice'); bm.to_mesh(me); bm.free(); ice=bpy.data.objects.new('ice',me); col_.objects.link(ice); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.materials.append(dielectric('ice',1.20,(.93,.98,1,1),.05,(5,.25),(.10,.62)))
    import itertools; V=[];Fb=[]
    for i in range(150):
        c=np.array([R.uniform(-.8,.8)*SX,R.uniform(-.8,.8)*SY,R.uniform(-SH+.08,-.10)]); a=.006+.022*R.uniform()**3; k0=len(V); sl=R.uniform(1,2.2)
        for u in range(5):
            for w_ in range(8): V.append(c+a*np.array([math.sin(math.pi*u/4)*math.cos(w_*math.pi/4),math.sin(math.pi*u/4)*math.sin(w_*math.pi/4),sl*math.cos(math.pi*u/4)]))
        Fb+=[(k0+u*8+w_,k0+(u+1)*8+w_,k0+(u+1)*8+(w_+1)%8,k0+u*8+(w_+1)%8) for u in range(4) for w_ in range(8)]
    m,t,p=nt('bubble'); p.inputs['Base Color'].default_value=(.93,.97,1,1); p.inputs['Roughness'].default_value=.15; p.inputs['Alpha'].default_value=.75; b=obj('bubbles',V,Fb,m)
    for f in range(F0,F0+T_):
        z,a,c=state(f,tk)
        for q in(ice,b): q.location=(0,0,z); q.rotation_euler=(math.atan(c),-math.atan(a),0); q.keyframe_insert('location',frame=f); q.keyframe_insert('rotation_euler',frame=f)
    if shot=='B':
        T=Matrix.Translation((4.3,0,0)); bpy.context.view_layer.update()
        for o in [q for q in bpy.data.objects if q.name in('dish','water','ice','bubbles')]: bpy.data.objects.remove(o)
        for o in bpy.data.objects:
            if o.parent is None and not o.name.startswith('Luna'): o.matrix_world=T@o.matrix_world
def faces(G,shot):
    face,eyes,blink=G['face'],G['eyes'],G['blink']; w=lambda *a:list(a)
    if shot=='B':
        face('Luna',dict(browInnerUp=w((1,.1),(12,.6),(40,.7),(60,.4)),browOuterUpLeft=w((1,.1),(14,.6),(60,.4)),mouthPress=w((1,.1),(18,.5),(60,.3)),mouthSmileLeft=w((1,.1),(40,.2),(60,.5)),eyeSquint=w((1,.1),(48,.3)),eyeBlink=blink([12,41])))
        eyes('Luna',dict(gx=w((1,.0),(60,.0)),gy=w((1,.0),(18,.35),(44,.35),(60,.1)))); return
    face('Bob',dict(browInnerUp=w((1,.3),(80,.4),(92,.8),(120,.6),(162,.4)),eyeWide=w((1,.1),(84,.2),(94,.5),(125,.4),(162,.2)),jawOpen=w((1,.02),(92,.2),(118,.1),(132,.3),(162,.15)),mouthSmile=w((1,.35),(100,.4),(125,.8),(162,.9)),eyeBlink=blink([22,64,112,150])))
    face('Luna',dict(mouthSmile=w((1,.25),(100,.3),(125,.7),(162,.7)),browInnerUp=w((1,.1),(100,.2),(108,.7),(162,.3)),eyeWide=w((1,0),(104,0),(110,.4),(140,.1)),eyeBlink=blink([34,84,140])))
