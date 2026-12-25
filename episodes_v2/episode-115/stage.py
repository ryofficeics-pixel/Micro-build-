"""Ep 115: a wooden hiker on wet sand. Water let in from below lifts the grains apart: the hiker sinks, but only to the waist, and floats there. Water off: the grains lock, and a hard pull does nothing. Water on again, cord off: the hiker leans back, tips over and floats up flat. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,tight,tank,gantry
BOOKS=[]; DESK_Z=0.; TOP=0.; N=310; G=245.; ZS,HX,HY=1.55,1.95,.98; XM=.10; RHO=2.0; HM=1.62      # sand level, tank; hiker's place; sand is twice as heavy as the hiker; hiker's height
ON1,OFF,PULL,REL=22,98,(108,146),172; ZB=4.25; KS=16.; L0S=.42      # water on, off; the pull; cord off and water on; beam; spring (weights of the hiker per unit), its length
quick=lambda f:max(sm(ON1,ON1+14,f)*(1-sm(OFF-4,OFF+8,f)),sm(REL-4,REL+10,f))
# the hiker as weighed points in the own frame: (sideways, up from the soles, volume)
def points():
    P=[]
    for z in np.linspace(.03,.57,10): P+=[(s*.0,z,2*.105**2*np.pi*.06) for s in(1,)]
    for z in np.linspace(.60,1.14,10): P+=[(q*.12,z,.25**2*np.pi*.06/3) for q in(-1,0,1)]
    for z in np.linspace(1.20,1.50,6): P+=[(q*.08,z,.17**2*np.pi*.055/3) for q in(-1,0,1)]
    P=np.array(P); P[:,2]/=P[:,2].sum(); return P
Q=points(); CM=float((Q[:,1]*Q[:,2]).sum()); NECK=1.12
def solve():
    x,z,a=XM,ZS-.03+CM,0.; v=np.zeros(3); sub=40; dt=1/30/sub; O=[]; I=float((Q[:,2]*(Q[:,0]**2+(Q[:,1]-CM)**2)).sum()); M=np.diag([1.,1.,I]); top=ZB-.25
    for f in range(-39,N+3):
        O.append((x,z,a)); q=quick(f); kd=(2600. if f<REL else 1400.)*(3e3)**(1-q)      # drag of quick sand; of packed sand
        for _ in range(sub):
            c,s=math.cos(a),math.sin(a); u,w=Q[:,0],Q[:,1]-CM; rx,rz=u*c+w*s,-u*s+w*c; pz=z+rz; un=np.clip((ZS-pz)/.05+.5,0,1); W=Q[:,2]; F=np.zeros(3); fz=-G*W+G*RHO*W*un; F[1]=fz.sum(); F[2]=(-(rx)*fz).sum(); J=np.stack([np.stack([np.ones_like(rx),0*rx,rz],1),np.stack([0*rx,np.ones_like(rx),-rx],1)],1)      # a turns clockwise: dx=+rz da, dz=-rx da
            D=np.einsum('n,nki,nkj->ij',W*un*kd,J,J)+np.eye(3)*[.4,.4,.02]*(1+(1-q)*200)
            if f<REL:
                nx,nz=(NECK-CM)*s,(NECK-CM)*c; pull=2.2*sm(*PULL,f)*(1-sm(158,170,f)); F[1]+=pull*G; F[2]+=-nx*pull*G+(-a*60.)*G*.05; D[0,0]+=200*(1-q*.5)
            else: F[2]+=-G*.030*sm(REL,REL+14,f)*(1-sm(REL+40,REL+60,f))      # leans back
            v=np.linalg.solve(M/dt+D,M@v/dt+F); x+=v[0]*dt; z+=v[1]*dt; a+=v[2]*dt
    return np.array(O)
S_=None
def st(f):
    global S_
    if S_ is None: S_=solve()
    return S_[min(max(int(f)+39,0),len(S_)-1)]
who=dict(Bob=('ep005:K',(-1.75,-2.2,0,-30),0),Luna=('ep009:U',(1.95,-2.3,0,-158),0)); bn=((-1.2,-6.4,4.2),(0,-.2,1.9),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G_):
    K=Kit(G_); K.park(); from mathutils import Matrix as M; TT=range(K.F0,K.F0+K.T); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); st_=K.mat('steel',(.72,.72,.74),rough=.2,metal=1); rd=K.mat('redm',(.72,.03,.02),rough=.3,coat=.4); wl=K.wood('dollw',(.66,.45,.25),(.88,.68,.44),axis=2,rough=.42); bl=K.mat('trous',(.05,.13,.36),rough=.45,coat=.2); bt=K.mat('bootm',(.20,.09,.035),rough=.4,coat=.3); hat=K.mat('hatm',(.62,.45,.24),rough=.7); dk=K.mat('dark',(.02,.018,.018),rough=.35); co=K.mat('cordm',(.80,.74,.60),rough=.8)
    tank(K,'tank',HX,HY,ZS+.20,wall=.05,floor=.08); gantry(K,-.95,.75,ZB,-.75,back=1.75)
    sd=K.mat('sand',(.74,.55,.31),rough=.78,noise=(16.,(.38,.25,.12),12.),bump=(60.,.9)); pr=next(n for n in sd.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
    for f in range(K.F0,K.F0+K.T,4): q=quick(f); w=max(q,.35*(f>OFF)); pr.inputs['Roughness'].default_value=.78-.56*w; pr.inputs['Roughness'].keyframe_insert('default_value',frame=f); pr.inputs['Coat Weight'].default_value=.6*w; pr.inputs['Coat Weight'].keyframe_insert('default_value',frame=f)
    nx,ny=260,130; X,Y=np.meshgrid(np.linspace(-HX+.012,HX-.012,nx),np.linspace(-HY+.012,HY-.012,ny),indexing='ij'); g=np.random.default_rng(11); base=g.normal(0,.0035,X.shape)+.010*np.sin(2.1*X+1)*np.cos(2.7*Y); B=[(g.uniform(-HX+.2,HX-.2),g.uniform(-HY+.15,HY-.15),g.uniform(0,6.28),g.uniform(.06,.12)) for _ in range(26)]; fr=[]
    for f in TT:
        q=quick(f); x,z,a=st(f); H=ZS+base*(1-.6*q)
        for bx,by,ph,r in B: H=H+q*.030*max(0,math.sin(f*.33+ph))*np.exp(-((X-bx)**2+(Y-by)**2)/r**2)
        d=np.hypot(X-x,Y); up=max(0.,math.cos(a)); H=H-.045*up*np.exp(-((d-.10)/.22)**2)*sm(ON1,ON1+20,f)+q*.012*np.sin(9*d-f*.9)*np.exp(-d*1.6)*(ON1<f); H=H+.03*2.2*.5*sm(*PULL,f)*(1-sm(158,170,f))*np.exp(-(d/.42)**2)
        fr.append(np.stack([X,Y,H],-1).reshape(-1,3))
    ei=[i*ny for i in range(nx)]+[(nx-1)*ny+j for j in range(1,ny)]+[i*ny+ny-1 for i in range(nx-2,-1,-1)]+[j for j in range(ny-2,0,-1)]; e0=len(fr[0]); m_=len(ei); rows=14; lv=lambda v,k:np.c_[v[ei][:,:2],.088+(v[ei][:,2]-.088)*(1-k/rows)]; fr=[np.concatenate([v]+[lv(v,k) for k in range(1,rows+1)]) for v in fr]; idx=lambda r,i:ei[i%m_] if r==0 else e0+(r-1)*m_+i%m_
    o=K.mesh('sand',fr[0],[(i*ny+j,(i+1)*ny+j,(i+1)*ny+j+1,i*ny+j+1) for i in range(nx-1) for j in range(ny-1)]+[(idx(r,i+1),idx(r,i),idx(r+1,i),idx(r+1,i+1)) for r in range(rows) for i in range(m_)]+[tuple(e0+(rows-1)*m_+i for i in range(m_))[::-1]],sd); K.anim(o,fr)
    # pebbles and tufts of grass along the edge
    g=np.random.default_rng(4); pb=[K.mat(f'peb{i}',c,rough=.6) for i,c in enumerate(((.42,.40,.37),(.24,.21,.19),(.55,.42,.30)))]; gm=K.mat('grass',(.16,.30,.05),rough=.6)
    for i in range(46):
        a=g.uniform(0,6.28); r=g.uniform(.024,.075); px,py=(HX-.12)*np.sign(math.cos(a))*abs(math.cos(a))**.45,(HY-.12)*np.sign(math.sin(a))*abs(math.sin(a))**.45; px*=g.uniform(.80,1); py*=g.uniform(.72,1)
        if math.hypot(px-XM,py)<.55: continue
        o=K.lathe(f'peb{i}',[(r*math.sin(q),-r*math.cos(q)) for q in np.linspace(0,math.pi,12)],pb[i%3],(px,py,ZS+r*.15),20); o.scale=(1.3,1.,.62); o.rotation_euler=(0,0,g.uniform(0,6))
    for cx,cy in((-1.65,.68),(1.62,.62),(-1.72,-.60),(1.40,.74)):
        for i in range(9): h=g.uniform(.28,.62); a=g.uniform(0,6.28); b_=g.uniform(.05,.24); K.tube(f'gr{cx}{i}',[(cx+.05*math.cos(a)+b_*u*u*math.cos(a),cy+.05*math.sin(a)+b_*u*u*math.sin(a)*.6,ZS-.03+h*(u-.25*u*u)) for u in np.linspace(0,1,8)],.011,gm,6)
    # the hiker, built standing with the soles at 0, then moved so that the centre of mass is the origin
    P=[]
    def put(o,m=None): o.data.transform(M.Translation((0,0,-CM))@(m or M())); o.location=(0,0,0); P.append(o); return o
    T_=lambda *v:M.Translation(v)
    for s in(-1,1):
        put(K.cyl(f'leg{s}',.095,.50,(0,0,0),bl,bev=.02),T_(0,s*.115,.34)); put(K.box(f'boot{s}',(.27,.16,.12),(0,0,0),bt,.045),T_(.045,s*.115,.06)); put(K.cyl(f'arm{s}',.060,.50,(0,0,0),rd,bev=.05),T_(.02,s*.36,.93)@M.Rotation(-s*.62,4,'X')); put(K.lathe(f'hand{s}',[(.072*math.sin(q),-.072*math.cos(q)) for q in np.linspace(0,math.pi,14)],wl,n=32),T_(.02,s*.52,.715)); q=K.lathe(f'ring{s}',[(.055+.014*math.cos(q),.014*math.sin(q)) for q in np.linspace(0,2*math.pi,13)],br,n=40); put(q,T_(0,s*.235,1.17)@M.Rotation(math.pi/2,4,'Y'))
    put(K.lathe('trunk',tight([(0,.55),(.20,.55),(.235,.60),(.25,.75),(.25,.98),(.21,1.09),(.10,1.14),(0,1.14)]),rd,n=64)); put(K.lathe('belt',[(.243,.64),(.262,.645),(.264,.70),(.250,.705)],bt,n=64)); put(K.cyl('neck',.07,.10,(0,0,0),wl,bev=.01),T_(0,0,1.15)); put(K.lathe('head',[(.175*math.sin(q),1.32-.175*math.cos(q)) for q in np.linspace(0,math.pi,30)],wl,n=64)); put(K.lathe('hat',tight([(.0,1.40),(.29,1.385),(.30,1.395),(.29,1.41),(.185,1.425),(.175,1.54),(.13,1.60),(0,1.61)]),hat,n=64)); put(K.lathe('band',[(.186,1.425),(.194,1.43),(.190,1.465),(.182,1.468)],dk,n=64))
    F_=-.95      # the face looks along +x and a little to the camera
    for s in(-1,1): u=F_+s*.36; put(K.lathe(f'eye{s}',[(.022*math.sin(q),-.022*math.cos(q)) for q in np.linspace(0,math.pi,10)],dk,n=20),T_(.168*math.cos(u),.168*math.sin(u),1.345))
    put(K.tube('smile',[(.176*math.cos(F_+u)*math.cos(-.32-.12*math.cos(u*3.2)),.176*math.sin(F_+u)*math.cos(-.32-.12*math.cos(u*3.2)),1.32+.176*math.sin(-.32-.12*math.cos(u*3.2))) for u in np.linspace(-.42,.42,17)],.0095,dk,8))
    for f in TT:
        x,z,a=st(f)
        for o in P: o.location=(x,0,z); o.rotation_euler=(0,a,0); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
    # harness, spreader bar, spring, cord
    LS=.62; sh=lambda f,s:np.array([st(f)[0]+(1.21-CM)*math.sin(st(f)[2]),s*.235,st(f)[1]+(1.21-CM)*math.cos(st(f)[2])]); r0=sh(REL-1,1)[2]+LS; top=ZB-.24
    def bar(f):
        if f<REL: return sh(f,1)[2]+LS
        u=f-REL; return r0+.95*(1-math.exp(-u/7.))+.06*math.sin(u*.8)*math.exp(-u/12.)
    pull=lambda f:2.2*sm(*PULL,f)*(1-sm(158,170,f)); b_=K.cyl('bar',.028,.62,(0,0,0),wl,(math.pi/2,0,0),.01)
    for f in TT: b_.location=(XM,0,bar(f)); b_.keyframe_insert('location',frame=f)
    for s in(-1,1):
        C=[]
        for f in TT:
            t0=np.array([XM,s*.27,bar(f)]); e=sh(f,s) if f<REL else np.array([XM+.10*math.sin((f-REL)*.5)*math.exp(-(f-REL)/25),s*.27,bar(f)-LS]); C.append([t0+(e-t0)*u for u in np.linspace(0,1,8)])
        K.tube(f'strand{s}',np.array(C),.014,co,8)
    w=np.linspace(0,1,170); C=[]; C2=[]
    for f in TT:
        L=L0S+.30*pull(f); z0=bar(f)+.06; an=w*9*2*np.pi; r=.095*np.minimum(1,np.minimum(w,1-w)*14); C.append(np.stack([XM+r*np.cos(an),r*np.sin(an),z0+L*w],1)); C2.append([(XM,0,z0+L+(top-z0-L)*u) for u in np.linspace(0,1,6)])
    K.tube('spring',np.array(C),.016,rd,8); K.tube('cord',np.array(C2),.014,co,8); h=K.tube('hook',np.array([[(XM,0,bar(f)-.02),(XM,0,bar(f)+.07)] for f in TT]),.02,st_,8); d_=K.cyl('drum',.11,.36,(0,0,0),br,bev=.02); d_.data.transform(M.Rotation(math.pi/2,4,'X')); d_.location=(XM-.11,0,top); c_=K.box('crank',(.05,.05,.26),(0,0,0),st_,.01)
    for s in(-1,1): K.box(f'cheek{s}',(.16,.035,.30),(XM-.11,s*.20,top+.05),br,.01)
    for f in TT:
        q=(top-bar(f)-L0S-.30*pull(f))/.11
        for o in(d_,c_): o.rotation_euler=(0,q,0); o.keyframe_insert('rotation_euler',frame=f)
    c_.data.transform(M.Translation((0,-.24,.10))); c_.location=(XM-.11,0,top)
    # the spring under the sand: a pipe with a tap
    x1=HX+.05; K.cyl('pipe',.075,.80,(x1+.38,0,.30),br,(0,math.pi/2,0),.01); K.lathe('flange',tight([(.075,0),(.16,0),(.16,.05),(.075,.05)]),br,(x1,0,.30),48,(0,math.pi/2,0)); K.cyl('down',.075,.34,(x1+.76,0,.17),br,bev=.01); K.lathe('body',[(.115*math.sin(q),-.115*math.cos(q)) for q in np.linspace(0,math.pi,20)],br,(x1+.40,0,.30),48); K.cyl('stem',.03,.30,(x1+.40,0,.50),st_,bev=.005); wh=K.lathe('wheel',[(.17+.026*math.cos(q),.026*math.sin(q)) for q in np.linspace(0,2*math.pi,17)],rd,(x1+.40,0,.64),64); sp=[wh]+[K.cyl(f'spoke{i}',.014,.34,(0,0,0),rd,bev=.003) for i in range(2)]
    for i,o in enumerate(sp[1:]): o.data.transform(M.Rotation(i*math.pi/2,4,'Z')@M.Rotation(math.pi/2,4,'Y')); o.location=wh.location
    for f in TT:
        q=4.5*sm(ON1-10,ON1+4,f)-4.5*sm(OFF-8,OFF+4,f)+4.5*sm(REL-10,REL+2,f)
        for o in sp: o.rotation_euler=(0,0,q); o.keyframe_insert('rotation_euler',frame=f)
def faces(G_,shot): watch(G_,60,True)
if __name__=='__main__':
    print('centre of mass',round(CM,2))
    for f in(0,20,30,40,60,80,100,120,146,160,172,185,200,215,230,250,280,310): x,z,a=st(f); print(f,'x %.2f sole depth %.2f turn %.0f'%(x,ZS-(z-CM*math.cos(a)),math.degrees(a)))
