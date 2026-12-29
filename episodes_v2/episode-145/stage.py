"""Ep 145: an air cannon. A clear drum full of smoke, a hole in front, a rubber skin behind: the skin snaps, a smoke ring flies out and puts a candle out. Units: 1 = 4 cm; z 0 = desk."""
import sys,os,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch
BOOKS=[]; DESK_Z=0.; TOP=0.; N=470; REL=112; ZA=2.05; RD,X0,X1=.95,-3.0,-1.45; RH=.40; XC=2.05; R0=.45; U0=.0515; GR=.022; FL=.62; HC=ZA-.42      # skin let go; axis height; drum radius and ends; hole; candle; ring radius at the hole, speed per frame, growth with distance; flame length; candle height
def fly():
    """a vortex ring slowly takes in still air: it grows with distance and slows with the cube of its size"""
    x=X1; o=[]
    for f in range(0,N+60):
        o.append(x)
        if f>=REL+4: x+=U0*(R0/(R0+GR*(x-X1)))**3*sm(REL+4,REL+7,f)
    return np.array(o)
XR=fly(); HIT=int(np.argmax(XR>XC-.12)); rad=lambda f:R0+GR*(XR[f]-X1)
pull=lambda f:.62*sm(58,100,f) if f<REL else -.30*math.exp(-(f-REL)/9)*math.cos((f-REL)*.75) if f>REL+1 else .1
who=dict(Bob=('ep005:K',(2.55,-1.75,0,-150),0),Luna=('ep009:U',(-.75,-1.85,0,-30),0)); bn=((-1.2,-6.4,5.2),(0,-.2,2.0),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def smoke(bpy,name,ani=.35):
    m=bpy.data.materials.new(name); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); vs=t.nodes.new('ShaderNodeVolumeScatter'); ou=t.nodes.new('ShaderNodeOutputMaterial'); t.links.new(vs.outputs[0],ou.inputs['Volume']); vs.inputs['Color'].default_value=(.97,.98,1,1); vs.inputs['Anisotropy'].default_value=ani
    def M(op,a,b=None):
        q=t.nodes.new('ShaderNodeMath'); q.operation=op
        for i,v in enumerate((a,b)):
            if v is None: continue
            if isinstance(v,(int,float)): q.inputs[i].default_value=v
            else: t.links.new(v,q.inputs[i])
        return q.outputs[0]
    def val(): return t.nodes.new('ShaderNodeValue')
    return m,t,vs,M,val
