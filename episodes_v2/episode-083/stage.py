"""Ep 83: Luna fills her mug at a thin stream of water. Bob holds his comb next to it: nothing. He rubs the comb on her wool, holds it there again without touching, and the stream bends right out of her mug.
Scenes: N (plain comb), R (rubbing), W (the stream bends). Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,curve,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; UP=np.array([0,0,1.]); NS=dict(N=150,R=130,W=265); SLOW=2.; G=245.; HB=.34; ZT,V0,R0=1.80,5.,.021; ZC=1.46; LC=.46; RC,HC=.105,.19; RBW,HBW=.40,.17; ZW=HB+.085; XB,XL=-1.05,.53      # block; nozzle height, speed and radius of the stream there; comb; mug; bowl and its water
QC=2.55e-9; Sx=np.linspace(.02,LC*.68,16)      # the comb's charge (C), spread along it
MUG=np.array([.060,0,.88])      # middle of the mug's bottom
def tip(shot,f):      # free end of the comb
    if shot=='N': q=1-sm(10,36,f)+sm(104,126,f); return np.array([-.11-.25*q,0,ZC-.20*q+.03*math.sin(f*.16)*sm(36,46,f)*(1-sm(92,104,f))])
    if shot=='R': return np.array([.0+.17*stroke(f),0,1.245])
    q=1-sm(10,38,f)+sm(128,150,f)-sm(172,196,f); return np.array([-.13-.24*q,0,ZC-.20*q+.008*math.sin(f*.13)])
def stroke(f): return math.sin(max(0,f-16)*2*math.pi/24)*sm(16,24,f)*(1-sm(106,114,f))
def accel_t(x,z,ff):      # pull on the stream, units/s^2: the grounded water carries the charge that keeps it at zero volts
    T=np.array([tip('W',q) for q in ff]); dx=(T[:,0][None]-Sx[:,None]-x)*.04; dz=(T[:,2][None]-z)*.04; d=np.sqrt(dx*dx+dz*dz); q=9e9*QC/len(Sx); phi=(q/d).sum(0); Ex=(q*dx/d**3).sum(0); Ez=(q*dz/d**3).sum(0); v=np.sqrt(V0**2+2*G*np.maximum(0,ZT-z)); r=R0*np.sqrt(V0/v)*.04; lam=2*math.pi*8.85e-12*phi/math.log(.10/.0012); k=lam/(1000*math.pi*r*r)/.04; return k*Ex,k*Ez
def stream(shot,f,n=80,zl=ZW):
    T=(-V0+math.sqrt(V0*V0+2*G*(ZT-zl)))/G*1.15; age=np.linspace(0,T,n); x=np.zeros(n); z=np.full(n,ZT); vx=np.zeros(n); vz=np.full(n,-V0); m=40; dt=age/m
    for j in range(m):
        ax,az=accel_t(x,z,f-(age-j*dt)*30*SLOW) if shot=='W' else (0.,0.); vx+=ax*dt; vz+=(az-G)*dt; x+=vx*dt; z+=vz*dt
    return x,z
IN={}      # does the stream fall into the mug at this frame?
def into(shot,f):
    if (shot,f) not in IN: x,z=stream(shot,f,40); xm=float(np.interp(-(MUG[2]+HC),-z,x)); IN[shot,f]=abs(xm-MUG[0])<RC-.016
    return IN[shot,f]
level=lambda shot,f: MUG[2]+.05+(.0005*max(0,f) if shot=='N' else .09)
def holdcomb(shot):
    def h(f,Sm): c=tip(shot,f)+np.array([-LC+.045,0,.012]); return {'r':(c+np.array([0,-.028,-.01]),(.88,.20,.30),(.05,.97,-.1),1.)}
    return h
def holdmug(f,Sm): return {s:(MUG+np.array([.018,k*(RC+.014),HC*.48]),(-.96,0,.10),(0,-k,0),1.) for s,k in(('l',-1),('r',1))}
WO=np.array([.12,0,1.17])      # the wool in her hands
def holdwool(f,Sm): s=.018*stroke(f); return {q:(WO+np.array([s+.02,k*.175,-.005]),(-.93,-k*.15,.1),(0,-k,0),1.) for q,k in(('l',-1),('r',1))}
f0=lambda f,x,y:(0.,UP)
yw=lambda K_,a:(lambda f:(K_(f)[0]+a,)+tuple(K_(f)[1:]))      # the clips look 35 degrees aside: turn the head back
bob=lambda s,**q:dict(dict(clip='shrug2',start=lambda i:12+max(0,i)*.28,x=XB,y=.06,stand=(XB,.06),aim=-3,floor=f0,neck=.4,curl=(44,58,42),hold=holdcomb(s),lift=-4),**q)
luna=lambda **q:dict(dict(clip='scare2',start=lambda i:150+max(0,i)*.25,x=XL,y=.03,stand=(XL,.03),aim=180,floor=f0,neck=.4,curl=(18,26,16),lift=-6),**q)
TAKES=dict(
 N=dict(N=NS['N'],cast=dict(Bob=bob('N',keys=lambda f:(-48*sm(112,130,f),0+5*sm(60,100,f),0)),Luna=luna(hold=holdmug,keys=lambda f:(56*sm(85,145,f),-10+5*sm(36,50,f),0)))),
 R=dict(N=NS['R'],cast=dict(Bob=bob('R',x=-.84,stand=(-.84,.06),keys=lambda f:(0,-4+4*sm(60,100,f),0)),Luna=luna(x=.60,stand=(.60,.03),lift=-3,hold=holdwool,keys=lambda f:(40*sm(85,130,f),-10,0)))),
 W=dict(N=NS['W'],cast=dict(Bob=bob('W',keys=lambda f:(-44*sm(214,232,f),0+5*sm(60,100,f),0)),Luna=luna(hold=holdmug,keys=lambda f:(60*sm(85,145,f),-8-6*sm(40,54,f)+10*sm(84,98,f)-8*sm(150,164,f)+8*sm(206,220,f),0)))))
for T_ in TAKES.values():
    for c in T_['cast'].values(): c['keys']=yw(c['keys'],33)
bn=((-1.2,-6.4,4.2),(0,-.2,1.5),300)
SHOTS={s:dict(N=NS[s],who=['Bob','Luna'],bounce=bn) for s in TAKES}
def set_(G_):
    K=Kit(G_); shot=G_['shot']; K.park(); TT=range(K.F0,K.F0+K.T); wt=K.mat('water',(.90,.97,.99),rough=0,trans=1,ior=1.333); br=K.mat('brass',(.80,.56,.20),rough=.16,metal=1); wd=K.wood('stand',(.45,.27,.13),(.70,.48,.27),axis=2,rough=.5); wx=K.wood('dstand',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); tl=K.mat('combred',(.62,.03,.05),rough=.16,coat=.6); en=K.mat('enamel',(.88,.88,.85),rough=.18,coat=.6); rim=K.mat('rimblue',(.04,.10,.34),rough=.25,coat=.5)
    # comb: teeth down, handle towards Bob
    pcs=[(K.box('comb',(LC,.020,.050),(0,0,0),tl,.007),(-LC/2,0,.045))]
    for i in range(26): pcs.append((K.box(f'tooth{i}',(.0065 if i else .016,.014,.075),(0,0,0),tl,.0025),(-.010-i*.0122,0,-.010)))
    for f in TT:
        p=tip(shot,f)
        for o,q in pcs: o.location=tuple(p+np.array(q)); o.keyframe_insert('location',frame=f)
    if shot=='R':      # a folded piece of knitted wool
        g=np.linspace(0,1,46); nx,ny=46,30; X=np.linspace(-.17,.17,nx); Y=np.linspace(-.165,.165,ny); wl=K.mat('wool',(.80,.72,.58),rough=1.,bump=(120.,.8)); V=[]
        for sgn in(1,-1):
            for x in X:
                for y in Y: e=(1-abs(x/.17)**6)**.5*(1-abs(y/.165)**8)**.5; V.append((x,y,sgn*(.004+.040*e)+(.0045*math.sin(x*190)*(.5+.5*math.cos(y*150)) if sgn>0 else 0)-.03*(y/.165)**2*0))
        n=nx*ny; F=[(i*ny+j,(i+1)*ny+j,(i+1)*ny+j+1,i*ny+j+1) for i in range(nx-1) for j in range(ny-1)]; F=F+[tuple(n+v for v in q[::-1]) for q in F]; B=[i*ny for i in range(nx)]+[(nx-1)*ny+j for j in range(1,ny)]+[i*ny+ny-1 for i in range(nx-2,-1,-1)]+[j for j in range(ny-2,0,-1)]; F+=[(B[i],B[(i+1)%len(B)],n+B[(i+1)%len(B)],n+B[i])[::-1] for i in range(len(B))]
        o=K.mesh('woolpad',V,F,wl)
        for f in TT: o.location=tuple(WO+np.array([.018*stroke(f),0,-.005])); o.keyframe_insert('location',frame=f)
        return
    # tap from behind, bent down over the bowl
    P=curve([(0,.74,1.2),(0,.74,1.90),(0,.70,2.02),(0,.56,2.07),(0,.20,2.07),(0,.05,2.045),(0,0,1.97),(0,0,ZT+.03)],80,9); P[-1]=(0,0,ZT+.03); K.tube('pipe',P,.040,br,20); K.lathe('nozzle',[(R0+.002,0),(.050,0),(.055,.007),(.055,.08),(.040,.095)],br,(0,0,ZT),40); K.box('tpost',(.13,.13,1.30),(0,.74,.65),wd,.014); K.box('tfoot',(.50,.44,.06),(0,.80,.03),wx,.014)
    K.lathe('valve',[(0,0),(.016,0),(.016,.07),(.085,.076),(.092,.09),(.085,.104),(0,.108)],br,(0,.40,2.10),40)
    K.box('blockw',(.76,.80,HB),(0,0,HB/2),wx,.03); w=.016; K.lathe('bowl',[(0,HB),(RBW*.55,HB),(RBW*.60,HB+.005),(RBW*.93,HB+HBW*.62),(RBW+w,HB+HBW-.006),(RBW+w,HB+HBW),(RBW,HB+HBW),(RBW*.90,HB+HBW*.62),(RBW*.57,HB+.022),(0,HB+.020)],en,(0,0,0),96); K.lathe('bowlrim',[(RBW-.002,HB+HBW-.006),(RBW+w+.003,HB+HBW-.008),(RBW+w+.004,HB+HBW+.004),(RBW+w*.5,HB+HBW+.009),(RBW-.003,HB+HBW+.003)],rim,(0,0,0),96)
    K.lathe('mug',tight([(0,0),(RC-.012,0),(RC,.010),(RC,HC-.004),(RC-.005,HC),(RC-.010,HC-.004),(RC-.010,.016),(0,.014)],mn=.03),en,tuple(MUG),72); K.lathe('mugrim',[(RC+.0005,HC-.016),(RC+.0015,HC-.014),(RC+.001,HC),(RC-.005,HC+.003),(RC-.0095,HC)],rim,tuple(MUG),72)
    # water: pond in the bowl, water in the mug, and the jet
    nr,na=22,72; an=np.linspace(0,2*np.pi,na,endpoint=False); Fq=[(i*na+j,(i+1)*na+j,(i+1)*na+(j+1)%na,i*na+(j+1)%na) for i in range(nr-1) for j in range(na)]; fr,fm=[],[]; rp=RBW*.81
    hit={f:stream(shot,f,40) for f in TT}
    for f in TT:
        x,z=hit[f]; out=not into(shot,f-5); lx=float(np.interp(-ZW,-z,x)); R_=np.linspace(0,1,nr)[:,None]; XX,YY=R_*np.cos(an),R_*np.sin(an); d=np.hypot(XX*rp-lx,YY*rp); k=1. if out else .12; fr.append(np.stack([XX*rp,YY*rp,ZW+k*.0075*np.exp(-5*d)*np.sin(42*d-1.05*f)],-1).reshape(-1,3))
        lv=level(shot,f); xm=float(np.interp(-lv,-z,x))-MUG[0]; rr=RC-.0105; d=np.hypot(XX*rr-xm,YY*rr); k=1. if into(shot,f) else .1; fm.append(np.stack([XX*rr+MUG[0],YY*rr,lv+k*.006*np.exp(-8*d)*np.sin(70*d-1.3*f)],-1).reshape(-1,3))
    o=K.mesh('pond',fr[0],Fq,wt); K.anim(o,fr); o=K.mesh('mugwater',fm[0],Fq,wt); K.anim(o,fm)
    fr=[]; k=14; c=np.linspace(0,2*math.pi,k,endpoint=False)
    for f in TT:
        i_=into(shot,f); x,z=stream(shot,f); ze=level(shot,f)-.006 if i_ else ZW-.006; jn=max(5,int(np.argmax(z<ze)) or len(z)-1); s0=np.linspace(0,jn,80); x=np.interp(s0,np.arange(len(x)),x); z=np.maximum(np.interp(s0,np.arange(len(z)),z),ze); v=np.sqrt(V0**2+2*G*np.maximum(0,ZT-z)); s=np.arange(80); r=R0*np.sqrt(V0/v)*(1+.05*np.sin((ZT-z)*42-f*2.1)*np.clip((ZT-z)/.5,0,1)); t=np.stack([np.gradient(x),0*x,np.minimum(np.gradient(z),-1e-5)],1); t/=np.linalg.norm(t,axis=1)[:,None]; u=np.cross([0,1.,0],t); fr.append((np.stack([x,0*x,z+.004],1)[:,None]+r[:,None,None]*(np.cos(c)[None,:,None]*u[:,None]+np.sin(c)[None,:,None]*np.array([0,1.,0]))).reshape(-1,3))
    o=K.mesh('jet',fr[0],[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(79) for j in range(k)],wt); o.visible_shadow=False; K.anim(o,fr)
def faces(G_,shot):
    face,b=G_['face'],G_['blink']; w=lambda *a:list(a); N=NS[shot]
    if shot=='N':
        face('Bob',dict(mouthSmile=w((1,.4),(40,.6),(70,.1)),browDown=w((60,.0),(78,.6),(104,.4),(114,.0)),mouthPress=w((66,.0),(82,.5),(108,.0)),browInnerUp=w((108,.1),(126,1.),(N,1.)),jawOpen=w((110,.0),(126,.35),(N,.2)),eyeBlink=b([24,68,110,138]))); face('Luna',dict(mouthSmile=w((1,.4),(80,.6),(120,1.),(N,1.)),browInnerUp=w((40,.1),(90,.5)),eyeBlink=b([34,80,126])))
    elif shot=='R':
        face('Bob',dict(mouthPress=w((10,.1),(26,.7),(100,.7),(114,.1)),browDown=w((12,.1),(28,.5),(104,.4),(114,.0)),mouthSmile=w((104,.1),(120,.8)),eyeBlink=b([30,74,112]))); face('Luna',dict(mouthSmile=w((1,.5),(60,.8),(N,1.)),browInnerUp=w((20,.2),(60,.6)),eyeBlink=b([20,58,98])))
    else:
        face('Bob',dict(mouthSmile=w((1,.3),(40,.5),(60,1.),(130,.6),(190,.9),(N,1.)),browInnerUp=w((30,.2),(50,.9),(120,.4),(200,.8)),eyeWide=w((34,.0),(50,.7),(110,.2),(196,.6),(N,.3)),jawOpen=w((38,.0),(54,.35),(110,.1),(200,.35),(N,.35)),eyeBlink=b([22,66,118,160,206,240]))); face('Luna',dict(mouthSmile=w((1,.6),(36,.4),(46,.0),(110,.2),(150,.5),(196,.1),(224,.8),(N,1.)),browInnerUp=w((34,.1),(48,1.),(130,.8),(160,.3),(196,1.),(N,.8)),eyeWide=w((36,.0),(48,.9),(110,.5),(160,.1),(196,.8),(N,.3)),jawOpen=w((38,.0),(50,.5),(110,.3),(150,.1),(196,.45),(N,.3)),eyeBlink=b([26,72,122,168,210,248])))
if __name__=='__main__':
    print('straight: %.3f'%stream('N',50)[0][-1],[(f,round(float(np.interp(-(MUG[2]+HC),-stream('W',f)[1],stream('W',f)[0])),3),round(float(np.interp(-ZW,-stream('W',f)[1],stream('W',f)[0])),3),into('W',f)) for f in range(0,265,14)])
