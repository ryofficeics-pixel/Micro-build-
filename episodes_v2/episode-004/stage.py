"""Ep 4: Bob and Luna on top of eggs in egg cups. Units: 1 = 4 cm. Egg 57 x 44 mm, blunt end up, top at z 0."""
import math,os,numpy as np
LE,BE=57/40,44/40; EGGS=[(0.,0.),(-1.75,.55)]; DESK_Z=-(LE+.34); BOOKS=[]; TOP=0
def prof(n=60):
    """egg outline (Huegelschaeffer-type), t along the axis from the blunt top; returns radius, depth"""
    t=.5-.5*np.cos(np.linspace(0,math.pi,n)); x=t*LE; a=LE/2; w=.075; r=BE/2*np.sqrt(np.clip(1-((x-a)/a)**2,0,None)/(1+2*w*(x-a)/a/a+ (w/a)**2)); r*=BE/2/r.max(); return r,x
R_,X_=prof(400)
def floor(cx,cy):
    top=slice(0,int(np.argmax(R_)))
    def fl(f,x,y):
        d=math.hypot(x-cx,y-cy); q=min(d,.50); z=-float(np.interp(q,R_[top],X_[top])); g=-(float(np.interp(q+.01,R_[top],X_[top]))-float(np.interp(max(q-.01,0),R_[top],X_[top])))/.02; g=max(g,-1.2) if d>1e-4 else 0; u=((x-cx)/max(d,1e-6),(y-cy)/max(d,1e-6)); n=np.array([-g*u[0],-g*u[1],1.]); return z,n/np.linalg.norm(n)
    return fl
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(min(1,max(0,(x-a)/(b-a))))
L_=lambda clip,start,keys:dict(clip=clip,start=start,x=EGGS[1][0],y=EGGS[1][1],stand=EGGS[1],aim=-38,wide=6,floor=floor(*EGGS[1]),keys=keys)
TAKES=dict(
 Q=dict(N=200,cast=dict(Bob=dict(clip='bal',start=60,x=0,y=0,stand=EGGS[0],on='l',aim=-70,floor=floor(0,0),neck=0,keys=lambda f:(-6*sm(95,130,f),36+16*sm(80,115,f),0)),
                        Luna=L_('look',20,lambda f:(0,6,0)))),
 J=dict(N=108,cast=dict(Bob=dict(clip='jmp3',start=0,x=0,y=0,stand=EGGS[0],aim=-70,floor=floor(0,0),keys=lambda f:(0,4,0)),
                        Luna=L_('Neutral_ID',90,lambda f:(16,4+4*sm(45,60,f)*(1-sm(70,90,f)),0)))))
