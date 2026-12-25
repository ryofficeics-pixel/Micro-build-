"""Ep 8: Bob falls past a bookcase under a paper tissue and lands. Everything is solved in Bob's frame: the desk, shelves and dust rise past him. Units: 1 = 4 cm."""
import math,os,runpy,numpy as np
_H=os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else 'episodes_v2/episode-008'
CH=runpy.run_path(os.path.join(_H,'chute.py'))
BOOKS=[]; DESK_Z=0.; TOP=0.
VT=8.2/30                                # terminal speed: 1.64 m/s real = 8.2 units per (slowed) second
TD=40; NL=104                            # touchdown frame of the landing take
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(min(1,max(0,(x-a)/(b-a))))
def HF(f,take):                          # how far his feet still are above the desk
    return 3.+VT*(130-f) if take=='D' else VT*max(0,TD-f)
TAKES=dict(
 D=dict(N=130,cast=dict(Bob=dict(clip='hang1',start=893,speed=1.,x=0,y=0,air=1,at=(0,0,1.05),aim=-70,neck=0,curl=(70,80,60),grip=(.05,.20,.44),keys=lambda f:(0,22-20*sm(60,90,f),0)))),
 L=dict(N=NL,cast=dict(Bob=dict(clip='jmp4',start=lambda f:96.5+.8*math.sin(f*.12) if f<TD-8 else 97+(f-(TD-8))*.95,x=0,y=0,aim=-62,neck=0,curl=(70,80,60),grip=(.05,.20,.44),keys=lambda f:(0,34-12*sm(TD+4,TD+26,f),0)))))
bn=((1.8,-4.8,2.6),(0,0,1.2),320)
SHOTS=dict(D=dict(N=130,who=['Bob'],bounce=bn),L=dict(N=NL,who=['Bob'],bounce=bn),B=dict(N=60,who=['Luna'],src='v3',close=1,bounce=((.3,-3.2,2.0),(2.7,.1,1.35),165)))
def sheet(D,take,F0,T_):
    n=list(D['Bob_names']); P=D['Bob_pose'].astype(float); g=lambda k:P[:T_,n.index(k),:3,3]; fist=lambda s:.4*g('hand_'+s)+.6*g('middle_01_'+s); hl,hr,hd=fist('l'),fist('r'),g('head')+[0,0,.10]
    lead=26; q=np.minimum(np.arange(T_)/lead,1)      # during the hidden lead-in the lines already hang from the first real pose
    hl,hr,hd=[np.where((q<1)[:,None],a[lead],a) for a in(hl,hr,hd)]
    fr=[F0+i for i in range(T_)]; H=np.array([HF(f,take) for f in fr]); w=np.zeros((T_,3)); w[:,2]=-np.gradient(H)*30
    if take=='L': k=np.array([sm(TD-3,TD+6,f) for f in fr]); w[:,0]+=-1.3*k; w[:,1]+=1.5*k
    return (*CH['run'](hl,hr,w,-H,hd),hl,hr,H)
def threads(X,cor,hand,hl,hr,m=9):
    out=[]
    for f in range(len(X)):
        r=[]
        for c,h in zip(cor,hand):
            a=(hl,hr)[h][f]; b=X[f,c]; l=np.linalg.norm(b-a); u=np.linspace(0,1,m); s=math.sqrt(max(0,(CH['LINE']**2-l*l))*3/16); r.append(a+(b-a)*u[:,None]-np.array([0,0,1.])*(4*u*(1-u))[:,None]*min(s,.9))
        out.append(r)
    return np.array(out)
def tube(P,r=.008,k=6):
    """F x 4 x m x 3 polylines -> F x V x 3, faces"""
    a=np.linspace(0,2*np.pi,k,endpoint=False); t=np.gradient(P,axis=2); t/=np.linalg.norm(t,axis=-1)[...,None]+1e-9; u=np.cross(t,[.3,1,.1]); u/=np.linalg.norm(u,axis=-1)[...,None]+1e-9; w=np.cross(t,u); V=P[...,None,:]+r*(np.cos(a)[:,None]*u[...,None,:]+np.sin(a)[:,None]*w[...,None,:]); F,L,m=P.shape[:3]
    fc=[(l*m*k+i*k+j,l*m*k+i*k+(j+1)%k,l*m*k+(i+1)*k+(j+1)%k,l*m*k+(i+1)*k+j) for l in range(L) for i in range(m-1) for j in range(k)]; return V.reshape(F,-1,3),fc
