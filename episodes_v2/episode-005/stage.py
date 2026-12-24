"""Ep 5: Bob on a small rubber bulb joined to a clear straw in a glass of orange juice. Units: 1 = 4 cm; book top at z 0."""
import math,os,numpy as np
BOOK='book_hardcover_01_cover42'; TOP=0.; BOOKS=[([BOOK],0.,-1,0.)]; DROP=1.
BX,BY=-.95,0.; AXX,AXY=.24,.155; H0,H1=.30,.095      # bulb half axes; height full / under Bob
GX,GY,GR,GTOP,LEV=1.18,.30,.80,.78,.45; RISE=.62      # glass; rise = Bob's weight / bulb area / (juice density x g) = 2.5 cm
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(min(1,max(0,(x-a)/(b-a))))
OFF=92                                                  # frame his boots leave the bulb (take J)
def bulb(f,take): 
    if take!='J': return H0
    return H0+(H1-H0)*sm(4,26,f) if f<OFF else H1+(H0-H1)*(1-math.exp(-(f-OFF)/16.))
def col(f,take):                                       # juice level inside the straw, relative to the glass
    if take!='J': return RISE+.012*math.sin(f*.21)
    return -.16*sm(4,22,f)*(1-sm(24,46,f)) if f<OFF+3 else RISE*(1-math.exp(-(f-OFF-3)/20.)*math.cos((f-OFF-3)*.10))
def stand(f,x,y):
    q=((x-BX)/AXX)**2+((y-BY)/AXY)**2; z=bulb(f,'J') if f<OFF+4 else H1
    return (z*math.sqrt(max(0,1-.35*min(q,1))) if q<1.9 and f<OFF+4 else 0.),np.array([0,0,1.])
flat=lambda f,x,y:(0.,np.array([0,0,1.]))
Ln=(-1.85,.35)
TAKES=dict(
 J=dict(N=162,cast=dict(Bob=dict(clip='jmp4',start=0,x=BX,y=BY,aim=-80,stand0=(BX,BY),wide=5,neck=0,floor=stand,keys=lambda f:(30*sm(112,130,f),30+4*sm(112,130,f),0)),
                        Luna=dict(clip='Neutral_ID',start=60,x=Ln[0],y=Ln[1],stand=Ln,aim=-25,wide=8,floor=flat,keys=lambda f:(-8+14*sm(96,115,f),2,0)))),
 K=dict(N=108,cast=dict(Bob=dict(clip='look',start=60,x=-.62,y=-.55,stand=(-.62,-.55),aim=35,neck=0,floor=flat,keys=lambda f:(0,36,0)),
                        Luna=dict(clip='Neutral_ID',start=250,x=-1.75,y=-.35,stand=(-1.75,-.35),aim=-12,wide=8,floor=flat,keys=lambda f:(-14*sm(50,70,f),4,0)))))
bn=((2.2,-4.6,2.4),(-.4,0,.8),300)
SHOTS=dict(J=dict(N=162,who=['Bob','Luna'],bounce=bn),K=dict(N=108,who=['Bob','Luna'],bounce=bn),B=dict(N=60,who=['Luna'],src='v3',close=1,bounce=((.3,-3.2,2.0),(2.7,.1,1.35),165)))
def path():
    """straw + soft tube centre line, from the bottom of the glass to the bulb"""
    A=np.array([(1.10,.30,-.70),(.95,.25,.10),(.80,.20,.90),(.70,.165,1.45),(.58,.13,1.72),(.34,.09,1.80),(.08,.05,1.66),(-.12,.02,1.25),(-.24,.0,.75),(-.34,.0,.32),(-.48,.0,.12),(-.66,.0,.10),(BX+AXX*.9,.0,.10)]); 
    from scipy.interpolate import splprep,splev
    t,_=splprep(A.T,s=0,k=3); P=np.stack(splev(np.linspace(0,1,400),t),1); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; u=np.linspace(0,d[-1],300); return np.stack([np.interp(u,d,P[:,i]) for i in range(3)],1)
