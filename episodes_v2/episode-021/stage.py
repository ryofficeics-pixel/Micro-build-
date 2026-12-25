"""Ep 21: same room, same ice: the cube on the steel spoon melts, the one on the wooden spoon hardly. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); import props; from props import Kit,smooth as sm
BOOKS=[]; DESK_Z=0.; TOP=0.; XS,XW=-1.35,1.35; EDGE=.62      # ice cubes 2.5 cm
bn=((-1.2,-5.6,3.),(0,-.2,1.),300)
SHOTS=dict(H=dict(N=130,who=['Bob','Luna'],cast=dict(Bob=('ep005:K',(2.55,-.35,0,150),0),Luna=('ep009:U',(-2.75,-.25,0,15),0)),bounce=bn),
 M=dict(N=150,who=['Bob','Luna'],cast=dict(Bob=('ep005:K',(2.55,-.35,0,150),0),Luna=('ep009:U',(-2.75,-.25,0,15),0)),bounce=bn),
 S=dict(N=130,who=['Bob','Luna'],cast=dict(Bob=('ep005:K',(2.35,-.25,0,170),0),Luna=('ep009:U',(XS-.15,-1.05,.02,30),0)),bounce=bn))
# time lapse: share of the cube left on frame f of shot M (40 s per second shown)
left=dict(steel=lambda f:max(.0,1-(max(0,f-8)/128)**.92),wood=lambda f:1-.13*max(0,f-8)/142)
def cube(K,name,x,z0,fn,mat,shot):
    """rounded cube that keeps its volume share fn(f); corners round off, sinks into its own pool"""
    n=20; g=np.linspace(-1,1,n); V=[]; F=[]
    for ax in range(3):
        for s in(-1,1):
            b=len(V)
            for i in range(n):
                for j in range(n): p=[0,0,0]; p[ax]=s; p[(ax+1)%3]=g[i]; p[(ax+2)%3]=g[j]; V.append(p)
            for i in range(n-1):
                for j in range(n-1): q=(b+i*n+j,b+(i+1)*n+j,b+(i+1)*n+j+1,b+i*n+j+1); F.append(q if s>0 else q[::-1])
    V=np.array(V,float); d=V/np.linalg.norm(V,axis=1)[:,None]; rng=np.random.default_rng(int(abs(x)*10)+(x>0)); ph=rng.uniform(0,6.3,(6,3)); kf=rng.normal(0,2.4,(6,3)); bump=sum(np.sin(V@kf[i]+ph[i,0]) for i in range(6))/6; fr=[]
    for f in range(K.F0,K.F0+K.T):
        v=fn(f); e=max(.02,v)**(1/3); k=.10+.62*(1-v)**.6; r=1/(np.abs(V)**(2/(.12+k))).sum(1)**((.12+k)/2); P=V*r[:,None]*(1-.0)+d*bump[:,None]*.05*(.4+(1-v)); P=P*EDGE/2*e*np.array([1.05+.12*(1-v),1.05+.12*(1-v),.98-.18*(1-v)]); P[:,2]+=EDGE/2*e*.95; P+=[x,0,z0]
        if v<=0: P=P*0+[x,0,-5]
        fr.append(P)
    o=K.mesh(name,fr[0],F,mat); K.anim(o,fr); md=o.modifiers.new('w','WELD'); md.merge_threshold=.0005; return o
def set_(G):
    from props import strip
    K=Kit(G); bpy=K.bpy; shot=G['shot']; K.park(); st=K.mat('steelspoon',(.70,.70,.69),rough=.14,metal=1,bump=(12,.02)); wd=K.wood('beech',(.62,.40,.20),(.80,.58,.34),1,rough=.55)
    ice,t,p=K.nt('ice'); p.inputs['Base Color'].default_value=(.95,.985,1,1); p.inputs['Roughness'].default_value=.05; p.inputs['Transmission Weight'].default_value=1; p.inputs['IOR'].default_value=1.31; nz=t.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=7; bm=t.nodes.new('ShaderNodeBump'); bm.inputs['Strength'].default_value=.35; bm.inputs['Distance'].default_value=.03; t.links.new(nz.outputs[0],bm.inputs['Height']); t.links.new(bm.outputs[0],p.inputs['Normal'])
    wt=K.mat('melt',(.97,.99,1),rough=0,trans=1,ior=1.333)
    # spoons lie along y (bowl in front at y 0, handle to the back); bowl = shallow dish
    def spoon(nm,x,m,a,b,dep,th,wh):
        nu,nv=16,56; V=[]; F=[]
        for lay in(0,1):
            for i in range(nu+1):
                r=i/nu
                for j in range(nv): q=j/nv*2*math.pi; z=.05+dep*(r**2.2)+(th if lay==0 else 0); V.append((x+a*r*math.cos(q),b*r*math.sin(q)*(1.0+.10*math.sin(q)),z))
        w=(nu+1)*nv
        for i in range(nu):
            for j in range(nv): q=(i*nv+j,(i+1)*nv+j,(i+1)*nv+(j+1)%nv,i*nv+(j+1)%nv); F.append(q); F.append(tuple(w+k for k in q)[::-1])
        for j in range(nv): i=nu; F.append((i*nv+j,w+i*nv+j,w+i*nv+(j+1)%nv,i*nv+(j+1)%nv))
        K.mesh(nm+'_bowl',V,F,m); y=np.linspace(b*.98,b+4.6,40); s=(y-y[0])/4.6; z=.05+dep+.02+.22*np.exp(-((s-.18)/.16)**2)-dep*.9*np.array([sm(.35,1,q) for q in s]); C=np.stack([np.full(40,x),y,z],1); K.box if 0 else strip(K,nm+'_handle',C,np.interp(s,[0,.12,.5,.95,1],wh),np.interp(s,[0,1],[th*1.6,th*1.3]),m)
    spoon('steel',XS,st,.80,1.10,.26,.035,[.42,.20,.24,.42,.22]); spoon('wood',XW,wd,.86,1.15,.24,.11,[.44,.30,.27,.30,.20])
    tm=lambda f:f if shot=='M' else (0 if shot=='H' else 136); fs=lambda f:left['steel'](tm(f)); fw=lambda f:left['wood'](tm(f)); zs,zw=.05+.035,.05+.11
    if shot!='S': cube(K,'ice_s',XS,zs+.01,fs,ice,shot)
    cube(K,'ice_w',XW,zw+.01,fw,ice,shot)
    def pool(nm,x,a,b,dep,z0,fn):
        """water level follows the melted volume inside the bowl"""
        n,m=14,56; q=np.linspace(0,2*np.pi,m,endpoint=False); fr=[]
        for f in range(K.F0,K.F0+K.T):
            V=(1-fn(f))*EDGE**3*.917; R=min(.93,(max(V,1e-7)*4.2/(math.pi*a*b*dep*2.2))**(1/4.2)); L=[]
            for i in range(n+1): r=R*i/n; L.append(np.stack([x+a*r*np.cos(q),b*r*np.sin(q)*(1+.10*np.sin(q)),np.full(m,z0+dep*R**2.2+(.012 if V>1e-5 else -.05))],1))
            for i in range(n,-1,-1): r=R*i/n; L.append(np.stack([x+a*r*np.cos(q),b*r*np.sin(q)*(1+.10*np.sin(q)),np.full(m,z0+dep*r**2.2-.004)],1))
            fr.append(np.concatenate(L))
        k=2*n+2; F=[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(k-1) for j in range(m)]; o=K.mesh(nm,fr[0],F,wt); K.anim(o,fr)
    pool('pool_s',XS,.80,1.10,.26,zs,fs); pool('pool_w',XW,.86,1.15,.24,zw,fw)
def faces(G,shot):
    face,eyes,blink=G['face'],G['eyes'],G['blink']; w=lambda *a:list(a); e=shot!='H'
    face('Bob',dict(browInnerUp=w((1,.4),(50,.9),(108,.6)),eyeWide=w((1,.2),(50,.6),(108,.3)),jawOpen=w((1,.02),(50,.20 if e else .06),(108,.06)),mouthSmile=w((1,.2),(70,.4),(108,.7)),eyeBlink=blink([22,64,98,132])))
    face('Luna',dict(browInnerUp=w((1,.2),(40,.5),(108,.3)),eyeWide=w((1,.1),(34,.3),(80,.2)),mouthSmile=w((1,.3),(40,.5),(90,.9)),eyeBlink=blink([12,58,96,128])))
