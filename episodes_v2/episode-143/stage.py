"""Ep 143: a water wheel. Bob lifts a brass weight of 11 kg a hand high, shakes, and has to put it down. Then Luna opens the tap: the buckets on one side fill and get heavy, the wheel turns, winds up the cord and lifts the same weight.
Scenes: A (Bob lifts), B (the water lifts). The wheel is worked out in its own units and made larger by Q. Units: people 1.7 tall; z 0 = floor."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,idle,smooth as sm,tank,pool,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; UP=np.array([0,0,1.]); NS=dict(A=175,B=345); N=NS['B']; MB=.5; Q=.30; TZ=.34; SLOW=1.; DT=1/(30*SLOW); G_=9.8/Q; CX,CZ=-.95,1.80; R,RI,WD=1.15,.70,.62; NB=12; ST=2*math.pi/NB; LEAN=.34; TH=.035      # axle; outer and inner radius and width of the buckets; number of buckets; how far the tips lean back; blade thickness
SX,SZ,V0=CX+.55,CZ+R+.42,1.2; RS=.12; OPEN=44; Q0=.24; YS=-.62; PX,PZ,PR=1.55,4.22,.20; NUT0=1.9; NW=.40; HGT=.62; X1=PX+PR      # spout; speed of the water there; radius of the spool; frame the tap opens; water per second (area, times the width); plane of the cord; pulley; the pedestal; the weight in units of water (.40*Q^3 = 10.8 litres); height of its bar
BL=[(RI-.01,0.),(RI+.20,-.03),(RI+.34,-LEAN*.55),(R,-LEAN)]      # blade: radius, angle from its root
def cell(i,a):      # bucket i between blade i and blade i+1, wheel turned by a; (x,z) from the axle; angle from straight up, clockwise
    A=[(r,t+i*ST+a+TH/2/r) for r,t in BL]; B=[(r,t+(i+1)*ST+a-TH/2/r) for r,t in BL]; m=[(R,A[-1][1]+(B[-1][1]-A[-1][1])*u) for u in(.25,.5,.75)]; d=[(RI,B[0][1]+(A[0][1]-B[0][1])*u) for u in(.33,.67)]; P=A+m+B[::-1]+d; return np.array([(r*math.sin(t),r*math.cos(t)) for r,t in P])
def cut(P,h):
    O=[]
    for (x0,z0),(x1,z1) in zip(P,np.roll(P,-1,0)):
        if z0<=h: O.append((x0,z0))
        if (z0<h)!=(z1<h) and z0!=z1: t=(h-z0)/(z1-z0); O.append((x0+(x1-x0)*t,h))
    return np.array(O)
def area(P):
    if len(P)<3: return 0.,0.
    x,z=P[:,0],P[:,1]; X,Z=np.roll(x,-1),np.roll(z,-1); c=x*Z-X*z; s=c.sum()/2; return abs(s),((x+X)*c).sum()/(6*s) if abs(s)>1e-9 else 0.
def level(P,A):
    lo,hi=P[:,1].min(),P[:,1].max()
    for _ in range(15):
        h=(lo+hi)/2
        if area(cut(P,h))[0]<A: lo=h
        else: hi=h
    return hi
FT=lambda z:(-V0+math.sqrt(V0*V0+2*G_*max(0.,SZ-z)))/G_
def run():
    a,w=.10,0.; W=np.zeros(NB); out=[]; ang=[]; spill=[]; hist=[]; arr=OPEN+FT(CZ+R-.15)/DT
    for f in range(-10,NS['B']+12):
        C=[cell(i,a) for i in range(NB)]; lost=np.zeros(NB)
        th0=math.asin(min(1,(SX-CX)/R)); k=int(math.floor((th0+LEAN*.9-a)/ST))%NB
        if f>=arr: W[k]+=Q0*DT
        tq=0.; H=np.full(NB,-9.)
        for i in range(NB):
            hs=min(C[i][3:8,1]); cap=area(cut(C[i],hs))[0]
            if W[i]>cap: lost[i]=min(W[i]-cap,max(.25*(W[i]-cap),.004)); W[i]-=lost[i]
            if W[i]<2e-4: lost[i]+=W[i]; W[i]=0.
            if W[i]>0: h=level(C[i],W[i]); H[i]=h; tq+=W[i]*WD*G_*area(cut(C[i],h))[1]
        ld=NW*G_*RS; net=tq-ld-w*1.5; hold=w<=0 and net<0; I=1.0+W.sum()*WD
        w=0. if hold else max(0.,w+net/I*DT); a+=w*DT; out.append((W.copy(),H)); ang.append(a); spill.append(lost); hist.append((tq,w))
    return np.array(ang),out,np.array(spill),hist
ANG,WAT,SP,HIST=run(); ix=lambda f:min(max(int(round(f))+10,0),len(ANG)-1); an=lambda f:float(ANG[ix(f)]); rise=lambda f:RS*(an(f)-ANG[0]); TURN=next(f for f in range(1,NS['B']) if rise(f)>.03)
TX,TY,TT_=1.55,.72,.55; LV=.36
TX,TY,TT_=1.55,.72,.55; LV=.36
W=lambda x,y,z:np.array([Q*x,Q*y,TZ+.0004+Q*z]); BX,BY=.87,.02; AIM=math.atan2(Q*YS-BY,Q*X1-BX); BD=np.array([math.cos(AIM),math.sin(AIM),0]); BL_=np.array([-BD[1],BD[0],0])      # where Bob stands, facing the weight; his left
def liftA(f): return .115*sm(34,62,f)*(1-sm(112,134,f))*(1+.045*math.sin(f*1.1)*sm(62,90,f))      # how high Bob gets it (m)
up=lambda shot,f:(liftA(f)/Q if shot=='A' else rise(f))      # machine units
bar=lambda shot,f:W(X1,YS,NUT0+up(shot,f)+HGT)
def bob_h(f,Sm): b=bar('A',f); u=sm(4,26,f)*(1-sm(142,164,f)); return {k:(b+BL_*d*.062+np.array([0,0,.024+.10*(1-u)])-BD*.012,tuple(BD*.86+np.array([0,0,-.42])),(.0,.0,-1.),u) for k,d in(('l',1),('r',-1))}
LP=np.array([Q*SX,.30,TZ+Q*(SZ+.42)+.085]); LL=.20; lev=lambda f:math.radians(180+52*sm(OPEN-12,OPEN+4,f)); LE=lambda f:LP+LL*np.array([math.cos(lev(f)),math.sin(lev(f)),0])      # lever of the tap
def luna_h(f,Sm): u=sm(6,28,f)*(1-sm(OPEN+22,OPEN+46,f)); a=lev(f); return {'l':(LE(f)+[-.018*math.cos(a)*0,0,.022+.05*(1-u)],(.62,-.74,-.18),(0,-.05,-1.),u)}
f0=lambda f,x,y:(0.,UP)
yw=lambda K_,a:(lambda f:(K_(f)[0]+a,)+tuple(K_(f)[1:]))      # the clips look 35 degrees aside: turn the head back
DEG=math.degrees(AIM)%360; BP=(BX,BY)
bob=lambda **q:dict(dict(clip='shrug2',start=lambda i:12+max(0,i)*.20,floor=f0,neck=.4,curl=(66,80,52),x=BX,y=BY,stand=BP),**q)
luna=lambda **q:dict(dict(clip='scare2',start=idle(.21),floor=f0,neck=.4,curl=(44,54,36),x=-.67,y=.42,stand=(-.67,.42)),**q)
TAKES=dict(
 A=dict(N=NS['A'],cast=dict(Bob=bob(aim=DEG,hold=bob_h,lift=lambda f:-7*sm(4,26,f)*(1-sm(36,60,f))+4*sm(40,62,f)*(1-sm(108,130,f))-5*sm(112,132,f)*(1-sm(144,164,f)),keys=lambda f:(14,-10+4*sm(60,100,f)+4*sm(36,60,f),0)),Luna=luna(aim=-62,lift=0,keys=lambda f:(60*sm(85,145,f)+4,-5,0)))),
 B=dict(N=NS['B'],cast=dict(Luna=luna(aim=-66,hold=luna_h,lift=0,keys=lambda f:(60*sm(85,145,f)+8,2-8*sm(OPEN+10,OPEN+30,f),0)),Bob=bob(aim=DEG+18,keys=lambda f:(0,-5+4*sm(60,100,f)+7*sm(TURN+20,TURN+140,f),0)))))
for T_ in TAKES.values():
    for c in T_['cast'].values(): c['keys']=yw(c['keys'],33)
bn=((-1.2,-6.4,4.2),(0,-.2,1.5),300)
SHOTS={s_:dict(N=NS[s_],who=['Bob','Luna'],bounce=bn) for s_ in TAKES}
def set_(G):
    K=Kit(G); shot=G['shot']; K.park(); TT=range(K.F0,K.F0+K.T); root=K.bpy.data.objects.new('wroot',None); K.col.objects.link(root); root.scale=(Q,)*3; root.location=(0,0,TZ+.0004); had=set(K.bpy.data.objects); B_=shot=='B'; OP=OPEN if B_ else 9999; an=(lambda f:float(ANG[ix(f)])) if B_ else (lambda f:float(ANG[0])); WT0=(np.zeros(NB),np.full(NB,-9.)); wat=(lambda f:WAT[ix(f)]) if B_ else (lambda f:WT0); SPL=SP if B_ else SP*0; wa=K.mat('water',(.06,.42,.95),rough=.02,trans=.5,ior=1.33,coat=.3); re=K.mat('blade',(.80,.09,.04),rough=.35,coat=.4); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); st=K.mat('steel',(.60,.61,.63),rough=.25,metal=1); wd=K.wood('base',(.36,.20,.09),(.58,.37,.19),axis=0,rough=.5); wz=K.wood('postw',(.36,.20,.09),(.58,.37,.19),axis=2,rough=.5); wl=K.wood('light',(.62,.42,.22),(.82,.62,.38),axis=0,rough=.5); gl=K.mat('glass',(.97,.99,.985),rough=0,trans=1,ior=1.2); cu=K.mat('tub',(.86,.84,.78),rough=.35,coat=.5); cd=K.mat('cord',(.78,.70,.55),rough=.8)
    spin=lambda o,y=0.:K.key(o,lambda f:((CX,y,CZ),(0,an(f),0)))
    def part(nm,V,F,m,y=0.,sm_=True): o=K.mesh(nm,V,F,m,sm_); spin(o,y); return o
    q=np.linspace(0,2*math.pi,96,endpoint=False)
    def disc(nm,r0,r1,h,y,m):      # a flat ring round the axle (y)
        c=np.stack([np.sin(q),np.cos(q)],1); V=[]
        for r,d in((r0,-1),(r1-.01,-1),(r1,-.6),(r1,.6),(r1-.01,1),(r0,1)): V.append(np.c_[r*c[:,0],np.full(96,d*h/2),r*c[:,1]])
        k=6; V=np.concatenate(V); F=[(i*96+j,((i+1)%k)*96+j,((i+1)%k)*96+(j+1)%96,i*96+(j+1)%96) for i in range(k) for j in range(96)]; o=part(nm,V,F,m,y); b=o.modifiers.new('e','EDGE_SPLIT'); b.split_angle=.6; return o
    disc('drum',.05,RI,WD-.02,0,wl)
    for s,nm in((-1,'f'),(1,'b')): g=disc('side'+nm,.16,R+.04,.03,s*(WD/2+.015),gl); g.visible_shadow=False
    P=np.array([(r*math.sin(t),r*math.cos(t)) for r,t in [(np.interp(u,range(4),[b[0] for b in BL]),np.interp(u,range(4),[b[1] for b in BL])) for u in np.linspace(0,3,19)]]); d=np.gradient(P,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]; nr=np.c_[-d[:,1],d[:,0]]; L=np.concatenate([P+nr*TH/2,(P-nr*TH/2)[::-1]]); n=len(L); y=WD/2-.004
    for i in range(NB):
        c,s=math.cos(i*ST),math.sin(i*ST); M=np.array([(x*c+z*s,-x*s+z*c) for x,z in L]); o=part(f'blade{i}',[(x,-y,z) for x,z in M]+[(x,y,z) for x,z in M],[(j,(j+1)%n,n+(j+1)%n,n+j) for j in range(n)]+[tuple(range(n))[::-1],tuple(range(n,2*n))],re); b=o.modifiers.new('e','EDGE_SPLIT'); b.split_angle=.7
    # axle, spool with a white mark, bearing post behind
    K.cyl('axle',.05,2.0,(CX,.24,CZ),st,(math.pi/2,0,0),.01,32); disc('spool',.03,RS-.012,.22,YS,br); [disc(f'flange{d}',.03,RS+.10,.03,YS+d*.125,br) for d in(-1,1)]; o=K.box('mark',(.04,.012,.15),(0,0,0),K.mat('markw',(.92,.9,.85),rough=.5),.004)
    for v in o.data.vertices: v.co.z+=.14; v.co.y+=YS-.146
    spin(o); K.box('axpost',(.34,.30,CZ+.24),(CX,TY+.40,(CZ+.24)/2),wz,.025); K.box('axfoot',(1.3,.80,.13),(CX,TY+.48,.065),wd,.025)
    # water in the buckets
    m=40; fr=[]; w2=WD/2+.002
    for f in TT:
        W,H=wat(f); a=an(f); V=[]
        for i in range(NB):
            p=np.tile([0.,.3],(m,1))
            if W[i]>.0012:
                c=cell(i,a); mid=c.mean(0); c=mid+(c-mid)*1.012; q_=cut(c,H[i])
                if len(q_)>=3:
                    j=int(np.lexsort((q_[:,0],-np.round(q_[:,1],4)))[0]); q_=np.roll(q_,-j,0); e=np.r_[0,np.cumsum(np.linalg.norm(np.diff(np.r_[q_,q_[:1]],axis=0),axis=1))]; u=np.linspace(0,e[-1],m,endpoint=False); qq=np.r_[q_,q_[:1]]; p=np.c_[np.interp(u,e,qq[:,0]),np.interp(u,e,qq[:,1])]
            V+=[np.c_[p[:,0]+CX,np.full(m,-w2),p[:,1]+CZ],np.c_[p[:,0]+CX,np.full(m,w2),p[:,1]+CZ]]
        fr.append(np.concatenate(V))
    F=[]
    for i in range(NB): o_=2*m*i; F+=[(o_+j,o_+m+j,o_+m+(j+1)%m,o_+(j+1)%m) for j in range(m)]+[tuple(o_+j for j in range(m)),tuple(o_+m+j for j in range(m))[::-1]]
    o=K.mesh('water',fr[-1],F,wa,False); o.visible_shadow=False; K.anim(o,fr)
    # the falling stream: down to whatever is under it (water, blade or drum)
    def under(f):
        W,H=wat(f); a=an(f); x=SX-CX; zz=CZ+math.sqrt(RI*RI-x*x)
        for z in np.arange(R+.02,.55,-.02):
            r=math.hypot(x,z); t=math.atan2(x,z)
            if r>R: continue
            if r<=RI: return CZ+z
            g=np.interp(r,[b[0] for b in BL],[b[1] for b in BL]); u=((t-a-g)/ST); i=int(math.floor(u))%NB; fz=(u%1)*ST*r
            if fz<TH or fz>ST*r-TH or z<H[i]: return CZ+z
        return zz
    k=20; q=np.linspace(0,2*math.pi,k,endpoint=False)
    def tubes(nm,n,fn):      # fn(f) -> n x 5 (x,y,z, half size across x, half size across y)
        fr=[]
        for f in TT: A=fn(f); fr.append((A[:,None,:3]+np.stack([A[:,None,3]*np.cos(q),A[:,None,4]*np.sin(q),np.zeros((len(A),k))],-1)).reshape(-1,3))
        o=K.mesh(nm,fr[-1],[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(n-1) for j in range(k)]+[tuple(range(k))[::-1],tuple((n-1)*k+j for j in range(k))],wa); o.visible_shadow=False; K.anim(o,fr)
    def jet(f):
        A=np.zeros((46,5)); t=max(0.,(f-OP)*DT); s=min(V0*t+.5*G_*t*t,SZ-under(f)+.03)
        for i,d in enumerate(np.linspace(0,s,46)): v=math.sqrt(V0*V0+2*G_*d); r=math.sqrt(Q0*WD/(math.pi*v))*(1+.05*math.sin(5*d-1.4*f))*min(1.,s*8); A[i]=(SX,0,SZ-d,r*(.4 if i in(0,45) else 1),r*(.4 if i in(0,45) else 1))
        return A
    tubes('jet',46,jet)
    # water leaving the buckets at the bottom
    FLOOR=LV-.03
    def tip(i,f): c=cell(i,an(f)); return min(c[3:8],key=lambda p:p[1])
    SM=np.stack([np.convolve(SPL[:,i],np.hanning(7)/np.hanning(7).sum(),'same') for i in range(NB)],1)
    for i in range(NB):
        def fall(f,i=i):
            x,z=tip(i,f); h=max(.05,CZ+z-FLOOR); tf=math.sqrt(2*h/G_)/DT; A=np.zeros((22,5)); on=False
            for j,u in enumerate(np.linspace(0,1,22)):
                e=f-tf*u; x,z=tip(i,e); t=tf*u*DT; s=float(np.interp(e+10,np.arange(len(SM)),SM[:,i]))*WD/DT; v=.75+G_*t; th=min(.07,s/(v*WD*.8)); th=0. if th<.004 else max(th,.012); A[j]=(CX+x,0,CZ+z-.5*G_*t*t,th,WD*.42*min(1,th/.02)*(1-.25*u)); on|=th>0
            if not on: A[:]=(CX,0,CZ,0,0)
            return A
        tubes(f'spill{i}',22,fall)
    tank(K,'tub',TX,TY,TT_,(CX,0,0),.07,.10,cu).visible_shadow=True; pool(K,'pool',TX,TY,lambda f:LV+(.10*sm(TURN,N,f) if B_ else 0),wa,(CX,0,0),.10,None,lambda f,x,y:(.012*math.sin(6*x-.55*f)*math.cos(5*y+.37*f)+.008*math.sin(9*x+.8*f))*(sm(TURN+30,TURN+60,f) if B_ else .3))
    # spout: a brass pipe from a post behind
    K.tube('pipe',[(SX,1.55-.02*i,SZ+.42) for i in range(66)]+[(SX,.25-.25*math.sin(t),SZ+.42-.25*(1-math.cos(t))) for t in np.linspace(.08,math.pi/2,14)]+[(SX,0,SZ+.17-.017*i) for i in range(1,11)],.17,br,28); K.lathe('mouth',[(.145,-.02),(.205,-.02),(.205,.10),(.17,.12)],br,(SX,0,SZ),48); K.box('pipepost',(.42,.36,SZ+.72),(SX,1.62,(SZ+.72)/2),wz,.025); K.box('pipefoot',(1.1,.8,.13),(SX+.05,1.75,.066),wd,.025)
    # cord, pulley and the weight
    from mathutils import Matrix as M
    nz=lambda f:NUT0+up(shot,f); sw=lambda f:(.05*math.sin((f-TURN)*.095)*sm(TURN,TURN+20,f)*math.exp(-max(0,f-TURN)/180) if B_ else 0.)
    c=np.array([PX-CX,PZ-CZ]); D=np.linalg.norm(c); ph=math.atan2(c[1],c[0]); be=math.asin((PR+RS)/D); t0=ph+be; n1=np.array([math.sin(t0),-math.cos(t0)]); A_=np.array([CX,CZ])+n1*RS; B2=np.array([PX,PZ])-n1*PR; a0=math.atan2(B2[1]-PZ,B2[0]-PX); arc=[(PX+PR*math.cos(t),YS,PZ+PR*math.sin(t)) for t in np.linspace(a0,0,16)]
    top=[(A_[0]+(B2[0]-A_[0])*u,YS,A_[1]+(B2[1]-A_[1])*u) for u in np.linspace(0,1,10)][:-1]+arc; u_=np.linspace(.04,1,26)
    def drop(f): z1=nz(f)+HGT+.02; h=PZ-z1; ex=0. if B_ else up(shot,f); bow=math.sqrt(max(0.,ex)*(h+ex)*.40); s_=np.sin(np.pi*u_); return [(X1+BD[0]*-.0+bow*.8*s_[i]*-BD[0],YS-bow*.5*s_[i]*0,PZ-h*u_[i]-.0) for i in range(26)]
    K.tube('cord',[top+drop(f) for f in TT],.016,cd,8); K.lathe('wound',[(RS-.02,-.05),(RS+.012,-.05),(RS+.018,0),(RS+.012,.05),(RS-.02,.05)],cd,(CX,YS,CZ),48,(math.pi/2,0,0))
    pw=K.lathe('pulley',[(0,-.06),(PR+.05,-.06),(PR+.05,-.045),(PR-.02,0),(PR+.05,.045),(PR+.05,.06),(0,.06)],br,(0,0,0),64); b=pw.modifiers.new('e','EDGE_SPLIT'); b.split_angle=.35; K.key(pw,lambda f:((PX,YS,PZ),(math.pi/2,(rise(f) if B_ else 0.)/PR,0))); K.cyl('pulleypin',.035,1.9,(PX,YS+.85,PZ),st,(math.pi/2,0,0),.008,24); K.box('ppost',(.26,.26,PZ+.2),(PX-.10,1.05,(PZ+.2)/2),wz,.025); K.box('pfoot',(.95,.95,.13),(PX-.10,1.08,.066),wd,.025)
    WH=.373; wr=K.bpy.data.objects.new('weightroot',None); K.col.objects.link(wr); yawb=math.atan2(BL_[1],BL_[0]); parts=[K.lathe('weight',tight([(0,0),(.185,0),(.200,.015),(.200,WH-.015),(.185,WH),(0,WH)]),br,(0,0,0),96)]      # 1.27 litres of brass: 10.8 kg
    parts+=[K.cyl('weightbar',.034,.68,(0,0,HGT),st,(0,math.pi/2,0),.008,32)]+[K.cyl(f'weightleg{d}',.022,HGT-WH+.02,(d*.13,0,(HGT+WH)/2),st,None,.004,24) for d in(-1,1)]+[K.cyl('weightknot',.045,.07,(0,0,HGT),cd,(0,math.pi/2,0),.015,24)]
    for o in parts: o.parent=wr
    K.key(wr,lambda f:((X1+sw(f)*.25,YS,nz(f)+.002),(sw(f)*.6,0,yawb)))
    K.box('pedestal',(.62,.62,NUT0-.10),(X1,YS,(NUT0-.10)/2),wz,.025); K.box('pedtop',(.74,.74,.10),(X1,YS,NUT0-.05),wd,.02)
    for o in set(K.bpy.data.objects)-had:
        if o.parent is None: o.parent=root
    # lever of the tap on top of the pipe
    K.cyl('tapstem',.016,.075,(LP[0],LP[1],LP[2]-.030),br,None,.003,32); lv=K.box('taplever',(LL+.03,.026,.014),(0,0,0),K.mat('tapred',(.80,.06,.04),rough=.35,coat=.5),.006)
    for v in lv.data.vertices: v.co.x+=LL/2
    K.key(lv,lambda f:(tuple(LP+[0,0,.012]),(0,0,lev(f) if B_ else math.pi)))
    tp=K.wood('platw',(.40,.22,.10),(.62,.40,.21),axis=0,rough=.5); K.box('plat',(1.46,.53,.05),(-.06,-.02,TZ-.025),tp,.006); K.box('platback',(1.10,.42,.05),(.06,.455,TZ-.025),tp,.006); tl=K.wood('platl',(.40,.22,.10),(.62,.40,.21),axis=2,rough=.5); [K.box(f'pleg{a}{b}',(.07,.07,TZ-.05),(x,y,(TZ-.05)/2),tl,.006) for a,x in enumerate((-.74,-.06,.62)) for b,y in enumerate((-.23,.19))]+[K.box(f'plegb{a}',(.07,.07,TZ-.05),(x,.61,(TZ-.05)/2),tl,.006) for a,x in enumerate((-.43,.55))]
def faces(G,shot):
    face,b=G['face'],G['blink']; w=lambda *a:list(a); N=NS[shot]; t=TURN
    if shot=='A': face('Bob',dict(mouthPress=w((26,.0),(40,1.),(108,1.),(122,.0)),eyeSquint=w((34,.0),(56,.7),(108,.8),(122,.0)),browDown=w((30,.0),(50,.8),(108,.9),(124,.0)),noseSneer=w((50,.0),(80,.5),(112,.0)),cheekPuff=w((60,.0),(84,.4),(114,.0)),browInnerUp=w((120,.0),(140,1.),(N,1.)),jawOpen=w((114,.0),(130,.6),(150,.4),(N,.5)),eyeBlink=b([18,118,146]))); face('Luna',dict(mouthSmile=w((1,.3),(70,.3),(130,.8),(N,.8)),browInnerUp=w((1,.3),(80,.9),(N,.5)),eyeWide=w((50,.0),(76,.5),(120,.1)),eyeBlink=b([24,66,132])))
    else: face('Luna',dict(mouthSmile=w((1,.4),(OPEN,.6),(t+20,1.),(N,1.)),browInnerUp=w((1,.3),(t+10,.7),(N,.5)),eyeWide=w((t,.0),(t+20,.5),(N,.2)),eyeBlink=b([20,70,128,190,250,300]))); face('Bob',dict(browInnerUp=w((1,.6),(t+10,1.),(N,.8)),eyeWide=w((t,.1),(t+24,1.),(t+110,.5),(N,.4)),jawOpen=w((1,.15),(t+4,.1),(t+24,.55),(t+90,.35),(N,.3)),mouthSmile=w((t+20,.0),(t+60,.7),(N,1.)),eyeBlink=b([26,84,140,t+70,t+130,310])))
if __name__=='__main__':
    print('weight kg',round(NW*Q**3*1000,1),'brass',round(math.pi*.2**2*.373*Q**3*8500,1),'flow l/s',round(Q0*WD*Q**3*1000,1),'turning from',TURN,'turns at end',round((an(N)-ANG[0])/6.283,2),[(f,round(rise(f)*Q,3)) for f in(120,160,200,240,280,320,360)],'room',round((PZ-PR-.06-NUT0-HGT)*Q,2),'fullest bucket l',round(max(w[0].max() for w in WAT)*WD*Q**3*1000,2)); print('bar',bar('B',1).round(2),'Bob faces',round(DEG),'lever end',LE(1).round(2),LE(99).round(2),'pulley z',W(0,0,PZ)[2].round(2))
