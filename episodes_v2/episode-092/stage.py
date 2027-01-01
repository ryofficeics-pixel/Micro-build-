"""Ep 92: Bob pulls a book over the edge of a table: past the middle it tips and falls. Luna pushes five books out one after the other, the top one by half its length, then the top two by a quarter, then a sixth, an eighth, a tenth: now the top book is completely past the edge. Bob gives it one nudge, and down they come (contact simulation).
Scenes: P (one book), S (five books). Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm
BOOKS=[]; DESK_Z=0.; TOP=0.; UP=np.array([0,0,1.]); NS=dict(P=150,S=340); L,TH,WD=.50,.068,.36; EDGE,HZ=0.,.84; SAFE=.96; ST,LEN=(30,68,106,138,168),22; NUDGE=(246,258); PULL=(22,62); FALL=dict(P=62,S=258); SLOW=2.2; G=245.; MU,MUD=.35,.45
X0=EDGE-L/2-.008; XL,YL=-.33,.50; XB=.92
NB=dict(P=1,S=5); HEAP=4      # in scene P four more books lie at the back of the table
# book 0 lies on the table, book 4 on top. The move number n takes the top n books out by L/(2n)
def shift(s,f,i):
    if s=='P': return .56*L*sm(*PULL,f)
    return sum(SAFE*L/(2*n)*sm(ST[n-1],ST[n-1]+LEN,f) for n in range(5-i,6))+.085*L*sm(*NUDGE,f)
def fallsim(s):
    nb=NB[s]; f0_=FALL[s]; p=np.array([[X0+shift(s,f0_,i),HZ+TH*(i+.5),0.] for i in range(nb)]); v=np.zeros((nb,3)); I=(L*L+TH*TH)/12; hx,hz=L/2,TH/2; C=np.array([(-hx,-hz),(hx,-hz),(hx,hz),(-hx,hz)]); sub=200; dt=1/30/SLOW/sub; k,c=9e5,340.; O=[]
    def push(F,a,pt,n,d,b,mu):      # corner pt of a is d deep in b (or a fixed thing, b None); n points from b to a
        ra=pt-p[a,:2]; va=v[a,:2]+v[a,2]*np.array([-ra[1],ra[0]]); vb=0.
        if b is not None: rb=pt-p[b,:2]; vb=v[b,:2]+v[b,2]*np.array([-rb[1],rb[0]])
        q=va-vb; vn=q@n; fn=max(0.,k*d-c*vn); t=np.array([-n[1],n[0]]); vt=q@t; f=fn*n-np.clip(c*vt,-mu*fn,mu*fn)*t; F[a,:2]+=f; F[a,2]+=ra[0]*f[1]-ra[1]*f[0]
        if b is not None: F[b,:2]-=f; F[b,2]-=rb[0]*f[1]-rb[1]*f[0]
    for fr in range(f0_,NS[s]+6):
        O.append(p.copy())
        for _ in range(sub):
            F=np.zeros((nb,3)); F[:,1]=-G; cs,sn=np.cos(p[:,2]),np.sin(p[:,2]); W=np.stack([p[:,None,0]+C[None,:,0]*cs[:,None]-C[None,:,1]*sn[:,None],p[:,None,1]+C[None,:,0]*sn[:,None]+C[None,:,1]*cs[:,None]],-1)
            for a in range(nb):
                for q in range(4):
                    w=W[a,q]
                    if w[1]<0: push(F,a,w,np.array([0,1.]),-w[1],None,MUD)
                    elif w[1]<HZ and w[0]<EDGE and w[1]>HZ-.05:
                        d1,d2=HZ-w[1],EDGE-w[0]; push(F,a,w,np.array([0,1.]) if d1<d2 else np.array([1.,0]),min(d1,d2),None,MU)
                e=np.array([EDGE,HZ]); r=e-p[a,:2]; u=(r[0]*cs[a]+r[1]*sn[a],-r[0]*sn[a]+r[1]*cs[a])      # the table's edge against the book
                if abs(u[0])<hx and abs(u[1])<hz: z=-1. if u[1]<0 else 1.; push(F,a,e,-z*np.array([-sn[a],cs[a]]),hz-abs(u[1]),None,MU)
            D=W[:,:,None,:]-p[None,None,:,:2]; U=D[...,0]*cs+D[...,1]*sn; V_=-D[...,0]*sn+D[...,1]*cs; hit=(np.abs(U)<hx)&(np.abs(V_)<hz)
            for a in range(nb): hit[a,:,a]=False
            for a,q,b in zip(*np.nonzero(hit)):
                u,w=U[a,q,b],V_[a,q,b]; du,dw=hx-abs(u),hz-abs(w); n=np.array([cs[b],sn[b]])*np.sign(u) if du<dw else np.array([-sn[b],cs[b]])*np.sign(w); push(F,a,W[a,q],n,min(du,dw),b,MU)
            v[:,:2]+=F[:,:2]*dt; v[:,2]+=F[:,2]/I*dt; p+=v*dt
    return np.array(O)
SIM={}
for s_ in NS:
    _c=os.path.join(os.environ.get('MB_V2_WORK','/tmp'),f'v4/ep092/solve_{s_}.npz')
    if os.path.exists(_c) and '--solve' not in sys.argv: SIM[s_]=np.load(_c)['a']
    else: SIM[s_]=fallsim(s_); np.savez(_c,a=SIM[s_])
def pose(s,f,i):
    if f<FALL[s]: return X0+shift(s,f,i),HZ+TH*(i+.5),0.
    return tuple(SIM[s][int(min(f-FALL[s],len(SIM[s])-1)),i])
def back(f,n): i=5-n; return np.array([X0-L/2+shift('S',f,i),.04,HZ+TH*(i+.5)])      # back edge of the lowest book that move n takes along
def slide(f,Sm):
    p=back(f,1)+np.array([-.05,0,0])
    for n in range(1,6):
        t=ST[n-1]; 
        if n>1: p=p+(back(f,n)+np.array([-.05,0,0])-p)*sm(ST[n-2]+LEN+2,t-3,f)
        p=p+np.array([.038*(sm(t-3,t,f)-sm(t+LEN,t+LEN+4,f)),0,0])
    w=sm(12,26,f)*(1-sm(192,212,f)); return {'r':(p,(.18,-.92,-.25),(1,0,0),w)}
def pull(f,Sm):      # flat hand on the cover
    x,z,a=pose('P',min(f,FALL['P']),0); q=sm(62,70,f); w=sm(4,18,f)*(1-sm(72,92,f)); return {'r':(np.array([x+L/2-.11,.05,z+TH/2+.014+.16*q+.06*(1-sm(6,18,f))]),(-.45,-.88,-.10),(0,0,-1.),w)}
def nudge(f,Sm):      # a finger taps the top cover
    x,z,a=pose('S',min(f,FALL['S']),4); up=1-sm(234,246,f)+sm(258,266,f); w=sm(216,234,f)*(1-sm(266,284,f)); return {'r':(np.array([x+L/2-.09,.13,z+TH/2+.045+.14*up]),(-.35,-.80,-.48),(.1,.45,-.88),w)}
f0=lambda f,x,y:(0.,UP)
yw=lambda K_,a:(lambda f:(K_(f)[0]+a,)+tuple(K_(f)[1:]))      # the clips look 35 degrees aside: turn the head back
bob=lambda **q:dict(dict(clip='shrug2',start=lambda i:12+max(0,i)*.25,x=XB,y=.02,stand=(XB,.02),aim=186,floor=f0,neck=.4),**q)
luna=lambda **q:dict(dict(clip='scare2',start=lambda i:150+max(0,i)*.22,x=XL,y=YL,stand=(XL,YL),aim=-90,floor=f0,neck=.4),**q)
TAKES=dict(
 P=dict(N=NS['P'],cast=dict(Bob=bob(x=.34,y=.46,stand=(.34,.46),aim=-96,start=lambda i:12+max(0,i)*.28,hold=pull,curl=(6,10,8),lift=lambda f:-9+6*sm(66,86,f),keys=lambda f:(-16+14*sm(64,74,f)-34*sm(104,122,f),-10-14*sm(64,74,f)+8*sm(60,100,f)+20*sm(98,118,f),0)),Luna=luna(x=-.38,stand=(-.38,.50),keys=lambda f:(56*sm(85,145,f)+44-12*sm(104,122,f),-9-6*sm(64,74,f)+12*sm(98,118,f),0)))),
 S=dict(N=NS['S'],cast=dict(Bob=bob(x=.68,y=.47,stand=(.68,.47),aim=-112,hold=nudge,curl=(4,62,52),lift=lambda f:-3-5*sm(216,238,f)*(1-sm(262,284,f)),keys=lambda f:(-18-22*sm(196,210,f)*(1-sm(222,234,f))+10*sm(262,272,f)-34*sm(300,318,f),-8+4*sm(60,100,f)-16*sm(262,272,f)*(1-sm(292,310,f)),0)),Luna=luna(hold=slide,curl=(6,8,6),lift=-4,keys=lambda f:(60*sm(85,145,f)+6+32*sm(196,212,f)-8*sm(262,274,f),-11+5*sm(196,212,f)-8*sm(264,274,f)+10*sm(300,316,f),0)))))
for T_ in TAKES.values():
    for c in T_['cast'].values(): c['keys']=yw(c['keys'],33)
bn=((-1.2,-6.4,4.2),(.2,-.2,1.3),300)
SHOTS={s:dict(N=NS[s],who=['Bob','Luna'],bounce=bn) for s in TAKES}
def set_(G_):
    K=Kit(G_); shot=G_['shot']; K.park(); TT=range(K.F0,K.F0+K.T); wd=K.wood('tabletop',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.45); lg=K.wood('tableleg',(.18,.09,.04),(.38,.21,.10),axis=2,rough=.5); pg=K.mat('pages',(.86,.80,.66),rough=.9); rd=K.mat('markred',(.75,.03,.02),rough=.4)
    K.box('table',(.80,.52,.045),(EDGE-.40,0,HZ-.0225),wd,.008); K.box('apron',(.70,.42,.07),(EDGE-.40,0,HZ-.08),lg,.006); [K.box(f'leg{i}{j}',(.05,.05,HZ-.045),(EDGE-.40+i*.335,j*.20,(HZ-.045)/2),lg,.006) for i in(-1,1) for j in(-1,1)]; K.box('edgeline',(.008,.53,.046),(EDGE-.001,0,HZ-.0225),rd,.002)
    col=[(.42,.05,.04),(.03,.13,.30),(.60,.33,.04),(.04,.20,.11),(.55,.48,.38)]; gd=K.mat('goldleaf',(.80,.60,.24),rough=.3,metal=1)
    def book(i,c_,poses):
        c=K.mat(f'cover{i}',c_,rough=.55,bump=(220.,.10)); e=.008; q=[K.box(f'pg{i}',(L-.017,WD-.022,TH-2*e+.001),(0,0,0),pg,.001),K.box(f'cb{i}',(L,WD,e),(0,0,0),c,.003),K.box(f'ct{i}',(L,WD,e),(0,0,0),c,.003),K.box(f'cs{i}',(L-.002,.010,TH-.002),(0,0,0),c,.004),K.box(f'lab{i}',(L*.42,.003,TH*.42),(0,0,0),gd,.001)]
        for o,d in zip(q,((0,0,0),(0,0,-TH/2+e/2),(0,0,TH/2-e/2),(0,-WD/2+.004,0),(0,-WD/2-.0015,0))): [setattr(v,'co',v.co+K.V(d)) for v in o.data.vertices]
        for f in TT:
            x,z,a=poses(f)
            for o in q: o.location=(x,0,z); o.rotation_euler=(0,-a,0); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
    if shot=='P': book(0,(.42,.05,.04),lambda f:pose('P',f,0))
    else: [book(i,col[i],lambda f,i=i:pose('S',f,i)) for i in range(5)]
def faces(G_,shot):
    face,b=G_['face'],G_['blink']; w=lambda *a:list(a); N=NS[shot]
    if shot=='P':
        face('Bob',dict(mouthPress=w((14,.1),(30,.6),(58,.6),(66,.0)),eyeWide=w((60,.0),(68,1.),(100,.3)),browInnerUp=w((58,.1),(68,1.),(N,1.)),jawOpen=w((60,.0),(70,.6),(100,.2),(120,.35),(N,.2)),mouthFrown=w((70,.0),(104,.5)),eyeBlink=b([20,50,82,112,138]))); face('Luna',dict(mouthSmile=w((1,.3),(66,.2),(104,.9),(N,1.)),browInnerUp=w((60,.1),(70,.9)),eyeBlink=b([30,74,116])))
    else:
        face('Luna',dict(mouthPress=w((18,.1),(36,.6),(190,.5),(204,.0)),mouthSmile=w((90,.2),(196,.4),(214,1.),(258,.9),(268,.1),(304,.9),(N,1.)),browInnerUp=w((196,.1),(214,.7),(260,.6),(268,1.)),eyeWide=w((258,.0),(267,1.),(300,.3)),jawOpen=w((258,.0),(270,.5),(300,.25)),browDown=w((20,.0),(36,.3),(190,.3),(200,.0)),eyeBlink=b([22,64,102,136,166,206,248,296]))); face('Bob',dict(browInnerUp=w((40,.1),(150,.8),(200,1.),(N,1.)),eyeWide=w((120,.0),(190,.8),(222,.2),(258,.1),(266,1.),(310,.3)),jawOpen=w((120,.0),(190,.5),(220,.1),(258,.05),(268,.6),(300,.2),(316,.35)),mouthSmile=w((60,.2),(224,.8),(258,.8),(268,.0),(316,.4)),eyeBlink=b([30,80,132,180,212,244,290,322])))
if __name__=='__main__':
    print('top book past the edge by',round(X0+shift('S',200,4)-L/2-EDGE,3),'reach',round(shift('S',200,4)/L,3))
    for n in range(1,6): m=np.mean([X0+shift('S',200,i) for i in range(5-n,5)]); e=EDGE if n==5 else X0+shift('S',200,5-n-1)+L/2; print('top',n,'middle of mass inside the edge below by',round(e-m,4))
    for s in NS:
        for f in(0,4,8,12,16,20,26,34,50,80): 
            if f<len(SIM[s]): print(s,f+FALL[s],[(round(x,2),round(z,2),round(math.degrees(a))) for x,z,a in SIM[s][f]])
