"""Ep 97: Bob turns a bucket of little foam balls over, slowly: they all fall out (contact simulation). Luna swings a cup of water on a long handle, a bit more each time, until it goes right over the top, again and again: not one drop falls out.
Scenes: B (slowly), S (fast). Units: 1 = 4 cm; z 0 = desk. The swing is worked out at four times its size and then made smaller."""
import sys,os,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; UP=np.array([0,0,1.]); NS=dict(B=150,S=330); N=330; SLOW=5.; G=245.; RM=1.75; RC,HC,WC=.48,1.05,.035; LV=.50; BOT=RM+LV/2      # radius of the water's middle; cup radius, depth, wall; water depth; distance hub - cup floor (inside)
Q=.235; HUB=np.array([-.24,-.33,1.30]); XL,YL=.27,.08; XBB=-.52
# energy that each push brings the cup to, in units of G*RM above the bottom
PUSH=[(.30,'swing'),(1.05,'swing'),(2.95,'over')]; REL=30; PHI0=math.radians(-24); ZONE=.50
def solve():
    a,w=PHI0,0.; m=math.tan(-PHI0); md=0.; O=[]; k=0; act=False; sub=80; dt=1/30/SLOW/sub; mx=0.; low=9.; inz=False
    for f in range(-39,N+6):
        O.append((a,m,w))
        if f<REL: continue
        for _ in range(sub):
            c=(a+math.pi)%(2*math.pi)-math.pi; F=0.; z=abs(c)<ZONE
            if z and not inz: E0=.5*w*w*RM/G+1-math.cos(c); goal=PUSH[min(k,len(PUSH)-1)][0]; F0=max(0,goal-E0)/(2*ZONE)*G/RM*1.0; k+=1; act=k>0
            inz=z
            if z and act: F=F0*math.copysign(1,w)*math.sin(math.pi*(c*math.copysign(1,w)+ZONE)/(2*ZONE))*math.pi/2
            al=-G/RM*math.sin(a)+F; w+=al*dt; a+=w*dt
            xe=-G*math.sin(a)-RM*al; ze=G*math.cos(a)+RM*w*w; low=min(low,ze/G) if k>2 else low; q=1.84*max(ze,20.)/RC      # what the water feels, along and into the cup; its slosh rate squared
            tg=xe/max(ze,.05*G); md+=(q*(tg-m)-2*.22*math.sqrt(q)*md)*dt; m+=md*dt; mx=max(mx,abs(m))
    return O,mx,low
SO,MX,LOW=solve(); at=lambda f:SO[int(min(max(0,f+39),len(SO)-1))]
# Bob's bucket: turned over about the line through his two hands
NBL,RBL,RK,HK=26,.034,.115,.25; TIP=(34,100); tilt=lambda f: math.radians(150)*sm(*TIP,f); KC=lambda f: np.array([XBB,-.02-.10*sm(20,44,f),1.06+.10*sm(20,44,f)])
def basket(f):      # middle, axis (from floor to rim), forward axis
    t=tilt(f); ax=np.array([0,-math.sin(t),math.cos(t)]); return KC(f),ax,np.array([0,-math.cos(t),-math.sin(t)])
