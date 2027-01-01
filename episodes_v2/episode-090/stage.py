"""Ep 90: Luna tries to lift Bob: no way. But he stands on a wide piston, and a hose full of water leads to a narrow one. She leans on that with her hands, and up he goes. She lets go, and he sinks back.
Scenes: A (she heaves), P (she pushes the piston). Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; UP=np.array([0,0,1.]); NS=dict(A=150,P=300); R1,R2=.20,.40; X1,X2=.58,-.36; F0=.075; H1,H2=.84,.17; T1,T2=.055,.07; L1,L2=.34,.10; TP=.028; DOWN=.52; XL=1.13      # inner radii, places, floor of the water, depths; piston thickness, rods, plates; Luna's push
PU=(34,128); RE=(182,262)
s_=lambda f: DOWN*(sm(*PU,f)-sm(*RE,f))      # how far the narrow piston is down
lev=lambda shot,f: (H1,H2) if shot=='A' else (H1-s_(f),H2+s_(f)*(R1/R2)**2)
top1=lambda shot,f: F0+lev(shot,f)[0]+T1+L1+TP; top2=lambda shot,f: F0+lev(shot,f)[1]+T2+L2+TP
STR=[(24,58),(74,112)]; strain=lambda f:max(sm(a,a+12,f)*(1-sm(b-6,b,f)) for a,b in STR)
def heave(f,Sm): w=sm(4,18,f)*(1-sm(114,130,f)); z=top2('A',0)+1.02; return {s:(np.array([X2+.19,k*.11,z+.012*strain(f)]),(-.80,-k*.10,.50),(-.45,0,.88),w) for s,k in(('l',-1),('r',1))}      # pushes against his vest
def push(f,Sm):
    o=sm(176,190,f); w=sm(10,26,f)*(1-sm(188,212,f)); z=top1('P',f)+.014+.10*o; return {s:(np.array([X1+.035+.06*o,k*.085,z]),(-.93,-k*.15,.0),(0,0,-1.),w) for s,k in(('l',-1),('r',1))}
def balance(shot):
    def h(f,Sm):
        w=sm(40,62,f)*(1-sm(266,286,f)) if shot=='P' else 0.; g=.05*math.sin(f*.22); return {s:(Sm+np.array([.12+.03*math.sin(f*.17+k),k*(.40),-.12+k*g+.06*sm(184,200,f)]),(.25,k*.93,.10),(.0,-.0,-1.),w) for s,k in(('l',1),('r',-1))}
    return h
f0=lambda f,x,y:(0.,UP)
yw=lambda K_,a:(lambda f:(K_(f)[0]+a,)+tuple(K_(f)[1:]))      # the clips look 35 degrees aside: turn the head back
bob=lambda s,**q:dict(dict(clip='shrug2',start=lambda i:12+max(0,i)*.25,x=X2,y=.0,stand=(X2,.0),aim=-14,floor=lambda f,x,y:(top2(s,f),UP),neck=.4,curl=(8,10,8),hold=balance(s)),**q)
luna=lambda **q:dict(dict(clip='scare2',start=lambda i:150+max(0,i)*.22,x=XL,y=.03,stand=(XL,.03),aim=180,floor=f0,neck=.4,curl=(6,8,4)),**q)
TAKES=dict(
 A=dict(N=NS['A'],cast=dict(Luna=luna(x=.34,stand=(.34,.03),hold=heave,lift=lambda f:-6+4*strain(f),keys=lambda f:(56*sm(85,145,f)+34*sm(122,138,f),4-4*strain(f),0)),Bob=bob('A',start=lambda i:12+max(0,i)*.28,keys=lambda f:(14-50*sm(116,134,f),-16+4*sm(60,100,f)+14*sm(112,130,f),0)))),
 P=dict(N=NS['P'],cast=dict(Luna=luna(hold=push,lift=lambda f:-7-24*s_(f)/DOWN*(1-sm(184,212,f)),keys=lambda f:(64*sm(100,170,f),-4+12*s_(f)/DOWN+6*sm(190,215,f),0)),Bob=bob('P',lift=lambda f:3*math.sin(f*.2)*sm(40,60,f)*(1-sm(150,170,f)),keys=lambda f:(14-54*sm(132,148,f)*(1-sm(178,190,f))-50*sm(262,280,f),-14+4*sm(60,100,f)+10*sm(132,148,f)*(1-sm(178,190,f))+12*sm(262,280,f),0)))))
for T_ in TAKES.values():
    for c in T_['cast'].values(): c['keys']=yw(c['keys'],33)
bn=((-1.2,-6.4,4.2),(0,-.2,1.5),300)
SHOTS={s:dict(N=NS[s],who=['Bob','Luna'],bounce=bn) for s in TAKES}
def set_(G):
    K=Kit(G); shot=G['shot']; K.park(); TT=range(K.F0,K.F0+K.T); wx=K.wood('dstand',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); st=K.mat('steel',(.66,.67,.70),rough=.2,metal=1); ru=K.mat('rubber',(.02,.02,.022),rough=.55); gl=K.mat('tubeglass',(.97,.99,.985),rough=0,trans=1,ior=1.47); wa=K.mat('water',(.98,.42,.16),rough=0,trans=1,ior=1.333); rd=K.mat('red',(.75,.04,.03),rough=.35,coat=.4); tr=K.mat('tread',(.10,.10,.105),rough=.8,bump=(160.,.5))
    for x,R,top,i in((X1,R1,F0+H1+T1+.05,1),(X2,R2,F0+H2+(R1/R2)**2*DOWN+T2+.03,2)):
        K.lathe(f'foot{i}',tight([(0,.0),(R+.055,.0),(R+.06,.006),(R+.06,F0+.025),(R+.055,F0+.03),(R+.022,F0+.03),(R+.022,F0-.006),(0,F0-.006)],mn=.03),br,(x,0,0),96)
        g=K.lathe(f'glass{i}',tight([(R,F0),(R+.020,F0),(R+.020,top-.006),(R+.014,top),(R+.006,top),(R,top-.006),(R,F0)],mn=.03),gl,(x,0,0),96); g.visible_shadow=False
        n=96; a=np.linspace(0,2*math.pi,n,endpoint=False); r_=[.001,R-.006,R+.001,R+.002,R+.002,R+.001,R-.006,.001]; fr=[]
        for f in TT: h=lev(shot,f)[i-1]; z_=[F0-.003,F0-.003,F0-.001,F0+.006,F0+h-.006,F0+h-.001,F0+h,F0+h]; fr.append(np.stack([np.stack([x+r*np.cos(a),r*np.sin(a),0*a+z],1) for r,z in zip(r_,z_)]).reshape(-1,3))
        o=K.mesh(f'water{i}',fr[0],[(k*n+j,k*n+(j+1)%n,(k+1)*n+(j+1)%n,(k+1)*n+j) for k in range(7) for j in range(n)],wa); K.anim(o,fr); o.visible_shadow=False
        T,L,rr,pr=(T1,L1,.030,.165) if i==1 else (T2,L2,.07,.385); P=[(K.lathe(f'piston{i}',tight([(0,0),(R-.006,0),(R-.002,.006),(R-.002,T-.006),(R-.006,T),(0,T)],mn=.03),ru,(0,0,0),96),0.),(K.cyl(f'prod{i}',rr,L,(0,0,0),st,bev=.004),T+L/2),(K.lathe(f'plate{i}',tight([(0,0),(pr-.008,0),(pr,.006),(pr,TP-.006),(pr-.008,TP)]+([(0,TP)] if i==1 else [(pr-.03,TP),(pr-.032,TP-.002),(0,TP-.002)]),mn=.03),rd if i==1 else st,(0,0,0),96),T+L)]
        if i==2: P.append((K.lathe('mat',[(pr-.033,TP-.001),(pr-.036,TP),(0,TP)],tr,(0,0,0),96),T+L))
        for f in TT:
            z=F0+lev(shot,f)[i-1]
            for o,d in P: o.location=(x,0,z+d); o.keyframe_insert('location',frame=f)
    t=np.linspace(0,1,60)[:,None]; P0,P1,P2,P3=[np.array(q) for q in((X1,-R1-.05,.045),(X1-.02,-.62,.042),(X2+.25,-.86,.042),(X2,-R2-.05,.045))]; C=(1-t)**3*P0+3*(1-t)**2*t*P1+3*(1-t)*t*t*P2+t**3*P3; ho=K.mat('hose',(.98,.42,.16),rough=.03,trans=1,ior=1.36); K.tube('hose',C,.030,ho,20); [K.cyl(f'nip{i}',.040,.05,(x,-r-.07,.045),br,(math.pi/2,0,0),.006) for i,x,r in((1,X1,R1),(2,X2,R2))]
def faces(G,shot):
    face,b=G['face'],G['blink']; w=lambda *a:list(a); N=NS[shot]
    if shot=='A':
        face('Luna',dict(mouthPress=w((16,.1),(32,1.),(56,1.),(64,.2),(82,1.),(110,1.),(116,.0)),browDown=w((16,.1),(34,.8),(56,.8),(66,.2),(84,.9),(110,.9),(118,.0)),eyeSquint=w((16,.0),(36,.6),(60,.2),(86,.8),(110,.8),(118,.0)),jawOpen=w((112,.0),(120,.5),(130,.2),(N,.3)),browInnerUp=w((114,.0),(132,1.),(N,1.)),eyeBlink=b([12,62,116,140]))); face('Bob',dict(mouthSmile=w((1,.4),(50,.7),(N,1.)),browInnerUp=w((20,.2),(50,.8)),eyeBlink=b([30,76,120])))
    else:
        face('Luna',dict(mouthPress=w((24,.1),(44,.7),(120,.6),(134,.0)),mouthSmile=w((60,.2),(134,1.),(N,1.)),browInnerUp=w((120,.0),(140,.7),(200,.9),(N,.6)),jawOpen=w((180,.0),(200,.35),(N,.3)),eyeBlink=b([20,72,126,170,216,262]))); face('Bob',dict(eyeWide=w((34,.0),(50,1.),(120,.5),(150,.3),(184,.3),(192,1.),(250,.4)),browInnerUp=w((34,.1),(50,1.),(N,.8)),jawOpen=w((36,.0),(52,.6),(100,.25),(140,.35),(176,.2),(192,.55),(240,.2),(280,.35)),mouthSmile=w((60,.0),(104,.5),(140,1.),(182,.9),(192,.2),(262,.7),(N,1.)),eyeBlink=b([28,82,128,164,206,256,284])))
if __name__=='__main__': print('area',(R2/R1)**2,'top of his plate',round(top2('P',0),3),round(top2('P',140),3),'hers',round(top1('P',0),2),round(top1('P',140),2))
