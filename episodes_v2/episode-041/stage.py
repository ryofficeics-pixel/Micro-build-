"""Ep 41: a soap film in a wire ring drains, its colours slide down, the top turns black, it bursts. Colour comes from the film's thickness, added up over the visible wavelengths. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch
BOOKS=[]; DESK_Z=0.; TOP=0.; RR,ZC=1.12,1.95; DMAX=1600.; FB=176; HX,HZ=.12,.80      # ring, height of its middle; thickness range of the colour table (nm); burst frame and where it starts
who=dict(Bob=('ep005:K',(-1.85,-.75,0,-50),0),Luna=('ep009:U',(1.85,-.80,0,-140),0)); bn=((-1.2,-6.4,4.2),(0,-.2,1.6),300)
SHOTS={s:dict(N=n,who=['Bob','Luna'],cast=who,bounce=bn) for s,n in(('H',130),('T',220))}
def rgb(l):
    g=lambda m,s1,s2:math.exp(-.5*((l-m)/(s1 if l<m else s2))**2); X=1.056*g(599.8,37.9,31)+.362*g(442,16,26.7)-.065*g(501.1,20.4,26.2); Y=.821*g(568.8,46.9,40.5)+.286*g(530.9,16.3,31.1); Z=1.217*g(437,11.8,36)+.681*g(459,26,13.8)
    return np.array([3.2406*X-1.5372*Y-.4986*Z,-.9689*X+1.8758*Y+.0415*Z,.0557*X-.2040*Y+1.0570*Z])
LAM=np.arange(400,701,4); RG=np.array([rgb(l) for l in LAM]); RG/=RG.sum(0)
def film(d):
    """share of white light sent back by a water film d nm thick, as red, green, blue: the light from the front face (flipped) and from the back face add or cancel"""
    r=((1.333-1)/(1.333+1))**2; return np.maximum((4*r*np.sin(2*np.pi*1.333*d/LAM)[:,None]**2*RG).sum(0),0)
def thick(shot,f):
    """thickness at the lowest point: drains as 1/sqrt(time), as a sheet of liquid running down does"""
    return 1250/math.sqrt(1+(f+40)/26.) if shot=='T' else 1250/math.sqrt(1+(70+.35*f)/26.)
def set_(G):
    K=Kit(G); shot=G['shot']; K.park(); bpy=K.bpy; TT=range(K.F0,K.F0+K.T); wr=K.mat('wire',(.60,.61,.63),rough=.22,metal=1); wd=K.wood('base',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); bk=K.mat('backcard',(.012,.012,.014),rough=.9)
    a=np.linspace(0,2*np.pi,97); K.tube('ring',[(RR*math.sin(t),0,ZC-RR*math.cos(t)) for t in a],.030,wr,10); K.tube('stem',[(0,0,.1),(0,0,ZC-RR)],.034,wr,10); K.box('foot',(1.1,.7,.16),(0,0,.08),wd,.03); K.box('backcard',(3.1,.05,3.7),(0,1.35,1.85),bk,.01); K.box('cardfoot',(1.4,.5,.12),(0,1.62,.06),wd,.02)
    im=bpy.data.images.new('filmLUT',1024,1,float_buffer=True,is_data=True); px=np.ones((1024,4),'f4'); px[:,:3]=[film((i+.5)/1024*DMAX) for i in range(1024)]; im.pixels.foreach_set(px.ravel()); im.pack()
    m,t,p=K.nt('film'); n=t.nodes.new; k=t.links.new; t.nodes.remove(p); u=next(q for q in t.nodes if q.type=='OUTPUT_MATERIAL'); gc=n('ShaderNodeNewGeometry'); sx=n('ShaderNodeSeparateXYZ'); k(gc.outputs['Position'],sx.inputs[0])
    def mt(op,*v,clamp=False):
        q=n('ShaderNodeMath'); q.operation=op; q.use_clamp=clamp
        for i,x in enumerate(v): k(x,q.inputs[i]) if hasattr(x,'links') else setattr(q.inputs[i],'default_value',x)
        return q.outputs[0]
    y=mt('MAXIMUM',mt('DIVIDE',mt('SUBTRACT',ZC+RR,sx.outputs[2]),2*RR),0.); nz=n('ShaderNodeTexNoise'); nz.noise_dimensions='4D'; nz.inputs['Scale'].default_value=1.; nz.inputs['Detail'].default_value=3.; nz.inputs['Distortion'].default_value=.9; cb=n('ShaderNodeCombineXYZ'); k(mt('MULTIPLY',sx.outputs[0],1.7),cb.inputs[0]); sh=n('ShaderNodeValue'); k(mt('ADD',mt('MULTIPLY',sx.outputs[2],1.1),sh.outputs[0]),cb.inputs[2]); k(cb.outputs[0],nz.inputs['Vector'])
    D=n('ShaderNodeValue')
    for f in TT:
        D.outputs[0].default_value=thick(shot,f)/DMAX; D.outputs[0].keyframe_insert('default_value',frame=f); sh.outputs[0].default_value=.012*f; sh.outputs[0].keyframe_insert('default_value',frame=f); nz.inputs['W'].default_value=.010*f; nz.inputs['W'].keyframe_insert('default_value',frame=f)
    d=mt('MULTIPLY',mt('MULTIPLY',D.outputs[0],mt('SQRT',y)),mt('ADD',.80,mt('MULTIPLY',nz.outputs[0],.40))); uv=n('ShaderNodeCombineXYZ'); k(d,uv.inputs[0]); uv.inputs[1].default_value=.5; ti=n('ShaderNodeTexImage'); ti.image=im; ti.extension='EXTEND'; k(uv.outputs[0],ti.inputs[0])
    gl=n('ShaderNodeEmission'); gl.inputs[1].default_value=5.5; k(ti.outputs[0],gl.inputs[0]); tr=n('ShaderNodeBsdfTransparent'); ad=n('ShaderNodeAddShader'); k(gl.outputs[0],ad.inputs[0]); k(tr.outputs[0],ad.inputs[1]); mx=n('ShaderNodeMixShader'); hr=n('ShaderNodeValue')
    vmax=.50      # hole edge, units per frame: about 11 m/s, shown some 700 times slower
    for f in TT: hr.outputs[0].default_value=max(0,(f-FB)*vmax) if shot=='T' else 0; hr.outputs[0].keyframe_insert('default_value',frame=f)
    r2=mt('SQRT',mt('ADD',mt('POWER',mt('SUBTRACT',sx.outputs[0],HX),2.),mt('POWER',mt('SUBTRACT',sx.outputs[2],ZC+HZ),2.))); k(mt('GREATER_THAN',r2,hr.outputs[0]),mx.inputs[0]); tr2=n('ShaderNodeBsdfTransparent'); k(tr2.outputs[0],mx.inputs[1]); k(ad.outputs[0],mx.inputs[2]); k(mx.outputs[0],u.inputs[0])
    # the film mirrors an evenly bright window behind the camera: brightness 5.5 times the share of light sent back
    N=96; V=[(0,0,ZC)]+[(RR*math.cos(q),0,ZC+RR*math.sin(q)) for q in np.linspace(0,2*np.pi,N,endpoint=False)]; o=K.mesh('film',V,[(0,1+i,1+(i+1)%N) for i in range(N)],m,False); o.visible_shadow=False; o.visible_diffuse=False
    # droplets thrown off by the burst
    if shot=='T':
        rn=np.random.default_rng(4); wt=K.mat('water',(.9,.96,.98),rough=0,trans=1,ior=1.333)
        for i in range(34):
            q=rn.uniform(0,2*np.pi); s0=rn.uniform(.25,.95); p0=np.array([HX+s0*math.cos(q),0,ZC+HZ+s0*math.sin(q)])
            if math.hypot(p0[0],p0[2]-ZC)>RR*.97: p0=np.array([.0,0,ZC])+(p0-[0,0,ZC])*RR*.9/math.hypot(p0[0],p0[2]-ZC)
            v=np.array([math.cos(q)*.05,rn.normal(0,.03),math.sin(q)*.05])*rn.uniform(.5,1.2); f1=FB+s0/vmax; dr=K.lathe(f'drop{i}',[(0,-.02),(.014,-.014),(.02,0),(.014,.014),(0,.02)],wt,(0,0,-5),12); g=9.81/.04/(30*6.)**2
            for f in range(FB-2,K.F0+K.T): h=f-f1; P=p0+v*h-np.array([0,0,.5*g*h*h]) if h>=0 else np.array([0,0,-5]); P[2]=P[2] if P[2]>.02 else -5; dr.location=P; dr.keyframe_insert('location',frame=f)
def faces(G,shot): watch(G,dict(H=60,T=FB+2)[shot],shot=='T')
if __name__=='__main__': print([(f,round(thick('T',f))) for f in(-39,1,60,120,176)],'H',round(thick('H',40)),[ (d,film(d).round(3).tolist()) for d in(10,100,200,300,400,600)])