def pour():
    rn=np.random.default_rng(6); p=np.array([[rn.uniform(-.05,.05),rn.uniform(-.05,.05),.045+.034*i] for i in range(NBL)]); p=p+np.array([XBB,-.02,1.06-HK/2]); v=np.zeros_like(p); O=[]; sub=60; g=9.8; k,c=2.2e3,16.; dt=1/30/1.6/sub
    for f in range(-60,NS['B']+6):
        if f>=-39: O.append(p.copy())
        for j in range(sub):
            t=f+j/sub; C,ax,_=basket(max(1,t)); C2,ax2,_=basket(max(1,t+1/sub)); F=np.zeros_like(p); F[:,2]-=g
            d=p[:,None]-p[None]; r=np.linalg.norm(d,axis=2)+1e-9; np.fill_diagonal(r,9); h=2*RBL-r; i,l=np.nonzero(h>0); n=d[i,l]/r[i,l][:,None]; vn=((v[i]-v[l])*n).sum(1); np.add.at(F,i,n*np.maximum(0,k*h[i,l]-c*vn)[:,None])
            q=p-C; z=q@ax; R=q-z[:,None]*ax; rr=np.linalg.norm(R,axis=1)+1e-9; n=R/rr[:,None]; wv=(C2-C)*sub/dt/sub/1.0*dt*0      # the wall moves slowly: its speed comes in through the contact depth
            ins=(z<(HK/2 if f>0 else 9.))&(z>-HK/2-.05)&(rr<RK+.02); dp=rr+RBL-RK; m=ins&(dp>0); F[m]-=n[m]*(np.maximum(0,k*dp[m]+c*(v[m]*n[m]).sum(1)))[:,None]; F[m]-=.8*(v[m]-n[m]*(v[m]*n[m]).sum(1)[:,None])
            df=-HK/2+RBL-z; m=ins&(df>0); F[m]+=ax*(np.maximum(0,k*df[m]-c*(v[m]@ax)))[:,None]
            fl=RBL-p[:,2]; m=fl>0; fn=np.maximum(0,k*fl[m]-22.*v[m,2]); F[m,2]+=fn; vt=v[m,:2]; F[m,:2]-=np.clip(vt*6,-.35*fn[:,None],.35*fn[:,None])
            bx=(np.abs(p[:,0]-XBB)<.24)&(p[:,1]>.20-RBL)&(p[:,2]<1.3); F[bx,1]-=k*(p[bx,1]-.20+RBL)      # his legs
            v+=F*dt; v*=1-.25*dt; p=p+v*dt
    return np.array(O)
_c=os.path.join(os.environ.get('MB_V2_WORK','/tmp'),'v4/ep097/solve.npz')
if os.path.exists(_c) and '--solve' not in sys.argv: POUR=np.load(_c)['a']
else: POUR=pour(); np.savez(_c,a=POUR)
def turn(f,Sm): C,ax,fw=basket(f); return {s:(C+np.array([e*(RK+.022),.0,0])-ax*.01,tuple(fw*.9+ax*.25),(-e,0,0),1.) for s,e in(('l',1),('r',-1))}
def grip(f,Sm): a=at(f)[0]; w=.022; return {'r':(HUB+np.array([w*math.sin(a),.115,-w*math.cos(a)-.004]),(-.45,-.88,.05),(-.05,-.03,-1.),1.)}      # her hand leads a little
f0=lambda f,x,y:(0.,UP)
yw=lambda K_,a:(lambda f:(K_(f)[0]+a,)+tuple(K_(f)[1:]))      # the clips look 35 degrees aside: turn the head back
bob=lambda **q:dict(dict(clip='shrug2',start=lambda i:12+max(0,i)*.28,x=XBB,y=.36,stand=(XBB,.36),aim=-88,floor=f0,neck=.4,curl=(14,22,16)),**q)
luna=lambda **q:dict(dict(clip='scare2',start=lambda i:150+max(0,i)*.22,x=XL,y=YL,stand=(XL,YL),aim=-100,floor=f0,neck=.4),**q)
OVER=150
TAKES=dict(
 B=dict(N=NS['B'],cast=dict(Bob=bob(hold=turn,lift=-3,keys=lambda f:(6+44*sm(116,132,f),-6-10*sm(44,64,f)+4*sm(60,100,f)+16*sm(112,128,f),0)),Luna=luna(x=.38,stand=(.38,.30),aim=-94,keys=lambda f:(56*sm(85,145,f)-42,-8-8*sm(60,84,f)+14*sm(112,128,f),0)))),
 S=dict(N=NS['S'],cast=dict(Luna=luna(hold=grip,curl=(50,66,48),lift=-4,keys=lambda f:(60*sm(85,145,f)+4-22*sm(40,60,f)-8*sm(260,280,f),-7+8*sm(130,160,f)-4*sm(262,280,f),0)),Bob=bob(x=-1.02,y=.26,stand=(-1.02,.26),start=lambda i:12+max(0,i)*.25,aim=-60,keys=lambda f:(10+8*sm(40,60,f),-6+4*sm(60,100,f)+12*sm(130,160,f)-6*sm(262,280,f),0)))))
