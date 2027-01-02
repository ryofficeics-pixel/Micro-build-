"""Ep 14: a paper spiral turns in the warm air over a tea light and carries Bob round. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); import props; from props import Kit,smooth as sm
BOOKS=[]; DESK_Z=0.; TOP=0.; RO=2.15; TURNS=3.; ZT=7.4; DROP=2.7; UPZ=2.55      # outer radius, turns, height of the hang point, drop of the spiral
W0=.052      # turn per frame at full speed: 1 turn in 4 s
def turn(shot):
    """angle(frame): full speed, or running down after the flame is out (shot O, from frame 24)"""
    F=np.arange(-39,260); w=np.full(len(F),W0) if shot!='O' else W0*np.exp(-np.maximum(F-34,0)/42.); a=np.cumsum(w); a-=a[39]; return lambda f:float(a[int(min(max(f+39,0),len(a)-1))])
A0=dict(H=-1.25,O=-.6)      # where on the circle he is on frame 1
def carry(shot): th=turn(shot); return lambda f:(0.,0.,.035*math.sin(f*.09),th(f)+A0[shot])
rc=lambda k:('ep008:D',(RO-.18,0,UPZ,-20),0,'grip')
bn=((-1.6,-5.4,4.2),(0,0,3.4),300)
SHOTS=dict(H=dict(N=130,who=['Bob'],cast=dict(Bob=rc('H')),carry=dict(Bob=carry('H')),bounce=bn),
 O=dict(N=130,who=['Bob','Luna'],cast=dict(Bob=rc('O'),Luna=('ep009:U',(-1.75,-1.5,0,0),0)),carry=dict(Bob=carry('O')),bounce=bn),
 U=dict(N=108,who=['Luna'],cast=dict(Luna=('ep009:U',(-1.5,-.7,0,4),0)),bounce=((-.2,-4.6,2.4),(-1.4,-.6,1.3),190)))
def candle(K,shot):
    """tea light: tin cup, wax with a melted pool, wick, flame (own light), smoke thread when it is out"""
    bpy=K.bpy; tin=K.mat('tin',(.74,.74,.76),rough=.25,metal=1,bump=(18,.08)); wax=K.mat('wax',(.90,.84,.70),rough=.35,sss=.5,sssr=(.5,.28,.14),coat=.2); R=.475; Hc=.42
    K.lathe('tin',[(0,.01),(R-.03,.01),(R,.04),(R+.01,Hc-.02),(R+.035,Hc),(R+.03,Hc+.015),(R-.005,Hc),(R-.012,.05),(0,.03)],tin); K.lathe('wax',[(0,.04),(R-.02,.04),(R-.018,Hc-.07),(R-.05,Hc-.085),(R*.6,Hc-.10),(0,Hc-.105)],wax)
    pool=K.mat('pool',(.92,.84,.62),rough=.03,trans=.6,ior=1.43); K.lathe('melt',[(0,Hc-.094),(R*.72,Hc-.094),(R*.76,Hc-.10)],pool); wk=K.mat('wick',(.03,.025,.02),rough=.95); K.tube('wick',[(0,0,Hc-.12),(0,0,Hc-.02),(.012,0,Hc+.05),(.035,0,Hc+.09)],.014,wk,8)
    # flame: teardrop, dark blue foot, bright body
    m,t,p=K.nt('flame'); n=t.nodes.new; L=t.links.new; o=next(q for q in t.nodes if q.type=='OUTPUT_MATERIAL'); tc=n('ShaderNodeTexCoord'); sx=n('ShaderNodeSeparateXYZ'); L(tc.outputs['Object'],sx.inputs[0]); mr=n('ShaderNodeMapRange'); mr.inputs[1].default_value=0; mr.inputs[2].default_value=.62; L(sx.outputs[2],mr.inputs[0]); r=n('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=0; e[0].color=(.02,.06,.45,1); e[1].position=1; e[1].color=(1.,.30,.03,1)
    for x,c in((.16,(.20,.10,.10,1)),(.30,(1.,.55,.13,1)),(.62,(1.,.66,.25,1))): q=e.new(x); q.color=c
    L(mr.outputs[0],r.inputs[0]); em=n('ShaderNodeEmission'); em.inputs[1].default_value=9.; L(r.outputs[0],em.inputs[0]); tr=n('ShaderNodeBsdfTransparent'); lw=n('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.35; mx=n('ShaderNodeMixShader'); L(lw.outputs['Facing'],mx.inputs[0]); L(em.outputs[0],mx.inputs[1]); L(tr.outputs[0],mx.inputs[2]); L(mx.outputs[0],o.inputs[0])
    u=np.linspace(0,1,34); prof=np.stack([.105*np.sin(np.pi*u**.62)**.9*(1-.25*u),u*.62],1); a=np.linspace(0,2*np.pi,28,endpoint=False); fr=[]; out=24 if shot=='O' else 1e9; pow_=[]
    for f in range(K.F0,K.F0+K.T):
        fl=1+.07*math.sin(f*.9)+.05*math.sin(f*2.1+1); k=1-sm(out-5,out,f); r=prof[:,0]*(.96+.05*math.sin(f*1.3))*(k**.6 if k>0 else 0); z=prof[:,1]*fl*k; sx_=.035*math.sin(f*.5)+.02*math.sin(f*1.7); fr.append(np.stack([np.outer(r,np.cos(a))+(sx_*u**2)[:,None]+.03,np.outer(r,np.sin(a)),np.repeat(z[:,None],28,1)+Hc+.045],-1).reshape(-1,3)); pow_.append(k*fl)
    F=[(i*28+j,i*28+(j+1)%28,(i+1)*28+(j+1)%28,(i+1)*28+j) for i in range(33) for j in range(28)]; fo=K.mesh('flame',fr[0],F,m); K.anim(fo,fr); fo.visible_shadow=False
    for v in fo.data.vertices: pass
    fo.data.transform(K.M.Identity(4)); tc.object=None
    l=bpy.data.lights.new('candle','POINT'); l.color=(1,.52,.18); l.shadow_soft_size=.12; lo=bpy.data.objects.new('candle',l); K.col.objects.link(lo); lo.location=(.03,0,Hc+.36)
    for i,q in enumerate(pow_): l.energy=70*q; l.keyframe_insert('energy',frame=K.F0+i)
    if shot=='O':      # thin smoke ribbon after it goes out
        sm_=K.mat('smoke',(.75,.75,.78),rough=1,alpha=.16); z=np.linspace(0,1,60); P=[]
        for f in range(K.F0,K.F0+K.T): h=max(.001,min(4.6,(f-out)*.075)); P.append(np.stack([.05+.22*z**1.3*np.sin(z*7-f*.13)*min(1,h/3),.16*z**1.3*np.cos(z*6-f*.11)*min(1,h/3),Hc+.12+h*z],1))
        o=K.tube('smoke',np.array(P),.022,sm_,8)
def set_(G):
    K=Kit(G); shot=G['shot']; K.park(); bpy=K.bpy; candle(K,shot)
    th=K.mat('cotton',(.85,.82,.74),rough=.9)
    # spiral cut from one sheet: narrow at the hang point, one loop below the other
    m,t,p=K.nt('paper'); q=t.nodes.new; L=t.links.new; p.inputs['Base Color'].default_value=(.10,.33,.55,1); p.inputs['Roughness'].default_value=.8; tl=q('ShaderNodeBsdfTranslucent'); tl.inputs[0].default_value=(.16,.45,.72,1); mx=q('ShaderNodeMixShader'); mx.inputs[0].default_value=.38; o_=next(z for z in t.nodes if z.type=='OUTPUT_MATERIAL'); L(p.outputs[0],mx.inputs[1]); L(tl.outputs[0],mx.inputs[2]); L(mx.outputs[0],o_.inputs[0])
    n=260; s=np.linspace(0,1,n); wd=.50; ph=-(1-s)*TURNS*2*np.pi; rad=.30+(RO-.30)*s; z=ZT-DROP*(s**1.25)-0*s; V=[]
    for k in range(6):
        v=k/5-.5; w=wd*(.75+.25*np.minimum(1,s*4)); r=rad+v*w; V.append(np.stack([r*np.cos(ph),r*np.sin(ph),z-v*w*.30],1))
    V=np.stack(V,1).reshape(-1,3); sp=K.mesh('spiral',V,[(i*6+j,(i+1)*6+j,(i+1)*6+j+1,i*6+j+1) for i in range(n-1) for j in range(5)],m); sp.modifiers.new('s','SOLIDIFY').thickness=.010
    hub=K.cyl('hub',.36,.012,(0,0,ZT+.0),m); th_=turn('O' if shot=='O' else 'H'); a0=A0.get(shot,0.); K.key(sp,lambda f:((0,0,.035*math.sin(f*.09)),(0,0,th_(f)+a0))); K.key(hub,lambda f:((0,0,ZT+.035*math.sin(f*.09)),(0,0,th_(f)+a0))); K.tube('hang',[(0,0,ZT+u*12) for u in np.linspace(0,1,6)],.014,th,6)
    if 'Bob' in SHOTS[shot]['who']:      # matchstick swing on two threads from the outer end of the paper
        l,r=K.fist('Bob','l'),K.fist('Bob','r'); q=np.arange(K.T)<26; l=np.where(q[:,None],l[26],l); r=np.where(q[:,None],r[26],r); mid=(l+r)/2; d=l-r; d[:,2]*=.3; d/=np.linalg.norm(d,axis=1)[:,None]; w=K.wood('match',(.62,.42,.22),(.80,.60,.36),0); u=np.linspace(-.5,.5,12); K.tube('Bob_stick',mid[:,None]+d[:,None]*u[None,:,None],.034,w,8); tip=[]
        for f in range(K.F0,K.F0+K.T): a=th_(f)+a0; tip.append([(RO-.05)*math.cos(a),(RO-.05)*math.sin(a),ZT-DROP+.035*math.sin(f*.09)-.0])
        tip=np.array(tip); s_=np.linspace(0,1,14)
        for i,sg in enumerate((1,-1)): e=mid+d*.44*sg; K.tube(f'Bob_line{i}',e[:,None]*(1-s_)[None,:,None]+tip[:,None]*s_[None,:,None],.012,th,6)
        print('SWING length',np.linalg.norm(tip-mid,axis=1)[[40,100]].round(2))
def faces(G,shot):
    face,eyes,blink=G['face'],G['eyes'],G['blink']; w=lambda *a:list(a)
    if 'Luna' in SHOTS[shot]['who']: face('Luna',dict(browInnerUp=w((1,.2),(30,.5),(108,.4)),browOuterUpLeft=w((1,.2),(30,.6),(108,.4)),eyeWide=w((1,.1),(30,.35),(108,.2)),jawOpen=w((1,.02),(36,.12),(80,.05)),mouthSmile=w((1,.2),(50,.5),(108,.85)),eyeBlink=blink([16,56,96])))
    if 'Bob' in SHOTS[shot]['who']: face('Bob',dict(browInnerUp=w((1,.8),(60,.6),(130,.4)),eyeWide=w((1,.6),(60,.4),(130,.2)),jawOpen=w((1,.18),(50,.2),(130,.15)),mouthSmile=w((1,.2),(60,.6),(130,.95)),eyeBlink=blink([26,70,110])))
