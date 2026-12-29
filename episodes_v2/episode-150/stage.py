"""Ep 150: a wire cube comes out of soapy water; the films inside do not form a cube but meet at a small square in the middle, the shape with (nearly) the least area. The shape is found by shrinking the area of a net of films step by step. Units: 1 = 4 cm; z 0 = desk."""
import sys,os,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,gantry
BOOKS=[]; DESK_Z=0.; TOP=0.; N=540; REL=118; A=.78; TW,TH=1.45,2.02; LV=1.84; ZU=3.02      # half edge of the cube; tank half width, height; water level; middle of the cube when up
ZD=.94; UP=lambda f: sm(REL,REL+66,f); zc=lambda f: ZD+(ZU-ZD)*UP(f); OUT=REL+66
YAW=lambda f: math.radians(24)+math.radians(150)*sm(330,520,f)+math.radians(3)*math.sin(.1*f)*sm(OUT,OUT+20,f)
def minimal(s0=.20,n=9,steps=3000):
    """13 flat films on a cube of half edge 1, then each point moves downhill in area. Returns points, triangles, square index."""
    sq=[(s,0.,t) for s,t in((-1,-1),(1,-1),(1,1),(-1,1))]; Q=[np.array(q)*s0 for q in sq]; cf=[np.array([q[0],-1.,q[2]]) for q in sq]; cb=[np.array([q[0],1.,q[2]]) for q in sq]; P=[]; key={}; T=[]; lab=[]
    def pt(p):
        k=tuple(np.round(p,6))
        if k not in key: key[k]=len(P); P.append(np.array(p,float))
        return key[k]
    def quad(a,b,c,d,l):
        g=[[pt((1-v)*((1-u)*a+u*b)+v*((1-u)*d+u*c)) for u in np.linspace(0,1,n)] for v in np.linspace(0,1,n)]
        for i in range(n-1):
            for j in range(n-1): T.extend([(g[i][j],g[i][j+1],g[i+1][j+1]),(g[i][j],g[i+1][j+1],g[i+1][j])]); lab.extend([l,l])
    quad(*Q,0)
    for i in range(4):
        j=(i+1)%4; quad(Q[i],Q[j],cf[j],cf[i],1+i); quad(Q[i],Q[j],cb[j],cb[i],5+i)
        a,b,c=Q[i],cf[i],cb[i]; g=[[pt(a+(v)*((1-u)*b+u*c-a)) for u in np.linspace(0,1,n)] for v in np.linspace(0,1,n)]
        for p in range(n-1):
            for q in range(n-1):
                for t in((g[p][q],g[p][q+1],g[p+1][q+1]),(g[p][q],g[p+1][q+1],g[p+1][q])):
                    if len(set(t))==3: T.append(t); lab.append(9+i)
    P=np.array(P); T=np.array(T); fixed=(np.abs(P)>1-1e-6).sum(1)>=2; area=[]
    for k in range(steps):
        a,b,c=P[T[:,0]],P[T[:,1]],P[T[:,2]]; nn=np.cross(b-a,c-a); L=np.linalg.norm(nn,axis=1,keepdims=True)+1e-12; nn/=L; area.append(L.sum()/2); g=np.zeros_like(P); np.add.at(g,T[:,0],np.cross(b-c,nn)/-2*-1); np.add.at(g,T[:,1],np.cross(c-a,nn)/2); np.add.at(g,T[:,2],np.cross(a-b,nn)/2); g[fixed]=0; P=P-.18*g
    return P,T,np.array(lab),area