for T_ in TAKES.values():
    for c in T_['cast'].values(): c['keys']=yw(c['keys'],33)
bn=((-1.2,-6.4,4.2),(-.1,-.2,1.5),300)
SHOTS={s:dict(N=NS[s],who=['Bob','Luna'],bounce=bn) for s in TAKES}
def set_(G_):
    K=Kit(G_); shot=G_['shot']; K.park(); import mathutils as mu; TT=range(K.F0,K.F0+K.T); st=K.mat('steel',(.70,.70,.72),rough=.14,metal=1); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); cl=K.mat('cupglass',(.97,.985,.98),rough=.01,trans=1,ior=1.47); wa=K.mat('water',(.98,.42,.16),rough=0,trans=1,ior=1.333); rd=K.mat('redp',(.75,.04,.03),rough=.35,coat=.4); hw=K.wood('handlew',(.18,.09,.04),(.38,.21,.10),axis=1,rough=.45)
    if shot=='B':
        bl=K.mat('bucketp',(.05,.20,.50),rough=.38,coat=.35); w=.008; b=K.lathe('bucket',tight([(0,-HK/2-w),(RK-.004,-HK/2-w),(RK+w,-HK/2+.004),(RK+w,HK/2-.012),(RK+w+.007,HK/2-.010),(RK+w+.007,HK/2+.002),(RK+.002,HK/2+.002),(RK,HK/2-.004),(RK,-HK/2+.006),(RK-.006,-HK/2),(0,-HK/2)],mn=.03),bl,(0,0,0),80)
        for f in TT: b.location=tuple(KC(f)); b.rotation_euler=(tilt(f),0,0); b.keyframe_insert('location',frame=f); b.keyframe_insert('rotation_euler',frame=f)
        cols=[K.mat(f'foam{i}',c,rough=.75) for i,c in enumerate([(.85,.55,.04),(.78,.08,.05),(.90,.88,.82),(.06,.40,.20)])]; o=[K.lathe(f'foam{i}',[(0,-RBL)]+[(RBL*math.cos(t),RBL*math.sin(t)) for t in np.linspace(-1.45,1.45,16)]+[(0,RBL)],cols[i%4],(0,0,0),24) for i in range(NBL)]
        for f in TT:
            P=POUR[int(min(max(0,f+39),len(POUR)-1))]
            for q,p in zip(o,P): q.location=tuple(p); q.keyframe_insert('location',frame=f)
        return
    zb=-BOT; r=RC; scale=mu.Matrix.Scale(Q,4)
    cup=K.lathe('cup',tight([(0,zb-WC),(r-.04,zb-WC),(r+WC-.01,zb-WC+.03),(r+WC,zb+.04),(r+WC,zb+HC-.02),(r+WC-.01,zb+HC),(r+.01,zb+HC),(r,zb+HC-.02),(r,zb+.05),(r-.05,zb),(0,zb)]),cl,(0,0,0),96); cup.visible_shadow=False
    parts=[cup,K.lathe('hoop',[(r+WC+.001,zb+HC-.16),(r+WC+.02,zb+HC-.155),(r+WC+.02,zb+HC-.045),(r+WC+.001,zb+HC-.04)],rd,(0,0,0),96)]
    for s in(-1,1):
        L=-(zb+HC-.10); b=K.box(f'arm{s}',(.075,.035,L),(0,0,0),st,.008); [setattr(v,'co',v.co+K.V((0,s*(r+WC+.03),-L/2))) for v in b.data.vertices]; parts.append(b)
    h=K.cyl('hub',.07,2*(r+WC)+.14,(0,0,0),br,bev=.015); h.data.transform(mu.Matrix.Rotation(math.pi/2,4,'X')); parts.append(h)
    na,nr=72,7; an=np.linspace(0,2*math.pi,na,endpoint=False); e=.004; rr=np.linspace(0,1,nr)[1:]; fr=[]
    for f in TT:
        a,m,w=at(f); m=max(-.95,min(.95,m)); V=[(0,0,zb-e)]+[(x*math.cos(t),x*math.sin(t),z) for x,z in((r-.055,zb-e),(r-.01,zb+.035),(r+e,zb+.055)) for t in an]
        for q in rr[::-1]: V+=[((r+e)*q*math.cos(t),(r+e)*q*math.sin(t),zb+LV+m*(r+e)*q*math.cos(t)+(.018*max(0,(q-.86)/.14)**2)) for t in an]
        V.append((0,0,zb+LV)); fr.append(np.array(V)*Q)
    k=3+len(rr); F=[(0,1+(j+1)%na,1+j) for j in range(na)]+[(1+i*na+j,1+i*na+(j+1)%na,1+(i+1)*na+(j+1)%na,1+(i+1)*na+j) for i in range(k-1) for j in range(na)]+[(1+(k-1)*na+j,1+(k-1)*na+(j+1)%na,1+k*na) for j in range(na)]
    for o in parts: o.data.transform(scale)
    g=K.cyl('grip',.021,.16,(0,0,0),hw,(0,0,0),.004); g.data.transform(mu.Matrix.Translation((0,Q*(r+WC)+.09,0))@mu.Matrix.Rotation(math.pi/2,4,'X')); parts.append(g)
    o=K.mesh('water',fr[0],F,wa); K.anim(o,fr); o.visible_shadow=False; parts.append(o)
    for f in TT:
        a=at(f)[0]; c=HUB+np.array([.022*math.sin(a),0,-.022*math.cos(a)])
        for o in parts: o.location=tuple(c); o.rotation_euler=(0,-a,0); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