bn=((2.6,-4.4,2.2),(-.3,0,.8),300)
SHOTS=dict(Q=dict(N=200,who=['Bob','Luna'],bounce=bn),J=dict(N=108,who=['Bob','Luna'],bounce=bn),B=dict(N=60,who=['Luna'],src='v3',close=1,bounce=((.3,-3.2,2.0),(2.7,.1,1.35),165)))
def set_(G):
    bpy,Vector,Matrix,col,nt,setmat,shot=(G[k] for k in('bpy','Vector','Matrix','col','nt','setmat','shot'))
    def lathe(name,P,at,m,n=128,mirror=1):
        V=[(r*math.cos(a),r*math.sin(a),z) for r,z in P for a in np.linspace(0,2*math.pi,n,endpoint=False)]; F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(P)-1) for j in range(n)]
        me=bpy.data.meshes.new(name); me.from_pydata([tuple(map(float,v)) for v in V],[],F); me.validate(); o=bpy.data.objects.new(name,me); col.objects.link(o); o.location=at; me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.materials.append(m); return o
    m,t,p=nt('eggshell'); N_=t.nodes.new; L=t.links.new; tc=N_('ShaderNodeTexCoord'); a=N_('ShaderNodeTexNoise'); a.inputs['Scale'].default_value=3; a.inputs['Detail'].default_value=8; L(tc.outputs['Object'],a.inputs['Vector']); r=N_('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.3; e[0].color=(.52,.26,.14,1); e[1].position=.72; e[1].color=(.70,.41,.25,1); L(a.outputs[0],r.inputs[0])
    s_=N_('ShaderNodeTexVoronoi'); s_.inputs['Scale'].default_value=16; L(tc.outputs['Object'],s_.inputs['Vector']); mr=N_('ShaderNodeMapRange'); mr.inputs[1].default_value=.05; mr.inputs[2].default_value=.12; mr.inputs[3].default_value=.45; mr.inputs[4].default_value=0; L(s_.outputs['Distance'],mr.inputs[0]); gt=N_('ShaderNodeMath'); gt.operation='GREATER_THAN'; gt.inputs[1].default_value=.62; sx=N_('ShaderNodeSeparateColor'); L(s_.outputs['Color'],sx.inputs[0]); L(sx.outputs[0],gt.inputs[0]); mu=N_('ShaderNodeMath'); mu.operation='MULTIPLY'; L(gt.outputs[0],mu.inputs[0]); L(mr.outputs[0],mu.inputs[1])
    mx=N_('ShaderNodeMix'); mx.data_type='RGBA'; L(mu.outputs[0],mx.inputs[0]); L(r.outputs[0],mx.inputs[6]); mx.inputs[7].default_value=(.26,.11,.055,1); L(mx.outputs[2],p.inputs['Base Color']); p.inputs['Roughness'].default_value=.50; p.inputs['Subsurface Weight'].default_value=.18; p.inputs['Subsurface Radius'].default_value=(.10,.05,.03); p.inputs['Subsurface Scale'].default_value=.6
    b=N_('ShaderNodeTexNoise'); b.inputs['Scale'].default_value=34; b.inputs['Detail'].default_value=5; L(tc.outputs['Object'],b.inputs['Vector']); bu=N_('ShaderNodeBump'); bu.inputs['Strength'].default_value=.25; bu.inputs['Distance'].default_value=.008; L(b.outputs[0],bu.inputs['Height']); L(bu.outputs[0],p.inputs['Normal'])
    m2,t,p=nt('eggcup'); p.inputs['Base Color'].default_value=(.74,.72,.67,1); p.inputs['Roughness'].default_value=.18; p.inputs['Coat Weight'].default_value=.5; m3,t,p=nt('cupband'); p.inputs['Base Color'].default_value=(.05,.16,.30,1); p.inputs['Roughness'].default_value=.2; p.inputs['Coat Weight'].default_value=.5
    rr,xx=prof(70); zd=DESK_Z; dx=0
    cup=[(0,zd+.02),(.50,zd+.0),(.56,zd+.03),(.55,zd+.07),(.34,zd+.16),(.25,zd+.26)]
    k=[(r,-x) for r,x in zip(R_,X_) if -x<-.80 and r>.30][::-1]; k=k[::max(1,len(k)//14)]; cup+=[(r+.075+.03*(i/len(k)),z-.05) for i,(r,z) in enumerate(k)]; r0,z0=cup[-1]; cup+=[(r0+.005,z0+.05),(r0-.03,z0+.075),(r0-.065,z0+.05)]+[(r+.012,z) for r,z in k[::-1]]
    for i,(x,y) in enumerate(EGGS):
        o=lathe('egg%d'%i,list(zip(np.maximum(rr,1e-4),-xx)),(x,y,0),m); lathe('eggcup%d'%i,cup,(x,y,0),m2 if i==0 else m3)
    for o in bpy.data.objects:      # tidy the desk around the cups
        if 'pencil_used' in o.name: o.location.x-=2.5
    if shot=='B':
        T=Matrix.Translation((2.75-EGGS[1][0],.1-EGGS[1][1],0)); bpy.context.view_layer.update()
        for o in bpy.data.objects:
            if o.parent is None and not o.name.startswith('Luna'): o.matrix_world=T@o.matrix_world
def faces(G,shot):
    face,eyes,blink=G['face'],G['eyes'],G['blink']; w=lambda *a:list(a)
    if shot=='B':
        face('Luna',dict(browOuterUpLeft=w((1,0),(8,.2),(16,.9),(60,.8)),browDownRight=w((1,.1),(16,.5),(60,.4)),mouthPress=w((1,.15),(16,.5),(34,.4),(60,.3)),mouthSmileLeft=w((1,0),(40,.1),(60,.3)),eyeSquint=w((1,.1),(16,.3),(48,.35)),eyeBlink=blink([10,37])))
        eyes('Luna',dict(gx=w((1,.0),(60,.0)),gy=w((1,.25),(30,.3),(44,.0),(60,0)))); return
    if shot=='Q':
        face('Bob',dict(browInnerUp=w((1,.8),(80,.7),(110,.2)),eyeWide=w((1,.6),(80,.5),(110,.15)),mouthStretch=w((1,.45),(80,.35),(105,0)),mouthSmile=w((1,0),(90,0),(125,.9),(200,.9)),jawOpen=w((1,.10),(90,.05),(130,.2)),eyeBlink=blink([24,58,120,165]))); eyes('Bob',dict(gx=w((1,0),(200,0)),gy=w((1,1.),(75,.9),(110,0))))
        face('Luna',dict(mouthSmile=w((1,.3),(90,.3),(130,.8)),eyeBlink=blink([30,85,140])))
    if shot=='J':
        face('Bob',dict(browInnerUp=w((1,.3),(45,.4),(60,.9),(80,.3)),eyeWide=w((1,.1),(50,.2),(60,.8),(82,.1)),jawOpen=w((1,.02),(52,.05),(60,.4),(80,.15)),mouthSmile=w((1,.2),(66,.3),(84,.95),(108,.95)),eyeBlink=blink([20,92])))
        face('Luna',dict(browInnerUp=w((1,.1),(48,.2),(60,.9),(88,.3)),eyeWide=w((1,0),(50,.1),(60,.7),(86,.1)),jawOpen=w((1,0),(52,0),(62,.4),(84,.1)),mouthSmile=w((1,.1),(70,.1),(90,.7)),eyeBlink=blink([28,88])))
