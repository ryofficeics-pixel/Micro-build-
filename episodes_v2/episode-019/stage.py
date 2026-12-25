"""Ep 19: two notebooks with their pages laid into each other, no glue, carry a 1 kg iron weight with Bob on it. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); import props; from props import Kit,smooth as sm,rot,ride
BOOKS=[]; DESK_Z=0.; TOP=0.; NS=26; PT=.0125; LP=2.8; OV=1.5; WX=1.12; ZW0,ZW1=.85,1.85; ZB=4.75; ZA=ZB+2*LP-OV; P0=np.array([0,0,ZA+2.2]); W=.070
def sway(shot):
    A={'H':.012,'N':.045}[shot]; return lambda q:rot(P0,(0,0,1),.07*math.sin(q*.021+.4))@rot(P0,(0,1,0),A*math.sin(W*q+.5)*math.exp(-max(0,q)/400))@rot(P0,(1,0,0),.3*A*math.sin(W*1.05*q+2))
bn=((-1.6,-6.0,4.0),(0,0,3.6),320); bob=('ep005:K',(.30,-.30,ZW1,200),0); lu=('ep009:U',(-1.75,-.75,0,20),0)
SHOTS=dict(H=dict(N=130,who=['Bob','Luna'],cast=dict(Bob=bob,Luna=lu),carry=dict(Bob=sway('H')),bounce=bn),
 N=dict(N=130,who=['Bob','Luna'],cast=dict(Bob=bob,Luna=lu),carry=dict(Bob=sway('N')),bounce=bn))
def set_(G):
    K=Kit(G); bpy=K.bpy; shot=G['shot']; K.park(); L=[]
    m,t,p=K.nt('page'); n=t.nodes.new; k=t.links.new; tc=n('ShaderNodeTexCoord'); sx=n('ShaderNodeSeparateXYZ'); k(tc.outputs['Object'],sx.inputs[0]); w=n('ShaderNodeMath'); w.operation='MULTIPLY'; w.inputs[1].default_value=5.7; k(sx.outputs[2],w.inputs[0]); fr=n('ShaderNodeMath'); fr.operation='FRACT'; k(w.outputs[0],fr.inputs[0]); r=n('ShaderNodeValToRGB'); r.color_ramp.interpolation='LINEAR'; e=r.color_ramp.elements; e[0].position=.05; e[0].color=(.38,.52,.72,1); e[1].position=.11; e[1].color=(.86,.83,.75,1); k(fr.outputs[0],r.inputs[0]); k(r.outputs[0],p.inputs['Base Color']); p.inputs['Roughness'].default_value=.85
    cov=lambda q,c:K.mat(q,c,rough=.45,coat=.25,bump=(70,.05)); ca,cb=cov('coverA',(.03,.16,.22)),cov('coverB',(.55,.06,.05)); tape=K.mat('tape',(.03,.03,.035),rough=.6); st=K.mat('steel',(.62,.63,.66),rough=.22,metal=1); bl=K.mat('clipblack',(.02,.02,.022),rough=.35,coat=.4); ir=K.mat('iron',(.10,.105,.11),rough=.42,metal=.9,bump=(24,.12)); tw=K.mat('twine',(.55,.40,.22),rough=.9)
    u=np.linspace(0,1,22)
    def sheet(nm,side,ys,yo,mat,th,dx):
        """side +1: hangs down from the upper spine; -1: stands up from the lower one. ys at the spine, yo inside the overlap"""
        z=(ZA-LP*u) if side>0 else (ZB+LP*u); s=np.array([sm(.05,1-OV/LP-.02,q) for q in u]); y=ys*(1-s)+yo*s; V=[]
        for i in range(22):
            for x in(-WX+dx,-.4,.4,WX+dx): V.append((x,y[i],z[i]))
        o=K.mesh(nm,V,[(i*4+j,i*4+j+1,(i+1)*4+j+1,(i+1)*4+j) for i in range(21) for j in range(3)],mat); o.modifiers.new('s','SOLIDIFY').thickness=th; o.modifiers['s'].offset=0; L.append(o)
    rng=np.random.default_rng(4)
    for i in range(NS):
        c=(i-(NS-1)/2); sheet(f'pgA{i}',1,c*PT*1.15,(2*c+.5)*PT,m,.007,rng.normal(0,.008)); sheet(f'pgB{i}',-1,c*PT*1.15,(2*c-.5)*PT,m,.007,rng.normal(0,.008))
    e=(NS*PT*1.15)/2+.02; f=NS*PT+.028
    for q,(sg,mm) in enumerate(((1,ca),(-1,cb))):
        for s in(1,-1): sheet(f'cov{q}{s}',sg,s*e,s*(f+.030 if sg>0 else f-.002),mm,.020,.03)
        z=ZA if sg>0 else ZB; L.append(K.box(f'spine{q}',(2*WX+.06,2*e+.03,.16),(.03,0,z+sg*.03),tape,.02))
        # wide bulldog clip on the spine
        L.append(K.box(f'clip{q}',(1.5,2*e+.16,.34),(0,0,z+sg*.14),bl,.05))
        for s in(1,-1): L.append(K.tube(f'clipw{q}{s}',[(-.34,s*(e+.10),z+sg*.05),(-.40,s*(e+.12),z+sg*.35),(-.20,s*.10,z+sg*.86),(.20,s*.10,z+sg*.86),(.40,s*(e+.12),z+sg*.35),(.34,s*(e+.10),z+sg*.05)],.026,st,10))
    a=np.linspace(0,2*np.pi,33); L.append(K.tube('cordtop',[(0,0,ZA+.98),(0,0,ZA+9)],.035,tw,10)); L.append(K.tube('loopt',[(.0,.16*math.cos(q),ZA+.86+.16*math.sin(q)) for q in a],.03,tw,8)); L.append(K.tube('loopb',[(.0,.16*math.cos(q),ZB-.86+.16*math.sin(q)) for q in a],.03,tw,8)); L.append(K.tube('cordlow',[(0,0,ZB-.98),(0,0,ZW1+.45)],.030,tw,10))
    L.append(K.lathe('weight',[(0,ZW0),(.74,ZW0),(.80,ZW0+.06),(.80,ZW1-.06),(.74,ZW1),(0,ZW1)],ir)); L.append(K.tube('eye',[(.0,.17*math.cos(q),ZW1+.22+.22*math.sin(q)) for q in a],.05,ir,12))
    bpy.ops.object.text_add(location=(0,-.805,(ZW0+ZW1)/2),rotation=(math.pi/2,0,0)); tx=bpy.context.object; tx.data.body='1 kg'; tx.data.size=.52; tx.data.align_x='CENTER'; tx.data.align_y='CENTER'; tx.data.extrude=.012; tx.data.bevel_depth=.004; tx.data.materials.append(K.mat('paint',(.80,.76,.66),rough=.6)); bpy.ops.object.convert(target='MESH'); tx=bpy.context.object; tx.name='mark'
    for v in tx.data.vertices: x=v.co.x; v.co.z-=(.80-math.sqrt(max(.01,.64-x*x)))
    L.append(tx); ride(K,L,sway(shot))
def faces(G,shot):
    face,eyes,blink=G['face'],G['eyes'],G['blink']; w=lambda *a:list(a); n=shot=='N'
    face('Bob',dict(browInnerUp=w((1,.6),(50,.8),(108,.5)),eyeWide=w((1,.4),(50,.5),(108,.2)),jawOpen=w((1,.05),(40,.15),(108,.05)),mouthSmile=w((1,.1),(70,.4),(108,.8)),eyeBlink=blink([22,64,98])))
    face('Luna',dict(browInnerUp=w((1,.2),(40,.5),(108,.3)),eyeWide=w((1,.1),(34,.3),(80,.2)),mouthSmile=w((1,.4),(40,.5),(90,.9)),eyeBlink=blink([12,58,96])))