def faces(G_,shot):
    face,b=G_['face'],G_['blink']; w=lambda *a:list(a); N=NS[shot]
    if shot=='B':
        face('Bob',dict(mouthSmile=w((1,.5),(56,.5),(74,.0)),browInnerUp=w((58,.1),(78,1.),(N,1.)),eyeWide=w((60,.0),(78,1.),(112,.2)),jawOpen=w((60,.0),(80,.55),(110,.2),(130,.4),(N,.2)),mouthFrown=w((84,.0),(112,.5)),eyeBlink=b([22,60,96,130]))); face('Luna',dict(mouthSmile=w((1,.3),(80,.3),(118,1.),(N,1.)),browInnerUp=w((60,.1),(82,.9)),eyeBlink=b([30,76,120])))
    else:
        face('Luna',dict(mouthPress=w((20,.2),(40,.5),(120,.6),(150,.1)),mouthSmile=w((60,.2),(150,.5),(176,1.),(N,1.)),browInnerUp=w((130,.1),(164,.7),(N,.5)),eyeWide=w((130,.0),(156,.5),(200,.1)),eyeBlink=b([24,70,112,172,214,262,304]))); face('Bob',dict(eyeWide=w((70,.0),(120,.6),(146,1.),(200,.7),(260,.3)),browInnerUp=w((40,.1),(120,.7),(146,1.),(N,.8)),jawOpen=w((110,.0),(148,.65),(200,.35),(N,.4)),mouthSmile=w((60,.1),(150,.0),(200,.6),(240,1.),(N,1.)),mouthStretch=w((110,.0),(140,.4),(190,.0)),eyeBlink=b([28,76,126,182,226,276,316])))
if __name__=='__main__':
    print('steepest water',round(math.degrees(math.atan(MX))),'least push into the cup / g',round(LOW,2)); print([(f,round(math.degrees(at(f)[0]))) for f in range(30,330,10)])
    for f in(1,40,60,80,100,140): P=POUR[f+39]; C,ax,_=basket(f); print(f,'in the bucket',int((((P-C)@ax<HK/2)&(np.linalg.norm(P-C,axis=1)<.2)).sum()),'on the floor',int((P[:,2]<.06).sum()),'x',P[:,0].min().round(2),P[:,0].max().round(2),'y',P[:,1].min().round(2),P[:,1].max().round(2))
