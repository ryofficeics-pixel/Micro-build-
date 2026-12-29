"""Ep 164: a bowl-shaped mirror (a paraboloid) turns to face the sun; all the light it catches lands on a coin-sized pan at its focus, and a spoonful of egg cooks. Units: 1 = 4 cm; z 0 = desk."""
import sys,os,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch
BOOKS=[]; DESK_Z=0.; TOP=0.; N=540; REL=124; R=1.42; FO=1.75; C=np.array([1.15,0.,1.62])      # mirror radius, focal length, middle of the mirror
AX=np.array([-.74,.12,.66]); AX=AX/np.linalg.norm(AX); F=C+FO*AX                             # toward the sun; focus
OFF=math.radians(46); tilt=lambda f: OFF*(1-sm(REL,REL+50,f))+math.radians(2.2)*math.exp(-max(0,f-REL-50)/9)*math.sin(.45*(f-REL-50))*(f>REL+50)      # turned away at first, then aimed
HOT=lambda f: sm(REL+36,REL+52,f); COOK=lambda f: sm(REL+66,REL+190,f)
who=dict(Bob=('ep005:K',(-2.75,-1.75,0,-35),0),Luna=('ep009:U',(3.10,-1.75,0,-155),0)); bn=((-1.2,-6.4,5.2),(0,-.2,1.8),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G):
    K=Kit(G); K.park(); bpy=K.bpy; M,Ve=K.M,K.V; TT=range(K.F0,K.F0+K.T); wd=K.wood('base',(.30,.16,.07),(.50,.31,.15),axis=0,rough=.45); wz=K.wood('postw',(.30,.16,.07),(.50,.31,.15),axis=2,rough=.45); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); mi=K.mat('mirror',(.93,.94,.95),rough=.012,metal=1); en=K.mat('enamel',(.03,.10,.30),rough=.3,coat=.6); ir=K.mat('iron',(.035,.035,.04),rough=.4,metal=.6); st=K.mat('steel',(.66,.67,.69),rough=.25,metal=1)
    # bowl: axis z in its own frame, turning about the y axis through its middle
    r=np.linspace(0,R,40); p=[(a,a*a/(4*FO)) for a in r]; bowl=K.lathe('bowl',p,mi,(0,0,0),160); back=K.lathe('bowlb',[(a,a*a/(4*FO)-.045) for a in r]+[(R+.04,R*R/(4*FO)-.03),(R+.055,R*R/(4*FO)+.01),(R+.03,R*R/(4*FO)+.035),(R,R*R/(4*FO)+.012)],en,(0,0,0),160); hub=K.cyl('hub',.20,.26,(0,0,0),br,None,.02,40)
    q0=Ve((0,0,1)).rotation_difference(Ve(tuple(AX))).to_matrix().to_4x4()
    for o,dz in((bowl,0),(back,0),(hub,-.17)):
        def fn(f,dz=dz): m=M.Translation(Ve(tuple(C)))@M.Rotation(-tilt(f),4,'Y')@q0@M.Translation(Ve((0,0,dz))); return (tuple(m.to_translation()),tuple(m.to_euler()))
        K.key(o,fn,near=True)
    # fork stand holding the hub
    K.box('foot',(1.9,1.6,.14),(1.35,0,.07),wd,.03); px,pz=C[0]-AX[0]*.18,C[2]-AX[2]*.18
    K.cyl('axle',.05,.86,(C[0],0,C[2]-.0-.0) if False else (px,0,pz-.0),st,(math.pi/2,0,0),.008,24)
    for s in(-1,1): K.box(f'fork{s}',(.20,.10,pz+.02),(px+.02,s*.36,.14+(pz+.02)/2-.02),wz,.02)
    # pan on its own post, at the focus
    x,y,z=F; K.box('foot2',(.9,.9,.12),(x-.95,y,.06),wd,.03); K.cyl('post2',.055,z+.10,(x-.95,y,(z+.10)/2+.06),wz,None,.01,28); K.cyl('arm2',.032,.70,(x-.62,y,z+.03),st,(0,math.pi/2,0),.006,20); K.lathe('pan',[(0,-.02),(.29,-.02),(.36,.10),(.385,.105),(.375,.12),(.345,.115),(.28,.015),(0,.015)],ir,(x,y,z),72)
    # egg: clear and runny, then white; the yolk stays orange
    we=K.mat('eggw',(.86,.80,.55),rough=.12,alpha=.42,coat=.8); yo=K.mat('yolk',(.98,.46,.02),rough=.16,coat=.8,sss=.25,sssr=(.08,.04,.01)); nr,nt=16,72; a=np.linspace(0,2*math.pi,nt,endpoint=False); u=np.linspace(0,1,nr); Fc=[(i*nt+j,i*nt+(j+1)%nt,(i+1)*nt+(j+1)%nt,(i+1)*nt+j) for i in range(nr-1) for j in range(nt)]; edge=.235*(1+.07*np.sin(3*a+.4)+.05*np.sin(5*a+2)); fr=[]
    for f in TT:
        c=COOK(f); ho=HOT(f)*(1-.6*c); W=[]
        for v in u: h=(.030+.022*c)*(1-v**4)+.006*ho*np.sin(9*v+5*a+.7*f)*(1-v)+c*.010*np.sin(7*a+9*v)*v*(1-v)*2; W.append(np.stack([edge*v*np.cos(a),edge*v*np.sin(a),h],1))
        fr.append(np.concatenate(W)+[x,y,z+.017])
    o=K.mesh('eggw',fr[0],Fc,we); K.anim(o,fr); b=next(q for q in we.node_tree.nodes if q.type=='BSDF_PRINCIPLED').inputs
    for f in TT:
        c=COOK(f); b['Alpha'].default_value=.42+.58*c; b['Base Color'].default_value=(.86+.10*c,.80+.14*c,.55+.35*c,1); b['Roughness'].default_value=.12+.2*c
        for k in('Alpha','Base Color','Roughness'): b[k].keyframe_insert('default_value',frame=f)
    K.lathe('yolk',[(.105*math.sin(t),.078*math.cos(t)) for t in np.linspace(math.pi/2,0,14)],yo,(x+.02,y-.02,z+.035),48)
    # the light: a faint cone from the bowl to the pan (dust in the air) and the bright spot under the pan
    def glow(nm,col,k):
        m,t,_=K.nt(nm); o_=next(q for q in t.nodes if q.type=='OUTPUT_MATERIAL'); e=t.nodes.new('ShaderNodeEmission'); tr=t.nodes.new('ShaderNodeBsdfTransparent'); ad=t.nodes.new('ShaderNodeAddShader'); e.inputs[0].default_value=(*col,1); t.links.new(e.outputs[0],ad.inputs[0]); t.links.new(tr.outputs[0],ad.inputs[1]); t.links.new(ad.outputs[0],o_.inputs['Surface'])
        mu=t.nodes.new('ShaderNodeMath'); mu.operation='MULTIPLY'; mu.inputs[1].default_value=1.; t.links.new(mu.outputs[0],e.inputs[1])
        if nm=='beam': lw=t.nodes.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.5; iv=t.nodes.new('ShaderNodeMath'); iv.operation='SUBTRACT'; iv.inputs[0].default_value=1.; t.links.new(lw.outputs['Facing'],iv.inputs[1]); pw=t.nodes.new('ShaderNodeMath'); pw.operation='POWER'; pw.inputs[1].default_value=1.6; t.links.new(iv.outputs[0],pw.inputs[0]); t.links.new(pw.outputs[0],mu.inputs[1])      # soft edges
        for f in TT: mu.inputs[0].default_value=k*HOT(f)*(1+.05*math.sin(.4*f)); mu.inputs[0].keyframe_insert('default_value',frame=f)
        return m
    gm=glow('beam',(1.,.80,.42),.15); H=R*R/(4*FO); co=K.lathe('cone',[(R*.985*(1-s),H+(FO-H)*s) for s in np.linspace(0,.93,12)],gm,tuple(C),128,tuple(q0.to_euler())); co.visible_shadow=False; co.visible_glossy=False; co.visible_diffuse=False
    sp=K.lathe('spot',[(.27*(1-i/6),-.0215) for i in range(7)],glow('spotm',(1.,.86,.55),14.),(x,y,z),48); sp.visible_shadow=False
    L=bpy.data.lights.new('spotl','POINT'); L.color=(1,.82,.5); L.shadow_soft_size=.15; lo=bpy.data.objects.new('spotl',L); bpy.context.scene.collection.objects.link(lo); lo.location=tuple(F-.28*AX)
    for f in TT: L.energy=130*HOT(f); L.keyframe_insert('energy',frame=f)
def faces(G,shot): watch(G,REL+50,True)
if __name__=='__main__': print('focus',F.round(2),[(f,round(math.degrees(tilt(f)),1),round(float(COOK(f)),2)) for f in range(110,330,20)])
