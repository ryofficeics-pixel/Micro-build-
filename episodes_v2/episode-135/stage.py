"""Ep 135: a thin road over a gap. Bob pushes a toy truck onto it: it sags and the truck is stuck. Then the road hangs on two cables over towers, and Bob and Luna hold the cable ends: the truck rolls across. They feel the pull, until Bob lets go to wave, and it all comes down.
Scenes: A (bare road), H (hung road). Units: people 1.7 tall; z 0 = floor; the road runs along x."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,idle,smooth as sm,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; UP=np.array([0,0,1.]); NS=dict(A=170,H=300); MB=.5; TZ=.52; HX=.455; DK=.272; DW=.105; ZT=.690; ZL=.410; YC=DW+.030; NH=9; SC=.34; TW=.0      # table; half span, road height over the table, half width, tower top, lowest point of the cable, cable's place, hangers; truck size (per old unit)
GA=(36,92); GB_=(20,170); LET=206; XS_=-.64      # truck on the bare road; on the hung road; Bob lets go; where the truck starts
LT=.46*SC      # wheel base
xa=lambda f:XS_+.50*sm(*GA,f)
xb=lambda f:XS_+(.66)*(lambda u:u*u*(3-2*u))(min(1,max(0,(f-GB_[0])/(GB_[1]-GB_[0]))))
def dip(x,X,d):      # the road under the truck at X, deepest d
    u=np.clip((np.asarray(x)+HX)/(2*HX),0,1); p=(X+HX)/(2*HX)
    if p<=0: return 0*u
    p=min(max(p,.02),.98); return d*min(1,p*(1-p)*4.2)*np.where(u<p,np.sin(np.pi/2*u/p),np.sin(np.pi/2*(1-u)/(1-p)))
def sagA(x,f): u=np.clip((np.asarray(x)+HX)/(2*HX),0,1); return .022*np.sin(np.pi*u)+dip(x,xa(f),.195)
DMAX=DK-.022
def fell(f):      # how far the middle has come down after he let go: a fall, slowed by what Luna still holds
    t=(f-LET)/30/1.25
    if t<=0: return 0.
    d=.5*9.8*.55*t*t; T=math.sqrt(2*DMAX/9.8/.55); return d if t<T else DMAX-.018*abs(math.sin((t-T)*16))*math.exp(-(t-T)*7)
def sagB(x,f): X=xb(f); return .010*np.exp(-((np.asarray(x)-X)/.15)**2)*np.clip(1-(np.asarray(x)/HX)**2,0,1)*(abs(X)<HX+.1)+dip(x,X,fell(f))
cab=lambda x,f:ZL+(ZT-ZL)*(np.asarray(x)/HX)**2-sagB(x,f)
def length(f): x=np.linspace(-HX,HX,121); z=cab(x,f); return float(np.hypot(np.diff(x),np.diff(z)).sum())
LEN0=length(1); HB=np.array([-.745,YC,.440]); HL=np.array([.745,YC,.440])      # hands over the table: Bob's, Luna's
def endB(f):      # end of a cable on Bob's side: in his hand, then pulled up and over the tower
    a=HB+[0,0,TZ]; top=np.array([-HX,YC,TZ+ZT+.010]); L0=np.linalg.norm(a-top); dl=length(f)-LEN0
    if f<=LET: return a+[-.006*math.sin(f*.3)*sm(40,80,f),0,0]
    k=max(.045,L0-dl); ang=math.atan2(a[2]-top[2],a[0]-top[0]); ang=ang+(1.0*sm(LET,LET+22,f))+.25*math.exp(-max(0,f-LET-16)/14.)*math.sin(max(0,f-LET-16)*.35); return top+[k*math.cos(ang),0,k*math.sin(ang)]
def grip(s,d): return lambda f,Sm:None
def hold_bob(f,Sm):
    o={}; lg=sm(LET-2,LET+8,f); w_=sm(LET+2,LET+18,f); nod=sm(250,272,f)
    for k,d in(('l',1),('r',-1)):
        a=HB+[0,0,TZ]; a[1]*=d; p=a+[-.006*math.sin(f*.3)*sm(40,80,f)-.035*lg,0,.0]
        if k=='r': p=p*(1-w_)+np.array([-.70,-.24,1.46+.02*math.sin(f*.5)])*w_ if not nod else (np.array([-.70,-.24,1.46])*(1-nod)+np.array([-.80,-.20,1.02])*nod); fd=np.array([.90,0,-.35])*(1-w_)+np.array([.10+.35*math.sin(f*.5)*(1-nod),-.25,.95])*w_; n=np.array([0,1.,0])*(1-w_)+np.array([.55,-.80,.1])*w_
        else: fd=np.array([.90,0,-.35]); n=np.array([0,-1.,0])
        o[k]=(p,tuple(fd),tuple(n),1-sm(LET+10,LET+34,f)*(k=='l')-nod*.0)
    return o
def hold_luna(f,Sm): return {k:(HL*[1,d,1]+[.006*math.sin(f*.3+1)*sm(40,80,f),0,TZ],(-.90,0,-.35),(0,-d*-1.,0),1.) for k,d in(('l',-1),('r',1))}
def push(f,Sm): X=xa(min(f,GA[0]+30)); u=sm(6,26,f); g=sm(GA[0]+24,GA[0]+40,f); w=1-sm(GA[0]+40,GA[0]+64,f); return {'r':((X-.150-.06*(1-u)-.05*g,-.02-.05*(1-u),TZ+DK+.085+.05*(1-u)+.03*g),(.80,.10,-.45+.3*g),(.70,.20,-.10),u*w)}
f0=lambda f,x,y:(0.,UP)
yw=lambda K_,a:(lambda f:(K_(f)[0]+a,)+tuple(K_(f)[1:]))      # the clips look 35 degrees aside: turn the head back
bob=lambda **q:dict(dict(clip='shrug2',start=lambda i:12+max(0,i)*.22,floor=f0,neck=.4),**q)
luna=lambda **q:dict(dict(clip='scare2',start=idle(.21),floor=f0,neck=.4),**q)
TAKES=dict(
 A=dict(N=NS['A'],cast=dict(Bob=bob(x=-1.02,y=.06,stand=(-1.02,.06),aim=-18,hold=push,curl=(20,26,20),lift=lambda f:-9*sm(6,26,f)*(1-sm(GA[0]+30,GA[0]+56,f)),keys=lambda f:(-4-34*sm(118,134,f),-14+4*sm(60,100,f)+10*sm(118,136,f),0)),
  Luna=luna(x=.92,y=.26,stand=(.92,.26),aim=-142,lift=0,curl=(16,20,14),keys=lambda f:(60*sm(85,145,f),-8,0)))),
 H=dict(N=NS['H'],cast=dict(Bob=bob(x=-1.08,y=.0,stand=(-1.08,.0),aim=-8,hold=hold_bob,curl=dict(l=(64,78,50),r=(64,78,50)),lift=lambda f:3*sm(30,70,f)*(1-sm(LET-4,LET+10,f)),keys=lambda f:(-8-40*sm(LET-26,LET-12,f)*(1-sm(LET+16,LET+28,f))-38*sm(270,286,f),-10+4*sm(60,100,f)+8*sm(LET-26,LET-12,f)*(1-sm(LET+16,LET+28,f))+8*sm(270,286,f),0)),
  Luna=luna(x=1.10,y=.14,stand=(1.10,.14),aim=192,hold=hold_luna,curl=(64,78,50),lift=lambda f:3*sm(30,70,f)*(1-sm(LET+4,LET+24,f)),keys=lambda f:(60*sm(85,145,f)-16+22*sm(LET+30,LET+46,f),-6,0)))))
for T_ in TAKES.values():
    for c in T_['cast'].values(): c['keys']=yw(c['keys'],33)
bn=((-1.2,-6.4,4.2),(0,-.2,1.5),300)
SHOTS={s:dict(N=NS[s],who=['Bob','Luna'],bounce=bn) for s in TAKES}
def truck(K,nm,col,fx,z0):      # toy truck: body, load, cab, wheels; fx(f) = place, z0(x,f) = road height
    s=SC; m=K.mat(nm+'m',col,rough=.28,coat=.7); dk=K.mat(nm+'t',(.025,.025,.028),rough=.6); gl=K.mat(nm+'g',(.10,.16,.20),rough=.08,coat=1.); st=K.mat(nm+'s',(.7,.7,.72),rough=.25,metal=1)
    P=[(K.box(nm+n,tuple(q*s for q in d),(0,0,0),mm,b*s),tuple(q*s for q in c)) for n,d,mm,b,c in(('bed',(.52,.34,.07),m,.015,(-.10,0,.17)),('load',(.40,.27,.18),st,.02,(-.13,0,.30)),('cab',(.21,.33,.27),m,.045,(.24,0,.29)),('win',(.11,.335,.10),gl,.02,(.27,0,.345)),('wind',(.02,.26,.10),gl,.008,(.342,0,.345)))]; r=.09*s
    W=[(K.cyl(f'{nm}wh{i}{d}',r,.07*s,(0,0,0),dk,None,.02*s,36),K.cyl(f'{nm}hub{i}{d}',.04*s,.08*s,(0,0,0),st,None,.008*s,20),x*s,d) for i,x in enumerate((-.24,.22)) for d in(-1,1)]
    def pose(f): X=fx(f); a,b=z0(X-.24*s,f),z0(X+.22*s,f); return X,(a*.22+b*.24)/.46,math.atan2(b-a,.46*s)
    for o,(x,yy,z) in P: K.key(o,lambda f,x=x,yy=yy,z=z:((lambda X,Z,t:((X+x*math.cos(t)-z*math.sin(t),yy,Z+x*math.sin(t)+z*math.cos(t)),(0,-t,0)))(*pose(f))))
    for wh,hb,x,d in W:
        for o in(wh,hb): K.key(o,lambda f,x=x,d=d:((lambda X,Z,t:((X+x*math.cos(t)-r*math.sin(t),d*.17*s,Z+x*math.sin(t)+r*math.cos(t)),(math.pi/2,0,0)))(*pose(f))))
def set_(G):
    K=Kit(G); shot=G['shot']; K.park(); TT=range(K.F0,K.F0+K.T); wd=K.wood('bank',(.40,.22,.10),(.62,.40,.21),axis=0,rough=.5); tw=K.wood('tower',(.50,.30,.14),(.76,.53,.30),axis=2,rough=.45); rd=K.mat('road',(.62,.60,.55),rough=.75); wl=K.mat('line',(.93,.92,.88),rough=.7); sg=K.mat('string',(.74,.05,.03),rough=.6)
    for d in(-1,1): K.box(f'bank{d}',(.34,.34,DK-.004),(d*(HX+.17),0,TZ+(DK-.004)/2),wd,.006)
    n=140; x=np.linspace(-HX-.30,HX+.30,n); h=.0028; fx,sag,wid=(xa,sagA,.085) if shot=='A' else (xb,sagB,DW)
    zr=lambda X,f:TZ+DK+h-(float(sag(X,f)) if abs(X)<HX else 0)
    def strip(nm,w,m,dz):
        F=[]
        for f in TT: z=TZ+DK-np.where(np.abs(x)<HX,sag(x,f),0)+dz; F.append(np.concatenate([np.c_[x,np.full(n,e*w),z+q] for e,q in((-1,0),(1,0),(1,-2*h),(-1,-2*h))]))
        f_=[(a*n+i,a*n+i+1,((a+1)%4)*n+i+1,((a+1)%4)*n+i) for a in range(4) for i in range(n-1)]+[(0,n,2*n,3*n),(4*n-1,3*n-1,2*n-1,n-1)]; o=K.mesh(nm,F[0],f_,m,False); K.anim(o,F)
    strip('roadb',wid,rd,h); strip('roadl',.004,wl,h+.0008)
    if shot=='H':
        for d in(-1,1):
            for e in(-1,1): K.box(f'tower{d}{e}',(.040,.032,ZT+.004),(d*(HX+.006),e*YC,TZ+(ZT+.004)/2),tw,.004); K.cyl(f'pulley{d}{e}',.012,.040,(d*HX,e*YC,TZ+ZT),K.mat('brass',(.80,.56,.20),rough=.2,metal=1),(math.pi/2,0,0),.002,32)
            K.box(f'beam{d}',(.032,2*YC+.02,.034),(d*(HX+.006),0,TZ+ZT-.050),tw,.004)
        hx=np.linspace(-HX,HX,NH+2)[1:-1]
        for e in(-1,1):
            F=[]
            for f in TT: u=np.linspace(-HX,HX,61); z=TZ+cab(u,f)+.012; a=endB(f)*[1,e,1]; b=np.array([HL[0]+.006*math.sin(f*.3+1)*sm(40,80,f),e*YC,TZ+HL[2]]); top=np.array([-HX,e*YC,TZ+ZT+.012]); tb=top*[-1,1,1]; q=(a-top)/max(1e-6,np.linalg.norm(a-top)); q2=(b-tb)/np.linalg.norm(b-tb); F.append(np.r_[[a+q*.075*(1 if f<=LET else .4)],[a],[top+(a-top)*.5],np.c_[u,np.full(61,e*YC),z],[tb+(b-tb)*.5],[b],[b+q2*.075]])
            K.tube(f'cable{e}',np.array(F),.0062,sg,10)
            for i,x0 in enumerate(hx): K.tube(f'hang{e}{i}',np.array([[(x0,e*YC,TZ+float(cab(x0,f))+.012),(x0,e*YC,TZ+float(DK-sagB(x0,f))-.006),(x0,e*(DW-.01),TZ+float(DK-sagB(x0,f))-.007)] for f in TT]),.0026,sg,6)
    truck(K,'truck',(.80,.42,.02) if shot=='H' else (.03,.20,.62),fx,zr)
    K.box('tab',(1.62,.50,.04),(0,0,TZ-.0205),wd,.006); tl=K.wood('tablel',(.40,.22,.10),(.62,.40,.21),axis=2,rough=.5); [K.box(f'tleg{sx}{sy}',(.05,.05,TZ-.04),(sx*.74,sy*.20,(TZ-.04)/2),tl,.006) for sx in(-1,1) for sy in(-1,1)]
def faces(G,shot):
    face,b=G['face'],G['blink']; w=lambda *a:list(a); N=NS[shot]
    if shot=='A':
        g=GA[0]+34; face('Bob',dict(mouthSmile=w((1,.7),(g,.6),(g+26,.0)),eyeWide=w((g,.0),(g+18,.9),(N,.2)),jawOpen=w((g+6,.0),(g+20,.5),(g+50,.1)),browInnerUp=w((g,.1),(g+20,1.),(N,.9)),mouthFrown=w((g+30,.0),(g+56,.8),(N,.8)),eyeBlink=b([20,g+6,g+46,g+78]))); face('Luna',dict(mouthSmile=w((1,.4),(g+50,.7),(N,.8)),browInnerUp=w((g,.2),(g+20,.6),(N,.4)),eyeBlink=b([28,g+24,g+70])))
    else:
        L=LET; face('Bob',dict(mouthPress=w((20,.2),(70,.8),(L-40,.6),(L-24,.0)),mouthSmile=w((L-34,.1),(L-18,1.),(L+8,1.),(L+18,.0)),browInnerUp=w((60,.2),(L-16,.5),(L+22,1.),(N,1.)),eyeWide=w((L+8,.0),(L+20,1.),(N,.5)),jawOpen=w((L-16,.2),(L+8,.2),(L+22,.6),(N,.2)),mouthFrown=w((L+40,.0),(L+64,.6)),eyeBlink=b([26,84,140,L-20,L+36,L+72]))); face('Luna',dict(mouthSmile=w((1,.4),(150,.8),(L,.7),(L+12,.0),(L+60,.4)),mouthPress=w((30,.1),(70,.5),(140,.1)),eyeWide=w((L+2,.0),(L+12,1.),(L+50,.2)),jawOpen=w((L+2,.0),(L+12,.6),(L+44,.1)),browInnerUp=w((1,.2),(L,.3),(L+12,1.),(N,.6)),eyeBlink=b([34,98,158,L+30,L+66])))
if __name__=='__main__': print('bare road deepest',round(max(float(sagA(x,160).max()) for x in[np.linspace(-HX,HX,99)]),3),'of',DK,'road on the ground at',next(f for f in range(LET,300) if fell(f)>DMAX*.97),'cable drawn in',round(length(260)-LEN0,3),'of',round(float(np.linalg.norm(HB+[0,0,TZ]-np.array([-HX,YC,TZ+ZT]))),3),'road z',TZ+DK,'tower top',TZ+ZT)
