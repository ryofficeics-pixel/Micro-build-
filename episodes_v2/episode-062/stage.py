"""Ep 62: Bob hugs a can and squeezes with all he has: not a dent. Luna hangs a hot can full of steam over a bowl of cold water, upside down, and cranks it down. The steam turns back to water, almost nothing is left inside to push back, and the air outside crushes the can. Bob covers his head, then looks at his own hands.
Scenes: P (Bob squeezes), C (the winch and the crunch). Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); sys.path.insert(0,'episodes_v2/episode-062'); from props import Kit,smooth as sm,glassware,liquid,gantry; import crush
BOOKS=[]; DESK_Z=0.; TOP=0.; UP=np.array([0,0,1.]); NS=dict(P=150,C=250); FLR=.14; RG,HG=1.28,.80; LW=.44; Z0=FLR+.02; F0_,F1,FC=8,92,116      # the crank starts, the can stands in the bowl, the crunch begins
R=crush.R; LIFT=2.3; RD=.14; XW,ZW,RC=1.72,1.12,.12      # drum radius; crank axle and arm
e_=lambda u:(lambda u:u*u*(3-2*u))(min(1,max(0,u)))
left=lambda f:1-.58*e_((f-FC)/20)      # share of the can the steam still fills: it condenses in about a tenth of a second (shown slowly)
def sim():
    p=os.environ.get('MB_V2_WORK','/tmp')+'/v4/ep062/can.npy'
    if not os.path.exists(p): np.save(p,crush.run(range(FC-4,FC+46),left).astype(np.float32))
    return np.load(p)
drop=lambda f:LIFT*(1-sm(F0_,F1,f))
turn=lambda f:-(LIFT-drop(f))/RD      # how far the crank has turned
def pin(f): a=turn(f)+2.4; return np.array([XW+RC*math.cos(a),0,ZW+RC*math.sin(a)])
f0=lambda f,x,y:(0.,UP); XB,XL=-1.27,2.17; PU=[(14,52),(62,112)]      # Bob's two squeezes
def press(f): return max(sm(a,a+12,f)*(1-sm(b-6,b,f)) for a,b in PU)
def squeeze(f,Sm):
    p=press(f); w=sm(2,12,f)*(1-sm(114,130,f)); g=.06*(1-p); j=.006*p*math.sin(f*1.1); return {s:(np.array([-(R+.01+g)*math.cos(.46),k*(R+.01+g)*math.sin(.46),1.24+j]),(.25,-k*.15,.95),(math.cos(.46),-k*math.sin(.46),0),w) for s,k in(('l',1),('r',-1))}
def crank(f,Sm):
    c=pin(f); w=1-sm(F1+8,F1+30,f); return {s:(c+np.array([0,k*.24,.03]),(-.92,0,.25),(-.2,0,-1),w) for s,k in(('l',-1),('r',1))}
def cover(f,Sm):      # both hands fly to the helmet, come down again and are looked at
    u=sm(FC+3,FC+11,f)*(1-sm(FC+50,FC+68,f)); v=sm(FC+66,FC+82,f)*(1-sm(246,262,f)); w=max(u,v)
    if w<=0: return {}
    return {s:((Sm+np.array([.10,k*.19,.50]),(-.35,-k*.45,.8),(0,-k,-.25),w) if u>=v else (Sm+np.array([.40,k*.13,-.10]),(.75,-k*.1,.45),(.3,0,-1.),w)) for s,k in(('l',1),('r',-1))}
yw=lambda K_,a:(lambda f:(K_(f)[0]+a,)+tuple(K_(f)[1:]))      # the clips look 35 degrees aside: turn the head back
TAKES=dict(
 P=dict(N=NS['P'],cast=dict(Bob=dict(clip='shrug2',start=lambda i:12+max(0,i)*.3,x=XB,y=0,stand=(XB,0),aim=0,floor=f0,neck=.4,hold=squeeze,lift=lambda f:-6*sm(2,12,f)-10*press(f)+8*sm(114,130,f),keys=lambda f:(-8*math.sin(f*.9)*press(f)*.3-50*sm(118,136,f),10*press(f)-8*sm(118,136,f),0)),
                            Luna=dict(clip='scare2',start=lambda i:150+max(0,i)*.3,x=1.62,y=-.25,stand=(1.62,-.25),aim=188,floor=f0,neck=.4,keys=lambda f:(56*sm(70,125,f),-9+6*sm(116,136,f),0)))),
 C=dict(N=NS['C'],cast=dict(Luna=dict(clip='scare2',start=lambda i:150+max(0,i)*.25,x=XL,y=0,stand=(XL,0),aim=180,floor=f0,neck=.4,curl=(56,70,40),hold=crank,lift=lambda f:-10*(1-sm(F1+8,F1+30,f)),keys=lambda f:(60*sm(85,145,f),-4-6*sm(F0_,30,f)*(1-sm(60,F1,f)),0)),
                            Bob=dict(clip='shrug2',start=lambda i:12+max(0,i)*.25,x=-1.86,y=-.1,stand=(-1.86,-.1),aim=0,floor=f0,neck=.4,hold=cover,lift=lambda f:13*sm(FC+2,FC+11,f)*(1-sm(FC+50,FC+70,f)),keys=lambda f:(0-34*sm(FC+70,FC+86,f)*(1-sm(232,246,f)),-16*(1-sm(40,F1,f))+2+8*sm(FC+3,FC+12,f)*(1-sm(FC+30,FC+50,f))+22*sm(FC+70,FC+86,f),0)))))
for T_ in TAKES.values():
    for c in T_['cast'].values(): c['keys']=yw(c['keys'],33)
bn=((-1.2,-6.4,4.2),(0,-.2,1.8),300)
SHOTS={s:dict(N=NS[s],who=['Bob','Luna'],bounce=bn) for s in TAKES}
def set_(G):
    K=Kit(G); shot=G['shot']; K.park(); TT=range(K.F0,K.F0+K.T); NA,NZ=crush.NA,crush.NZ
    al=K.mat('alu',(.80,.80,.82),rough=.24,metal=1); pt=K.mat('paint',(.72,.06,.05),rough=.22,metal=.55,coat=.6); wh=K.mat('paintw',(.90,.89,.86),rough=.25,metal=.25,coat=.6)
    def can(fr,lid):      # fr: the wall net per frame, plus the end that is on top
        R_=NZ+6; F=[(i*NA+j,i*NA+(j+1)%NA,(i+1)*NA+(j+1)%NA,(i+1)*NA+j) for i in range(R_-1) for j in range(NA)]; o=K.mesh('can',fr[0],F,al); o.data.materials.append(pt); o.data.materials.append(wh); idx=[(2 if 19<=i<27 else 1) if 3<=i<NZ-4 else 0 for i in range(R_-1) for j in range(NA)]; o.data.polygons.foreach_set('material_index',idx); K.anim(o,fr) if len(fr)>1 else None; m=o.modifiers.new('ss','SUBSURF'); m.levels=0; m.render_levels=1
    def full(X,hollow):
        r=X[-1]; c=r.mean(0); n=np.cross(r[NA//4]-c,r[NA//2]-c); n/=np.linalg.norm(n); n*=np.sign(n[2]) or 1; L=[X.reshape(-1,3)]
        for s,d in hollow: L.append(c+(r-c)*s+n*d)
        return np.concatenate(L)
    if shot=='P':      # a can the right way up, with its ring
        can([full(crush.rest()+[0,0,.02],((.97,.03),(.93,.02),(.90,-.07),(.60,-.075),(.30,-.075),(.01,-.075)))],True)
        t=crush.H+.02-.055; K.box('tab',(.16,.34,.025),(0,.10,t+.03),al,.01); K.cyl('rivet',.045,.05,(0,0,t+.02),al); return
    S=sim(); rip=lambda f,r,q:sum(a*math.exp(-max(0,f-t)/22)*math.sin(6*r-.5*(f-t))*min(1,(f-t)/4) for t,a in((F1-14,.014),(FC+4,.028)) if f>t)
    glassware(K,'dish',(0,0,0),RG,HG); liquid(K,'water',(0,0,0),RG,HG,lambda f:LW-.05*e_((f-FC)/24)+.03*e_((f-F1+24)/20),K.mat('water',(.72,.90,.97),rough=0,trans=1,ior=1.333),wave=rip)
    can([full(S[min(max(0,f-(FC-4)),len(S)-1)].astype(float)+[0,0,Z0+drop(f)],((.93,.035),(.86,.0),(.80,-.07),(.55,-.17),(.25,-.215),(.01,-.225))) for f in TT],False)
    # tongs on the rope: they let go when the can stands
    st=K.mat('steel',(.72,.72,.74),rough=.22,metal=1); rb=K.mat('pad',(.10,.10,.11),rough=.7); op=lambda f:.20*e_((f-F1-6)/10); parts=[]
    for s in(-1,1): parts+=[(K.box('pad%d'%(s>0),(.10,.50,.34),(0,0,0),rb,.03),s*(R+.052),2.35,s),(K.box('arm%d'%(s>0),(.07,.22,1.05),(0,0,0),st,.02),s*(R+.13),2.86,s)]
    parts+=[(K.box('fork',(2.45,.24,.10),(0,0,0),st,.02),0,3.40,0),(K.cyl('eye',.09,.16,(0,0,0),st),0,3.52,0)]
    for q,x,z,s in parts:
        for f in TT: q.location=(x+s*op(f),0,z+Z0+drop(f)); q.keyframe_insert('location',frame=f)
    zb=6.9; rp=K.mat('rope',(.62,.48,.30),rough=.9,bump=(60.,.4)); gantry(K,-.6,2.6,zb,2.75)
    K.tube('ropea',np.array([[(0,0,3.56+Z0+drop(f)+u*(zb-.25-(3.56+Z0+drop(f)))) for u in np.linspace(0,1,8)] for f in TT]),.028,rp); K.tube('ropeb',np.array([(XW-RD,0,ZW+u*(zb-.25-ZW)) for u in np.linspace(0,1,8)]),.028,rp)
    for n,x in(('pua',.0),('pub',XW-RD)): K.cyl(n,.13,.10,(x,0,zb-.20),st,(math.pi/2,0,0))
    # winch: two posts, a drum with the rope round it, a crank on each side joined by one bar
    wd=K.wood('wpost',(.45,.27,.13),(.70,.48,.27),axis=2,rough=.5)
    for s in(-1,1): K.box(f'wp{s}',(.13,.07,ZW+.10),(XW,s*.145,(ZW+.10)/2),wd,.015)
    K.box('wfoot',(.95,.52,.09),(XW-.12,0,.045),wd,.02); dr=K.cyl('drum',RD-.01,.20,(0,0,0),rp,(0,0,0),.02,40); ax=K.cyl('axle',.030,.46,(0,0,0),st,(0,0,0),.008,24); arms=[K.box(f'carm{s}',(RC+.08,.035,.07),(0,0,0),st,.012) for s in(-1,1)]; gr=[K.cyl(f'grip{s}',.034,.20,(0,0,0),wd,(0,0,0),.01,24) for s in(-1,1)]
    for f in TT:
        a=turn(f)+2.4; c=pin(f)
        for o in(dr,ax): o.location=(XW,0,ZW); o.rotation_euler=(math.pi/2,-a,0)
        for s,o,g in zip((-1,1),arms,gr): o.location=(XW+RC/2*math.cos(a),s*.225,ZW+RC/2*math.sin(a)); o.rotation_euler=(0,-a,0); g.location=(c[0],s*.33,c[2]); g.rotation_euler=(math.pi/2,0,0)
        for o in(dr,ax,*arms,*gr): o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
def faces(G,shot):
    face,b=G['face'],G['blink']; w=lambda *a:list(a); N=NS[shot]
    if shot=='P':
        face('Bob',dict(mouthPress=w((10,.1),(28,.9),(46,.9),(56,.2),(76,1.),(104,1.),(116,.1)),browDown=w((10,.1),(28,.9),(46,.9),(56,.3),(76,1.),(104,1.),(116,.1)),eyeSquint=w((12,.0),(28,.7),(52,.2),(76,.9),(104,.9),(114,.0)),jawOpen=w((108,.0),(122,.45),(N,.35)),browInnerUp=w((110,.0),(126,1.),(N,1.)),mouthFrown=w((112,.0),(130,.6),(N,.6)),eyeBlink=b([8,56,114,138]))); face('Luna',dict(mouthSmile=w((1,.3),(60,.6),(N,1.)),browInnerUp=w((60,.1),(110,.6)),eyeBlink=b([30,78,126])))
    else:
        face('Luna',dict(mouthPress=w((1,.3),(40,.5),(F1,.1)),browInnerUp=w((F1,.1),(FC+12,1.),(N,.5)),eyeWide=w((FC,.0),(FC+10,.9),(FC+50,.3)),jawOpen=w((FC,.0),(FC+12,.45),(FC+40,.15)),mouthSmile=w((1,.3),(FC+6,.2),(FC+44,1.),(N,1.)),eyeBlink=b([26,70,FC-6,170,216])))
        face('Bob',dict(browInnerUp=w((1,.3),(FC,.5),(FC+9,1.),(N,.8)),eyeWide=w((40,.1),(FC,.4),(FC+9,1.),(FC+50,.5),(N,.5)),eyeBlink=b([20,64,FC-4,172,206,238]),jawOpen=w((FC,.05),(FC+9,.75),(FC+36,.5),(FC+70,.15),(N,.2)),mouthSmile=w((FC+80,.0),(FC+108,.9),(N,1.))))
if __name__=='__main__':
    S=sim(); print(S.shape,'space inside',[round(crush.vol(S[i])/crush.vol(S[0]),2) for i in range(0,50,7)]); r=np.hypot(S[...,0],S[...,1]); print('widest',r.max().round(2),'turns',round(-turn(200)/2/math.pi,1),'top at the end',S[-1,-1,:,2].mean().round(2))
