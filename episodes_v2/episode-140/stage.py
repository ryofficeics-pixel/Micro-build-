"""Ep 140: a trebuchet (castle thrower) on a table. Luna pulls the pin with two weight blocks on the beam: the ball just plops down. Then with one block more: the ball sails over to Bob, right into his bucket. The throw is solved (hinged weight, beam, sling, ball sliding on its trough).
Scenes: A (two blocks), B (three). The machine is worked out in its own units and made larger by Q. Units: people 1.7 tall; z 0 = floor."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,idle,smooth as sm,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; UP=np.array([0,0,1.]); NS=dict(A=200,B=250); REL=60; Q=.27; TZ=.60; YT=-.06; X0=-.10; SLOW=2.6; G_=9.8/Q; XP,ZP=-1.45,1.72; A,B,HG,SL=.46,1.72,.42,1.22; MB=.5; MB_=2.8; MBEAM=3.5; RB=.14; Z0=.14+RB; YB=0.; WEIGHT=dict(A=26.,B=39.)      # pivot; short and long arm, weight hanger, sling; masses; ball radius; trough height
OPEN=dict(A=math.radians(25),B=math.radians(55))      # the sling lets go when the ball flies at this angle above level
def geo(q):
    t,p,s=q; E=np.array([math.cos(t),math.sin(t)]); tipL=-B*E; tipS=A*E; w=tipS+HG*np.array([math.sin(p),-math.cos(p)]); b=tipL+SL*np.array([math.cos(s),math.sin(s)]); return w,b      # t: angle of the beam (short arm towards the target), p: hanger from straight down, s: direction of the sling from the long tip
def jac(q):
    t,p,s=q; n=np.array([-math.sin(t),math.cos(t)]); Jw=np.zeros((2,3)); Jw[:,0]=A*n; Jw[:,1]=HG*np.array([math.cos(p),math.sin(p)]); Jb=np.zeros((2,3)); Jb[:,0]=-B*n; Jb[:,2]=SL*np.array([-math.sin(s),math.cos(s)]); return Jw,Jb
def acc(q,v,slide):
    Jw,Jb=jac(q); t,p,s=q; e=np.array([math.cos(t),math.sin(t)]); aw=-A*e*v[0]**2+HG*np.array([-math.sin(p),math.cos(p)])*v[1]**2; ab=B*e*v[0]**2-SL*np.array([math.cos(s),math.sin(s)])*v[2]**2; I=MBEAM*((A+B)**2/12+((B-A)/2)**2); M=MW*Jw.T@Jw+MB_*Jb.T@Jb; M[0,0]+=I; g=np.array([0,-G_]); f=MW*Jw.T@(g-aw)+MB_*Jb.T@(g-ab); f[0]+=MBEAM*G_*(B-A)/2*math.cos(t); f[1]-=6.*v[1]
    if not slide: return np.linalg.solve(M,f),0.
    c=Jb[1]; K_=np.zeros((4,4)); K_[:3,:3]=M; K_[:3,3]=-c; K_[3,:3]=c; r=np.r_[f,-ab[1]]; x=np.linalg.solve(K_,r); return x[:3],x[3]
def solve(shot):
    global MW; MW=WEIGHT[shot]
    zt=Z0-ZP; t0=math.asin(min(.98,(ZP-.42)/B)); tip=-B*np.array([math.cos(t0),math.sin(t0)]); s0=math.asin((zt-tip[1])/SL); q=np.array([t0,0.,s0]); v=np.zeros(3); sl=True; h=1/30/SLOW/200; O=[]; fly=None; k=0
    while len(O)<NS[shot]+8-REL:
        if k%200==0: w,b=geo(q); O.append((q.copy(),b.copy() if fly is None else None))
        k+=1; a,Nf=acc(q,v,sl) if fly is None else acc2(q,v)
        if sl and Nf<0: sl=False
        v=v+a*h; q=q+v*h
        if fly is None and not sl:
            vb=jac(q)[1]@v
            if vb[0]>0 and math.atan2(vb[1],vb[0])<OPEN[shot] and geo(q)[1][1]>0: fly=(k/200,geo(q)[1].copy(),vb.copy())
    return O,fly,t0
def acc2(q,v):      # after the release: beam and weight only, the empty sling trails
    Jw,_=jac(q); t,p,s=q; e=np.array([math.cos(t),math.sin(t)]); aw=-A*e*v[0]**2+HG*np.array([-math.sin(p),math.cos(p)])*v[1]**2; I=MBEAM*((A+B)**2/12+((B-A)/2)**2); J=Jw[:,:2]; M=MW*J.T@J; M[0,0]+=I; f=MW*J.T@(np.array([0,-G_])-aw); f[0]+=MBEAM*G_*(B-A)/2*math.cos(t)-40*v[0]; f[1]-=30.*v[1]; a=np.linalg.solve(M,f); ds=((-math.pi/2-s+math.pi)%(2*math.pi))-math.pi; return np.r_[a,260*ds-14*v[2]],0.
RUN={s_:solve(s_) for s_ in NS}; TH0=RUN['A'][2]; FL={s_:REL+r[1][0] for s_,r in RUN.items()}; st=lambda shot,f:RUN[shot][0][min(max(0,int(f-REL)),len(RUN[shot][0])-1)][0]; g_=G_/(30*SLOW)**2; vf={s_:r[1][2]/(30*SLOW) for s_,r in RUN.items()}
def free(shot,f): t=f-FL[shot]; p=RUN[shot][1][1]; v=vf[shot]; return np.array([XP+p[0]+v[0]*t,ZP+p[1]+v[1]*t-.5*g_*t*t])
W=lambda p,y=0.:np.array([X0+Q*p[0],YT+Q*y,TZ+.0004+Q*p[1]])      # from machine units to the room
HITA=next(f for f in np.arange(FL['A'],NS['A'],.05) if free('A',f)[1]<=RB)
RIMZ=(1.02-TZ)/Q; HITB=next(f for f in np.arange(FL['B']+6,NS['B'],.05) if free('B',f)[1]<=RIMZ and vf['B'][1]-g_*(f-FL['B'])<0); BK=W(free('B',HITB)); RK,HK=.105,.19      # bucket: where its mouth waits; radius, height
def dip(f): t=f-HITB; return 0. if t<4 else -.030*sm(4,9,f-HITB)*math.exp(-(t-4)/16)*math.cos((t-4)*.22)      # the bucket gives a little as the ball lands
def bucket(f): return BK+[0,0,dip(f)+.004*math.sin(f*.11)-.10*sm(HITB+30,HITB+52,f)]+np.array([.05,0,0])*sm(HITB+30,HITB+52,f)      # middle of the mouth
BIN=[]
def inside(f):      # the ball in the bucket: falls to the bottom, two small hops
    t=f-HITB; g=g_*Q; v0=-(vf['B'][1]-g_*(HITB-FL['B']))*Q; bot=HK-.012-RB*Q; tl=(-v0+math.sqrt(v0*v0+2*g*bot))/g
    if t<tl: d=v0*t+.5*g*t*t
    else:
        u=t-tl; v=.34*(v0+g*tl); d=bot
        for _ in range(3):
            T=2*v/g
            if u<T: d=bot-(v*u-.5*g*u*u); break
            u-=T; v*=.34
    return np.array([(RK-.02-RB*Q)*(1-math.exp(-t/14))*.55,0,-d])
def ball(shot,f):      # in the room
    if f<FL[shot]: b=RUN[shot][0][int(max(0,f-REL))][1]; return W([XP+b[0],ZP+b[1]])
    if shot=='A':
        if f<HITA: return W(free('A',f))
        p=free('A',HITA); t=f-HITA; v=vf['A'][0]; vz=-.42*(vf['A'][1]-g_*(HITA-FL['A'])); h=0.
        for _ in range(3):
            T=2*vz/g_
            if t<T: h=vz*t-.5*g_*t*t; break
            t-=T; vz*=.42
        return W([p[0]+.55*v*26*(1-math.exp(-(f-HITA)/26)),RB+h])
    return W(free('B',f)) if f<HITB else bucket(f)+inside(f)
CT=W([XP-B*math.cos(TH0)+.18*math.cos(TH0),ZP-B*math.sin(TH0)+.18*math.sin(TH0)+.10],.02)      # the catch over the long arm
pull=lambda f:.10*sm(REL-7,REL,f)
def luna_h(f,Sm): return {'r':(CT+[0,.115+pull(f),.026],(.10,-.97,-.20),(0,-.12,-1.),sm(6,34,f)*(1-sm(REL+24,REL+48,f)))}
BP=(float(BK[0])+.36,.02)
def bob_h(shot):
    def h(f,Sm): c=bucket(f) if shot=='B' else BK+[0,0,.004*math.sin(f*.11)-.12*sm(HITA+10,HITA+34,f)]; return {k:(c+[.0,d*(RK+.012),-.075],(-.86,-d*.18,.10),(0,-d,0),1.) for k,d in(('l',-1),('r',1))}
    return h
f0=lambda f,x,y:(0.,UP)
yw=lambda K_,a:(lambda f:(K_(f)[0]+a,)+tuple(K_(f)[1:]))      # the clips look 35 degrees aside: turn the head back
bob=lambda **q:dict(dict(clip='shrug2',start=lambda i:12+max(0,i)*.23,floor=f0,neck=.4,curl=(22,28,20),x=BP[0],y=BP[1],stand=BP,aim=188),**q)
luna=lambda **q:dict(dict(clip='scare2',start=idle(.22),floor=f0,neck=.4,curl=(40,52,34),x=-.66,y=.40,stand=(-.66,.40),aim=-84,hold=luna_h),**q)
TAKES=dict(
 A=dict(N=NS['A'],cast=dict(Luna=luna(lift=lambda f:-3*sm(8,34,f)*(1-sm(REL+24,REL+48,f)),keys=lambda f:(60*sm(85,145,f)+2+20*sm(REL+4,REL+20,f),-10+5*sm(REL+4,REL+20,f),0)),Bob=bob(hold=bob_h('A'),keys=lambda f:(6+30*sm(HITA+12,HITA+28,f),-4+4*sm(60,100,f)-5*sm(HITA-6,HITA+6,f),0)))),
 B=dict(N=NS['B'],cast=dict(Luna=luna(lift=lambda f:-3*sm(8,34,f)*(1-sm(REL+24,REL+48,f)),keys=lambda f:(60*sm(85,145,f)+2+22*sm(REL+4,REL+24,f),-10+12*sm(REL+4,REL+24,f)-4*sm(HITB-4,HITB+10,f),0)),Bob=bob(hold=bob_h('B'),keys=lambda f:(6+34*sm(HITB+34,HITB+52,f),-4+4*sm(60,100,f)+8*sm(FL['B'],FL['B']+10,f)*(1-sm(HITB-8,HITB+6,f))-9*sm(HITB-8,HITB+6,f)*(1-sm(HITB+30,HITB+46,f)),0)))))
for T_ in TAKES.values():
    for c in T_['cast'].values(): c['keys']=yw(c['keys'],33)
bn=((-1.2,-6.4,4.2),(0,-.2,1.5),300)
SHOTS={s_:dict(N=NS[s_],who=['Bob','Luna'],bounce=bn) for s_ in TAKES}
def set_(G):
    K=Kit(G); shot=G['shot']; K.park(); TT=range(K.F0,K.F0+K.T); root=K.bpy.data.objects.new('mroot',None); K.col.objects.link(root); root.scale=(Q,)*3; root.location=(X0,YT,TZ+.0004); had=set(K.bpy.data.objects); pst=st; fl=FL[shot]
    wd=K.wood('frame',(.42,.24,.11),(.66,.44,.23),axis=0,rough=.5); wz=K.wood('framez',(.42,.24,.11),(.66,.44,.23),axis=2,rough=.5); wb=K.wood('beamw',(.55,.36,.18),(.80,.60,.36),axis=0,rough=.45); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); co=K.mat('cordm',(.78,.70,.52),rough=.8); ss=K.mat('ballred',(.78,.05,.03),rough=.35,coat=.4); stl=K.mat('steelm',(.66,.67,.69),rough=.2,metal=1)
    q=(math.pi/2,0,0)
    for e in(-1,1):
        K.box(f'rail{e}',(2.9,.13,.14),(XP-.30,e*.36,.07),wd,.02)
        for d in(-1,1): L=math.hypot(.72,ZP-.10); K.box(f'leg{e}{d}',(.12,.11+.006*d,L),(XP+d*.36,e*.36,.12+(ZP-.10)/2),wz,.02,(0,-d*math.atan2(.72,ZP-.10),0))
        K.cyl(f'bear{e}',.13,.10,(XP,e*.36,ZP),br,q,.015,40)
    K.cyl('axle',.055,.95,(XP,0,ZP),br,q,.012,32); K.box('cross1',(.13,.83,.106),(XP-1.55,0,.08),wd,.02); K.box('cross2',(.13,.83,.106),(XP+1.0,0,.08),wd,.02); K.box('trough',(2.0,.34,.05),(XP-.55,0,.115),wb,.012)
    bm=K.box('beam',(A+B+.16,.13,.13),(0,0,0),wb,.02); ws=[K.box(f'weight{i}',(.44,.38,.135),(0,0,0),br,.018) for i in range(3 if shot=='B' else 2)]; hn=[K.box(f'hang{e}',(.05,.025,HG),(0,0,0),br,.006) for e in(-1,1)]; pn=K.cyl('weightpin',.035,.30,(0,0,0),br,q,.006,20)
    def pose(f):
        t,p,s=pst(shot,f); E=np.array([math.cos(t),math.sin(t)]); P=np.array([XP,ZP]); return t,p,s,P+E*(A-B)/2,P+A*E,P-B*E
    K.key(bm,lambda f:((lambda a:((a[3][0],0,a[3][1]),(0,-a[0],0)))(pose(f)))); K.key(pn,lambda f:((lambda a:((a[4][0],0,a[4][1]),None))(pose(f))))
    for i,w in enumerate(ws): K.key(w,lambda f,l=HG-.05+.142*i:((lambda a:((a[4][0]+l*math.sin(a[1]),0,a[4][1]-l*math.cos(a[1])),(0,-a[1],0)))(pose(f))))
    for e,o in zip((-1,1),hn): K.key(o,lambda f,e=e:((lambda a:((a[4][0]+HG/2*math.sin(a[1]),e*.10,a[4][1]-HG/2*math.cos(a[1])),(0,-a[1],0)))(pose(f))))
    b=K.lathe('ball',[(RB*math.sin(v),-RB*math.cos(v)) for v in np.linspace(0,math.pi,40)],ss,n=48); K.key(b,lambda f:((lambda c:(((c[0]-X0)/Q,(c[1]-YT)/Q,(c[2]-TZ-.0004)/Q),(0,.05*max(0,f-fl)*(1-sm(fl+50,fl+90,f)),0)))(ball(shot,f))))
    # sling: two cords and a pouch; after the release it trails from the tip
    F=[[],[]]; PO=[]
    for f in TT:
        t,p,s,_,_,tip=pose(f); e=(ball(shot,f)[[0,2]]-[X0,TZ+.0004])/Q if f<fl else tip+SL*np.array([math.cos(s),math.sin(s)]); u=np.linspace(0,1,24)
        for i,d in enumerate((-1,1)): F[i].append(np.c_[tip[0]+(e[0]-tip[0])*u,d*(.05+.07*u),tip[1]+(e[1]-tip[1])*u-.10*(f<REL)*0*u])
        dr=(e-tip)/max(1e-6,np.linalg.norm(e-tip)); nr=np.array([-dr[1],dr[0]]); a=np.linspace(-1.9,1.9,20); PO.append(np.c_[e[0]+(RB+.016)*(np.cos(a)*dr[0]+0*a),(RB+.016)*np.sin(a),e[1]+(RB+.016)*(np.cos(a)*dr[1])])
    for i in(0,1): K.tube(f'sling{i}',np.array(F[i]),.013,co,6)
    K.tube('slingpouch',np.array(PO),.03,K.mat('leather',(.30,.14,.06),rough=.7),8)
    # wooden catch that holds the beam's long end down, pulled back at the start
    tp=pose(1)[5]; c=K.box('catch',(.10,.50,.06),(0,0,0),br,.015); K.key(c,lambda f:((tp[0]+.18*math.cos(TH0),.02+pull(f)/Q,tp[1]+.18*math.sin(TH0)+.10),(0,-TH0,0))); K.box('catchpost',(.12,.12,tp[1]+.40),(tp[0]+.18,.52,(tp[1]+.40)/2),wz,.02)
    for o in set(K.bpy.data.objects)-had:
        if o.parent is None: o.parent=root
    o=K.cyl('pullrod',.005,.10,(0,0,0),br,(math.pi/2,0,0)); K.key(o,lambda f:(tuple(CT+[0,.07+pull(f),0]),None)); o=K.lathe('pullknob',[(0,-.016),(.010,-.013),(.016,0),(.010,.013),(0,.016)],br,n=32); K.key(o,lambda f:(tuple(CT+[0,.120+pull(f),0]),None))
    # bucket in Bob's hands
    bm_=K.mat('bucketm',(.04,.22,.62),rough=.3,coat=.5); R0=.72*RK; P=tight([(0,-HK),(R0,-HK),(RK-.004,-.012),(RK+.004,-.010),(RK+.005,-.002),(RK,0),(RK-.006,-.004),(RK-.010,-.014),(R0-.006,-HK+.008),(0,-HK+.008)],mn=.0015); b_=K.lathe('bucket',P,bm_,n=96); c_=bob_h(shot); K.key(b_,lambda f:(tuple(bucket(f) if shot=='B' else c_(f,None)['r'][0]-np.array([0,RK+.012,-.075])),None))
    tp_=K.wood('tablew',(.40,.22,.10),(.62,.40,.21),axis=0,rough=.5); tl=K.wood('tablel',(.40,.22,.10),(.62,.40,.21),axis=2,rough=.5); x0,x1=-1.06,.24; K.box('tab',(x1-x0,.50,.04),((x0+x1)/2,YT+.02,TZ-.02),tp_,.006); [K.box(f'tleg{a}{b}',(.05,.05,TZ-.04),(a,YT+.02+b*.20,(TZ-.04)/2),tl,.006) for a in(x0+.06,x1-.06) for b in(-1,1)]
def faces(G,shot):
    face,b=G['face'],G['blink']; w=lambda *a:list(a); N=NS[shot]
    if shot=='A': h=int(HITA); face('Luna',dict(mouthSmile=w((1,.5),(REL,.8),(h,.5),(h+14,.0)),browInnerUp=w((1,.3),(h+4,.4),(h+20,1.),(N,.8)),mouthFrown=w((h+14,.0),(h+32,.5),(N,.5)),eyeWide=w((REL,.2),(h,.5),(h+30,.1)),eyeBlink=b([20,REL+28,h+40]))); face('Bob',dict(mouthSmile=w((1,.7),(REL+10,.8),(h+4,.3),(h+20,.0)),eyeWide=w((REL,.2),(REL+12,.7),(h+20,.2)),browInnerUp=w((1,.4),(h+20,1.),(N,.9)),mouthPress=w((h+14,.0),(h+30,.7),(N,.6)),eyeBlink=b([28,REL+34,h+34])))
    else: h=int(HITB); face('Luna',dict(mouthPress=w((20,.0),(REL-8,.6),(REL+4,.0)),mouthSmile=w((REL+4,.2),(h,.6),(h+14,1.),(N,1.)),eyeWide=w((REL,.1),(REL+14,.9),(h+10,.4),(N,.2)),jawOpen=w((REL+4,.0),(REL+18,.35),(h,.2),(h+14,.45),(N,.2)),browInnerUp=w((1,.3),(REL+14,.8),(N,.6)),eyeBlink=b([22,h+30,h+74]))); face('Bob',dict(eyeWide=w((REL,.2),(REL+12,1.),(h,1.),(h+40,.4)),jawOpen=w((REL+6,.0),(REL+20,.5),(h,.3),(h+10,.6),(h+50,.3)),mouthSmile=w((1,.3),(h,.2),(h+14,1.),(N,1.)),browInnerUp=w((1,.4),(REL+16,1.),(N,.7)),eyeBlink=b([26,h+22,h+60])))
if __name__=='__main__':
    for s_ in NS: print(s_,'beam starts',round(math.degrees(TH0)),'release',round(FL[s_],1),'beam then',round(math.degrees(st(s_,FL[s_])[0])),'speed m/s',round(math.hypot(*RUN[s_][1][2])*Q,2),'ball at release',W(np.array([XP,ZP])+RUN[s_][1][1]).round(2),'highest',round(max(W(free(s_,f))[2] for f in np.arange(FL[s_],FL[s_]+120)),2),'weight lowest',round(min(geo(o[0])[0][1] for o in RUN[s_][0])+ZP-.2,2))
    print('A lands',round(float(HITA),1),W(free('A',HITA)).round(2),'ends',ball('A',NS['A']).round(2)); print('B bucket',BK.round(2),'frame',round(float(HITB),1),'Bob at',BP,'catch',CT.round(2))
