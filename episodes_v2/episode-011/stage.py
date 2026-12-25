"""Ep 11: a tumbler of water hangs upside down, closed only by a playing card; Bob and Luna walk underneath. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); import props; from props import Kit,smooth as sm
BOOKS=[]; DESK_Z=0.; TOP=0.; ZC=2.45; RR=.88; RB_=.70; HG=2.75; WH=2.25      # card height, rim and base radius, glass height (11 cm), water depth (9 cm)
bn=((1.6,-5.0,3.0),(0,0,1.6),320)
SHOTS=dict(P=dict(N=150,who=['Bob','Luna'],cast=dict(Bob=('ep005:K',(.52,-.10,0,-122),0),Luna=('ep009:U',(-.50,.05,0,-22),0)),bounce=bn),
 V=dict(N=104,who=['Bob','Luna'],cast=dict(Bob=('v3:C',(-2.35,.30,0,0),0),Luna=('v3:C',(-1.12,-.26,0,0),0)),bounce=bn))
def set_(G):
    K=Kit(G); bpy=K.bpy; K.park(); rnd=np.random.default_rng(3)
    gl=K.mat('glass',(1,1,1),rough=.0,trans=1,ior=1.47,spec=.5); wa=K.mat('water',(.60,.86,.98),rough=.0,trans=1,ior=1.33); t=.045
    for m in(gl,wa): m.use_screen_refraction=False if hasattr(m,'use_screen_refraction') else False
    R=lambda z:RR+(RB_-RR)*z/HG      # inside of the glass runs from the rim (z=0, below) up to the base
    out=[(R(0)+t*.35,.0),(R(0)+t*.9,.012),(R(0)+t,.04)]+[(R(z)+t,z) for z in np.linspace(.12,HG,14)]+[(R(HG)+t-.03,HG+.13),(R(HG)-.02,HG+.17),(0,HG+.17)]
    inn=[(0,HG)]+[(R(HG)-.08,HG),(R(HG)-.02,HG-.025),(R(HG),HG-.09)]+[(R(z),z) for z in np.linspace(HG-.2,.05,14)]+[(R(0)-.005,.012),(R(0)+t*.35,.0)]
    K.lathe('glass',out+inn,gl,(0,0,ZC+.012),128)
    e=.004; wat=[(0,.002)]+[(R(0)-.03,.002),(R(0)-.012,.012)]+[(R(z)+e,z) for z in np.linspace(.05,WH,16)]+[(R(WH)-.03,WH-.02),(R(WH)-.10,WH-.035),(0,WH-.04)]; K.lathe('water',wat,wa,(0,0,ZC+.012),128)
    # playing card, bowed up a hair by the pressure, blank back pattern
    m,tn,p=G['nt']('cardback'); n=tn.nodes.new; L=tn.links.new; tc=n('ShaderNodeTexCoord'); vo=n('ShaderNodeTexVoronoi'); vo.distance='CHEBYCHEV'; vo.inputs['Scale'].default_value=9; vo.inputs['Randomness'].default_value=0; L(tc.outputs['Object'],vo.inputs['Vector']); r=n('ShaderNodeValToRGB'); r.color_ramp.interpolation='CONSTANT'; r.color_ramp.elements[0].color=(.60,.03,.04,1); r.color_ramp.elements[1].position=.36; r.color_ramp.elements[1].color=(.86,.83,.76,1); L(vo.outputs['Distance'],r.inputs[0]); L(r.outputs[0],p.inputs['Base Color']); p.inputs['Roughness'].default_value=.38; p.inputs['Coat Weight'].default_value=.3
    cw,cl,rc=1.0,1.42,.09; nx,ny=26,36; X,Y=np.meshgrid(np.linspace(-cw,cw,nx),np.linspace(-cl,cl,ny),indexing='ij'); q=np.hypot(X,Y); Z=.018*np.clip(1-(q/RR)**2,0,1)-.05*np.clip((np.abs(Y)-RR)/(cl-RR),0,1)**2; V=np.stack([X,Y,Z],-1)
    for a in(0,-1):
        for b in(0,-1): V[a,b,:2]*=.965
    cd=K.mesh('card',V.reshape(-1,3),[(i*ny+j,(i+1)*ny+j,(i+1)*ny+j+1,i*ny+j+1) for i in range(nx-1) for j in range(ny-1)],m,True,(0,0,ZC-.012)); cd.modifiers.new('s','SOLIDIFY').thickness=.014; cd.rotation_euler=(0,0,.5)
    white=K.mat('cardedge',(.86,.83,.76),rough=.4)
    # drops hanging at the rim, a few bubbles in the water
    for i in range(9):
        a=rnd.uniform(0,6.28); s=rnd.uniform(.018,.034); K.lathe(f'drop{i}',[(0,-1.25*s),(.6*s,-1.05*s),(s,-.3*s),(.85*s,.4*s),(.4*s,.8*s),(0,.9*s)],wa,((RR+.03)*math.cos(a),(RR+.03)*math.sin(a),ZC-.005+s*.2),20)
    air=K.mat('bubble',(1,1,1),rough=0,trans=1,ior=.752)
    for i in range(7):
        a=rnd.uniform(0,6.28); rr=rnd.uniform(.1,.7); s=rnd.uniform(.016,.034); bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=12,radius=s); o=bpy.context.object; o.name=f'bub{i}'; o.data.materials.append(air); o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons)); f0=rnd.uniform(-30,90); z0=rnd.uniform(.03,.1); K.key(o,lambda f,a=a,rr=rr,f0=f0,z0=z0:((rr*math.cos(a)*.75+.03*math.sin(f*.3+a),rr*math.sin(a)*.75,ZC+.012+z0+min(WH-.12-z0,max(0,(f-f0))*.045)),None))
    # two cords round the glass hold it up; the card has nothing
    co=K.mat('cord',(.45,.34,.20),rough=.92); ring=lambda z,r:[(r*math.cos(a),r*math.sin(a),z) for a in np.linspace(0,2*math.pi,64)]; z1=ZC+HG*.62
    for k,z in enumerate((z1,z1+.055)): K.tube(f'ring{k}',ring(z,R(HG*.62)+t+.028),.03,co,8)
    for k,a in enumerate((.4,.4+2*math.pi/3,.4+4*math.pi/3)): r_=R(HG*.62)+t+.05; K.tube(f'sling{k}',[(r_*math.cos(a)*(1-u*.0),r_*math.sin(a),z1+u*11) for u in np.linspace(0,1,10)],.022,co,8)
def faces(G,shot):
    face,eyes,blink=G['face'],G['eyes'],G['blink']; w=lambda *a:list(a)
    if shot=='P':
        face('Bob',dict(browInnerUp=w((1,.8),(50,1.),(108,.7)),eyeWide=w((1,.4),(50,.7),(108,.4)),mouthStretch=w((1,.4),(60,.6),(108,.2)),jawOpen=w((1,.05),(60,.14),(108,.06)),eyeBlink=blink([22,50,88])))
        face('Luna',dict(browInnerUp=w((1,.1),(60,.3),(108,.3)),mouthSmile=w((1,.4),(50,.7),(108,.95)),eyeWide=w((1,.1),(50,.25),(108,.2)),eyeBlink=blink([16,62,96])))
    else:
        face('Bob',dict(browInnerUp=w((1,.7),(104,.8)),eyeWide=w((1,.3),(104,.5)),mouthStretch=w((1,.4),(104,.4)),eyeBlink=blink([20,66]))); face('Luna',dict(mouthSmile=w((1,.6),(104,.8)),eyeBlink=blink([34,80])))
