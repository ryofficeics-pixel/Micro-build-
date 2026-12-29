"""Ep 140: a trebuchet throws a ball over the desk and knocks the top block off a tower. The throw is solved (hinged weight, beam, sling, ball sliding on its trough). Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch
BOOKS=[]; DESK_Z=0.; TOP=0.; N=420; REL=150; SLOW=5.; G_=245.; XP,ZP=-1.45,1.72; A,B,HG,SL=.46,1.72,.42,1.22; MW,MB=32.82,2.8; MBEAM=3.5; RB=.11; Z0=.14+RB; YB=0.      # pivot; short and long arm, weight hanger, sling; masses in g; ball radius; trough height
OPEN=math.radians(38)      # the sling lets go when the ball flies at this angle above level
def geo(q):
    t,p,s=q; E=np.array([math.cos(t),math.sin(t)]); tipL=-B*E; tipS=A*E; w=tipS+HG*np.array([math.sin(p),-math.cos(p)]); b=tipL+SL*np.array([math.cos(s),math.sin(s)]); return w,b      # t: angle of the beam (short arm towards the target), p: hanger from straight down, s: direction of the sling from the long tip
def jac(q):
    t,p,s=q; n=np.array([-math.sin(t),math.cos(t)]); Jw=np.zeros((2,3)); Jw[:,0]=A*n; Jw[:,1]=HG*np.array([math.cos(p),math.sin(p)]); Jb=np.zeros((2,3)); Jb[:,0]=-B*n; Jb[:,2]=SL*np.array([-math.sin(s),math.cos(s)]); return Jw,Jb
def acc(q,v,slide):
    Jw,Jb=jac(q); t,p,s=q; e=np.array([math.cos(t),math.sin(t)]); aw=-A*e*v[0]**2+HG*np.array([-math.sin(p),math.cos(p)])*v[1]**2; ab=B*e*v[0]**2-SL*np.array([math.cos(s),math.sin(s)])*v[2]**2; I=MBEAM*((A+B)**2/12+((B-A)/2)**2); M=MW*Jw.T@Jw+MB*Jb.T@Jb; M[0,0]+=I; g=np.array([0,-G_]); f=MW*Jw.T@(g-aw)+MB*Jb.T@(g-ab); f[0]+=MBEAM*G_*(B-A)/2*math.cos(t); f[1]-=6.*v[1]
    if not slide: return np.linalg.solve(M,f),0.
    c=Jb[1]; K_=np.zeros((4,4)); K_[:3,:3]=M; K_[:3,3]=-c; K_[3,:3]=c; r=np.r_[f,-ab[1]]; x=np.linalg.solve(K_,r); return x[:3],x[3]
def solve():
    zt=Z0-ZP; t0=math.asin(min(.98,(ZP-.42)/B)); tip=-B*np.array([math.cos(t0),math.sin(t0)]); s0=math.asin((zt-tip[1])/SL); q=np.array([t0,0.,s0]); v=np.zeros(3); sl=True; h=1/30/SLOW/200; O=[]; fly=None; k=0
    while len(O)<N+8-REL:
        if k%200==0: w,b=geo(q); O.append((q.copy(),b.copy() if fly is None else None))
        k+=1; a,Nf=acc(q,v,sl) if fly is None else acc2(q,v)
        if sl and Nf<0: sl=False; lift=k/200
        v=v+a*h; q=q+v*h
        if fly is None and not sl:
            vb=jac(q)[1]@v
            if vb[0]>0 and math.atan2(vb[1],vb[0])<OPEN and geo(q)[1][1]>0: fly=(k/200,geo(q)[1].copy(),vb.copy())
    return O,fly,t0
def acc2(q,v):      # after the release: beam and weight only, the empty sling trails
    Jw,_=jac(q); t,p,s=q; e=np.array([math.cos(t),math.sin(t)]); aw=-A*e*v[0]**2+HG*np.array([-math.sin(p),math.cos(p)])*v[1]**2; I=MBEAM*((A+B)**2/12+((B-A)/2)**2); J=Jw[:,:2]; M=MW*J.T@J; M[0,0]+=I; f=MW*J.T@(np.array([0,-G_])-aw); f[0]+=MBEAM*G_*(B-A)/2*math.cos(t)-40*v[0]; f[1]-=30.*v[1]; a=np.linalg.solve(M,f); ds=((-math.pi/2-s+math.pi)%(2*math.pi))-math.pi; return np.r_[a,260*ds-14*v[2]],0.
SO,FLY,TH0=solve(); FL=REL+FLY[0]; st=lambda f:SO[min(max(0,int(f-REL)),len(SO)-1)][0]; g_=G_/(30*SLOW)**2; vf=FLY[2]/(30*SLOW)
def ballfree(f): t=f-FL; return np.array([XP+FLY[1][0]+vf[0]*t,ZP+FLY[1][1]+vf[1]*t-.5*g_*t*t])
BS=.44; NB=4; XT=1.95; ZT=NB*BS      # tower of cubes, the top one gets hit
HIT=next((f for f in np.arange(FL,N,.05) if ballfree(f)[0]>=XT-BS/2-RB),N); ZH=ballfree(HIT)[1]; VH=np.array([vf[0],vf[1]-g_*(HIT-FL)])
def ball(f):
    if f<REL: b=SO[0][1]; return np.array([XP+b[0],ZP+b[1]])
    if f<FL: i=int(f-REL); b=SO[i][1]; return np.array([XP+b[0],ZP+b[1]])
    if f<HIT: return ballfree(f)
    t=f-HIT; x0=XT-BS/2-RB; vx=-.16*VH[0]; z=ZH+.15*VH[1]*t-.5*g_*t*t
    tl=(.15*VH[1]+math.sqrt((.15*VH[1])**2+2*g_*(ZH-RB)))/g_
    if t<tl: return np.array([x0+vx*t,z])
    u=t-tl; vz=.35*g_*tl; T=2*vz/g_; z=RB+max(0,vz*u-.5*g_*u*u) if u<T else RB; return np.array([x0+vx*tl+vx*30*(1-math.exp(-u/30)),z])
def block(f):
    """the top cube: knocked off backwards, tumbles, lands flat on the desk"""
    if f<=HIT: return (XT,ZT-BS/2,0.)
    t=f-HIT; v=.034; tl=math.sqrt(2*(ZT-BS)/g_)+15; slide=min(t,15); x=XT+v*t
    if t<15: return (x,ZT-BS/2+.02*t/15,.10*(t/15)**2)
    u=t-15; z=ZT-BS/2+.02-.5*g_*u*u; zl=BS/2; ul=math.sqrt(2*(ZT-BS/2+.02-zl)/g_)
    if u<ul: r=.10+(math.pi/2-.10)*sm(0,ul,u); return (x,max(z,BS/2*(abs(math.sin(r))+abs(math.cos(r)))),r)
    w=u-ul; vz=.18*g_*ul; h=max(0,vz*w-.5*g_*w*w); return (XT+v*(15+ul)+v*8*(1-math.exp(-w/8)),zl+h,math.pi/2)
who=dict(Bob=('ep005:K',(-2.95,-1.35,0,-50),0),Luna=('ep009:U',(.55,-1.75,0,-105),0)); bn=((-1.2,-6.4,4.2),(0,-.2,1.8),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); wd=K.wood('frame',(.42,.24,.11),(.66,.44,.23),axis=0,rough=.5); wz=K.wood('framez',(.42,.24,.11),(.66,.44,.23),axis=2,rough=.5); wb=K.wood('beamw',(.55,.36,.18),(.80,.60,.36),axis=0,rough=.45); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); co=K.mat('cordm',(.78,.70,.52),rough=.8); ss=K.mat('steelball',(.62,.63,.65),rough=.15,metal=1); T=[K.mat(f'cube{i}',c,rough=.35,coat=.4) for i,c in enumerate(((.05,.22,.60),(.85,.55,.05),(.10,.42,.16),(.75,.06,.04)))]
    q=(math.pi/2,0,0)
    for e in(-1,1):
        K.box(f'rail{e}',(2.9,.13,.14),(XP-.30,e*.36,.07),wd,.02)
        for d in(-1,1): L=math.hypot(.72,ZP-.10); K.box(f'leg{e}{d}',(.12,.11+.006*d,L),(XP+d*.36,e*.36,.12+(ZP-.10)/2),wz,.02,(0,-d*math.atan2(.72,ZP-.10),0))
        K.cyl(f'bear{e}',.13,.10,(XP,e*.36,ZP),br,q,.015,40)
    K.cyl('axle',.055,.95,(XP,0,ZP),br,q,.012,32); K.box('cross1',(.13,.83,.106),(XP-1.55,0,.08),wd,.02); K.box('cross2',(.13,.83,.106),(XP+1.0,0,.08),wd,.02); K.box('trough',(2.0,.34,.05),(XP-.55,0,.115),wb,.012)
    bm=K.box('beam',(A+B+.16,.13,.13),(0,0,0),wb,.02); w=K.box('weight',(.40,.34,.36),(0,0,0),br,.04); hn=[K.box(f'hang{e}',(.05,.025,HG),(0,0,0),br,.006) for e in(-1,1)]; pn=K.cyl('weightpin',.035,.30,(0,0,0),br,q,.006,20)
    def pose(f):
        t,p,s=st(f); E=np.array([math.cos(t),math.sin(t)]); P=np.array([XP,ZP]); return t,p,s,P+E*(A-B)/2,P+A*E,P-B*E
    K.key(bm,lambda f:((lambda a:((a[3][0],0,a[3][1]),(0,-a[0],0)))(pose(f)))); K.key(pn,lambda f:((lambda a:((a[4][0],0,a[4][1]),None))(pose(f))))
    K.key(w,lambda f:((lambda a:((a[4][0]+(HG+.02)*math.sin(a[1]),0,a[4][1]-(HG+.02)*math.cos(a[1])),(0,-a[1],0)))(pose(f))))
    for e,o in zip((-1,1),hn): K.key(o,lambda f,e=e:((lambda a:((a[4][0]+HG/2*math.sin(a[1]),e*.10,a[4][1]-HG/2*math.cos(a[1])),(0,-a[1],0)))(pose(f))))
    b=K.lathe('ball',[(RB*math.sin(v),-RB*math.cos(v)) for v in np.linspace(0,math.pi,40)],ss,n=48); K.key(b,lambda f:((lambda c:((c[0],YB,c[1]),(0,.05*max(0,f-FL),0)))(ball(f))))
    # sling: two cords and a pouch; after the release it trails from the tip
    F=[[],[]]; PO=[]
    for f in TT:
        t,p,s,_,_,tip=pose(f); e=ball(f) if f<FL else tip+SL*np.array([math.cos(s),math.sin(s)]); u=np.linspace(0,1,24)
        for i,d in enumerate((-1,1)): F[i].append(np.c_[tip[0]+(e[0]-tip[0])*u,d*(.05+.07*u),tip[1]+(e[1]-tip[1])*u-.10*(f<REL)*0*u])
        dr=(e-tip)/max(1e-6,np.linalg.norm(e-tip)); nr=np.array([-dr[1],dr[0]]); a=np.linspace(-1.9,1.9,20); PO.append(np.c_[e[0]+(RB+.016)*(np.cos(a)*dr[0]+0*a),(RB+.016)*np.sin(a),e[1]+(RB+.016)*(np.cos(a)*dr[1])])
    for i in(0,1): K.tube(f'sling{i}',np.array(F[i]),.013,co,6)
    K.tube('slingpouch',np.array(PO),.03,K.mat('leather',(.30,.14,.06),rough=.7),8)
    # wooden catch that holds the beam's long end down, pulled back at the start
    tp=pose(1)[5]; c=K.box('catch',(.10,.50,.06),(0,0,0),br,.015); K.key(c,lambda f:((tp[0]+.18*math.cos(TH0),.02+.55*sm(REL-5,REL,f),tp[1]+.18*math.sin(TH0)+.10),(0,-TH0,0))); K.box('catchpost',(.12,.12,tp[1]+.40),(tp[0]+.18,.52,(tp[1]+.40)/2),wz,.02)
    for i in range(NB-1): K.box(f'tower{i}',(BS,BS,BS),(XT,0,BS*(i+.5)),T[i],.025)
    o=K.box('towertop',(BS,BS,BS),(0,0,0),T[3],.025); K.key(o,lambda f:((lambda c:((c[0],0,c[1]),(0,c[2],0)))(block(f))))
def faces(G,shot): watch(G,REL+20,True)
if __name__=='__main__':
    print('beam starts at',round(math.degrees(TH0)),'deg; release at frame',round(FL,1),'beam then',round(math.degrees(st(FL)[0])),'ball speed m/s',round(math.hypot(*FLY[2])*.04,2)); print('ball at release',(FLY[1]+[XP,ZP]).round(2),'hits at frame',round(float(HIT),1),'height',round(float(ZH),2),'top cube',round(ZT-BS,2),round(ZT,2)); h=[ballfree(f)[1] for f in np.arange(FL,HIT)]; print('highest point',round(max(h),2)); print('weight falls',round((geo(SO[0][0])[0][1]-min(geo(o[0])[0][1] for o in SO)),2),'ball end',ball(N).round(2),'block end',[round(x,2) for x in block(N)]); lo=min(geo(o[0])[0][1] for o in SO)+ZP; print('weight lowest',round(lo-.2,2)); d=[(REL+i,[round(float(x),2) for x in o[0]]) for i,o in enumerate(SO) if i%12==0]; print(d[:9])
