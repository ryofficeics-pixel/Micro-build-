"""Ep 170: a white beam crosses a tank of water; a few drops of milk and the beam turns blue from the side and orange on the card. Colours come from the scattering law (strength ~ 1/wavelength^4) worked out along the beam. Units: 1 = 4 cm; z 0 = desk."""
import sys,os,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,torch
BOOKS=[]; DESK_Z=0.; TOP=0.; N=540; REL=124; TX,TY,TH=1.62,.62,1.62; LV=1.38; ZB=.86; XC=2.62      # tank half sizes, height, water level; beam height; card
MILK=lambda f: sm(REL+22,REL+200,f); LAM=(640.,540.,442.); KS=[(540/l)**4 for l in LAM]; K0=.78      # how much of each colour is thrown aside per unit of way
DR=[(REL,-.55),(REL+16,-.52),(REL+32,-.56)]; ZT=2.42
who=dict(Bob=('ep005:K',(-3.45,-1.25,0,-50),0),Luna=('ep009:U',(3.65,-1.05,0,-140),0)); bn=((-1.2,-6.4,5.2),(0,-.2,1.4),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G):
    K=Kit(G); K.park(); bpy=K.bpy; TT=range(K.F0,K.F0+K.T); wd=K.wood('base',(.30,.16,.07),(.50,.31,.15),axis=0,rough=.45); wz=K.wood('postw',(.30,.16,.07),(.50,.31,.15),axis=2,rough=.45); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); gl=K.mat('tankg',(.45,.60,.68),rough=.03,alpha=.07,coat=.5); wa=K.mat('water',(.12,.24,.34),rough=.03,alpha=.10,coat=.6); st=K.mat('steel',(.66,.67,.69),rough=.25,metal=1); cd=K.mat('card',(.20,.195,.19),rough=.8); mk=K.mat('milk',(.96,.95,.92),rough=.3,coat=.4); red=K.mat('redm',(.80,.05,.04),rough=.4); cg=K.mat('dropg',(.8,.9,.95),rough=.03,alpha=.25,coat=.8)
    for s in(-1,1): K.box(f'gx{s}',(.05,2*TY,TH),(s*(TX-.025),0,TH/2+.10),gl).visible_shadow=False; K.box(f'gy{s}',(2*TX-.11,.05,TH),(0,s*(TY-.025),TH/2+.10),gl).visible_shadow=False
    K.box('tfloor',(2*TX+.12,2*TY+.12,.10),(0,0,.05),wd,.02)
    for s in(-1,1): K.box(f'rx{s}',(.07,2*TY+.05,.05),(s*(TX-.02),0,TH+.125),br,.01); K.box(f'ry{s}',(2*TX+.10,.07,.056),(0,s*(TY-.02),TH+.125),br,.01)
    wx,wy=TX-.055,TY-.055; n,q=70,26; X,Y=np.meshgrid(np.linspace(-wx,wx,n),np.linspace(-wy,wy,q)); F=[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(q-1) for i in range(n-1)]; ring=[i for i in range(n)]+[j*n+n-1 for j in range(1,q)]+[(q-1)*n+i for i in range(n-2,-1,-1)]+[j*n for j in range(q-2,0,-1)]; m=len(ring); F=F+[(ring[i],n*q+i,n*q+(i+1)%m,ring[(i+1)%m]) for i in range(m)]; fr=[]
    hit=lambda b: b+math.sqrt(2*(ZT-LV)/(245/900))
    for f in TT:
        z=LV+.004*np.sin(3*X+.1*f)*np.cos(4*Y-.09*f)
        for b,x in DR:
            d=f-hit(b)
            if d>0: R=np.hypot(X-x,Y); z=z+.045*math.exp(-d/16)*np.cos(9*R-.6*d)*np.exp(-1.6*R)
        t=np.stack([X,Y,z],-1).reshape(-1,3); fr.append(np.concatenate([t,np.concatenate([t[ring][:,:2],np.full((m,1),.115)],1)]))
    o=K.mesh('water',fr[0],F,wa); K.anim(o,fr); o.visible_shadow=False
    b_=next(p for p in wa.node_tree.nodes if p.type=='BSDF_PRINCIPLED').inputs
    for f in TT: c=MILK(f); b_['Alpha'].default_value=.10+.12*c; b_['Alpha'].keyframe_insert('default_value',frame=f)
    # flashlight on a small stand
    torch(K,'torch',lambda f:(-TX-.42,0,ZB),lambda f:0.,(5,0,ZB),r=.24); K.box('tst',(.9,.42,ZB-.17),(-TX-1.35,0,(ZB-.17)/2),wd,.03); K.lathe('tcl',[(.125,-.10),(.17,-.10),(.17,.10),(.125,.10),(.125,-.10)],br,(-TX-1.35,0,ZB),40,(0,math.pi/2,0))
    # light: glow of the beam seen from the side = what is thrown aside here, out of what is left here
    def mix(nm):
        m,t,p=K.nt(nm); t.nodes.remove(p); ou=next(z for z in t.nodes if z.type=='OUTPUT_MATERIAL'); e=t.nodes.new('ShaderNodeEmission'); tr=t.nodes.new('ShaderNodeBsdfTransparent'); ad=t.nodes.new('ShaderNodeAddShader'); L=t.links.new; L(e.outputs[0],ad.inputs[0]); L(tr.outputs[0],ad.inputs[1]); L(ad.outputs[0],ou.inputs['Surface'])
        def mt(op,*v):
            z=t.nodes.new('ShaderNodeMath'); z.operation=op
            for i,x in enumerate(v): L(x,z.inputs[i]) if hasattr(x,'links') else setattr(z.inputs[i],'default_value',x)
            return z.outputs[0]
        mv=t.nodes.new('ShaderNodeValue')
        for f in TT: mv.outputs[0].default_value=MILK(f); mv.outputs[0].keyframe_insert('default_value',frame=f)
        return m,t,e,mt,mv.outputs[0]
    def side(nm,gain,soft,clear):
        m,t,e,mt,mv=mix(nm); g=t.nodes.new('ShaderNodeNewGeometry'); s=t.nodes.new('ShaderNodeSeparateXYZ'); t.links.new(g.outputs['Position'],s.inputs[0]); way=mt('ADD',s.outputs[0],TX); cc=t.nodes.new('ShaderNodeCombineColor')
        for i,k in enumerate(KS): kk=mt('MULTIPLY',mv,K0*k); t.links.new(mt('ADD',mt('MULTIPLY',kk,mt('EXPONENT',mt('MULTIPLY',mt('MULTIPLY',kk,way),-1.))),clear),cc.inputs[i])
        t.links.new(cc.outputs[0],e.inputs[0]); lw=t.nodes.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.5; t.links.new(mt('MULTIPLY',mt('POWER',mt('SUBTRACT',1.,lw.outputs['Facing']),soft),gain),e.inputs[1]); return m
    beam=K.lathe('beam',[(.17+.012*i/10,-TX+.06+(2*TX-.12)*i/10) for i in range(11)],side('beamm',.42,1.5,.045),(0,0,ZB),48,(0,math.pi/2,0)); halo=K.lathe('halo',[(.44,-TX+.07+(2*TX-.14)*i/10) for i in range(11)],side('halom',.13,2.2,0.),(0,0,ZB),48,(0,math.pi/2,0))
    for o in(beam,halo): o.visible_shadow=False; o.visible_diffuse=False
    # what is left reaches the card
    ax=math.radians(48); K.box('cardb',(.06,1.75,1.75),(XC,0,1.03),cd,.01,(0,0,ax)); K.box('cfoot',(.42,1.0,.10),(XC+.02,0,.05),wd,.02,(0,0,ax))
    m,t,e,mt,mv=mix('spotm'); cc=t.nodes.new('ShaderNodeCombineColor')
    for i,k in enumerate(KS): t.links.new(mt('EXPONENT',mt('MULTIPLY',mv,-K0*k*2*TX)),cc.inputs[i])
    t.links.new(cc.outputs[0],e.inputs[0]); tc=t.nodes.new('ShaderNodeTexCoord'); vl=t.nodes.new('ShaderNodeVectorMath'); vl.operation='LENGTH'; t.links.new(tc.outputs['Object'],vl.inputs[0]); fall=mt('POWER',mt('MAXIMUM',mt('SUBTRACT',1.,mt('DIVIDE',vl.outputs['Value'],.62)),0.),1.1); t.links.new(mt('MULTIPLY',fall,mt('ADD',.75,mt('MULTIPLY',mv,3.4))),e.inputs[1])
    nx,ny=-math.cos(ax),-math.sin(ax); o=K.lathe('spot',[(.62*i/20,0) for i in range(21)],m,(XC+nx*.036,ny*.036,ZB),64); o.rotation_euler=(0,-math.pi/2,ax); o.visible_shadow=False
    l=bpy.data.lights.new('cardl','POINT'); l.shadow_soft_size=.25; lo=bpy.data.objects.new('cardl',l); K.col.objects.link(lo); lo.location=(XC+nx*.5,ny*.5,ZB)
    for f in TT: c=MILK(f); T=[math.exp(-K0*k*2*TX*c) for k in KS]; l.color=T; l.energy=16*(1+2.4*c); l.keyframe_insert('color',frame=f); l.keyframe_insert('energy',frame=f)
    # dropper with milk on a stand behind the tank
    K.box('dfoot',(.7,.6,.10),(-1.2,1.25,.05),wd,.02); K.cyl('drod',.05,3.0,(-1.2,1.25,1.52),st,None,.01,24); K.tube('darm',[(-1.2,1.25,2.86),(-.60,.16,2.86)],.038,st,12); K.lathe('dring',[(.125,-.05),(.17,-.05),(.17,.05),(.125,.05),(.125,-.05)],br,(-.55,0,2.86),40); K.lathe('dtip',[(.032,-.36),(.05,-.36),(.07,-.14),(.115,-.04),(.115,.40),(.09,.40),(.09,-.03),(.045,-.14),(.032,-.36)],cg,(-.55,0,2.86),40); K.lathe('dmilk',[(0,-.34),(.028,-.34),(.043,-.14),(.086,-.03),(.086,.26),(0,.26)],mk,(-.55,0,2.86),32); K.lathe('dbulb',[(0,.92),(.09,.89),(.15,.75),(.15,.56),(.125,.42),(.125,.36),(0,.36)],red,(-.55,0,2.86),40)
    for i,(b,x) in enumerate(DR):
        o=K.lathe(f'drop{i}',[(.052*math.sin(a),.052*math.cos(a)) for a in np.linspace(0,math.pi,13)],mk,(0,0,-3),20)
        def fn(f,b=b,x=x): t=f-b; z=ZT-.5*245/900*t*t; return ((x,0,z if t>=0 and z>LV-.05 else -3.),(0,0,0))
        K.key(o,fn)
        # its cloud sinks, spreads and thins out
        m_,t_,p_=K.nt(f'cloud{i}'); p_.inputs['Base Color'].default_value=(.93,.93,.95,1); p_.inputs['Roughness'].default_value=1.; lw=t_.nodes.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.5; iv=t_.nodes.new('ShaderNodeMath'); iv.operation='SUBTRACT'; iv.inputs[0].default_value=1.; t_.links.new(lw.outputs['Facing'],iv.inputs[1]); mu=t_.nodes.new('ShaderNodeMath'); mu.operation='MULTIPLY'; pw=t_.nodes.new('ShaderNodeMath'); pw.operation='POWER'; pw.inputs[1].default_value=2.4; t_.links.new(iv.outputs[0],pw.inputs[0]); t_.links.new(pw.outputs[0],mu.inputs[0]); t_.links.new(mu.outputs[0],p_.inputs['Alpha']); h=hit(b)
        th,ph=np.meshgrid(np.linspace(0,math.pi,22),np.linspace(0,2*math.pi,36,endpoint=False),indexing='ij'); D=np.stack([np.sin(th)*np.cos(ph),np.sin(th)*np.sin(ph),np.cos(th)],-1); FF=[(a*36+j,(a+1)*36+j,(a+1)*36+(j+1)%36,a*36+(j+1)%36) for a in range(21) for j in range(36)]; fr=[]
        for f in TT:
            d=max(0.,f-h); g=1-math.exp(-d/26); r=.05+.33*g; R=r*(1+.22*np.sin(3*ph+i+.05*d)*np.sin(2*th)+.13*np.sin(5*ph-.04*d)*np.sin(4*th)); P=D*R[...,None]*[1.15,1,.85+.5*(1-g)]; fr.append(P.reshape(-1,3)+([x+.10*i*g-.08*g,0,LV-.06-.62*g] if d>0 else [0,0,-4]))
            mu.inputs[1].default_value=.62*math.exp(-d/30) if d>0 else 0; mu.inputs[1].keyframe_insert('default_value',frame=f)
        o=K.mesh(f'cloud{i}',fr[0],FF,m_); K.anim(o,fr); o.visible_shadow=False
def faces(G,shot): watch(G,REL+90,True)
if __name__=='__main__':
    for f in(100,200,240,280,330): c=MILK(f); print(f,round(float(c),2),'card',[round(math.exp(-K0*k*2*TX*c),2) for k in KS],'start',[round(K0*k*c*math.exp(-K0*k*c*.3),2) for k in KS],'end',[round(K0*k*c*math.exp(-K0*k*c*3),2) for k in KS])
