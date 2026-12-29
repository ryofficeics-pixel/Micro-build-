"""Ep 163: a thin round box with a ring of small lamps and a mirror at the back. A door with a half-see-through mirror closes in front: light bounces between the two and a deep tunnel appears. All reflections are computed. Units: 1 = 4 cm; z 0 = desk."""
import sys,os,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch
BOOKS=[]; DESK_Z=0.; TOP=0.; N=540; REL=124; R=1.45; ZC=1.86; YB,YF=.40,.0; NL=20      # mirror radius, centre height, back mirror, front mirror, lamps
OPEN=math.radians(118); door=lambda f: OPEN*(1-sm(REL,REL+58,f))*1.0+.0
who=dict(Bob=('ep005:K',(-2.55,-1.75,0,-20),0),Luna=('ep009:U',(2.45,-1.75,0,-160),0)); bn=((-1.2,-6.4,5.2),(0,-.2,1.8),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G):
    K=Kit(G); K.park(); bpy=K.bpy; TT=range(K.F0,K.F0+K.T); wd=K.wood('base',(.30,.16,.07),(.50,.31,.15),axis=0,rough=.45); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); bk=K.mat('dark',(.015,.015,.018),rough=.55); mi=K.mat('mirror',(.93,.96,.94),rough=0,metal=1); q90=(math.pi/2,0,0)
    # half mirror: three quarters bounce back, one quarter goes through
    hm,t,p=K.nt('half'); o_=next(q for q in t.nodes if q.type=='OUTPUT_MATERIAL'); gl=t.nodes.new('ShaderNodeBsdfAnisotropic' if hasattr(bpy.types,'ShaderNodeBsdfAnisotropic') else 'ShaderNodeBsdfGlossy'); gl.inputs['Color'].default_value=(.95,.98,.96,1); gl.inputs['Roughness'].default_value=0; tr=t.nodes.new('ShaderNodeBsdfTransparent'); mx=t.nodes.new('ShaderNodeMixShader'); mx.inputs[0].default_value=.74; t.links.new(tr.outputs[0],mx.inputs[1]); t.links.new(gl.outputs[0],mx.inputs[2]); t.links.new(mx.outputs[0],o_.inputs['Surface'])
    # box: a shallow drum on edge (lathe axis = y)
    K.lathe('case',[(0,-YB-.10),(R+.13,-YB-.10),(R+.16,-YB-.07),(R+.16,-.045),(R+.14,-.03),(R+.02,-.03),(R,-.045),(R,-YB+.0),(0,-YB)],wd,(0,0,ZC),144,q90); K.lathe('liner',[(R-.002,-.05),(R-.002,-YB+.004),(R-.012,-YB+.004),(R-.012,-.05),(R-.002,-.05)],bk,(0,0,ZC),144,q90)
    K.mesh('back',[(0,YB-.004,ZC)]+[((R-.01)*math.cos(a),YB-.004,ZC+(R-.01)*math.sin(a)) for a in np.linspace(0,2*math.pi,144,endpoint=False)],[(0,1+i,1+(i+1)%144) for i in range(144)],mi,sm=False)
    # stand
    K.box('foot',(2.2,1.3,.14),(0,.20,.07),wd,.03)
    for s in(-1,1): K.box(f'cr{s}',(.18,.42,.56),(s*.86,.24,.38),wd,.03,(0,-s*.45,0))
    # lamps
    for i in range(NL):
        a=2*math.pi*i/NL+.157; c=((1.,.50,.12),(.15,.55,1.))[i%2]; m=K.mat(f'lamp{i}',(1,.95,.9),rough=.4,emit=(c,6.)); x,z=(R-.17)*math.cos(a),ZC+(R-.17)*math.sin(a); o=K.lathe(f'glob{i}',[(.052*math.sin(math.pi*q/12),-.052*math.cos(math.pi*q/12)) for q in range(13)],m,(x,.19,z),24); o.visible_shadow=False; K.cyl(f'sock{i}',.034,.12,((R-.075)*math.cos(a),.19,ZC+(R-.075)*math.sin(a)),br,(0,math.pi/2-a,0),.008,20)
        es=next(q for q in m.node_tree.nodes if q.type=='BSDF_PRINCIPLED').inputs['Emission Strength']
        for f in TT: es.default_value=7.+5.*math.cos(a*2-.13*f); es.keyframe_insert('default_value',frame=f)
    # door: ring frame with the half mirror, hinge on the left
    hxx=-(R+.17); fr=K.lathe('dring',[(R-.03,.0),(R+.13,.0),(R+.15,.02),(R+.15,.07),(R+.13,.09),(R-.03,.09),(R-.05,.07),(R-.05,.02),(R-.03,.0)],br,(0,0,0),144); a=np.linspace(0,2*math.pi,144,endpoint=False); gm=K.mesh('dglass',[(0,0,.045)]+[((R-.035)*math.cos(q),(R-.035)*math.sin(q),.045) for q in a],[(0,1+i,1+(i+1)%144) for i in range(144)],hm,sm=False); gm.visible_shadow=False; kn=K.lathe('knob',[(0,.19),(.05,.185),(.07,.15),(.04,.11),(.03,.08),(0,.08)],br,(0,0,0),32)
    M,Ve=K.M,K.V
    for o,off in((fr,(0,0,0)),(gm,(0,0,0)),(kn,(R+.05,0,0))):
        def fn(f,off=off): m=M.Translation(Ve((hxx,-.035,ZC)))@M.Rotation(-door(f),4,'Z')@M.Translation(Ve((-hxx,0,0)))@M.Rotation(math.pi/2,4,'X')@M.Translation(Ve(off)); return (tuple(m.to_translation()),tuple(m.to_euler()))
        K.key(o,fn,near=True)
    for z in(-.35,.35): K.cyl(f'hg{z}',.045,.22,(hxx,-.035,ZC+z),br,None,.01,24)
def faces(G,shot): watch(G,REL+55,True)
if __name__=='__main__': print([(f,round(math.degrees(door(f)))) for f in range(110,200,10)])
