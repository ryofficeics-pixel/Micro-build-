"""Ep 107: Bob presses a balloon onto one nail: it bursts (time slowed for the burst). Luna presses one onto a hundred nails: it only gets flat, even when she leans on it.
Scenes: B (one nail), L (a hundred). Balloon and nails are worked out at five times their size, then made smaller by Q. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; UP=np.array([0,0,1.]); NS=dict(B=150,L=200); Q=.19; TZ=.70; ZT=.92; RB=.98; PF,PS=58,22; ROOT=np.array([0,0,TZ])      # size factor; table; nail tips over the table (big units); balloon; burst: frame, how many frames are slowed
VOL=4/3*math.pi*RB**3
def patch(h):      # flat radius of the squeezed balloon with height h, same volume
    lo,hi=0.,2.; z=np.linspace(-h/2,h/2,201); s=np.sqrt(np.maximum(0,h*h/4-z*z))
    for _ in range(40):
        a=(lo+hi)/2; v=np.trapezoid(np.pi*(a+s)**2,z) if hasattr(np,'trapezoid') else np.trapz(np.pi*(a+s)**2,z); lo,hi=(a,hi) if v<VOL else (lo,a)
    return a
HH=np.linspace(.8,2*RB,120); AA=np.array([patch(h) for h in HH]); h_of=lambda a:float(np.interp(a,AA[::-1],HH[::-1])); a_of=lambda h:float(np.interp(h,HH,AA))
PL=.10      # the wooden disc under the hands
def top(shot,f):      # height of the balloon's top over the nails (big units)
    if shot=='B':
        h=2*RB+.95*(1-sm(10,PF-10,f))-.16*sm(PF-12,PF,f)
        return h if f<=PF else 2*RB-.16-.16*math.exp(-(f-PF-5)**2/14.)*(f>PF)+.62*sm(PF+14,PF+46,f)
    return 2*RB+.95*(1-sm(8,44,f))-.56*sm(44,84,f)-.34*sm(118,146,f)+.20*sm(172,194,f)
def press(shot):
    def h(f,Sm): z=TZ+(ZT+top(shot,f)+PL)*Q+.016; return {s:(np.array([k*.085,.035,z]),(-k*.25,-.96,-.05),(0,0,-1),1.) for s,k in(('l',1),('r',-1))}
    return h
eo=lambda f:sm(14,34,f)*(1-sm(98,122,f))
def ears(f,Sm): w=eo(f); d=np.array([math.cos(math.radians(-52)),math.sin(math.radians(-52)),0]); L=np.array([-d[1],d[0],0]); return {s:(Sm+d*.045+L*k*.145+[0,0,.262],tuple(d*.30-L*k*.10+[0,0,.95]),tuple(-L*k),w) for s,k in(('l',1),('r',-1))}
f0=lambda f,x,y:(0.,UP)
yw=lambda K_,a:(lambda f:(K_(f)[0]+a,)+tuple(K_(f)[1:]))      # the clips look 35 degrees aside: turn the head back
bob=lambda **q:dict(dict(clip='shrug2',start=lambda i:12+max(0,i)*.28,floor=f0,neck=.4),**q)
luna=lambda **q:dict(dict(clip='scare2',start=lambda i:150+max(0,i)*.22,floor=f0,neck=.4),**q)
TAKES=dict(
 B=dict(N=NS['B'],cast=dict(Bob=bob(x=0,y=.37,stand=(0,.37),aim=-90,hold=press('B'),curl=(8,12,8),lift=lambda f:-7+9*sm(PF,PF+5,f)-3*sm(PF+14,PF+40,f),keys=lambda f:(2-14*sm(PF,PF+5,f)*(1-sm(PF+16,PF+34,f)),-12+16*sm(PF,PF+5,f)+4*sm(60,100,f)-4*sm(PF+18,PF+36,f),0)),Luna=luna(x=.66,y=.24,stand=(.66,.24),aim=-132,lift=lambda f:3*sm(PF,PF+6,f),keys=lambda f:(56*sm(85,145,f)+16*sm(PF,PF+6,f)*(1-sm(PF+16,PF+34,f)),-6+8*sm(PF,PF+6,f),0)))),
 L=dict(N=NS['L'],cast=dict(Luna=luna(x=0,y=.33,stand=(0,.33),aim=-90,hold=press('L'),curl=(8,12,8),lift=lambda f:-7-4*sm(118,146,f)+4*sm(172,194,f),keys=lambda f:(60*sm(85,145,f)-30*sm(150,170,f),-10+4*sm(60,84,f)-4*sm(118,140,f)+14*sm(148,168,f),0)),Bob=bob(x=-.66,y=.24,stand=(-.66,.24),aim=-52,hold=ears,curl=(10,14,10),start=lambda i:12+max(0,i)*.25,keys=lambda f:(-20*sm(20,36,f)*(1-sm(92,112,f)),-4+4*sm(60,100,f)+10*sm(150,170,f),0)))))
for T_ in TAKES.values():
    for c in T_['cast'].values(): c['keys']=yw(c['keys'],33)
bn=((-1.2,-6.4,4.2),(0,-.2,1.5),300)
SHOTS={s:dict(N=NS[s],who=['Bob','Luna'],bounce=bn) for s in TAKES}
def meridian(h,n=44):      # half outline of the balloon, bottom middle to top middle: radius, height over the tips
    if h>=2*RB: a=np.linspace(-np.pi/2,np.pi/2,2*n); return RB*np.cos(a),h-RB+RB*np.sin(a)
    a=a_of(h); k=n//2; q=np.linspace(-np.pi/2,np.pi/2,2*n-2*k); return np.r_[np.linspace(0,a,k,endpoint=False),a+h/2*np.cos(q),np.linspace(a,0,k,endpoint=False)[::1]],np.r_[np.zeros(k),h/2+h/2*np.sin(q),np.full(k,h)]
def set_(G_):
    K=Kit(G_); shot=G_['shot']; K.park(); TT=range(K.F0,K.F0+K.T); root=K.bpy.data.objects.new('mroot',None); K.col.objects.link(root); root.location=tuple(ROOT); root.scale=(Q,Q,Q); had=set(K.bpy.data.objects); g=np.random.default_rng(3)
    wd=K.wood('postw',(.18,.09,.04),(.38,.21,.10),axis=0,rough=.45); wp=K.wood('discw',(.66,.45,.25),(.88,.68,.44),axis=0,rough=.45); st=K.mat('steel',(.75,.75,.77),rough=.16,metal=1); rl=K.mat('rubl',(.78,.02,.03),rough=.16,trans=.35,ior=1.12,sss=.3,sssr=(.3,.05,.05),coat=.5); rr=K.mat('rubr',(.02,.16,.70),rough=.16,trans=.35,ior=1.12,sss=.3,sssr=(.05,.08,.3),coat=.5)
    bed=[((i-4.5)*.22,(j-4.5)*.22) for i in range(10) for j in range(10)]; nails=[(0.,0.)] if shot=='B' else bed; V=[]; F=[]; prof=[(.030,.30),(.030,ZT-.13),(.022,ZT-.085),(.0035,ZT-.004),(.0,ZT)]; m=14
    for x,y in nails:
        o=len(V); V+=[(x+r*math.cos(2*math.pi*i/m),y+r*math.sin(2*math.pi*i/m),z) for r,z in prof for i in range(m)]; F+=[(o+k*m+i,o+k*m+(i+1)%m,o+(k+1)*m+(i+1)%m,o+(k+1)*m+i) for k in range(len(prof)-1) for i in range(m)]
    K.mesh('nails',V,F,st)
    K.mesh('nails',V,F,st); b=(.80,.80) if shot=='B' else (2.45,2.30); K.box('board',(b[0],b[1],.34),(0,0,.17),wd,.03); d=K.cyl('disc',.80,PL,(0,0,0),wp,bev=.025,n=96)
    kn=K.lathe('knot',[(0,0),(.05,0),(.075,.05),(.055,.10),(.035,.12),(.05,.17),(.10,.24),(.085,.245),(.03,.19),(0,.18)],rl if shot=='B' else rr,(0,0,0),32)      # the balloon's neck comes up through the disc and is knotted there
    for f in TT:
        for o,q in((d,PL/2),(kn,PL)): o.location=(0,0,ZT+top(shot,f)+q+.002); o.keyframe_insert('location',frame=f)
    na=120; an=np.linspace(0,2*np.pi,na,endpoint=False); ca,sa=np.cos(an),np.sin(an); NX=np.array(bed)
    def skin(r,z,x): return np.concatenate([np.c_[x+q*ca,q*sa,np.full(na,ZT+w)] for q,w in zip(r,z)])
    k=len(meridian(1.8)[0]); Fq=[(i*na+j,i*na+(j+1)%na,(i+1)*na+(j+1)%na,(i+1)*na+j) for i in range(k-1) for j in range(na)]; fr=[]
    if shot=='L':
        for f in TT:
            h=top(shot,f); r,z=meridian(h); V=skin(np.maximum(r,1e-3),z,0.)
            if h<2*RB:
                low=V[:,2]<ZT+.12; P=V[low][:,:2]-[0.,0]; d=np.sqrt(((P[:,None]-NX[None])**2).sum(2)).min(1); k_=min(1,(2*RB-h)/.12); V[low,2]+=.030*k_*np.exp(-(d/.045)**2)-.016*k_*np.minimum(1,d/.10)*(np.hypot(*P.T)<a_of(h)+.05)
            V[:,2]=np.minimum(V[:,2],ZT+h-.002); fr.append(V)
        K.anim(K.mesh('balloonR',fr[0],Fq,rr),fr)
    else:
        ph=g.uniform(0,6.28,8); hp=top('B',PF)
        for f in TT:
            h=top(shot,f); tp=(f-PF)
            if tp<=0: r,z=meridian(h); fr.append(skin(np.maximum(r,1e-3),z+(0 if h<2*RB else 0),0.)); continue
            # the hole runs from the nail round to the neck; the rubber behind its edge is gathered into the rim
            r0,z0=meridian(hp); s=np.r_[0,np.cumsum(np.hypot(np.diff(r0),np.diff(z0)))]; s/=s[-1]; e=min(.93,.93*(tp/15.)**.85); q=e+(1-e)*s; w=.10*max(0,1-e)+.02; edge=np.exp(-(q-e)/w); R=np.interp(q,s,r0); Z=np.interp(q,s,z0); V=[]
            for i in range(k):
                wob=1+edge[i]*(.10*np.sin(5*an+ph[0])+.07*np.sin(9*an+ph[1]+tp*.2)+.05*np.sin(17*an+ph[2]))*min(1,tp/4); V.append(np.c_[0.+R[i]*wob*ca,R[i]*wob*sa,ZT+Z[i]+edge[i]*(.10*np.sin(7*an+ph[3])+.05*np.sin(13*an+ph[4]))*min(1,tp/5)])
            V=np.concatenate(V); V[:,2]=np.minimum(V[:,2],ZT+hp-.004)+(h-hp)
            if tp>12:      # what is left hangs, crumpled, from the plate
                u=sm(12,PS,tp); c=V-[0.,0,ZT+h]; c[:,:2]*=1-.35*u; c[:,2]=c[:,2]*(1+.3*u)-.10*u*(1+np.sin(4*np.tile(an,k)+ph[5]))*np.repeat(edge,na); V=c+[0.,0,ZT+h]
            fr.append(V)
        K.anim(K.mesh('balloonL',fr[0],Fq,rl),fr)
    tp=K.wood('tablew',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); tl=K.wood('tablel',(.45,.27,.13),(.70,.48,.27),axis=2,rough=.5)
    tb=[K.box('tab',(1.05,.48,.045),(0,-.01,TZ-.0225),tp,.006),K.box('apron',(.95,.025,.07),(0,-.20,TZ-.08),tp,.004)]+[K.box(f'leg{sx}{sy}',(.05,.05,TZ-.045),(sx*.47,sy*.19-.01,(TZ-.045)/2),tl,.006) for sx in(-1,1) for sy in(-1,1)]
    for o in set(K.bpy.data.objects)-had-set(tb):
        if o.parent is None: o.parent=root
def faces(G_,shot):
    face,b=G_['face'],G_['blink']; w=lambda *a:list(a); N=NS[shot]
    if shot=='B':
        face('Bob',dict(mouthSmile=w((1,.4),(PF-16,.3),(PF-4,.0)),eyeSquint=w((PF-20,.0),(PF-4,.6),(PF+2,.0)),eyeWide=w((PF,.0),(PF+4,1.),(PF+40,.5),(N,.2)),jawOpen=w((PF,.0),(PF+5,.85),(PF+36,.3),(N,.15)),browInnerUp=w((PF-10,.1),(PF+4,1.),(N,1.)),mouthFrown=w((PF+20,.0),(PF+46,.7),(N,.7)),eyeBlink=b([20,PF+1,PF+44,PF+78]))); face('Luna',dict(mouthSmile=w((1,.2),(PF,.0),(PF+44,.0),(N,.5)),eyeWide=w((PF,.0),(PF+4,1.),(PF+36,.2)),jawOpen=w((PF,.0),(PF+5,.6),(PF+36,.1)),browInnerUp=w((PF-10,.3),(PF+4,1.),(N,.5)),eyeBlink=b([26,PF+2,PF+40,PF+80])))
    else:
        face('Luna',dict(mouthPress=w((30,.1),(60,.5),(90,.1),(122,.5),(146,.2),(160,.0)),mouthSmile=w((80,.1),(104,.6),(118,.4),(150,.6),(168,1.),(N,1.)),browInnerUp=w((40,.5),(90,.2),(150,.3),(168,.8)),eyeBlink=b([24,58,98,140,176]))); face('Bob',dict(eyeSquint=w((16,.1),(40,1.),(88,1.),(104,.0)),eyeBlink=b([12,112,150,184]),browInnerUp=w((16,.2),(40,1.),(N,.9)),mouthStretch=w((16,.0),(40,.8),(90,.7),(108,.0)),eyeWide=w((100,.0),(114,1.),(160,.3)),jawOpen=w((100,.0),(116,.6),(160,.3),(N,.25)),mouthSmile=w((120,.0),(160,.9),(N,1.))))
if __name__=='__main__': print([(f,round(top('B',f),2),round(top('L',f),2),'flat radius',round(a_of(min(1.96,top('L',f))),2)) for f in range(1,200,12)]); n=lambda a:sum(math.hypot((i-4.5)*.22,(j-4.5)*.22)<a for i in range(10) for j in range(10)); print('nails under it',n(a_of(top('L',100))),n(a_of(top('L',150))),'hands at',round(TZ+(ZT+top('L',150)+PL)*Q,2))
