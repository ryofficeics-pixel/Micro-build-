"""Ep 149: a drop of water on a warm plate boils away at once; on a very hot plate it rides on its own steam and skates (Leidenfrost). Units: 1 = 4 cm; z 0 = desk."""
import sys,os,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch
BOOKS=[]; DESK_Z=0.; TOP=0.; N=470; REL=112; SLOW=3.; XL,XR=-1.85,1.85; ZP=1.02; RP=1.40; RB=.21; ZD=3.15; RC=12.; GAP=.045      # drops let go; slow motion; plates: middles, top, radius; drop radius and start height; curve of the plate; steam gap
G_=245/(30*SLOW)**2; dish=lambda r:r*r/(2*RC); TF=math.sqrt(2*(ZD-ZP-RB)/G_); HIT=REL+TF; OM=math.sqrt(245/RC)/(30*SLOW)
def hot(f):
    """middle x,y of the drop on the hot plate, height of its foot, squash (1 = round)"""
    if f<REL: return 0.,0.,ZD-RB,1.
    if f<HIT: d=f-REL; return 0.,0.,ZD-RB-.5*G_*d*d,1+.10*math.sin(.6*d)
    d=f-HIT; v=G_*TF*.42; h=0.; t=d; k=0
    while k<4:
        T=2*v/G_
        if t<T: h=v*t-.5*G_*t*t; break
        t-=T; v*=.42; k+=1
    a=.98*(1-math.exp(-d/9))*math.exp(-d/900); b=.42*(1-math.exp(-d/9))*math.exp(-d/900); u=OM*d; x=a*math.sin(u+.0)*(1 if d>0 else 0); y=b*math.sin(u*1.06+.9)-b*math.sin(.9)*math.exp(-d/20)
    q=1-.42*math.exp(-d/7)*math.cos(.55*d)-.10*(1-math.exp(-d/7)); return x,y,ZP+dish(math.hypot(x,y))+GAP+h,q
