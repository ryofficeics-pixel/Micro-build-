"""Ep 9: a rubbed balloon sticks to a painted wall and carries Bob. Units: 1 = 4 cm; z 0 = desk (or the wool lying on it)."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); import props; from props import Kit,smooth as sm
BOOKS=[]; DESK_Z=0.; TOP=0.; W_=os.environ['MB_V2_WORK']+'/v4/'
XW=2.35; RB=2.35; UPZ=2.3              # wall plane, balloon radius (19 cm across), how high Bob hangs
flat=lambda f,x,y:(0.,np.array([0,0,1.]))
TAKES=dict(U=dict(N=110,cast=dict(Luna=dict(clip='Neutral_ID',start=150,x=0,y=0,stand=(0,0),aim=-50,wide=10,floor=flat,keys=lambda f:(6*sm(30,60,f),6+36*sm(8,34,f),0)))))
bn=((-1.2,-5.2,4.6),(0,0,3.2),340)
SHOTS=dict(H=dict(N=130,who=['Bob'],cast=dict(Bob=('ep008:D',(0,0,UPZ,0),0,'grip')),bounce=bn),
 R=dict(N=130,who=['Bob'],cast=dict(Bob=('ep007:R',(-2.2,0,0,0),0)),bounce=((1.8,-4.8,2.6),(0,0,1.2),320)),
 U=dict(N=110,who=['Luna'],cast=dict(Luna=('ep009:U',(0,0,0,-38),0)),bounce=((1.6,-4.4,2.4),(0,0,1.2),300)),B=props.B)
def shape(R,n=70,sq=0.):
    """balloon outline from the neck (z=-1.32 R) to the crown, a little pear shaped"""
    t=np.linspace(0,math.pi,n); z=-np.cos(t); r=np.sin(t)*(1+.0*z); lo=z<-.2; r=np.where(lo,np.sin(t)*(1-.10*((-.2-z)/.8)**2),r); z=np.where(lo,z*(1+.26*((-.2-z)/.8)**2),z); P=[(a*R,b*R) for a,b in zip(r,z)]
    k=next(i for i,(a,b) in enumerate(P) if a>.055*R); return P[k:]
def balloon(K,at,R=RB,col=(.62,.02,.025),rot=None,name='balloon'):
    m=K.mat('latex',col,rough=.22,coat=.7,sss=.16,sssr=(.35,.04,.03),trans=.06,ior=1.5); P=shape(R); r0,z0=P[0]; n=[(r0*.55,z0-.03*R),(r0*.62,z0-.05*R),(r0*1.25,z0-.085*R),(r0*1.35,z0-.10*R),(r0*1.15,z0-.108*R),(r0*.3,z0-.06*R)][::-1]
    return K.lathe(name,n+P,m,at,128,rot)
def set_(G):
    K=Kit(G); bpy=K.bpy; shot=G['shot']
    if shot=='B': K.closeup(); return
    K.park()
    if shot in 'HU':
        # painted wall on the right, low skirting, faint roller texture
        wm=K.mat('paint',(.40,.52,.50),rough=.62,noise=(.7,(.44,.56,.535),8),bump=(26,.35)); K.box('wall',(1.2,60,60),(XW+.6 if shot=='H' else 3.6,10,20),wm,0); sk=K.mat('skirt',(.56,.53,.47),rough=.4,coat=.2); K.box('skirting',(.30,60,2.2),((XW if shot=='H' else 3.0)-.15,10,1.1),sk,.06)
    if shot=='H':
        zc=UPZ+5.75; a=.045; o=balloon(K,(XW-RB*.955,.0,zc)); 
        # flat contact patch: skin pressed against the paint
        for v in o.data.vertices:
            if v.co.x>RB*.94: v.co.x=RB*.94+(v.co.x-RB*.94)*.10
        # matchstick swing: hands hold the stick, two threads meet at the knot
        l,r=K.fist('Bob','l'),K.fist('Bob','r'); z0=shape(RB)[0][1]; kn=np.array([XW-RB*.955,0,zc+z0-.085*RB]); lead=26; q=np.arange(K.T)<lead; l=np.where(q[:,None],l[lead],l); r=np.where(q[:,None],r[lead],r); mid=(l+r)/2; d=(l-r)/np.linalg.norm(l-r,axis=1)[:,None]
        # the knot sits in the mouth of the neck; he hangs from it: the stick stays level with his fists
        w=K.wood('match',(.62,.42,.22),(.80,.60,.36),0); n=14; u=np.linspace(-.62,.62,n); K.tube('Bob_stick',mid[:,None]+d[:,None]*u[None,:,None],.034,w,8)
        th=K.mat('twine',(.30,.11,.05),rough=.9); K.lathe('Bob_knot',[(.045*math.sin(q),-.045*math.cos(q)) for q in np.linspace(0,math.pi,12)],th,tuple(kn-[0,0,.03]),16)
        for i,sg in enumerate((1,-1)): e=mid+d*.55*sg; s_=np.linspace(0,1,16); K.tube(f'Bob_line{i}',e[:,None]*(1-s_)[None,:,None]+kn[None,None]*s_[None,:,None],.015,th,6)
    if shot=='R':
        # wool jumper lying flat; the balloon is pushed across it
        px=np.load(W_+'ep007/perf_R.npz')['push_x']; px=np.concatenate([np.full(39,px[0]),px]); sh=-2.2-(-2.2); R=1.95; cx=px+math.sqrt(R*R-(R-.92)**2)+.02
        o=balloon(K,(0,0,0),R,rot=(0,math.radians(97),0)); K.key(o,lambda f:((cx[min(f+39,len(cx)-1)],0,R*.985+.012*math.sin(f*.5)),(0,math.radians(97)+.03*math.sin(f*.21),.02*math.sin(f*.33))))
        m,t,p=G['nt']('wool'); n=t.nodes.new; L=t.links.new; tc=n('ShaderNodeTexCoord'); mp=n('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.42,.42,.42); L(tc.outputs['Object'],mp.inputs[0]); import glob; D=G['PH']+'poly_wool_herringbone/'; fs={k:next((q for q in sorted(glob.glob(D+'**/*.*',recursive=True)) if k in q.lower()),None) for k in('diff','rough','nor_gl')}; print('WOOL',fs)
        for k,q in fs.items():
            if not q: continue
            i=n('ShaderNodeTexImage'); i.image=G['img'](q,k!='diff'); L(mp.outputs[0],i.inputs[0])
            if k=='diff': h=n('ShaderNodeHueSaturation'); h.inputs['Value'].default_value=.95; L(i.outputs[0],h.inputs['Color']); mx=n('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; mx.inputs[7].default_value=(.42,.62,.95,1); L(h.outputs[0],mx.inputs[6]); L(mx.outputs[2],p.inputs['Base Color'])
            elif k=='rough': L(i.outputs[0],p.inputs['Roughness'])
            else: q_=n('ShaderNodeNormalMap'); q_.inputs[0].default_value=2.; L(i.outputs[0],q_.inputs[1]); L(q_.outputs[0],p.inputs['Normal'])
        p.inputs['Sheen Weight'].default_value=.8; nx,ny=150,90; x=np.linspace(-6,6.5,nx); y=np.linspace(-3.4,4.2,ny); X,Y=np.meshgrid(x,y,indexing='ij'); ed=np.minimum(np.minimum(X+6,6.5-X),np.minimum(Y+3.4,4.2-Y)); near=np.exp(-((Y/1.5)**2)**2); Z=.10*np.sin(X*.9+Y*1.3)*np.sin(Y*.8-.7*X)*(1-near)+.05*np.sin(X*2.3-Y)*(1-near); Z=np.where(near>.5,Z*0,np.abs(Z))-.004; Z=np.where(ed<.18,-.12+.116*np.sqrt(np.clip(1-(1-ed/.18)**2,0,1))+np.maximum(Z,0)*ed/.18,Z)
        o=G['grid_mesh']('jumper',np.stack([X,Y,Z],-1).reshape(-1,3),nx,ny); G['setmat'](o,m); bpy.data.objects['desk'].location.z=-.12
        # crumbs of static: fluff standing up near the balloon
    if shot=='U':
        # the charged balloon is lowered over her; scraps of paper leap up and stick
        R=RB; C=np.array([.25,.30,4.95]); drop=lambda f:1.6*(1-sm(-20,16,f)); o=balloon(K,tuple(C),R); K.key(o,lambda f:((C[0]+.35,C[1],C[2]+drop(f)),(0,math.radians(96),0))); th=K.mat('cotton',(.86,.83,.76),rough=.9); G['BALL']=(C,R)
        from mathutils.bvhtree import BVHTree
        RM=K.M.Translation((C[0]+.35,C[1],C[2]))@K.M.Rotation(math.radians(96),4,'Y'); bv=BVHTree.FromPolygons([RM@v.co for v in o.data.vertices],[tuple(p.vertices) for p in o.data.polygons])
        rg=np.random.default_rng(4); pm=[K.mat(f'pap{i}',c,rough=.85) for i,c in enumerate(((.88,.86,.80),(.90,.72,.18),(.20,.46,.66)))]
        for i in range(46):
            a=rg.uniform(0,6.283); d=1.95*math.sqrt(rg.uniform(.10,1)); x,y=C[0]+d*math.cos(a),C[1]+d*math.sin(a)
            if math.hypot(x,y)<.42 or (y<-.2 and abs(x+.2)<.45): x+=.8
            z0=.012; dd=math.hypot(x-C[0],y-C[1]); tz=C[2]-math.sqrt(max(R*R-dd*dd*.36,0))*.985-.02; tx,ty=C[0]+(x-C[0])*.6,C[1]+(y-C[1])*.6; t0=20+26*(dd/2)+rg.uniform(0,16); T=9.+rg.uniform(0,3); go=rg.uniform()<.86; s0=rg.uniform(.07,.13); q=rg.uniform(-1,1,3); ht=bv.ray_cast(K.V((tx,ty,0)),K.V((0,0,1))); tz=ht[0].z-.02 if ht[0] else tz; go=go and ht[0] is not None; nrm=np.array(ht[1]) if ht[0] else np.array([0,0,-1.]); nrm=nrm if nrm[2]<0 else -nrm; pit=math.atan2(math.hypot(nrm[0],nrm[1]),-nrm[2]); az=math.atan2(nrm[1],nrm[0]); w=s0*rg.uniform(.6,1.)
            V=[(-s0,-w,0),(0,-w,s0*.18*q[0]),(s0,-w,0),(-s0,w,s0*.12*q[1]),(0,w,0),(s0,w,s0*.2)]; o=K.mesh(f'scrap{i:02d}',V,[(0,1,4,3),(1,2,5,4)],pm[0 if i%5 else 1+i%2]); o.modifiers.new('s','SOLIDIFY').thickness=.004
            def fn(f,x=x,y=y,z0=z0,tx=tx,ty=ty,tz=tz,t0=t0,T=T,go=go,q=q,pit=pit,az=az):
                if not go or f<t0: j=.05*max(0,min(1,(f-8)/20)) if go else 0; return (x,y,z0+.02*j),(j*math.sin(f*1.1+q[0]*9),j*math.cos(f*1.3+q[1]*9),q[2]*3)
                u=min(1,(f-t0)/T); k=u**2.2; e=sm(.55,1,u); return (x+(tx-x)*k,y+(ty-y)*k,z0+(tz-z0)*k),((1-e)*q[0]*5*u+e*pit*math.sin(az)*-1,(1-e)*q[1]*5*u+e*pit*math.cos(az),q[2]*3)
            K.key(o,fn)
        # her loose hair is pulled up towards the balloon
        w0=G['wind_fn']
        def lift(gain,ph):
            b=w0(gain*.4,ph)
            def w(f,X): k=sm(14,40,f)*(1+.12*math.sin(f*.35)); d_=np.array([C[0],C[1],C[2]-R])-X; r_=np.linalg.norm(d_,axis=-1,keepdims=True); return b(f,X)+d_/r_*7.5*k*np.minimum(1,(1.7/r_)**2)
            return w
        G['wind_fn']=lift
def faces(G,shot):
    face,eyes,blink=G['face'],G['eyes'],G['blink']; w=lambda *a:list(a)
    if shot=='B':
        face('Luna',dict(browInnerUp=w((1,.1),(14,.6),(60,.4)),browOuterUpLeft=w((1,.1),(16,.7),(60,.5)),eyeWide=w((1,.1),(14,.35),(60,.2)),mouthSmileLeft=w((1,.05),(30,.3),(60,.7)),mouthSmileRight=w((1,.0),(36,.15),(60,.45)),eyeBlink=blink([9,40]))); eyes('Luna',dict(gx=w((1,.0),(60,.0)),gy=w((1,.7),(26,.5),(40,.0),(60,.0)))); return
    if shot=='U': face('Luna',dict(browInnerUp=w((1,.1),(30,.4),(50,.9),(110,.6)),browOuterUpLeft=w((1,.1),(48,.7),(110,.5)),browOuterUpRight=w((1,.1),(48,.7),(110,.5)),eyeWide=w((1,.1),(46,.6),(110,.3)),jawOpen=w((1,.0),(48,.25),(80,.12),(110,.10)),mouthSmile=w((1,.1),(60,.4),(110,.9)),eyeBlink=blink([16,70,100]))); return
    if shot=='H': face('Bob',dict(browInnerUp=w((1,.9),(60,.8),(130,.4)),eyeWide=w((1,.7),(60,.5),(130,.2)),jawOpen=w((1,.18),(50,.12),(130,.10)),mouthStretch=w((1,.4),(50,.2),(90,0)),mouthSmile=w((1,.0),(60,.2),(130,.8)),eyeBlink=blink([26,70,110]))); return
    face('Bob',dict(browDownLeft=w((1,.35),(130,.25)),browDownRight=w((1,.35),(130,.25)),mouthPress=w((1,.4),(60,.4),(130,.1)),mouthSmile=w((1,.1),(70,.4),(130,.8)),eyeBlink=blink([30,75,118])))
