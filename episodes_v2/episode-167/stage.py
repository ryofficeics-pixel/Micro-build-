"""Ep 167: a wheel with eight equal spokes under a lamp that blinks once per frame: a bit less than one spoke gap per blink = it seems to turn backwards; exactly one gap = it stands still. Units: 1 = 4 cm; z 0 = desk."""
import sys,os,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,torch
BOOKS=[]; DESK_Z=0.; TOP=0.; N=570; REL=185; NS=8; R=1.18; WS=.13; ZW=1.80; F_=range(-60,N+80)
def speed(f): return 4+39.2*sm(8,86,f)+1.8*sm(360,388,f)+1.1*sm(462,476,f)      # degrees between two blinks; 45 = one spoke gap
A_=np.cumsum([speed(f) for f in F_])
def ang(f): return math.radians(float(A_[f+60]))
who=dict(Bob=('ep005:K',(-2.85,-1.70,0,-35),0),Luna=('ep009:U',(2.35,-1.65,0,-150),0)); bn=((-1.2,-6.4,5.2),(0,-.2,1.6),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); wd=K.wood('base',(.30,.16,.07),(.50,.31,.15),axis=0,rough=.45); wz=K.wood('postw',(.30,.16,.07),(.50,.31,.15),axis=2,rough=.45); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); bk=K.mat('dark',(.03,.03,.035),rough=.4,coat=.3); COL=(.72,.055,.03); rm=K.mat('rimm',(.70,.68,.62),rough=.35,coat=.4)
    def spokes(name,m):
        V=[];F=[]
        for i in range(NS):
            a=2*math.pi*i/NS; e=np.array([math.sin(a),0,math.cos(a)]); s=np.array([math.cos(a),0,-math.sin(a)]); b=len(V)
            for r in(.14,R+.03):
                for x,y in((-1,-1),(1,-1),(1,1),(-1,1)): V.append(e*r+s*x*WS/2+np.array([0,y*.045,0]))
            F+=[(b+j,b+(j+1)%4,b+4+(j+1)%4,b+4+j) for j in range(4)]
        o=K.mesh(name,V,F,m,False,(0,0,ZW)); return o
    def fade(m,fn):
        """transparency of a material, frame by frame; returns the material's alpha input's value node"""
        t=m.node_tree; p=next(q for q in t.nodes if q.type=='BSDF_PRINCIPLED'); v=t.nodes.new('ShaderNodeValue')
        for f in TT: v.outputs[0].default_value=fn(f); v.outputs[0].keyframe_insert('default_value',frame=f)
        return t,p,v
    gone=lambda f:1-sm(11,23,speed(f))        # the eye loses the single spokes as the wheel speeds up
    m1=K.mat('spokeA',COL,rough=.45); t,p,v=fade(m1,gone); t.links.new(v.outputs[0],p.inputs['Alpha']); o1=spokes('spokesA',m1); o2=spokes('spokesB',K.mat('spokeB',COL,rough=.45)); o2.cycles.use_motion_blur=False
    md=K.mat('smearm',COL,rough=.6); t,p,v=fade(md,lambda f:1-gone(f)); g=t.nodes.new('ShaderNodeTexCoord'); l=t.nodes.new('ShaderNodeVectorMath'); l.operation='LENGTH'; t.links.new(g.outputs['Object'],l.inputs[0]); d=t.nodes.new('ShaderNodeMath'); d.operation='DIVIDE'; d.inputs[0].default_value=NS*WS/(2*math.pi); t.links.new(l.outputs['Value'],d.inputs[1]); u=t.nodes.new('ShaderNodeMath'); u.operation='MULTIPLY'; t.links.new(d.outputs[0],u.inputs[0]); t.links.new(v.outputs[0],u.inputs[1]); t.links.new(u.outputs[0],p.inputs['Alpha'])
    a=np.linspace(0,2*math.pi,96,endpoint=False); V=[(r*math.sin(q),0,r*math.cos(q)) for r in(.145,.4,.75,R+.02) for q in a]; sd=K.mesh('smear',V,[(i*96+j,i*96+(j+1)%96,(i+1)*96+(j+1)%96,(i+1)*96+j) for i in range(3) for j in range(96)],md,True,(0,0,ZW)); sd.visible_shadow=False
    for o in(o1,o2): K.key(o,lambda f:((0,0,ZW),(0,ang(f),0)))
    for o,on in((o1,lambda f:f<REL),(sd,lambda f:f<REL),(o2,lambda f:f>=REL)):
        for f in TT: o.hide_render=o.hide_viewport=not on(f); o.keyframe_insert('hide_render',frame=f); o.keyframe_insert('hide_viewport',frame=f)
    X=(math.pi/2,0,0); K.lathe('rim',[(R,-.09),(R+.16,-.09),(R+.18,-.07),(R+.18,.07),(R+.16,.09),(R,.09),(R-.02,.07),(R-.02,-.07),(R,-.09)],rm,(0,0,ZW),128,X); K.cyl('hub',.18,.24,(0,0,ZW),br,X,.03,48); K.cyl('nut',.07,.10,(0,-.16,ZW),bk,X,.02,32)
    K.cyl('axle',.05,.62,(0,.36,ZW),br,X,.01,24); K.cyl('motor',.34,.62,(0,.82,ZW),bk,X,.04,56); K.box('post',(.34,.34,ZW-.36),(0,.82,(ZW-.36)/2+.05),wz,.03); K.cyl('foot',1.05,.12,(0,.62,.06),wd,None,.03,72)
    # the blinking lamp
    zl=1.02; at=(-1.95,-1.05,zl); K.box('lampst',(.42,.42,zl-.30),(-2.18,-1.17,(zl-.30)/2),wd,.03); torch(K,'torch',lambda f:at,lambda f:650.*sm(REL-1,REL,f),(0,0,ZW),r=.24,size=.05,cone=62,col=(.92,.96,1.))
    e=next(q for q in K.bpy.data.materials['torchL'].node_tree.nodes if q.type=='EMISSION').inputs[1]
    for f in TT: e.default_value=.1+16*sm(REL-1,REL,f); e.keyframe_insert('default_value',frame=f)
def faces(G,shot): watch(G,REL+6,True)
if __name__=='__main__': print([(f,round(speed(f),2)) for f in(1,40,86,185,300,362,375,400,480)],[round(math.degrees(ang(f))%45,1) for f in range(236,246)])
