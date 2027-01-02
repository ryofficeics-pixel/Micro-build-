"""Ep 116: Bob wants the big nut at the bottom of a jar of beans and can't reach it. Luna puts the lid on, Bob shakes the jar up and down: at every jump beans roll in under the nut, and it climbs to the top. The beans are solved as hard round grains (file beans_v4.npz); the nut's own climb per jolt is set.
Scene S. The jar is worked out at 1 = 4 cm and made 2.6 times as large (Q per unit). Units: people 1.7 tall; z 0 = floor. Solver frames = film frames - D."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,idle,smooth as sm,tight,glassware
from scipy.spatial import cKDTree
BOOKS=[]; DESK_Z=0.; TOP=0.; G=245.; RJ=.88; HJ=2.45; NB=520; RS=(.088,.104); RBIG=.31; Z0=0.; S0,S1=80,318      # jar inside radius, height; beans; big ball; jar floor; shaking from, to
PER=11.; AMP=.45; TS=.5      # film frames per shake, height of a shake, shown at half speed
WF=.1; AX=0.; PX=17.; MU=.3; KN=0.; KV=3.      # grip of the wall; sideways part of the shaking; friction; bounce between beans
def side(f): e=sm(S0,S0+12,f)*(1-sm(S1-10,S1,f)); return AX*e*math.sin(2*math.pi*max(0,f-S0)/PX)
FN=os.environ.get('MB_V2_WORK','/tmp')+'/v4/ep116/beans_v4.npz'
def jar(f): e=sm(S0,S0+12,f)*(1-sm(S1-10,S1,f)); u=(max(0,f-S0)/PER)%1; return AMP*e*(u/.25 if u<.25 else .5*(1+math.cos(math.pi*(u-.25)/.75)))      # up at an even speed, stops short, eases back
ZT=1.43; K0,K1=1,19      # where the ball ends (over the jar floor); jolts during which it climbs
def base(f):      # resting height of the ball: one small step up per jolt, taken while it is in the air
    u=(f-S0)/PER-.25; k=min(max(u,K0),K1)-K0; n=math.floor(k); return RBIG+(ZT-RBIG)*(n+sm(0,.38,k-n))/(K1-K0)
def solve(seed=4,log=False):
    g=np.random.default_rng(seed); n=NB+1; R=np.r_[RBIG,g.uniform(*RS,NB)]; P=np.zeros((n,3)); P[0]=(0.10,-.50,RBIG); th=g.uniform(0,6.28,NB); q=np.sqrt(g.uniform(0,1,NB))*(RJ-.12); P[1:,0]=q*np.cos(th); P[1:,1]=q*np.sin(th); P[1:,2]=.7+np.arange(NB)*.010; W=np.zeros((n,3)); im=1/(R/R[1:].mean())**3; im[0]=0; zb=vb=0.; O=[]; Qr=[]; sub=9; dt=TS/30/sub; mu=MU
    ang=np.tile([1.,0,0,0],(n,1))
    for f in range(-160,363):
        for s_ in range(sub):
            zj=jar(f+s_/sub); P0=P.copy(); zp=jar(f+(s_-1)/sub); W[:,2]-=G*dt; W*=.9995; X=P+W*dt
            pr=cKDTree(X).query_pairs(2*RS[1]+.004,output_type='ndarray') if True else 0; big=np.where((np.linalg.norm(X[1:]-X[0],axis=1)<RBIG+RS[1]+.02))[0]+1; pr=np.concatenate([pr[(pr[:,0]!=0)],np.c_[np.zeros(len(big),int),big]]).astype(int); i,j=pr.T
            vb-=G*dt; zb+=vb*dt; fl=zj+base(f+s_/sub)
            if zb<fl: vb=max((zj-zp)/dt,0) if S0<f<S1 else 0.; zb=fl
            X[0]=(.10,-.50,zb)
            for it in range(6):
                d=X[j]-X[i]; L=np.linalg.norm(d,axis=1)+1e-9; pen=R[i]+R[j]-L; c=pen>0; nn=d/L[:,None]; w=im[i]+im[j]+1e-9; k=(np.maximum(pen,0)/w)[:,None]*nn; DX=np.zeros_like(X); cn=np.zeros(n); np.add.at(DX,i,-k*im[i][:,None]); np.add.at(DX,j,k*im[j][:,None]); np.add.at(cn,i,c); np.add.at(cn,j,c)
                # friction: hold back sliding between touching grains
                dv=(X[j]-P0[j])-(X[i]-P0[i]); tv=dv-(dv*nn).sum(1)[:,None]*nn; tl=np.linalg.norm(tv,axis=1)+1e-9; fr=(np.minimum(1,mu*np.maximum(pen,0)/tl)/w)[:,None]*tv; np.add.at(DX,i,fr*im[i][:,None]); np.add.at(DX,j,-fr*im[j][:,None]); X+=DX/np.maximum(1,cn*.55)[:,None]
                xj=side(f+s_/sub); X[:,0]-=xj; r=np.hypot(X[:,0],X[:,1]); o=r>RJ-R; X[o,:2]*=((RJ-R[o])/r[o])[:,None]; X[:,0]+=xj; dz=zj-zp; X[o,2]-=WF*np.clip(X[o,2]-P0[o,2]-dz,-.02,.02); lo=X[:,2]<zj+R; X[lo,2]=zj+R[lo]; X[lo,:2]-=.4*(X[lo,:2]-P0[lo,:2])
            W0=W; W=(X-P0)/dt; hit=np.linalg.norm(W-W0,axis=1)[:,None]; W+=KN*np.minimum(hit,8.)*g.normal(0,1,W.shape)*im[:,None]**.33*(1 if S0<f<S1 else 0); sp=np.linalg.norm(W,axis=1); u0,u1=((f+q_/sub-S0)/PER%1 for q_ in(s_-1,s_)); W[0]=0; W[1:]+=(KV*g.normal(0,1,(NB,3))*[1,1,.5]) if S0+4<f<S1-6 and u0<.25<=u1 else 0; W*=np.minimum(1,22./np.maximum(sp,1e-9))[:,None]; P=X
        if f>=-40: P[0]=(.10,-.50,zb); O.append(P.copy())
        if log and f%30==0: print(f,'ball',P[0].round(2),'top of beans',round(float(np.sort(P[1:,2])[-12:].mean()+.1),2),flush=True)
    return np.array(O,'f4'),R
def beans():
    if not os.path.exists(FN): O,R=solve(); os.makedirs(os.path.dirname(FN),exist_ok=True); np.savez_compressed(FN,O=O,R=R)
    d=np.load(FN); return d['O'],d['R']
def turns(O,R):      # each bean rolls with its way across; 3x3 matrices per frame
    g=np.random.default_rng(3); q=np.linalg.qr(g.normal(size=(len(R),3,3)))[0]; q[np.linalg.det(q)<0,:,0]*=-1; L=[q]
    for a,b in zip(O[:-1],O[1:]):
        v=b-a; w=np.c_[-v[:,1],v[:,0],.35*(v[:,0]-v[:,1])]/R[:,None]*.8; h=np.linalg.norm(w,axis=1)+1e-9; k=w/h[:,None]; h=np.minimum(h,.6); C=np.zeros((len(R),3,3)); C[:,0,1],C[:,0,2],C[:,1,2]=-k[:,2],k[:,1],-k[:,0]; C[:,1,0],C[:,2,0],C[:,2,1]=k[:,2],-k[:,1],k[:,0]; M_=np.eye(3)+np.sin(h)[:,None,None]*C+(1-np.cos(h))[:,None,None]*(C@C); L.append(M_@L[-1])
    return np.array(L)
# ---- the film
N=460; NS=dict(S=N); UP=np.array([0,0,1.]); D=40; A0,A1=S0+D,S1+D; Q_=.105; TZ=.79; XJ=-.06; FL=.10; RO=(RJ+.052)*Q_+.006      # film length; shaking from, to; size factor; table; jar; its outside radius
raise_=lambda f:.060*sm(A0-14,A0-3,f)*(1-sm(A1+2,A1+12,f))
jz=lambda f:TZ+raise_(f)+jar(f-D)*Q_      # foot of the jar
T1,T2,T3,T4=68,84,108,112; U1,U2,U3,U4=A1+8,A1+16,A1+36,A1+52      # lid: picked up, carried, on; taken off again
LID=np.array([.27,-.03,TZ]); LT=.235      # where the lid lies; height of its top over its foot when it is on the jar
def lid(f):      # middle of the top of the lid
    on=np.array([XJ,0,jz(f)+(HJ+.06)*Q_]); ly=LID+[0,0,(.23)*Q_]
    u=sm(T2,T3,f)*(1-sm(U2+2,U3,f)); a=math.sin(math.pi*u); return ly*(1-u)+on*u+[0,0,.10*a]
NUT0=lambda f:np.array([XJ+.10*Q_,-.50*Q_,jz(f)+(FL+(1.43 if f-D>300 else .31))*Q_]); V1,V2,V3=A1+38,A1+52,A1+78      # he takes the nut
GD=np.array([.12,-.42,-.90]); GD/=np.linalg.norm(GD)
def bob_r(f):      # palm, finger direction, palm normal of his right hand
    z=jz(f); grip=(np.array([XJ-RO*.97,RO*.25,z+.150]),np.array([.25,-.96,.05]),np.array([.97,.24,0])); w=sm(4,14,f)*(1-sm(48,58,f)); dig=(np.array([XJ+.008*math.sin(f*.5),.012,TZ+.290+.022*math.sin(f*.33)+.10*(1-w)]),np.array([.10,-.30,-.95]),np.array([.55,.80,-.20]))
    n0=NUT0(max(f,V2)); get=(n0-GD*.083+[0,0,.11*(1-sm(V1,V2,f))],GD,np.array([.60,.74,-.27])); show=(np.array([XJ-.06,-.14,1.20]),np.array([.25,-.45,.86]),np.array([.30,-.85,-.42]))
    d=1-sm(50,64,f); g=sm(V1-10,V1+6,f); s_=sm(V2+2,V3,f); W=[d*(1-g),(1-d)*(1-g),g*(1-s_),g*s_]; return tuple(sum(w_*np.asarray(q[i],float) for w_,q in zip(W,(dig,grip,get,show))) for i in range(3))
def nut_at(f):
    if f<=V2: return None
    p,d,n=bob_r(f); d=d/np.linalg.norm(d); n=n/np.linalg.norm(n); s_=sm(V2+2,V3,f); return p+d*(.083*(1-s_)+.045*s_)+n*(.0*(1-s_)+.045*s_)
def bob_h(f,Sm): z=jz(f); return {'r':tuple(bob_r(f))+(1.,),'l':((XJ+RO*.97,RO*.25,z+.150),(-.25,-.96,.05),(-.97,.24,0),1.)}
def luna_h(f,Sm):
    u=sm(T1-16,T1,f)*(1-sm(T4,T4+16,f))+sm(U1-16,U1,f)*(1-sm(U4,U4+16,f)); near=sm(T1-8,T1,f)*(1-sm(T4,T4+8,f))+sm(U1-8,U1,f)*(1-sm(U4,U4+8,f)); p=lid(f)+[.030,.018,.012+.05*(1-near)]; return {'r':(p,(-.80,-.60,-.05),(0,-.05,-1.),u)}
f0=lambda f,x,y:(0.,UP)
yw=lambda K_,a:(lambda f:(K_(f)[0]+a,)+tuple(K_(f)[1:]))      # the clips look 35 degrees aside: turn the head back
TAKES=dict(S=dict(N=N,cast=dict(
 Bob=dict(clip='shrug2',start=lambda i:12+max(0,i)*.19,floor=f0,neck=.4,curl=dict(l=(18,24,18),r=(20,26,18)),x=-.10,y=.33,stand=(-.10,.33),aim=-88,hold=bob_h,lift=lambda f:-6+14*(jar(f-D))*Q_-3*sm(V1,V2,f)*(1-sm(V2,V3,f)),keys=lambda f:(3-10*sm(28,40,f)*(1-sm(56,66,f))+30*sm(56,68,f)*(1-sm(100,114,f))+28*sm(V3,V3+14,f)*0,-12+4*sm(60,100,f)+8*sm(56,68,f)*(1-sm(100,114,f))+5*sm(150,180,f)+10*sm(V2+6,V3,f),0)),
 Luna=dict(square=-112,clip='scare2',start=idle(.165),floor=f0,neck=.4,curl=(20,26,20),x=.42,y=.27,stand=(.42,.27),aim=-118,hold=luna_h,lift=lambda f:-6*sm(T1-16,T1,f)*(1-sm(T4,T4+16,f))-6*sm(U1-16,U1,f)*(1-sm(U4,U4+16,f)),keys=lambda f:(60*sm(85,145,f)-18*sm(V3-6,V3+14,f),-6+5*sm(A0+60,A0+120,f)*(1-sm(U1-20,U1,f))+4*sm(V3-10,V3+10,f),0)))))
for T_ in TAKES.values():
    for c in T_['cast'].values(): c['keys']=yw(c['keys'],33)
bn=((-1.2,-6.4,4.2),(0,-.2,1.5),300)
SHOTS=dict(S=dict(N=N,who=['Bob','Luna'],bounce=bn))
def set_(G_):
    K=Kit(G_); K.park(); TT=range(K.F0,K.F0+K.T); O,R=beans(); Q=turns(O,R); ZF=FL; mx=len(O)-1; ix=lambda f:min(max(f+39,0),mx)
    def root(n): r=K.bpy.data.objects.new(n,None); K.col.objects.link(r); r.scale=(Q_,Q_,Q_); return r
    br_=root('beanroot'); jr=root('jarroot'); lr=root('lidroot'); nr=root('nutroot'); had=set(K.bpy.data.objects); rd=K.mat('redm',(.70,.03,.02),rough=.28,coat=.5)
    th=np.linspace(0,np.pi,9); be=np.linspace(0,2*np.pi,12,endpoint=False); U=np.array([(math.sin(a)*math.cos(b),math.sin(a)*math.sin(b),math.cos(a)) for a in th for b in be]); Fb=[(i*12+j,(i+1)*12+j,(i+1)*12+(j+1)%12,i*12+(j+1)%12) for i in range(8) for j in range(12)]
    U=U*[.94,.86,1.22]; U[:,0]+=.16*(U[:,2]/1.22)**2-.05      # a bean: longer than wide, a little bent
    mats=[K.mat('bean0',(.86,.80,.66),rough=.28,coat=.35,sss=.1,sssr=(.05,.04,.03)),K.mat('bean1',(.30,.035,.02),rough=.22,coat=.5,noise=(9.,(.16,.02,.012),4.)),K.mat('bean2',(.70,.42,.16),rough=.3,coat=.35,noise=(14.,(.45,.20,.07),5.))]
    for c in range(3):
        I=np.arange(1+c,NB+1,3); fr=[(np.einsum('nij,vj->nvi',Q[ix(f-D)][I],U)*R[I][:,None,None]+O[ix(f-D)][I][:,None,:]+[0,0,ZF]).reshape(-1,3) for f in TT]; o=K.mesh(f'beans{c}',fr[0],[tuple(v+108*j for v in q) for j in range(len(I)) for q in Fb],mats[c]); K.anim(o,fr)
    # the big hazelnut
    n=96; pr=[]
    for q in np.linspace(0,math.pi,60): r=RBIG*(1+.10*math.exp(-(q/.22)**2)-.05*math.exp(-((math.pi-q)/.5)**2)); pr.append((r*math.sin(q)*(.99),r*math.cos(q)))
    nut=K.lathe('nut',pr[::-1],K.mat('nutm',(.36,.13,.035),rough=.25,coat=.5,noise=(7.,(.20,.06,.015),8.)),n=n); cap=K.lathe('nutcap',[(r*1.006,z*1.006) for r,z in pr[::-1] if z<-RBIG*.70],K.mat('nutc',(.62,.42,.22),rough=.8,bump=(60.,.5)),n=n)
    for o in set(K.bpy.data.objects)-had: o.parent=nr if o in(nut,cap) else br_
    glassware(K,'jar',(0,0,0),RJ+.052,HJ,floor=FL).parent=jr
    K.lathe('lid',tight([(0,0),(RJ+.06,0),(RJ+.10,-.04),(RJ+.10,-.23),(RJ+.07,-.23),(RJ+.07,-.055),(0,-.055)]),rd,n=128).parent=lr
    for f in TT:
        k=(base(f-D)-RBIG)/(ZT-RBIG); p=O[ix(f-D)][0]; z=TZ+.0005+raise_(f); br_.location=(XJ,0,z); jr.location=(XJ,0,z+jar(f-D)*Q_); lr.location=tuple(lid(f)); c=np.array([XJ+p[0]*Q_,p[1]*Q_,z+(ZF+p[2])*Q_]); h=nut_at(f); nr.location=tuple(c if h is None else c+(h-c)*sm(V2,V2+4,f)); nr.rotation_euler=(.35+.9*k,.5-1.1*k,1.8*k)
        for o in(br_,jr,lr,nr): o.keyframe_insert('location',frame=f)
        nr.keyframe_insert('rotation_euler',frame=f)
    tp=K.wood('tablew',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); tl=K.wood('tablel',(.45,.27,.13),(.70,.48,.27),axis=2,rough=.5)
    K.box('tab',(1.10,.48,.045),(.10,0,TZ-.0225),tp,.006); K.box('apron',(1.00,.025,.07),(.10,-.20,TZ-.08),tp,.004); [K.box(f'leg{sx}{sy}',(.05,.05,TZ-.045),(.10+sx*.49,sy*.19,(TZ-.045)/2),tl,.006) for sx in(-1,1) for sy in(-1,1)]
def faces(G_,shot):
    face,b=G_['face'],G_['blink']; w=lambda *a:list(a)
    face('Bob',dict(mouthPress=w((8,.1),(24,.7),(48,.5),(60,.0),(A0,.0),(A0+14,.6),(A0+80,.3),(A0+110,.0)),mouthFrown=w((40,.0),(54,.7),(74,.1)),browInnerUp=w((20,.2),(54,.9),(90,.3),(A0+90,.3),(A0+130,1.),(N,.8)),eyeWide=w((A0+80,.0),(A0+120,.7),(A1,.3),(V2,.2),(V3,.7),(N,.3)),mouthSmile=w((76,.0),(100,.5),(A0+70,.3),(A0+130,.8),(V3,1.),(N,1.)),jawOpen=w((46,.0),(56,.25),(72,.0),(A0+100,.0),(A0+124,.4),(A1,.15),(V3-6,.2),(V3+8,.5),(N,.25)),eyeBlink=b([16,44,70,104,A0+30,A0+76,A0+140,A0+200,A1+10,V2,V3+20])))
    face('Luna',dict(mouthSmile=w((1,.4),(60,.6),(A0,.6),(A0+120,.9),(N,1.)),browInnerUp=w((30,.2),(60,.6),(A0+100,.7),(N,.5)),eyeWide=w((A0+90,.0),(A0+124,.6),(A1,.2),(V3,.5),(N,.2)),jawOpen=w((A0+100,.0),(A0+126,.35),(A1,.1),(V3,.35),(N,.15)),eyeBlink=b([22,58,92,A0+20,A0+62,A0+110,A0+170,A0+226,V1,V3+12])))
if __name__=='__main__':
    if '--solve' in sys.argv: O,R=solve(log=True); os.makedirs(os.path.dirname(FN),exist_ok=True); np.savez_compressed(FN,O=O,R=R)
    print('shake',A0,A1,'nut taken',V2,V3,[(f,np.round(bob_r(f)[0],2).tolist(),np.round(lid(f),2).tolist()) for f in(1,30,66,100,120,200,V1,V2,V2+14,V3,N)])
