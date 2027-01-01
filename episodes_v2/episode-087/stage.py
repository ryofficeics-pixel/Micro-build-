"""Ep 87: Bob swings his hammer at a piece of firewood: it does not care. Then a thin steel wedge stands on it. He hits that three times: the wedge pushes the wood apart sideways, a crack runs ahead of it, and the log falls in two.
Scenes: H (hammer on wood), W (hammer on wedge). Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; UP=np.array([0,0,1.]); NS=dict(H=150,W=285); SLOW=3.; G=245.; ZB=.30; RW,LW=.20,.50; WH,WY=.30,.20; WT=WH/7.25; E_,GC=8e9,1200.; HA=RW*.78*.04      # chopping block, log (radius, length); wedge: height, width, thickness at the top; stiffness and toughness of wood; mean thickness of a half
HITS=dict(H=[46,96],W=[48,100,152]); YB=.76; XL=1.22; LHN=.40; HDH=.16      # blows; hammer: handle, head
crack=lambda d: (3*E_*(d*.04)**2*HA**3/(16*GC))**.25/.04      # crack length when the wood is held d apart
dmax=(LW*.04)**2*math.sqrt(16*GC/(3*E_*HA**3))/.04      # opening at which the crack reaches the bottom
SINK=[.42*dmax*WH/WT,.76*dmax*WH/WT,1.02*dmax*WH/WT]; H3=HITS['W'][2]
def depth(f):
    d=.0
    for h,s in zip(HITS['W'],SINK): d+=(s-d)*sm(h,h+2,f) if f>=h else 0
    return d
def fall():      # one half tips over its outer edge after the last blow
    cx,cz=RW-.42*RW,LW/2; k2=LW*LW/12+RW*RW*.07+cx*cx+cz*cz; th,w=0.,12.6; O=[]; sub=80; dt=1/30/SLOW/sub
    for f in range(NS['W']+8-H3):
        O.append(th)
        for _ in range(sub):
            w+=G*(cz*math.sin(th)-cx*math.cos(th))/k2*dt-.05*w*dt; th+=w*dt
            if th>math.pi/2: th=math.pi/2; w=-w*.22 if w>.8 else 0.
            if th<0: th=0; w=0
    return O
TH=fall(); theta=lambda f: 0. if f<H3+1 else TH[int(min(f-H3-1,len(TH)-1))]
def wedge(f):      # height of its thin edge
    z=ZB+LW-depth(f)
    if f>H3+4: t=(f-H3-4)/30/SLOW; z=max(ZB+.004,z-.5*G*t*t)
    return z
face_=lambda shot,f: ZB+LW if shot=='H' else ZB+LW-depth(min(f,H3+3))+WH      # what the hammer lands on
def hammer(shot,f):      # grip end and angle of the handle (0 = level, towards the camera)
    u=.0; z=face_(shot,0); R=.17 if shot=='W' else .40
    for i,h in enumerate(HITS[shot]):
        s=h-44 if i==0 else h-34
        if f<h-10: u=max(u,sm(s,h-15,f)) if f>=s else u; z=face_(shot,s)+(face_(shot,h-1)-face_(shot,s))*sm(s,h-15,f); break
        if f<h: u=1-((f-h+10)/10.)**2; z=face_(shot,h-1); break
        u=.10*math.sin(math.pi*min(1,(f-h)/12.))*(1 if f<h+12 else 0); z=face_(shot,f)
    L=HITS[shot][-1]; q=sm(L+20,L+44,f); rest=np.array([.02,.47,.95]); g=np.array([0,LHN,z+HDH/2+.004+R*u]); a=math.radians(104)*u
    return g+(rest-g)*q,a*(1-q)+math.radians(58)*q
ax=lambda a: np.array([0,-math.cos(a),math.sin(a)])
def swing(shot):
    def h(f,Sm):
        g,a=hammer(shot,f); d=ax(a); n=np.array([0,math.sin(a),math.cos(a)]); fd=d*.55-n*.83; return {s:(g+d*t+n*.012+np.array([k*.021,0,0]),tuple(fd),(-k,0,0),1.) for s,k,t in(('l',1,.115),('r',-1,.025))}
    return h
EARS=(24,42); eo=lambda f: sm(*EARS,f)*(1-sm(H3+30,H3+54,f))
def ears(f,Sm): w=eo(f); return {s:(Sm+np.array([-.045,k*.115,.262]),(-.30,-k*.10,.95),(0,-k,0),w) for s,k in(('l',-1),('r',1))}
f0=lambda f,x,y:(0.,UP)
yw=lambda K_,a:(lambda f:(K_(f)[0]+a,)+tuple(K_(f)[1:]))      # the clips look 35 degrees aside: turn the head back
bump=lambda shot,f: sum(math.exp(-(f-h)/6.) for h in HITS[shot] if f>=h)
up_=lambda shot,f: hammer(shot,f)[1]/math.radians(104) if hammer(shot,f)[1]>0 else 0.
bob=lambda s,**q:dict(dict(clip='shrug2',start=lambda i:12+max(0,i)*.28,x=0,y=YB,stand=(0,YB),aim=-90,floor=f0,neck=.4,curl=(48,62,46),hold=swing(s)),**q)
luna=lambda **q:dict(dict(clip='scare2',start=lambda i:150+max(0,i)*.25,x=XL,y=.10,stand=(XL,.10),aim=184,floor=f0,neck=.4),**q)
TAKES=dict(
 H=dict(N=NS['H'],cast=dict(Bob=bob('H',lift=lambda f:-15+13*up_('H',f)+9*sm(112,136,f),keys=lambda f:(0,-10+6*up_('H',f)+10*sm(112,130,f),0)),Luna=luna(keys=lambda f:(56*sm(85,145,f),-6+2*sm(110,130,f),0)))),
 W=dict(N=NS['W'],cast=dict(Bob=bob('W',start=lambda i:12+max(0,i)*.25,lift=lambda f:-9+9*up_('W',f)+6*sm(H3+20,H3+44,f),keys=lambda f:(-20*sm(H3+6,H3+12,f)*(1-sm(H3+22,H3+32,f))+22*sm(H3+28,H3+40,f)*(1-sm(H3+66,H3+82,f)),-8+4*up_('W',f)+4*sm(60,100,f)+4*sm(H3+66,H3+86,f),0)),Luna=luna(hold=ears,lift=2,keys=lambda f:(60*sm(85,145,f)+36*sm(H3+70,H3+88,f),-8+6*sm(H3+50,H3+70,f),0)))))
for T_ in TAKES.values():
    for c in T_['cast'].values(): c['keys']=yw(c['keys'],33)
bn=((-1.2,-6.4,4.2),(.2,-.2,1.5),300)
SHOTS={s:dict(N=NS[s],who=['Bob','Luna'],bounce=bn) for s in TAKES}
def set_(G_):
    K=Kit(G_); shot=G_['shot']; K.park(); TT=range(K.F0,K.F0+K.T); fw=K.wood('split',(.78,.55,.31),(.93,.76,.52),axis=2,rough=.75); bk=K.mat('bark',(.115,.075,.05),rough=.95,bump=(32.,.8)); st=K.mat('steel',(.62,.63,.66),rough=.2,metal=1); ir=K.mat('iron',(.05,.055,.065),rough=.4,coat=.25); hw=K.wood('handle',(.50,.30,.14),(.72,.49,.27),axis=1,rough=.45); top_=K.wood('chop',(.50,.34,.19),(.70,.52,.33),axis=0,rough=.7); rd=K.mat('markred',(.72,.05,.03),rough=.4,coat=.3)
    K.lathe('block',[(0,0),(.40,0),(.415,.02),(.405,ZB*.5),(.41,ZB-.02),(.398,ZB)],bk,(0,0,0),80); K.lathe('blocktop',[(.398,ZB),(.385,ZB+.002),(0,ZB+.002)],top_,(0,0,0),80)
    rn=np.random.default_rng(4); nz,nc,ni=60,40,18; zz=np.linspace(0,LW,nz); a=np.linspace(-math.pi/2,math.pi/2,nc); k=np.hanning(7); k/=k.sum(); q_=RW/.72
    sm2=lambda M: np.apply_along_axis(lambda v:np.convolve(np.pad(v,3,'edge'),k,'valid'),0,np.apply_along_axis(lambda v:np.convolve(np.pad(v,3,'edge'),k,'valid'),1,M)); inner=(sm2(rn.normal(0,1,(nz,ni)))*.028+np.convolve(np.pad(rn.normal(0,1,nz),3,'edge'),k,'valid')[:,None]*.022)*q_; bark=sm2(rn.normal(0,1,(nz,nc)))*.045*q_; bark[:,0]=bark[:,-1]=0
    for s in(-1,1):      # outline of a half: bark side, then the split face (both halves share it)
        yi=np.linspace(1,-1,ni+2)[1:-1]; base=[]
        for i,z in enumerate(zz): R=RW+bark[i]*(1 if s>0 else .9); base.append(np.concatenate([np.stack([s*R*np.cos(a),R*np.sin(a),0*a+z],1),np.stack([inner[i]*np.minimum(1,(1-np.abs(yi))*4),yi*RW,0*yi+z],1)]))
        B=np.array(base); m=nc+ni; fr=[]
        for f in TT:
            P=B.copy(); d=depth(f)*WT/WH if shot=='W' else 0.; c=min(crack(d),LW) if d>1e-5 else 0.; t=theta(f) if shot=='W' else 0.
            if c>0 and f<=H3: x=np.clip((LW-zz)/c,0,1); P[:,:,0]+=s*(d/2*(1-1.5*x+.5*x**3))[:,None]
            if shot=='W' and f>H3: P[:,:,0]+=s*(d/2*max(0,1-t*3))*((zz/LW)[:,None])
            X=P[:,:,0]*s-RW; Z=P[:,:,2]; P[:,:,0]=s*(RW+X*math.cos(t)+Z*math.sin(t)); P[:,:,2]=-X*math.sin(t)+Z*math.cos(t)+ZB+.002+.014*sm(.6,1.5,t); fr.append(P.reshape(-1,3))
        F=[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j)[::1 if s>0 else -1] for i in range(nz-1) for j in range(m)]+[tuple(range(m))[::-1 if s>0 else 1],tuple((nz-1)*m+j for j in range(m))[::1 if s>0 else -1]]; o=K.mesh(f'half{s}',fr[0],F,fw); o.data.materials.append(bk); o.data.polygons.foreach_set('material_index',[1 if j<nc-1 else 0 for i in range(nz-1) for j in range(m)]+[0,0]); K.anim(o,fr)
    if shot=='W':
        V=[(x*WT/2*q,y*WY/2,z) for z,q in((0,.02),(WH-.010,.98),(WH,.80)) for x,y in((-1,-1),(1,-1),(1,1),(-1,1))]; w=K.mesh('wedge',V,[(3,2,1,0),(8,9,10,11)]+[(4*i+j,4*i+(j+1)%4,4*i+4+(j+1)%4,4*i+4+j) for i in(0,1) for j in range(4)],st,False)
        for f in TT: w.location=(0,0,wedge(f)); w.keyframe_insert('location',frame=f)
    hp=[(K.cyl('hhandle',.0165,LHN+.04,(0,0,0),hw,(math.pi/2,0,0),.005),(0,-LHN/2,0)),(K.box('hhead',(.105,.105,HDH-.05),(0,0,0),ir,.012),(0,-LHN,0))]+[(K.cyl(f'hface{s}',.050,.03,(0,0,0),st,bev=.006),(0,-LHN,s*(HDH/2-.014))) for s in(-1,1)]+[(K.cyl('hband',.0172,.03,(0,0,0),rd,(math.pi/2,0,0),.002),(0,-.19,0))]
    import mathutils as mu
    for f in TT:
        g,a_=hammer(shot,f); M=mu.Matrix.Translation(tuple(g))@mu.Matrix.Rotation(-a_,4,'X')
        for o,q in hp: b=mu.Matrix.Rotation(math.pi/2,4,'X') if o.name.startswith(('hhandle','hband')) else mu.Matrix(); X_=M@mu.Matrix.Translation(q)@b; o.rotation_mode='QUATERNION'; o.location=X_.to_translation(); o.rotation_quaternion=X_.to_quaternion(); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_quaternion',frame=f)
def faces(G_,shot):
    face,b=G_['face'],G_['blink']; w=lambda *a:list(a); N=NS[shot]; hp=lambda lo,hi: w(*[p for h in HITS[shot] for p in((h-30,lo),(h-8,hi),(h+4,hi),(h+14,lo))])
    if shot=='H':
        face('Bob',dict(mouthPress=hp(.2,.9),browDown=w((10,.2),(40,.8),(54,.5),(90,.9),(104,.4),(118,.0)),browInnerUp=w((106,.0),(124,1.),(N,1.)),jawOpen=w((108,.0),(122,.45),(136,.2),(N,.3)),mouthSmile=w((1,.3),(20,.1)),eyeBlink=b([20,52,104,130]))); face('Luna',dict(mouthSmile=w((1,.3),(100,.6),(N,.9)),browInnerUp=w((46,.1),(52,.7),(110,.5)),eyeBlink=b([30,47,97,136])))
    else:
        face('Bob',dict(mouthPress=w(*[p for h in HITS['W'] for p in((h-30,.2),(h-8,.9),(h+4,.9),(h+12,.1))]),browDown=w((10,.2),(40,.7),(64,.4),(92,.8),(114,.3),(144,.8),(H3+6,.0)),browInnerUp=w((H3,.0),(H3+12,1.),(N,.8)),eyeWide=w((H3,.0),(H3+8,1.),(H3+50,.4)),jawOpen=w((H3+2,.0),(H3+12,.6),(H3+50,.3),(N,.4)),mouthSmile=w((H3+14,.1),(H3+48,.9),(N,1.)),eyeBlink=b([22,56,108,160,206,246]))); face('Luna',dict(eyeSquint=w((30,.0),(44,.7),(H3+8,.5),(H3+24,.0)),browInnerUp=w((30,.2),(44,.9),(N,.7)),mouthSmile=w((1,.4),(44,.2),(H3+10,.3),(H3+40,1.),(N,1.)),mouthStretch=w((30,.0),(44,.5),(H3+10,.3),(H3+24,.0)),eyeWide=w((H3+4,.0),(H3+18,.7),(H3+60,.2)),jawOpen=w((H3+6,.0),(H3+20,.4),(N,.25)),eyeBlink=b([20,48,100,152,200,240,272])))
if __name__=='__main__': print('opening to split %.3f'%dmax,'sinks',[round(s,3) for s in SINK],'crack',[round(min(LW,crack(s*WT/WH)),2) for s in SINK],'flat at',next(i for i,t in enumerate(TH) if t>1.56)+H3,[(f,np.round(hammer('W',f)[0],2).tolist(),round(math.degrees(hammer('W',f)[1]))) for f in(0,30,40,47,48,54,70,99,151,152,200)])
