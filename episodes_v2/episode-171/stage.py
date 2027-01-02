"""Ep 171: two clear drinks under an ultraviolet lamp: the tonic water shines blue (quinine turns ultraviolet into blue light), plain water does not. Units: 1 = 4 cm; z 0 = desk."""
import sys,os,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,glassware,liquid
BOOKS=[]; DESK_Z=0.; TOP=0.; N=540; REL=160; OFF=376; ON2=442; R,H,LV=.66,1.72,1.24; XW,XT=-.92,.92; ZC=.09; ZL=2.92      # lamp on, off, on again; glass; places of water and tonic; coaster; lamp height
def lamp(f):
    """how brightly the lamp shines: it flickers once when it starts, as a tube does"""
    a=sm(REL,REL+3,f)*(1-.75*sm(REL+4,REL+6,f)+.75*sm(REL+9,REL+13,f)); return a*(1-sm(OFF,OFF+4,f))+sm(ON2,ON2+4,f)
who=dict(Bob=('ep005:K',(-2.35,-1.55,0,-30),0),Luna=('ep009:U',(2.35,-1.55,0,-150),0)); bn=((-1.2,-6.4,5.2),(0,-.2,1.6),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G):
    K=Kit(G); K.park(); bpy=K.bpy; TT=range(K.F0,K.F0+K.T); wd=K.wood('base',(.30,.16,.07),(.50,.31,.15),axis=0,rough=.45); wz=K.wood('postw',(.30,.16,.07),(.50,.31,.15),axis=2,rough=.45); bk=K.mat('dark',(.025,.025,.03),rough=.35,coat=.3); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); wa=K.mat('water',(.97,.99,1.),rough=0,trans=1,ior=1.33); to=K.mat('tonic',(.94,.98,1.),rough=0,trans=1,ior=1.33,emit=((.05,.33,1.),0.)); cb=K.mat('coasterb',(.10,.28,.55),rough=.7); cy=K.mat('coastery',(.85,.55,.05),rough=.7)
    for nm,x,m,c in(('w',XW,wa,cb),('t',XT,to,cy)): K.lathe('co'+nm,[(0,0),(.84,0),(.87,.02),(.87,.06),(.84,.085),(0,.085)],c,(x,0,0),72); glassware(K,'glass'+nm,(x,0,ZC),R,H); liquid(K,'liq'+nm,(x,0,ZC),R,H,lambda f:LV,m,wave=lambda f,r,a:.004*math.sin(7*r-.16*f+a)*math.cos(5*r+.11*f))
    # glow: strongest near the top, where the ultraviolet comes in and is used up on its way down
    t=to.node_tree; b=next(q for q in t.nodes if q.type=='BSDF_PRINCIPLED'); g=t.nodes.new('ShaderNodeNewGeometry'); s=t.nodes.new('ShaderNodeSeparateXYZ'); t.links.new(g.outputs['Position'],s.inputs[0])
    def mt(op,*v):
        q=t.nodes.new('ShaderNodeMath'); q.operation=op
        for i,x in enumerate(v): t.links.new(x,q.inputs[i]) if hasattr(x,'links') else setattr(q.inputs[i],'default_value',x)
        return q.outputs[0]
    P=t.nodes.new('ShaderNodeValue'); t.links.new(mt('MULTIPLY',P.outputs[0],mt('ADD',.30,mt('MULTIPLY',.95,mt('EXPONENT',mt('MULTIPLY',2.3,mt('SUBTRACT',s.outputs[2],ZC+.14+LV)))))),b.inputs['Emission Strength'])
    for f in TT: P.outputs[0].default_value=.50*lamp(f); P.outputs[0].keyframe_insert('default_value',frame=f)
    # bubbles in the tonic, on the glass and rising
    rg=np.random.default_rng(5); bm=K.mat('bubble',(.95,.98,1.),rough=.02,alpha=.35,coat=1.)
    nb=34; th,ph=np.meshgrid(np.linspace(0,math.pi,8),np.linspace(0,2*math.pi,12,endpoint=False),indexing='ij'); D=np.stack([np.sin(th)*np.cos(ph),np.sin(th)*np.sin(ph),np.cos(th)],-1).reshape(-1,3); F=[(k*96+i*12+j,k*96+(i+1)*12+j,k*96+(i+1)*12+(j+1)%12,k*96+i*12+(j+1)%12) for k in range(nb) for i in range(7) for j in range(12)]; a=rg.uniform(0,2*math.pi,nb); q=np.sqrt(rg.uniform(0,.72,nb))*(R-.12); p0=rg.uniform(0,1,nb); sp=rg.uniform(.010,.019,nb); rr=rg.uniform(.011,.022,nb); fr=[]
    for f in TT:
        A=[]
        for k in range(nb): u=(p0[k]+f*sp[k]/LV)%1; A.append(D*rr[k]*(.6+.5*u)+[XT+q[k]*math.cos(a[k])+.02*math.sin(.3*f+k),q[k]*math.sin(a[k]),ZC+.17+u*(LV-.07)])
        fr.append(np.concatenate(A))
    o=K.mesh('bubbles',fr[0],F,bm); K.anim(o,fr); o.visible_shadow=False
    # lamp: a dark hood with a tube, on two posts
    for s_ in(-1,1): K.box(f'post{s_}',(.16,.16,ZL+.30),(s_*2.02,.55,(ZL+.30)/2+.10),wz,.02); K.box(f'pf{s_}',(.60,1.3,.10),(s_*2.02,.35,.05),wd,.02); K.box(f'arm{s_}',(.12,.70,.12),(s_*2.02,.27,ZL+.30),wz,.02)
    K.box('hood',(3.90,.62,.10),(0,0,ZL+.36),bk,.03); K.box('hoodf',(3.86,.05,.16),(0,-.285,ZL+.26),bk,.015); K.box('hoodb',(3.86,.05,.34),(0,.285,ZL+.17),bk,.015)
    tm=K.mat('tubem',(.10,.05,.20),rough=.15,coat=.8,emit=((.26,.05,1.),0.)); tu=K.cyl('tube',.10,3.35,(0,0,ZL+.12),tm,(0,math.pi/2,0),.01,32); es=next(z for z in tm.node_tree.nodes if z.type=='BSDF_PRINCIPLED').inputs['Emission Strength']
    for s_ in(-1,1): K.cyl(f'cap{s_}',.115,.16,(s_*1.74,0,ZL+.12),br,(0,math.pi/2,0),.01,32)
    sw=K.box('switch',(.16,.05,.10),(1.55,-.335,ZL+.26),K.mat('swm',(.8,.06,.04),rough=.4),.01)
    L=bpy.data.lights.new('uv','AREA'); L.shape='RECTANGLE'; L.size=3.3; L.size_y=.25; L.color=(.30,.08,1.); lo=bpy.data.objects.new('uv',L); K.col.objects.link(lo); lo.location=(0,0,ZL-.02); lo.visible_camera=False; lo.visible_transmission=False; lo.visible_glossy=False
    L2=bpy.data.lights.new('glow','POINT'); L2.color=(.08,.36,1.); L2.shadow_soft_size=.45; l2=bpy.data.objects.new('glow',L2); K.col.objects.link(l2); l2.location=(XT,0,ZC+.95); l2.visible_camera=False; l2.visible_transmission=False; l2.visible_glossy=False
    for f in TT:
        a_=lamp(f); es.default_value=5.*a_; es.keyframe_insert('default_value',frame=f); L.energy=150*a_; L.keyframe_insert('energy',frame=f); L2.energy=95*a_; L2.keyframe_insert('energy',frame=f)
def faces(G,shot): watch(G,REL+4,True)
if __name__=='__main__': print([(f,round(float(lamp(f)),2)) for f in range(156,180,3)],lamp(395),lamp(446))