size=lambda f:1-.10*sm(HIT,N,f)      # the hot drop shrinks slowly
GONE=HIT+104.
who=dict(Bob=('ep005:K',(-3.6,-1.45,0,-35),0),Luna=('ep009:U',(3.6,-1.45,0,-145),0)); bn=((-1.2,-6.4,5.2),(0,-.2,1.6),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); ir=K.mat('iron',(.045,.045,.05),rough=.30,metal=.7,coat=.2); st=K.mat('steel',(.66,.67,.69),rough=.25,metal=1); en=K.mat('enamel',(.86,.84,.78),rough=.25,coat=.6); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); red=K.mat('redm',(.85,.05,.03),rough=.4); bk=K.mat('dark',(.03,.03,.035),rough=.6); wa=K.mat('water',(.42,.74,.98),rough=.02,trans=.85,ior=1.33,coat=.4); gl=K.mat('glass',(.97,.99,1.),rough=0,trans=1,ior=1.45); wd=K.wood('postw',(.36,.20,.09),(.58,.37,.19),axis=2,rough=.5)
    for nm,x,hotp in(('l',XL,False),('r',XR,True)):
        K.lathe('body_'+nm,[(0,.03),(1.22,.03),(1.30,.10),(1.30,.60),(1.24,.68),(1.10,.70),(0,.70)],en,(x,0,0),96)
        K.lathe('coil_'+nm,[(1.02,.70),(1.10,.70),(1.12,.76),(1.10,.82),(1.02,.82),(1.00,.76),(1.02,.70)],K.mat('coil_'+nm,(.9,.16,.03),rough=.6,emit=((1.,.16,.02),7.)) if hotp else bk,(x,0,0),96); K.lathe('hub_'+nm,[(0,.70),(.80,.70),(.80,.84),(0,.84)],bk,(x,0,0),64)
        r=np.linspace(0,RP-.10,14); K.lathe('plate_'+nm,[(0,.85),(RP-.14,.85),(RP-.04,.90),(RP,ZP+.02),(RP-.01,ZP+.075),(RP-.04,ZP+.085),(RP-.07,ZP+dish(RP-.10)+.004)]+[(a,ZP+dish(a)) for a in r[::-1]],ir,(x,0,0),128)
        # dial: needle low or high
        y=-1.32; K.lathe('dial_'+nm,[(0,-.04),(.23,-.04),(.25,-.02),(.25,.03),(.22,.045),(.215,.02),(0,.02)],br,(x,y,.36),48,(math.pi/2,0,0)); K.cyl('face_'+nm,.205,.012,(x,y-.028,.36),en,(math.pi/2,0,0),.002,48)
        a=np.linspace(math.radians(-40),math.radians(35),18); V=[(x+q*math.cos(t),y-.036,.36+q*math.sin(t)) for t in a for q in(.13,.19)]; K.mesh('zone_'+nm,V,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(17)],red); t=math.radians(5 if hotp else 128); o=K.box('needle_'+nm,(.17,.012,.022),(x+.075*math.cos(t),y-.045,.36+.075*math.sin(t)),bk,.003,(0,-t,0))
        # dropper on a stand behind the plate
        K.box('foot_'+nm,(.7,.5,.10),(x,1.85,.05),wd,.02); K.cyl('rod_'+nm,.055,3.55,(x,1.85,1.80),st,None,.01,24); K.tube('arm_'+nm,[(x,1.85,3.45),(x,.17,3.45)],.04,st,12); K.lathe('ring_'+nm,[(.115,-.06),(.17,-.06),(.17,.06),(.115,.06),(.115,-.06)],br,(x,0,3.45),40); K.lathe('tip_'+nm,[(.035,-.30),(.055,-.30),(.075,-.10),(.110,.0),(.110,.42),(.085,.42),(.085,.0),(.05,-.10),(.035,-.30)],gl,(x,0,3.45),40); K.lathe('bulb_'+nm,[(0,.98),(.09,.95),(.15,.80),(.15,.60),(.125,.44),(.125,.38),(0,.38)],red,(x,0,3.45),40)
    # the skating drop
    nu,nv=48,26; ph=np.linspace(0,2*math.pi,nu,endpoint=False); th=np.linspace(0,math.pi,nv); F=[(i*nu+j,(i+1)*nu+j,(i+1)*nu+(j+1)%nu,i*nu+(j+1)%nu) for i in range(nv-1) for j in range(nu)]; fr=[]
    for f in TT:
        x,y,z,q=hot(f); s=RB*size(f); d=max(0,f-HIT); lob=.055*sm(20,60,d)*math.sin(.42*d); hz=s*q; hr=s/math.sqrt(max(.3,q)); R=1+lob*np.cos(3*ph+.02*d)[None,:]*np.sin(th)[:,None]**2; flat=np.cos(th); zz=np.where(flat<0,-np.abs(flat)**.8,flat); fr.append(np.stack([hr*np.sin(th)[:,None]*np.cos(ph)*R,hr*np.sin(th)[:,None]*np.sin(ph)*R,np.repeat((hz*(1+zz))[:,None],nu,1)],-1).reshape(-1,3)+[XR+x,y,z])
    o=K.mesh('dropR',fr[0],F,wa); K.anim(o,fr)
    # the drop on the warm plate: falls, spreads, boils and is gone
    fr=[]; rg=np.random.default_rng(4); pa=rg.uniform(0,2*math.pi,6)
    def left(f): return max(0.,1-max(0,f-HIT-6)/(GONE-HIT-6))**.8
    for f in TT:
        if f<HIT: d=max(0,f-REL); z=ZD-RB-.5*G_*d*d; P=np.stack([RB*np.sin(th)[:,None]*np.cos(ph),RB*np.sin(th)[:,None]*np.sin(ph),np.repeat((RB*(1+np.cos(th)))[:,None],nu,1)],-1).reshape(-1,3)+[0,0,z]
        else:
            d=f-HIT; m=left(f); e=1-math.exp(-d/5); r=(RB+(.60-RB)*e)*m**.38; h=(2*RB*(1-e)+.125*e)*m**.45; W=1+e*.10*sum(np.cos((k+2)*ph+pa[k]+.03*d*(k%3-1))/(k+1.5) for k in range(4)); J=1+e*.16*np.sin(9*np.sin(th)[:,None]*np.cos(ph)+.9*d)*np.sin(7*np.sin(th)[:,None]*np.sin(ph)-1.1*d); up=(1+np.cos(th)); P=np.stack([r*np.sin(th)[:,None]**.7*np.cos(ph)*W,r*np.sin(th)[:,None]**.7*np.sin(ph)*W,(h/2*up[:,None])*J],-1).reshape(-1,3)+[0,0,ZP+.004]
            if m<=.002: P=P*0+[0,0,.8]
        fr.append(P+[XL,0,0])
    o=K.mesh('dropL',fr[0],F,wa); K.anim(o,fr)
    # bubbles that swell and pop in it
    nb=46; bt=HIT+4+rg.uniform(0,1,nb)*(GONE-HIT-12); bl=rg.uniform(7,14,nb); ba=rg.uniform(0,2*math.pi,nb); bq=np.sqrt(rg.uniform(0,1,nb)); bs=rg.uniform(.05,.115,nb); a=np.linspace(0,2*math.pi,16,endpoint=False); e=np.linspace(0,math.pi/2,8); D=np.stack([np.sin(e)[:,None]*np.cos(a),np.sin(e)[:,None]*np.sin(a),np.repeat(np.cos(e)[:,None],16,1)],-1).reshape(-1,3); FF=[(b*128+i*16+j,b*128+(i+1)*16+j,b*128+(i+1)*16+(j+1)%16,b*128+i*16+(j+1)%16) for b in range(nb) for i in range(7) for j in range(16)]; fr=[]
    for f in TT:
        A=[]
        for b in range(nb):
            u=(f-bt[b])/bl[b]; m=left(f); r=bs[b]*math.sqrt(u) if 0<u<1 else 0.; R_=.50*m**.38*bq[b]; A.append(D*r+[XL+R_*math.cos(ba[b]),R_*math.sin(ba[b]),ZP+.05*m] if r else D*0+[XL,0,.8])
        fr.append(np.concatenate(A))
    o=K.mesh('bubbles',fr[0],FF,wa); K.anim(o,fr)
    # steam over the boiling drop: a cloud whose pattern drifts up
    bpy=K.bpy; o=K.lathe('steam',[(0,0),(.75,0),(.95,2.3),(0,2.3)],None,(XL,0,ZP+.09),48); m=bpy.data.materials.new('steamm'); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); n=t.nodes.new; L=t.links.new; vs=n('ShaderNodeVolumeScatter'); ou=n('ShaderNodeOutputMaterial'); L(vs.outputs[0],ou.inputs['Volume']); vs.inputs['Color'].default_value=(.97,.98,1,1); vs.inputs['Anisotropy'].default_value=.4
    def M(op,a,b=None):
        q=n('ShaderNodeMath'); q.operation=op
        for i,v in enumerate((a,b)):
            if v is None: continue
            if isinstance(v,(int,float)): q.inputs[i].default_value=v
            else: L(v,q.inputs[i])
        return q.outputs[0]
    tc=n('ShaderNodeTexCoord'); sx=n('ShaderNodeSeparateXYZ'); L(tc.outputs['Object'],sx.inputs[0]); x,y,z=sx.outputs; up,am=n('ShaderNodeValue'),n('ShaderNodeValue'); cx=n('ShaderNodeCombineXYZ'); L(M('MULTIPLY',x,1.),cx.inputs[0]); L(y,cx.inputs[1]); L(M('SUBTRACT',M('MULTIPLY',z,.55),up.outputs[0]),cx.inputs[2]); no=n('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=2.6; no.inputs['Detail'].default_value=2.; no.inputs['Distortion'].default_value=.8; L(cx.outputs[0],no.inputs['Vector'])
    w=M('ADD',.22,M('MULTIPLY',z,.16)); rr=M('ADD',M('MULTIPLY',x,x),M('MULTIPLY',y,y)); ra=M('EXPONENT',M('MULTIPLY',M('DIVIDE',rr,M('MULTIPLY',w,w)),-1.)); hz=M('MAXIMUM',M('SUBTRACT',1.,M('DIVIDE',z,2.2)),0.); L(M('MULTIPLY',M('MULTIPLY',M('MULTIPLY',ra,hz),M('MULTIPLY',M('MAXIMUM',M('SUBTRACT',no.outputs[0],.44),0.),10.)),am.outputs[0]),vs.inputs['Density']); o.data.materials.clear(); o.data.materials.append(m); o.visible_shadow=False
    for f in TT:
        for q,v in((up,.022*f),(am,3.2*sm(HIT+3,HIT+26,f)*(1-sm(GONE-22,GONE+26,f)))): q.outputs[0].default_value=v; q.outputs[0].keyframe_insert('default_value',frame=f)
def faces(G,shot): watch(G,HIT,True)
if __name__=='__main__': print('hit',round(HIT,1),'gone',round(GONE),'period',round(2*math.pi/OM)); print([(f,[round(v,2) for v in hot(f)]) for f in range(118,470,16)])
