"""Ep 87: a weight drops three times on a thin steel wedge standing on a piece of firewood. The wedge pushes the wood apart sideways, a crack runs ahead of it, and at the third blow the wood falls in two. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; N=290; SLOW=3.; ZB=.16; RW,LW=.72,2.05; HITS=[50,100,150]; WT,WH,WY=.20,1.45,.95; E_,GC=8e9,1200.; HA=RW*.78*.04      # block, wood radius and length; blows; wedge: thickness at the top, height, width; stiffness and toughness of wood; mean thickness of a half
crack=lambda d: (3*E_*(d*.04)**2*HA**3/(16*GC))**.25/.04      # crack length when the wood is held d apart
DN=.0; dmax=(LW*.04)**2*math.sqrt(16*GC/(3*E_*HA**3))/.04      # opening at which the crack reaches the bottom
SINK=[.42*dmax*WH/WT,.76*dmax*WH/WT,1.02*dmax*WH/WT]; G=245.
def depth(f):
    d=.0
    for h,s in zip(HITS,SINK): d+=(s-d)*sm(h,h+2,f) if f>=h else 0
    return d
def fall():      # one half tips over its outer edge after the last blow
    cx,cz=RW-.42*RW,LW/2; k2=LW*LW/12+RW*RW*.07+cx*cx+cz*cz; th,w=0.,5.7; O=[]; sub=80; dt=1/30/SLOW/sub
    for f in range(N+8-HITS[2]):
        O.append(th)
        for _ in range(sub):
            w+=G*(cz*math.sin(th)-cx*math.cos(th))/k2*dt-.05*w*dt; th+=w*dt
            if th>math.pi/2: th=math.pi/2; w=-w*.22 if w>.5 else 0.
            if th<0: th=0; w=0
    return O
TH=fall(); theta=lambda f: 0. if f<HITS[2]+1 else TH[min(f-HITS[2]-1,len(TH)-1)]
FLAT=HITS[2]+1+next((i for i,t in enumerate(TH) if t>1.565),999)
ZW1=ZB+.03+WH      # wedge top when it has dropped through
def wedge(f):      # height of its thin edge
    z=ZB+LW-depth(f)
    if f>HITS[2]+5: t=(f-HITS[2]-5)/30/SLOW; z=max(ZB+.01,z-.5*G*t*t)
    return z
def ram(f):      # height of the weight's lower face
    zt=lambda q: wedge(q)+WH; up=1.55
    for i,h in enumerate(HITS):
        t=math.sqrt(2*up/G)*30*SLOW
        if f<h-t: 
            a=HITS[i-1]+10 if i else -10; b=zt(h-1)+up; lo=zt(HITS[i-1]+3) if i else b; return lo+(b-lo)*sm(a,h-t-4,f)
        if f<h: return zt(h-1)+up-.5*G*((f-h+t)/30/SLOW)**2
        if f<h+10: return zt(min(f,h+3))
    return ZB+LW-depth(HITS[2]+3)+WH+1.75*sm(HITS[2]+10,HITS[2]+45,f)
who=dict(Bob=('ep005:K',(-1.75,-2.15,0,-55),0),Luna=('ep009:U',(1.75,-2.2,0,-140),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.0),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G_):
    K=Kit(G_); K.park(); TT=range(K.F0,K.F0+K.T); wx=K.wood('dstand',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); wd=K.wood('post',(.45,.27,.13),(.70,.48,.27),axis=2,rough=.5); fw=K.wood('split',(.78,.55,.31),(.93,.76,.52),axis=2,rough=.75); bk=K.mat('bark',(.115,.075,.05),rough=.95,bump=(9.,.8)); st=K.mat('steel',(.62,.63,.66),rough=.2,metal=1); ir=K.mat('iron',(.05,.055,.065),rough=.4,coat=.25)
    K.box('block',(2.1,1.7,ZB),(0,0,ZB/2),wx,.04)
    rn=np.random.default_rng(4); nz,nc,ni=60,40,18; zz=np.linspace(0,LW,nz); a=np.linspace(-math.pi/2,math.pi/2,nc); k=np.hanning(7); k/=k.sum()
    sm2=lambda M: np.apply_along_axis(lambda v:np.convolve(np.pad(v,3,'edge'),k,'valid'),0,np.apply_along_axis(lambda v:np.convolve(np.pad(v,3,'edge'),k,'valid'),1,M)); inner=sm2(rn.normal(0,1,(nz,ni)))*.028+np.convolve(np.pad(rn.normal(0,1,nz),3,'edge'),k,'valid')[:,None]*.022; bark=sm2(rn.normal(0,1,(nz,nc)))*.045; bark[:,0]=bark[:,-1]=0
    for s in(-1,1):      # outline of a half: bark side, then the split face (both halves share it)
        yi=np.linspace(1,-1,ni+2)[1:-1]; base=[]
        for i,z in enumerate(zz): R=RW+bark[i]*(1 if s>0 else .9); base.append(np.concatenate([np.stack([s*R*np.cos(a),R*np.sin(a),0*a+z],1),np.stack([inner[i]*np.minimum(1,(1-np.abs(yi))*4),yi*RW,0*yi+z],1)]))
        B=np.array(base); m=nc+ni; fr=[]
        for f in TT:
            P=B.copy(); d=depth(f)*WT/WH; c=min(crack(d),LW) if d>1e-5 else 0.
            if c>0 and f<=HITS[2]: x=np.clip((LW-zz)/c,0,1); P[:,:,0]+=s*(d/2*(1-1.5*x+.5*x**3))[:,None]
            t=theta(f)
            if f>HITS[2]: P[:,:,0]+=s*(d/2*max(0,1-t*3))*((zz/LW)[:,None])
            X=P[:,:,0]*s-RW; Z=P[:,:,2]; P[:,:,0]=s*(RW+X*math.cos(t)+Z*math.sin(t)); P[:,:,2]=-X*math.sin(t)+Z*math.cos(t)+ZB*(1-sm(.25,1.45,t))+(.05 if t>0 else 0)*sm(.6,1.5,t); fr.append(P.reshape(-1,3))
        F=[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j)[::1 if s>0 else -1] for i in range(nz-1) for j in range(m)]+[tuple(range(m))[::-1 if s>0 else 1],tuple((nz-1)*m+j for j in range(m))[::1 if s>0 else -1]]; o=K.mesh(f'half{s}',fr[0],F,fw); o.data.materials.append(bk); o.data.polygons.foreach_set('material_index',[1 if j<nc-1 else 0 for i in range(nz-1) for j in range(m)]+[0,0]); K.anim(o,fr)
    V=[(x*WT/2*q,y*WY/2,z) for z,q in((0,.02),(WH-.03,.98),(WH,.86)) for x,y in((-1,-1),(1,-1),(1,1),(-1,1))]; w=K.mesh('wedge',V,[(3,2,1,0),(8,9,10,11)]+[(4*i+j,4*i+(j+1)%4,4*i+4+(j+1)%4,4*i+4+j) for i in(0,1) for j in range(4)],st,False)
    rm=[(K.cyl('ram',.52,.80,(0,0,0),ir,bev=.05),(0,0,.40)),(K.box('ramarm',(.22,1.05,.20),(0,0,0),st,.02),(0,.72,.52)),(K.box('sleeve',(.36,.34,.50),(0,0,0),st,.03),(0,1.32,.52))]; K.cyl('mast',.085,6.9,(0,1.32,3.45),st); K.box('mfoot',(1.5,.8,.14),(0,1.45,.07),wd,.03)
    for f in TT:
        w.location=(0,0,wedge(f)); w.keyframe_insert('location',frame=f); z=ram(f)
        for o,q in rm: o.location=(q[0],q[1],z+q[2]); o.keyframe_insert('location',frame=f)
def faces(G_,shot): watch(G_,HITS[2]+2,True)
if __name__=='__main__':
    print('opening to split %.1f mm'%(dmax*40),'sinks mm',[round(s*40,1) for s in SINK],'crack cm',[round(min(LW,crack(s*WT/WH))*4,1) for s in SINK],'lies flat',FLAT); print([(f,round(ram(f)-wedge(f)-WH,2)) for f in(0,30,44,48,50,53,62,90,99,101,149,152,200)],[round(theta(f),2) for f in range(150,230,8)])