who=dict(Bob=('ep005:K',(-2.35,-1.85,0,-30),0),Luna=('ep009:U',(2.35,-1.85,0,-150),0)); bn=((-1.2,-6.4,5.2),(0,-.2,2.),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G):
    K=Kit(G); K.park(); bpy=K.bpy; M,Ve=K.M,K.V; TT=range(K.F0,K.F0+K.T); wz=K.wood('postw',(.36,.20,.09),(.58,.37,.19),axis=2,rough=.5); wx=K.wood('base',(.36,.20,.09),(.58,.37,.19),axis=0,rough=.5); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); gl=K.mat('tankg',(.45,.60,.68),rough=.03,alpha=.06,coat=.35); wa=K.mat('water',(.05,.42,.86),rough=.03,alpha=.40,coat=.5); fo=K.mat('foam',(.95,.97,1.),rough=.25,alpha=.55,coat=.6); st=K.mat('string',(.90,.88,.80),rough=.8)
    # tank
    for s in(-1,1): K.box(f'gx{s}',(.05,2*TW,TH),(s*(TW-.025),0,TH/2+.06),gl).visible_shadow=False; K.box(f'gy{s}',(2*TW-.11,.05,TH),(0,s*(TW-.025),TH/2+.06),gl).visible_shadow=False
    K.box('tfloor',(2*TW+.16,2*TW+.16,.06),(0,0,.03),wx,.015); w=TW-.055; n=60; u=np.linspace(-w,w,n); X,Y=np.meshgrid(u,u); F=[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(n-1) for i in range(n-1)]; ring=[i for i in range(n)]+[j*n+n-1 for j in range(1,n)]+[(n-1)*n+i for i in range(n-2,-1,-1)]+[j*n for j in range(n-2,0,-1)]; m=len(ring); F=F+[(ring[i],n*n+i,n*n+(i+1)%m,ring[(i+1)%m]) for i in range(m)]; fr=[]
    for f in TT:
        a=.004+.045*math.exp(-abs(f-(REL+34))/16.); R=np.hypot(X,Y); z=LV+a*np.sin(7*R-.45*f)*np.exp(-.5*R)+.004*np.sin(4*X+.13*f)*np.cos(3*Y-.1*f); top=np.stack([X,Y,z],-1).reshape(-1,3); fr.append(np.concatenate([top,np.concatenate([top[ring][:,:2],np.full((m,1),.075)],1)]))
    o=K.mesh('water',fr[0],F,wa); K.anim(o,fr); o.visible_shadow=False
    # foam at the edges
    rg=np.random.default_rng(3)
    for i in range(46):
        s=rg.integers(4); q=rg.uniform(-.92,.92)*w; r=rg.uniform(.04,.11); d=w-r*rg.uniform(.9,1.9); x,y=((q,d),(q,-d),(d,q),(-d,q))[s]; o=K.lathe(f'fo{i}',[(r*math.sin(t),r*math.cos(t)) for t in np.linspace(0,math.pi/2+.3,9)],fo,(x,y,LV-.004),20); o.visible_shadow=False
    # stand, string, cube
    for s in(-1,1): K.box(f'pst{s}',(.16,.16,5.0),(s*2.0,.9,2.5),wz,.02); K.box(f'psf{s}',(.5,1.1,.12),(s*2.0,.9,.06),wx,.02)
    K.box('beam',(4.3,.16,.18),(0,.9,5.03),wx,.02); K.box('arm',(.16,1.1,.12),(0,.42,5.18),wz,.02); K.lathe('hook',[(.0,-.10),(.05,-.08),(.06,.0),(.05,.05),(0,.05)],br,(0,0,5.08),24)
    place=lambda f:((0,0,zc(f)),(0,0,YAW(f)))
    c=[np.array((x,y,z),float)*A for x in(-1,1) for y in(-1,1) for z in(-1,1)]
    for i in range(8):
        K.key(K.lathe(f'cn{i}',[(.052*math.sin(t),.052*math.cos(t)) for t in np.linspace(0,math.pi,11)],br,(0,0,0),20),lambda f,i=i:(tuple((M.Translation(Ve((0,0,zc(f))))@M.Rotation(YAW(f),4,'Z')@Ve(tuple(c[i])))),(0,0,YAW(f))))
        for j in range(i+1,8):
            if abs(np.abs(c[i]-c[j]).sum()-2*A)<1e-6: K.key(K.tube(f'ed{i}{j}',[tuple(c[i]),tuple(c[j])],.034,br,12),place)
    tp=(0,0,1.62)
    for i,p in enumerate(q for q in c if q[2]>0): K.key(K.tube(f'sl{i}',[tuple(p),tp],.012,st,6),place)
    K.key(K.lathe('knot',[(0,-.05),(.045,0),(0,.05)],st,(0,0,0),16),lambda f:((0,0,zc(f)+1.62),(0,0,0)))
    a=np.linspace(0,2*math.pi,8,endpoint=False); rg_=np.stack([.014*np.cos(a),.014*np.sin(a),0*a],1); fr=[np.concatenate([rg_+[0,0,zc(f)+1.62],rg_+[0,0,5.03]]) for f in TT]; s=K.mesh('string',fr[0],[(i,(i+1)%8,8+(i+1)%8,8+i) for i in range(8)],st); K.anim(s,fr)
    # films
    cache=os.path.join(os.environ.get('MB_V2_WORK','/tmp'),'v4','ep150','film.npz')
    if os.path.exists(cache): d=np.load(cache); P,T,lab=d['P'],d['T'],d['lab']
    else: P,T,lab,_=minimal(); os.makedirs(os.path.dirname(cache),exist_ok=True); np.savez(cache,P=P,T=T,lab=lab)
    free=((np.abs(P)<1-1e-6).sum(1)>=2)*1.; dist=np.clip(1-np.abs(P).max(1),0,1)*free; fr=[]
    for f in TT:
        z=zc(f); d=max(0,f-OUT); w1=(.17*math.exp(-d/24.)*math.cos(.36*d) if f>=OUT else .17*sm(REL+20,OUT,f))+.022*math.sin(.17*f); q=P*A; lift=np.stack([.35*w1*dist*np.sin(2*P[:,2]+.12*f),.25*w1*dist*np.cos(2*P[:,0]+.1*f),-w1*dist],1); q=q+lift*A; fr.append(q)
    o=K.mesh('film',fr[0],[tuple(int(v) for v in t) for t in T],None); K.anim(o,fr); K.key(o,place); o.visible_shadow=False
    m,t,p=K.nt('film'); n_=t.nodes.new; L=t.links.new; ou=next(q for q in t.nodes if q.type=='OUTPUT_MATERIAL'); t.nodes.remove(p)
    def mt(op,*v,clamp=False):
        q=n_('ShaderNodeMath'); q.operation=op; q.use_clamp=clamp
        for i,x in enumerate(v): L(x,q.inputs[i]) if hasattr(x,'links') else setattr(q.inputs[i],'default_value',x)
        return q.outputs[0]
    # colours from the film thickness: two light waves (front and back of the film) add or cancel; thicker lower down
    geo=n_('ShaderNodeNewGeometry'); tc=n_('ShaderNodeTexCoord'); sx=n_('ShaderNodeSeparateXYZ'); L(tc.outputs['Object'],sx.inputs[0]); nz=n_('ShaderNodeTexNoise'); nz.noise_dimensions='4D'; nz.inputs['Scale'].default_value=1.9; nz.inputs['Detail'].default_value=2; nz.inputs['Distortion'].default_value=1.2; L(tc.outputs['Object'],nz.inputs['Vector'])
    for f in(TT[0],TT[-1]): nz.inputs['W'].default_value=.011*f; nz.inputs['W'].keyframe_insert('default_value',frame=f)
    th=mt('ADD',mt('MULTIPLY',sx.outputs[2],-260.),mt('ADD',260.,mt('MULTIPLY',nz.outputs[0],620.))); cc=n_('ShaderNodeCombineColor')
    for i,l in enumerate((615.,540.,455.)): L(mt('ADD',.20,mt('MULTIPLY',mt('POWER',mt('SINE',mt('MULTIPLY',th,2*math.pi*1.333/l)),2.),.95)),cc.inputs[i])
    lw=n_('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.42; fac=mt('ADD',.13,mt('MULTIPLY',lw.outputs['Fresnel'],.62),clamp=True); wz_=n_('ShaderNodeSeparateXYZ'); L(geo.outputs['Position'],wz_.inputs[0]); fac=mt('MULTIPLY',fac,mt('GREATER_THAN',wz_.outputs[2],LV)); gs=n_('ShaderNodeBsdfAnisotropic'); gs.inputs['Roughness'].default_value=.03; L(cc.outputs[0],gs.inputs['Color']); em=n_('ShaderNodeEmission'); L(cc.outputs[0],em.inputs[0]); em.inputs[1].default_value=.55; mg=n_('ShaderNodeMixShader'); mg.inputs[0].default_value=.38; L(gs.outputs[0],mg.inputs[1]); L(em.outputs[0],mg.inputs[2]); tr=n_('ShaderNodeBsdfTransparent'); mx=n_('ShaderNodeMixShader'); L(fac,mx.inputs[0]); L(tr.outputs[0],mx.inputs[1]); L(mg.outputs[0],mx.inputs[2]); L(mx.outputs[0],ou.inputs['Surface']); o.data.materials.clear(); o.data.materials.append(m)
    # the edges where films meet are thicker threads of water
    ed={}
    for t_,l in zip(T,lab):
        for a,b in((0,1),(1,2),(2,0)): ed.setdefault(tuple(sorted((int(t_[a]),int(t_[b])))),set()).add(int(l))
    pl=K.mat('thread',(.80,.90,1.),rough=.05,alpha=.75,coat=1.); pn=pl.node_tree; b_=next(q for q in pn.nodes if q.type=='BSDF_PRINCIPLED'); g_=pn.nodes.new('ShaderNodeNewGeometry'); s_=pn.nodes.new('ShaderNodeSeparateXYZ'); c_=pn.nodes.new('ShaderNodeMath'); c_.operation='GREATER_THAN'; c_.inputs[1].default_value=LV; d_=pn.nodes.new('ShaderNodeMath'); d_.operation='MULTIPLY'; d_.inputs[1].default_value=.75; pn.links.new(g_.outputs['Position'],s_.inputs[0]); pn.links.new(s_.outputs[2],c_.inputs[0]); pn.links.new(c_.outputs[0],d_.inputs[0]); pn.links.new(d_.outputs[0],b_.inputs['Alpha']); th_=[e for e,v in ed.items() if len(v)>=3]; V=[];F=[]
    k6=6; ang=np.linspace(0,2*math.pi,k6,endpoint=False); E=np.array(th_)
    for i in range(len(E)): F+=[(i*12+j,i*12+(j+1)%6,i*12+6+(j+1)%6,i*12+6+j) for j in range(6)]
    f2=[]
    for q in fr:
        a,b=q[E[:,0]],q[E[:,1]]; d=b-a; d/=np.linalg.norm(d,axis=1,keepdims=True)+1e-9; h=np.where(np.abs(d[:,2:3])<.9,np.array([[0,0,1.]]),np.array([[1.,0,0]])); e1=np.cross(d,h); e1/=np.linalg.norm(e1,axis=1,keepdims=True); e2=np.cross(d,e1); rr=.011*(np.cos(ang)[None,:,None]*e1[:,None]+np.sin(ang)[None,:,None]*e2[:,None]); f2.append(np.concatenate([a[:,None]+rr,b[:,None]+rr],1).reshape(-1,3))
    o=K.mesh('threads',f2[0],F,pl); K.anim(o,f2); K.key(o,place); o.visible_shadow=False
    # drips from the lowest corners
    for i,(b0,cn) in enumerate(((REL+58,0),(REL+72,4),(REL+90,2),(REL+112,0))):
        o=K.lathe(f'drip{i}',[(0,-.045),(.028,-.035),(.040,-.012),(.030,.018),(.010,.05),(0,.06)],K.mat('dripm',(.55,.82,1.),rough=.03,alpha=.7,coat=1.),(0,0,-1),16)
        def fn(f,b0=b0,cn=cn):
            q=c[cn]; a=YAW(b0); x,y=q[0]*math.cos(a)-q[1]*math.sin(a),q[0]*math.sin(a)+q[1]*math.cos(a); t=f-b0; z0=zc(b0)-A-.09; z=z0-.5*245/900*t*t; return ((x,y,z if t>=0 and z>LV-.05 else -3.),(0,0,0))
        K.key(o,fn)
def faces(G,shot): watch(G,OUT,True)
if __name__=='__main__':
    P,T,lab,ar=minimal(); s=P[np.unique(T[lab==0])]; print('area',round(ar[0],3),round(ar[len(ar)//2],3),round(ar[-1],3),'square half side',round(float(np.abs(s[:,0]).max()),3),round(float(np.abs(s[:,2]).max()),3),'| six walls',24.)