def set_(G):
    bpy,Vector,Matrix,col_,nt,place,st,shot,F0,ts,T_,PF,OUT,pc2,cache,append,PH=(G[k] for k in('bpy','Vector','Matrix','col','nt','place','st','shot','F0','ts','T','PF','OUT','pc2','cache','append','PH'))
    if shot=='B':
        T=Matrix.Translation((4.3,0,0)); bpy.context.view_layer.update()
        for o in bpy.data.objects:
            if o.parent is None and not o.name.startswith('Luna'): o.matrix_world=T@o.matrix_world
        return
    place(st['eraser'],2.6,-2.0,rz=.5); place(st['pencil_new_a'],-3.6,-1.2,rz=1.2); place(st['pencil_used'],4.6,1.0,rz=1.0); place(st['pen_fancy'],-5.9,2.6,rz=1.2)
    for k in('saucer_circular_03','cup_small_01'): place(ts[k],-6.0,6.4,rz=-.6,z=None if k[0]=='s' else .22)
    bpy.data.objects['tea'].location=(-11.0,12.0,0)
    # bookcase on the right: boards every 34 cm, books on each
    wd=bpy.data.materials['desk']; BX,BY,BD,TOPZ=(3.6,24.),7.5,6.5,52.
    def board(lo,hi):
        x0,y0,z0=lo; x1,y1,z1=hi; me=bpy.data.meshes.new('shelf'); me.from_pydata([(x,y,z) for z in(z0,z1) for x,y in((x0,y0),(x1,y0),(x1,y1),(x0,y1))],[],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]); o=bpy.data.objects.new('shelf',me); col_.objects.link(o); me.materials.append(wd); b=o.modifiers.new('b','BEVEL'); b.width=.05; b.segments=3
    board((BX[0]-.45,BY,0),(BX[0],BY+BD,TOPZ)); board((BX[0],BY+BD-.2,0),(BX[1],BY+BD,TOPZ)); lv=[.02+8.4*i for i in range(7)]
    for z in lv: board((BX[0],BY+.1,z),(BX[1],BY+BD-.2,z+.45))
    bk=[b for b in append(PH+'decorative_book_set_01/decorative_book_set_01.blend',lambda n:n.startswith('book_')) if b.type=='MESH']; up=[b for b in bk if .02<b.dimensions.x<.06 and b.dimensions.z>.2]; R=np.random.default_rng(11); size={b:(b.dimensions.x*25,[min(c[i] for c in b.bound_box) for i in range(3)]) for b in up}
    for z in lv:
        x=BX[0]+.12; od=list(up)
        for rep in range(2):
            R.shuffle(od)
            for b in od:
                if x>BX[1]-3 or R.uniform()<.06: x+=.15; continue
                w,mn=size[b]; o=b.copy(); col_.objects.link(o); o.parent=None; o.matrix_world=Matrix.Translation((x-mn[0]*25,BY+1.6+R.uniform(-.25,.25)-0,z+.46-mn[2]*25))@Matrix.Scale(25,4); x+=w+.015
    for b in bk: bpy.data.objects.remove(b)
    # everything that stands still in the room rises past him
    root=bpy.data.objects.new('room',None); col_.objects.link(root); bpy.context.view_layer.update()
    for o in bpy.data.objects:
        if o.parent is None and o is not root and not o.name.startswith('Bob'): o.parent=root
    X,cor,hand,hl,hr,H=sheet(PF,shot,F0,T_)
    for i,h in enumerate(H): root.location.z=-h; root.keyframe_insert('location',frame=F0+i)
    for fc in root.animation_data.action.layers[0].strips[0].channelbags[0].fcurves:
        for k in fc.keyframe_points: k.interpolation='LINEAR'
    G['ROOM']=root
    # tissue: soft white paper, lets light through; pressed dot pattern along the edges
    n=CH['NG']; m,t,p=nt('tissue'); q=t.nodes.new; K=t.links.new; p.inputs['Base Color'].default_value=(.90,.885,.86,1); p.inputs['Roughness'].default_value=.95; p.inputs['Specular IOR Level'].default_value=.15; tl=q('ShaderNodeBsdfTranslucent'); tl.inputs[0].default_value=(.95,.90,.82,1); mx=q('ShaderNodeMixShader'); mx.inputs[0].default_value=.52; o_=next(z for z in t.nodes if z.type=='OUTPUT_MATERIAL'); K(p.outputs[0],mx.inputs[1]); K(tl.outputs[0],mx.inputs[2]); K(mx.outputs[0],o_.inputs[0])
    uv=q('ShaderNodeUVMap'); ns=q('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value=60; ns.inputs['Detail'].default_value=6; K(uv.outputs[0],ns.inputs[0]); wr=q('ShaderNodeTexNoise'); wr.inputs['Scale'].default_value=7; wr.inputs['Detail'].default_value=5; K(uv.outputs[0],wr.inputs[0]); ad=q('ShaderNodeMath'); ad.operation='MULTIPLY_ADD'; ad.inputs[1].default_value=.12; K(ns.outputs[0],ad.inputs[0]); K(wr.outputs[0],ad.inputs[2]); b=q('ShaderNodeBump'); b.inputs['Strength'].default_value=.5; b.inputs['Distance'].default_value=.06; K(ad.outputs[0],b.inputs['Height']); K(b.outputs[0],p.inputs['Normal']); K(b.outputs[0],tl.inputs['Normal'])
    # printed fold lines (it came folded in four)
    F=[(a*n+c,(a+1)*n+c,(a+1)*n+c+1,a*n+c+1) for a in range(n-1) for c in range(n-1)]; me=bpy.data.meshes.new('tissue'); me.from_pydata(X[0].tolist(),[],F); o=bpy.data.objects.new('Bob_tissue',me); col_.objects.link(o); me.polygons.foreach_set('use_smooth',[True]*len(F)); me.materials.append(m); ul=me.uv_layers.new(name='UVMap'); ul.data.foreach_set('uv',np.array([(v//n/(n-1),v%n/(n-1)) for f in F for v in f],np.float32).ravel()); pc2(OUT+f'{shot}_tissue.pc2',list(X.astype(np.float32)),F0); cache(o,OUT+f'{shot}_tissue.pc2',F0); s_=o.modifiers.new('s','SUBSURF'); s_.levels=s_.render_levels=1
    V,fc=tube(threads(X,cor,hand,hl,hr)); me=bpy.data.meshes.new('threads'); me.from_pydata(V[0].tolist(),[],fc); o=bpy.data.objects.new('Bob_threads',me); col_.objects.link(o); m,t,p=nt('thread'); p.inputs['Base Color'].default_value=(.75,.12,.08,1); p.inputs['Roughness'].default_value=.8; me.materials.append(m); pc2(OUT+f'{shot}_threads.pc2',list(V.astype(np.float32)),F0); cache(o,OUT+f'{shot}_threads.pc2',F0)
    print('TISSUE top above fists',np.round((X[:,:,2].max(1)-hl[:,2])[40::12],2).tolist(),'width',np.round(np.ptp(X[:,:,0],1)[40::12],2).tolist())
def faces(G,shot):
    face,eyes,blink=G['face'],G['eyes'],G['blink']; w=lambda *a:list(a)
    if shot=='B':
        face('Luna',dict(browInnerUp=w((1,.3),(16,.9),(60,.8)),browOuterUpLeft=w((1,.2),(16,.7),(60,.5)),browOuterUpRight=w((1,.2),(16,.7),(60,.5)),eyeWide=w((1,.1),(16,.5),(60,.3)),jawOpen=w((1,.02),(18,.18),(60,.10)),mouthSmile=w((1,.0),(34,.2),(60,.6)),eyeBlink=blink([10,46])))
        eyes('Luna',dict(gx=w((1,.0),(60,.0)),gy=w((1,-.55),(30,-.2),(60,.15)))); return
    d=G.get('ROOM')
    if shot=='D': face('Bob',dict(browInnerUp=w((1,.8),(60,.8),(130,.4)),eyeWide=w((1,.6),(60,.5),(130,.2)),jawOpen=w((1,.22),(50,.15),(130,.12)),mouthSmile=w((1,.0),(60,.3),(130,.8)),eyeBlink=blink([26,70,110])))
    else: face('Bob',dict(browInnerUp=w((1,.6),(TD,.8),(NL,.4)),eyeWide=w((1,.3),(TD,.5),(NL,.2)),jawOpen=w((1,.05),(TD,.2),(NL,.18)),mouthSmile=w((1,.3),(TD,.2),(NL,.95)),eyeBlink=blink([14,TD+3,82])))
PEEK=(0,0,2.6); PEEKD=15
def peek(bpy,D,take):
    N=TAKES[take]['N']; X,cor,hand,hl,hr,H=sheet(D,take,-39,N+40); n=CH['NG']; F=[(a*n+c,(a+1)*n+c,(a+1)*n+c+1,a*n+c+1) for a in range(n-1) for c in range(n-1)]; print('TISSUE top',np.round((X[:,:,2].max(1)-hl[:,2])[::15],2).tolist(),'width',np.round(np.ptp(X[:,:,0],1)[::15],2).tolist())
    V,fc=tube(threads(X,cor,hand,hl,hr),.02)
    for f in eval(__import__('sys').argv[3]):
        for A,q in((X,F),(V,fc)):
            me=bpy.data.meshes.new('x'); me.from_pydata(A[f+39].tolist(),[],q); o=bpy.data.objects.new('x',me); bpy.context.scene.collection.objects.link(o)
            for g,h in((0,True),(f,False),(f+1,True)): o.hide_render=h; o.keyframe_insert('hide_render',frame=g)