def vkey(v,f,x): v.outputs[0].default_value=x; v.outputs[0].keyframe_insert('default_value',frame=f)
def set_(G):
    K=Kit(G); K.park(); bpy=K.bpy; OLD=set(bpy.data.objects); TT=range(K.F0,K.F0+K.T); hx=(0,math.pi/2,0); wd=K.wood('base',(.36,.20,.09),(.58,.37,.19),axis=0,rough=.5); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); gl=K.mat('acryl',(.97,.99,1.),rough=0,trans=1,ior=1.05); ru=K.mat('rubber',(.80,.09,.07),rough=.42,sss=.12,sssr=(.2,.05,.03)); bk=K.mat('wickm',(.03,.025,.02),rough=.9); XM=(X0+X1)/2; LD=X1-X0
    # drum: clear wall, wooden front with the hole, brass back rim, cradle
    K.lathe('wall',[(RD,-LD/2),(RD,LD/2),(RD-.04,LD/2),(RD-.04,-LD/2),(RD,-LD/2)],gl,(XM,0,ZA),96,hx).visible_shadow=False; wf=K.wood('front',(.40,.22,.10),(.62,.40,.21),axis=1,rough=.45); K.lathe('face',[(RH,-.06),(RH+.02,-.08),(RD+.10,-.08),(RD+.12,-.06),(RD+.12,.06),(RD+.10,.08),(RH+.02,.08),(RH,.06),(RH,-.06)],wf,(X1,0,ZA),96,hx); K.lathe('band',[(RD+.005,-.10),(RD+.07,-.10),(RD+.07,.10),(RD+.005,.10),(RD+.005,-.10)],br,(X0+.08,0,ZA),96,hx)
    for x in(X0+.35,X1-.30): K.box('leg',(.16,1.5,ZA-RD+.12),(x,0,(ZA-RD+.12)/2+.05),wd,.03)
    K.box('foot',(LD+.3,1.7,.12),(XM,0,.06),wd,.03)
    # skin with a knob
    r_=np.linspace(0,1,26); a=np.linspace(0,2*math.pi,64,endpoint=False); fr=[]
    for f in TT: h=pull(f); X=X0-.03-h*(1-r_)**1.15*(1 if h>0 else .8); fr.append(np.stack([np.repeat(X[:,None],64,1),(RD+.02)*r_[:,None]*np.cos(a),(RD+.02)*r_[:,None]*np.sin(a)],-1).reshape(-1,3)+[0,0,ZA])
    o=K.mesh('skin',fr[0],[(i*64+j,i*64+(j+1)%64,(i+1)*64+(j+1)%64,(i+1)*64+j) for i in range(25) for j in range(64)],ru); K.anim(o,fr); o=K.lathe('knob',[(0,-.12),(.09,-.12),(.13,-.06),(.13,.03),(.08,.10),(0,.11)],br,(0,0,0),40,hx); K.key(o,lambda f:((X0-.08-pull(f)*(1 if pull(f)>0 else .8),0,ZA),hx))
    # smoke in the drum
    o=K.lathe('fog',[(0,-LD/2+.05),(RD-.06,-LD/2+.05),(RD-.06,LD/2-.10),(0,LD/2-.10)],None,(XM,0,ZA),64,hx); m,t,vs,M,val=smoke(bpy,'fogm'); tc=t.nodes.new('ShaderNodeTexCoord'); no=t.nodes.new('ShaderNodeTexNoise'); no.noise_dimensions='4D'; no.inputs['Scale'].default_value=1.5; no.inputs['Detail'].default_value=2.; no.inputs['Distortion'].default_value=.7; t.links.new(tc.outputs['Object'],no.inputs['Vector']); g=val(); t.links.new(M('MULTIPLY',M('MAXIMUM',M('SUBTRACT',no.outputs[0],.30),.03),g.outputs[0]),vs.inputs['Density']); o.data.materials.clear(); o.data.materials.append(m); o.visible_shadow=False
    for f in TT: vkey(g,f,2.6-.8*sm(REL,REL+30,f)); no.inputs['W'].default_value=f*.007+.5*sm(REL,REL+40,f); no.inputs['W'].keyframe_insert('default_value',frame=f)
    # the ring: smoke wound round a circle; the pattern turns with the air
    B=(.42,1.0,1.0); o=K.mesh('ring',[(x*B[0],y*B[1],z*B[2]) for x in(-1,1) for y in(-1,1) for z in(-1,1)],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],None,sm=False); m,t,vs,M,val=smoke(bpy,'ringm',.3); o.data.materials.clear(); o.data.materials.append(m); o.visible_shadow=False; tc=t.nodes.new('ShaderNodeTexCoord'); sx=t.nodes.new('ShaderNodeSeparateXYZ'); t.links.new(tc.outputs['Object'],sx.inputs[0]); x,y,z=sx.outputs; rv,av,wv,dv=val(),val(),val(),val()
    p=M('SUBTRACT',M('SQRT',M('ADD',M('MULTIPLY',y,y),M('MULTIPLY',z,z))),rv.outputs[0]); d2=M('ADD',M('MULTIPLY',p,p),M('MULTIPLY',x,x)); d=M('SQRT',d2); ph=M('ADD',M('ARCTAN2',x,p),M('ADD',wv.outputs[0],M('MULTIPLY',d,-16.))); cx=t.nodes.new('ShaderNodeCombineXYZ'); L=t.links.new; L(M('MULTIPLY',M('COSINE',ph),.55),cx.inputs[0]); L(M('ADD',M('MULTIPLY',M('SINE',ph),.55),M('MULTIPLY',y,1.6)),cx.inputs[1]); L(M('MULTIPLY',z,1.6),cx.inputs[2])
    no=t.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=1.9; no.inputs['Detail'].default_value=1.5; L(cx.outputs[0],no.inputs['Vector']); gs=M('EXPONENT',M('MULTIPLY',M('DIVIDE',d2,M('MULTIPLY',av.outputs[0],av.outputs[0])),-1.)); L(M('MULTIPLY',M('MULTIPLY',M('MAXIMUM',M('SUBTRACT',gs,.03),0.),M('ADD',M('MULTIPLY',M('MAXIMUM',M('SUBTRACT',no.outputs[0],.36),0.),5.),.25)),dv.outputs[0]),vs.inputs['Density'])
    for f in TT:
        i=min(max(f,0),N+50); e=max(0,f-HIT); vkey(rv,f,min(.72,rad(i)+.012*e)); vkey(av,f,.125+.0002*max(0,f-REL)+.006*e); vkey(wv,f,.26*max(0,f-REL)*(1 if f<HIT else 1)); vkey(dv,f,13*sm(REL+4,REL+13,f)*(1-sm(HIT,HIT+24,f))+0.)
    K.key(o,lambda f:((XR[min(max(f,0),N+50)],0,ZA if REL+3<f<HIT+26 else -4.),(0,0,0)))
    # candle, flame and the last wisp
    R=.24; K.lathe('wax',[(0,.12),(R+.02,.12),(R,.17),(R,HC-.05),(R-.03,HC),(R-.07,HC-.01),(R*.5,HC-.05),(0,HC-.06)],K.mat('waxm',(.90,.84,.70),rough=.35,sss=.5,sssr=(.5,.28,.14),coat=.2),(XC,0,0),64); K.lathe('dish',[(0,0),(.50,0),(.56,.05),(.58,.13),(.54,.13),(.51,.08),(0,.07)],br,(XC,0,.0),64); K.tube('wick',[(XC,0,HC-.08),(XC,0,HC+.02),(XC+.012,0,HC+.07),(XC+.03,0,HC+.10)],.013,bk,8)
    mt,t,pr=K.nt('flame'); n=t.nodes.new; L=t.links.new; ou=next(q for q in t.nodes if q.type=='OUTPUT_MATERIAL'); tc=n('ShaderNodeTexCoord'); sx=n('ShaderNodeSeparateXYZ'); L(tc.outputs['Object'],sx.inputs[0]); mr=n('ShaderNodeMapRange'); mr.inputs[1].default_value=0; mr.inputs[2].default_value=FL; L(sx.outputs[2],mr.inputs[0]); rp=n('ShaderNodeValToRGB'); e=rp.color_ramp.elements; e[0].position=0; e[0].color=(.02,.06,.45,1); e[1].position=1; e[1].color=(1.,.30,.03,1); q=e.new(.18); q.color=(.9,.28,.05,1); q=e.new(.45); q.color=(1.,.62,.18,1); L(mr.outputs[0],rp.inputs[0]); em=n('ShaderNodeEmission'); em.inputs[1].default_value=5.; L(rp.outputs[0],em.inputs[0]); L(em.outputs[0],ou.inputs[0])
    u=np.linspace(0,1,34); a=np.linspace(0,2*np.pi,28,endpoint=False); fr=[]; w=.098*np.sqrt(np.clip(u,0,1))*(1-u)**.62*1.9
    for f in TT:
        k=1-sm(HIT-1,HIT+7,f); k=max(k,0.); bend=.9*sm(HIT-7,HIT+2,f); h=FL*(.93+.07*math.sin(f*.31)+.03*math.sin(f*.83))*k; cx=.02*math.sin(f*.21)*u**2+bend*h*u**1.4*.9; zz=h*u*(1-.35*bend*u); V=np.stack([cx[:,None]+w[:,None]*np.cos(a)*(k**.5),w[:,None]*np.sin(a)*(k**.5),np.repeat(zz[:,None],28,1)],-1).reshape(-1,3); fr.append(V if k>.02 else np.zeros((34*28,3))+[0,0,-HC])
    o=K.mesh('flame',fr[0],[(i*28+j,i*28+(j+1)%28,(i+1)*28+(j+1)%28,(i+1)*28+j) for i in range(33) for j in range(28)],mt); K.anim(o,fr); o.location=(XC+.02,0,HC+.05); o.visible_shadow=False
    wm=K.mat('wisp',(.93,.94,.96),rough=1,alpha=.30); fr=[]; s=np.linspace(0,1,70); q=np.linspace(0,2*math.pi,10,endpoint=False)
    for f in TT:
        d=f-HIT-8; H=min(2.7,.045*max(0,d)); z_=s*H; am=.17*s**1.3*min(1,H); C=np.stack([.03+am*np.sin(3.1*z_-.13*f)+.10*z_,am*.6*np.sin(2.3*z_-.10*f+1),HC+.10+z_],1); r=(.012+.035*s)*(1-s**3)*(d>0)*(1-.7*sm(160,300,d)); T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]+1e-9; e1=np.cross(T,[0,1,0]); e1/=np.linalg.norm(e1,axis=1)[:,None]+1e-9; e2=np.cross(T,e1); V=(C[:,None]+r[:,None,None]*(np.cos(q)[None,:,None]*e1[:,None]+np.sin(q)[None,:,None]*e2[:,None])).reshape(-1,3); fr.append(V+[XC,0,0] if d>0 else np.zeros((700,3))+[XC,0,.5])
    o=K.mesh('wisp',fr[0],[(i*10+j,i*10+(j+1)%10,(i+1)*10+(j+1)%10,(i+1)*10+j) for i in range(69) for j in range(10)],wm); K.anim(o,fr); o.visible_shadow=False
    # the whole rig is turned round: it shoots to the left, in front of the dark cabinet
    e=bpy.data.objects.new('turn',None); K.col.objects.link(e); e.rotation_euler=(0,0,math.pi)
    for q in set(bpy.data.objects)-OLD-{e}:
        if q.parent is None: q.parent=e
def faces(G,shot): watch(G,REL,True)
if __name__=='__main__': print('ring leaves',REL+4,'hits candle at',HIT,'size',round(R0,2),'->',round(rad(HIT),2),'speed ratio',round((R0/rad(HIT))**3,2))
