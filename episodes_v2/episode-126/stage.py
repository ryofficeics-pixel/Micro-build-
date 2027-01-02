"""Ep 126: a race down two slides with the same start and the same finish. Bob takes the straight one (the shortest way) and loses; he takes a very steep one and loses again; Luna's curve (a cycloid) wins both times.
Scenes: R (straight against curve), Q (steep against curve). The slides are worked out at 1 = 4 cm and made larger by QS. Units: people 1.7 tall; z 0 = floor."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,idle,smooth as sm,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; UP=np.array([0,0,1.]); NS=dict(R=215,Q=230); MB=.5; QS=.165; TZ=.77; RX=-.02; REL=66; SLOW=2.5*math.sqrt(QS*245/9.8); W,H=4.30,2.20; XL,ZE=-2.15,.40; G_=245.*5/7; RM=.15; EX=.42; YS=dict(R=dict(straight=-.43,curve=.43),Q=dict(steep=-.43,curve=.43))      # size factor; table; let go; time slowed 2.5 times at the real size
def cycloid():      # through (0,0) and (W,-H), flat or rising at the end as it comes
    a,b=.5,2*math.pi-.01
    for _ in range(80): m=(a+b)/2; a,b=(m,b) if (m-math.sin(m))/(1-math.cos(m))<W/H else (a,m)
    t=np.linspace(0,a,400); r=H/(1-math.cos(a)); return np.c_[r*(t-np.sin(t)),-r*(1-np.cos(t))]
def steep():      # nearly straight down, a round corner, then flat
    r=.75; x0=.30; t=np.linspace(0,1,120)[:,None]; A=np.array([[0.,0.]]); B=np.array([[x0,-H+r]]); q=np.linspace(math.pi,1.5*math.pi,120); C=np.c_[x0+r+r*np.cos(q),-H+r+r*np.sin(q)]; return np.r_[A+(B-A)*t,C[1:],np.c_[np.linspace(x0+r,W,120)[1:],np.full(119,-H)]]
def dense(P):
    d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; s=np.linspace(0,d[-1],900); return np.c_[np.interp(s,d,P[:,0]),np.interp(s,d,P[:,1])],s
T0=np.c_[np.linspace(0,W,200),-H*np.linspace(0,1,200)]; TR={k:dense(p) for k,p in(('straight',T0),('steep',steep()),('curve',cycloid()))}
def run(P,s):      # time to reach every point, from energy; first bit from the slope
    d=np.maximum(-P[:,1],1e-9); v=np.sqrt(2*G_*d); i0=6; a=G_*(-P[i0,1])/s[i0]; t=np.zeros(len(s)); t[:i0+1]=np.sqrt(2*s[:i0+1]/a); t[i0+1:]=t[i0]+np.cumsum(2*np.diff(s)[i0:]/(v[i0+1:]+v[i0:-1])); return t
TI={k:run(*TR[k]) for k in TR}; TE={k:TI[k][-1] for k in TR}
def ball(k,f):
    """distance rolled along the slide, then on the flat end until the stop"""
    t=max(0,(f-REL)/30/SLOW); P,s=TR[k]
    if t<TE[k]: return float(np.interp(t,TI[k],s))
    v=math.sqrt(2*G_*H); return float(s[-1]+min(EX,(t-TE[k])*v))
ATE={k:round(REL+v*30*SLOW) for k,v in TE.items()}      # frame at the finish
def where(k,y,f):      # middle of the ball in the room
    P,s=TR[k]; L=np.r_[P,np.c_[W+np.linspace(.01,EX+.02,20),np.full(20,-H)]]; sl=np.r_[0,np.cumsum(np.linalg.norm(np.diff(L,axis=0),axis=1))]; e=ball(k,f); a=lambda q:np.array([np.interp(q,sl,L[:,0]),np.interp(q,sl,L[:,1])]); p=a(e); t=a(min(e+.02,sl[-1]))-a(max(0,e-.02)); t/=np.linalg.norm(t); c=p+np.array([-t[1],t[0]])*(RM+.008); return np.array([RX+QS*(XL+c[0]),QS*y,TZ+QS*(ZE+H+c[1])])
BR,BL=where('straight',-.43,0),where('curve',.43,0)
def bob_h(shot):
    c=where('straight' if shot=='R' else 'steep',-.43,0)
    def h(f,Sm): u=sm(8,34,f); g=sm(REL-3,REL+5,f); w=1-sm(REL+8,REL+36,f); return {'l':(c+[-.035-.05*g-.05*(1-u),.055+.03*g,.060+.07*g+.05*(1-u)],(.52,-.66,-.54),(.35,-.40,-.85),u*w)}
    return h
def luna_h(f,Sm): u=sm(8,34,f); g=sm(REL-3,REL+5,f); w=1-sm(REL+8,REL+36,f); return {'r':(BL+[.022+.03*g,.055+.04*g,.062+.08*g+.05*(1-u)],(-.25,-.75,-.60),(-.10,-.60,-.80),u*w)}
f0=lambda f,x,y:(0.,UP)
yw=lambda K_,a:(lambda f:(K_(f)[0]+a,)+tuple(K_(f)[1:]))      # the clips look 35 degrees aside: turn the head back
go=lambda f:sm(REL,ATE['curve']+4,f)
def kb(shot): e=max(ATE['straight' if shot=='R' else 'steep'],ATE['curve']); return lambda f:(-4+20*go(f)-8*sm(e+18,e+34,f),-10+4*sm(60,100,f)-3*go(f)+12*sm(e+10,e+28,f),0)
kl=lambda f:(60*sm(85,145,f)-16+24*go(f)-26*sm(ATE['curve']+26,ATE['curve']+42,f),-6-7*go(f)+9*sm(ATE['curve']+12,ATE['curve']+28,f),0)
bob=lambda s:dict(clip='shrug2',start=lambda i:12+max(0,i)*.25,floor=f0,neck=.4,curl=(24,32,24),x=-.64,y=.30,stand=(-.64,.30),aim=-64,lift=lambda f:-3*sm(8,34,f)*(1-sm(REL+8,REL+36,f)),hold=bob_h(s),keys=kb(s))
luna=lambda s:dict(clip='scare2',start=idle(.24),floor=f0,neck=.4,curl=(24,32,24),x=-.10,y=.36,stand=(-.10,.36),aim=-98,lift=0,hold=luna_h,keys=kl)
TAKES={s:dict(N=NS[s],cast=dict(Bob=bob(s),Luna=luna(s))) for s in NS}
for T_ in TAKES.values():
    for c in T_['cast'].values(): c['keys']=yw(c['keys'],33)
bn=((-1.2,-6.4,4.2),(0,-.2,1.5),300)
SHOTS={s:dict(N=NS[s],who=['Bob','Luna'],bounce=bn) for s in TAKES}
def set_(G):
    K=Kit(G); shot=G['shot']; K.park(); TT=range(K.F0,K.F0+K.T); root=K.bpy.data.objects.new('slideroot',None); K.col.objects.link(root); root.scale=(QS,)*3; root.location=(RX,0,TZ+.0003); had=set(K.bpy.data.objects)
    wd=K.wood('stand',(.40,.22,.10),(.62,.40,.21),axis=0,rough=.5); wz=K.wood('postw',(.40,.22,.10),(.62,.40,.21),axis=2,rough=.5); wh=K.mat('white',(.86,.86,.83),rough=.35,coat=.3)
    col=dict(steep=((.93,.58,.04),),curve=((.75,.04,.03),),straight=((.04,.22,.62),)); K.box('base',(5.1,1.75,.12),(.12,0,.06),wd,.03); K.box('finish',(.12,1.65,.012),(XL+W,0,.127),wh,0)
    sp=lambda r:[(r*math.sin(q),-r*math.cos(q)) for q in np.linspace(0,math.pi,48)]
    sec=[(-.23,.17),(-.175,.17),(-.135,.05),(-.06,.008),(.06,.008),(.135,.05),(.175,.17),(.23,.17),(.23,-.045),(-.23,-.045)]; n=len(sec)
    for k,y in YS[shot].items():
        P,s=TR[k]; m=K.mat('sl'+k,col[k][0],rough=.28,coat=.5); Q=np.r_[P[::9],P[-1:],np.c_[np.linspace(W,W+EX+RM,8)[1:],np.full(7,-H)]]; d=np.gradient(Q,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]; nn=np.c_[-d[:,1],d[:,0]]; V=[(XL+q[0]+u[0]*h,y+a,ZE+H+q[1]+u[1]*h) for q,u in zip(Q,nn) for a,h in sec]; c=len(Q)
        K.mesh('slide'+k,V,[(n*i+j,n*i+(j+1)%n,n*(i+1)+(j+1)%n,n*(i+1)+j) for i in range(c-1) for j in range(n)]+[tuple(range(n))[::-1],tuple((c-1)*n+j for j in range(n))],m,False)
        for i,u in enumerate((.02,.33,.66,.985)):
            x=u*W; z=ZE+H+float(np.interp(x,P[:,0],P[:,1])) if k!='steep' or i else ZE+H-.12; K.box(f'leg{k}{i}',(.10,.12,z-.10),(XL+x,y,.10+(z-.10)/2),wz,.015)
        K.box('end'+k,(.08,.46,.34),(XL+W+EX+RM+.05,y,ZE+.12),wz,.015); B=[K.lathe('ball'+k,sp(RM),wh,(0,0,0),56),K.lathe('ring'+k,[(RM*math.cos(q)+.0015,RM*math.sin(q)) for q in np.linspace(-.34,.34,9)],m,(0,0,0),56)]
        L=np.r_[P,np.c_[W+np.linspace(.01,EX+.02,20),np.full(20,-H)]]; sl=np.r_[0,np.cumsum(np.linalg.norm(np.diff(L,axis=0),axis=1))]
        for f in TT:
            e=ball(k,f); a=lambda q:np.array([np.interp(q,sl,L[:,0]),np.interp(q,sl,L[:,1])]); p=a(e); t=a(min(e+.02,sl[-1]))-a(max(0,e-.02)); t/=np.linalg.norm(t); c_=p+np.array([-t[1],t[0]])*(RM+.008)
            for o in B: o.location=(XL+c_[0],y,ZE+H+c_[1]); o.rotation_euler=(.5,e/RM,0); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
    for o in set(K.bpy.data.objects)-had:
        if o.parent is None: o.parent=root
    tp=K.wood('tablew',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); tl=K.wood('tablel',(.45,.27,.13),(.70,.48,.27),axis=2,rough=.5)
    K.box('tab',(1.20,.42,.04),(.05,-.03,TZ-.02),tp,.006); K.box('apron',(1.10,.02,.07),(.05,-.21,TZ-.075),tp,.003); [K.box(f'tleg{sx}{sy}',(.05,.05,TZ-.04),(.05+sx*.55,-.03+sy*.16,(TZ-.04)/2),tl,.006) for sx in(-1,1) for sy in(-1,1)]
def faces(G,shot):
    face,b=G['face'],G['blink']; w=lambda *a:list(a); N=NS[shot]; a=ATE['curve']; z=ATE['straight' if shot=='R' else 'steep']
    face('Bob',dict(mouthSmile=w((1,.7 if shot=='R' else .3),(REL,.6),(a,.3),(z+4,.0)),mouthFrown=w((z,.0),(z+22,.8),(N,.7)),browInnerUp=w((REL,.1),(a,.7),(z+14,1.),(N,.9)),eyeWide=w((REL,.1),(a-6,.8),(z+20,.3)),jawOpen=w((a-8,.0),(a+6,.5),(z+20,.2)),eyeBlink=b([20,REL-10,a+10,z+30,z+66]))); face('Luna',dict(mouthSmile=w((1,.5),(REL,.5),(a,.7),(a+12,1.),(N,1.)),browInnerUp=w((REL,.2),(a,.6),(N,.5)),eyeWide=w((REL,.1),(a,.6),(a+30,.1)),jawOpen=w((a-2,.0),(a+10,.45),(a+40,.15)),eyeBlink=b([26,REL+20,a+26,a+62])))
if __name__=='__main__': print({k:(round(v*math.sqrt(QS*245/9.8),3),'s, at frame',ATE[k]) for k,v in TE.items()},'curve is %.0f %% faster than straight'%(100*(1-TE['curve']/TE['straight'])),'balls at the start',BR.round(2),BL.round(2),'at the end',where('curve',.43,200).round(2))