def set_(G):
    bpy,Vector,Matrix,col_,nt,setmat,place,st,shot,F0,OUT,pc2,cache,zb=(G[k] for k in('bpy','Vector','Matrix','col','nt','setmat','place','st','shot','F0','OUT','pc2','cache','zb')); N=G['N']
    def obj(name,V,F,m,smooth=True):
        me=bpy.data.meshes.new(name); me.from_pydata([tuple(map(float,v)) for v in V],[],F); o=bpy.data.objects.new(name,me); col_.objects.link(o); me.polygons.foreach_set('use_smooth',[smooth]*len(F)); me.materials.append(m); return o
    def lathe(name,P,at,m,n=128): 
        V=[(r*math.cos(a),r*math.sin(a),z) for r,z in P for a in np.linspace(0,2*math.pi,n,endpoint=False)]; F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(P)-1) for j in range(n)]; o=obj(name,V,F,m); o.location=at; return o
    if shot!='B': place(st['eraser'],-.6,-4.3,rz=.4); place(st['pencil_new_a'],3.6,-2.6,rz=1.1)
    # glass tumbler
    m,t,p=nt('glass'); t.nodes.clear(); n=t.nodes.new; L=t.links.new; g=n('ShaderNodeBsdfGlass'); g.inputs['IOR'].default_value=1.48; g.inputs['Roughness'].default_value=0; g.inputs['Color'].default_value=(.97,.99,.98,1); tr=n('ShaderNodeBsdfTransparent'); lp=n('ShaderNodeLightPath'); mx=n('ShaderNodeMixShader'); mm=n('ShaderNodeMath'); mm.operation='MAXIMUM'; L(lp.outputs['Is Shadow Ray'],mm.inputs[0]); L(lp.outputs['Is Diffuse Ray'],mm.inputs[1]); L(mm.outputs[0],mx.inputs[0]); L(g.outputs[0],mx.inputs[1]); L(tr.outputs[0],mx.inputs[2]); o_=n('ShaderNodeOutputMaterial'); L(mx.outputs[0],o_.inputs[0])
    ri=GR-.045; lathe('tumbler',[(0,zb),(GR*.80,zb),(GR*.84,zb+.04),(GR,GTOP-.02),(GR-.012,GTOP+.006),(GR-.034,GTOP+.006),(ri,GTOP-.02),(ri*.84+.0,zb+.20),(ri*.76,zb+.16),(0,zb+.15)],(GX,GY,0),m)
    # orange juice
    m,t,p=nt('juice'); n=t.nodes.new; L=t.links.new; tc=n('ShaderNodeTexCoord'); a=n('ShaderNodeTexNoise'); a.inputs['Scale'].default_value=7; a.inputs['Detail'].default_value=6; L(tc.outputs['Object'],a.inputs['Vector']); r=n('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.3; e[0].color=(.86,.26,.012,1); e[1].position=.7; e[1].color=(.95,.40,.03,1); L(a.outputs[0],r.inputs[0]); L(r.outputs[0],p.inputs['Base Color']); p.inputs['Roughness'].default_value=.10; p.inputs['Subsurface Weight'].default_value=.35; p.inputs['Subsurface Radius'].default_value=(.12,.06,.02); p.inputs['Subsurface Scale'].default_value=.5
    k=lambda z:ri*(.84+.16*(z-(zb+.20))/(GTOP-.02-zb-.20))+.006; lathe('juice',[(0,zb+.16),(ri*.76,zb+.165)]+[(k(z),z) for z in np.linspace(zb+.21,LEV,8)]+[(k(LEV)-.03,LEV-.012),(k(LEV)-.09,LEV-.018),(0,LEV-.018)],(GX,GY,0),m)
    # clear straw / tube, thin walled
    m2,t,p=nt('clear'); t.nodes.clear(); n=t.nodes.new; L=t.links.new; tr=n('ShaderNodeBsdfTransparent'); tr.inputs[0].default_value=(.93,.96,.97,1); gl=n('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value=.07; lw=n('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.38; mr=n('ShaderNodeMapRange'); mr.inputs[3].default_value=.05; mr.inputs[4].default_value=.75; L(lw.outputs['Facing'],mr.inputs[0]); mx=n('ShaderNodeMixShader'); L(mr.outputs[0],mx.inputs[0]); L(tr.outputs[0],mx.inputs[1]); L(gl.outputs[0],mx.inputs[2]); o_=n('ShaderNodeOutputMaterial'); L(mx.outputs[0],o_.inputs[0])
    P=path(); K=len(P); tg=np.gradient(P,axis=0); tg/=np.linalg.norm(tg,axis=1)[:,None]; nr=np.cross(tg,[0,1,0]); nr/=np.linalg.norm(nr,axis=1)[:,None]; bn_=np.cross(tg,nr); q=20; an=np.linspace(0,2*math.pi,q,endpoint=False)
    ring=lambda i,r:P[i][None]+r*(np.cos(an)[:,None]*nr[i]+np.sin(an)[:,None]*bn_[i]); F=[(i*q+j,i*q+(j+1)%q,(i+1)*q+(j+1)%q,(i+1)*q+j) for i in range(K-1) for j in range(q)]
    obj('straw',np.concatenate([ring(i,.066) for i in range(K)]),F,m2)
    # juice column inside it
    first=0; up=int(np.argmax(P[:,2])); T_=G['T']; tk='J' if shot=='J' else 'K'; fr=[]
    for w in range(T_):
        f=w+F0; z=LEV+col(max(f,1),tk); e=float(np.interp(z,P[:up,2],np.arange(up))); V=[]
        for i in range(K+1):
            c=min(i,e) if i<K else e; j=int(c); u=c-j; j2=min(j+1,K-1); r=.052 if i<K else .001; R=ring(j,r)*(1-u)+ring(j2,r)*u; V.append(R)
        fr.append(np.concatenate(V).astype(np.float32))
    F2=[(i*q+j,i*q+(j+1)%q,(i+1)*q+(j+1)%q,(i+1)*q+j) for i in range(K) for j in range(q)]; o=obj('column',fr[0],F2,m)
    if shot!='B': pc2(OUT+f'{shot}_column.pc2',fr,F0); cache(o,OUT+f'{shot}_column.pc2',F0)
    # bubbles leaving the straw break the surface while he squashes the bulb
    # rubber bulb
    m3,t,p=nt('rubber'); p.inputs['Base Color'].default_value=(.50,.035,.025,1); p.inputs['Roughness'].default_value=.42; p.inputs['Coat Weight'].default_value=.15; p.inputs['Subsurface Weight'].default_value=.08
    nu,nv=48,20; fr=[]
    for w in range(T_):
        h=bulb(max(w+F0,1),tk); sq=(H0/h)**.22; V=[]
        for i in range(nv+1):
            a=math.pi*i/nv; r=abs(math.sin(a))**(.62 if h<.2 else .85); z=h/2*(1-math.copysign(abs(math.cos(a))**.8,math.cos(a)))
            for b in np.linspace(0,2*math.pi,nu,endpoint=False): V.append((BX+AXX*sq*r*math.cos(b),BY+AXY*sq*r*math.sin(b),z+.002))
        fr.append(np.array(V,np.float32))
    F3=[(i*nu+j,i*nu+(j+1)%nu,(i+1)*nu+(j+1)%nu,(i+1)*nu+j) for i in range(nv) for j in range(nu)]; o=obj('bulb',fr[0],F3,m3)
    if shot!='B': pc2(OUT+f'{shot}_bulb.pc2',fr,F0); cache(o,OUT+f'{shot}_bulb.pc2',F0)
    bpy.ops.mesh.primitive_cylinder_add(radius=.082,depth=.12,location=(BX+AXX+.05,0,.10),rotation=(0,math.pi/2,0),vertices=40); o=bpy.context.object; o.name='collar'; o.data.materials.append(m3); b=o.modifiers.new('b','BEVEL'); b.width=.012; b.segments=3
    if shot=='B':
        T=Matrix.Translation((4.3,0,-.0)); bpy.context.view_layer.update()
        for o in bpy.data.objects:
            if o.parent is None and not o.name.startswith('Luna'): o.matrix_world=T@o.matrix_world
def faces(G,shot):
    face,eyes,blink=G['face'],G['eyes'],G['blink']; w=lambda *a:list(a)
    if shot=='B':
        face('Luna',dict(browOuterUpLeft=w((1,.1),(10,.2),(18,1),(60,.9)),mouthSmileLeft=w((1,.1),(30,.2),(42,.8),(60,.8)),mouthSmileRight=w((1,.1),(34,.1),(46,.35),(60,.4)),mouthPress=w((1,.1),(16,.4),(34,.3),(46,.1)),eyeSquint=w((1,.1),(48,.35)),eyeBlink=blink([10,37])))
        eyes('Luna',dict(gx=w((1,.0),(60,.0)),gy=w((1,.25),(30,.3),(44,.0),(60,0)))); return
    face('Bob',dict(browInnerUp=w((1,.3),(80,.4),(92,.8),(120,.6),(162,.5)),eyeWide=w((1,.1),(84,.2),(94,.6),(125,.5),(162,.3)),jawOpen=w((1,.02),(88,.05),(96,.3),(118,.1),(132,.3),(162,.2)),mouthSmile=w((1,.3),(100,.3),(125,.8),(162,.9)),eyeBlink=blink([22,64,112,150])))
    face('Luna',dict(mouthSmile=w((1,.25),(100,.3),(125,.8),(162,.8)),browInnerUp=w((1,.1),(100,.2),(112,.7),(162,.4)),eyeBlink=blink([34,84,140])))
