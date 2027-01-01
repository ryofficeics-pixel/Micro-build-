"""Ep 45: Bob blows into a bottle: nothing. Luna blows across hers and it sings; then Bob does it too, lower, because his bottle holds more air. The plug of air in each neck bounces on the air below it (Helmholtz); foam beads and mist make it visible, SLOW times slower.
Scenes: A (Bob fails), T (Luna sings, Bob joins). Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; SLOW=150.; RB,HB,RN,LN=.38,.92,.08,.32; HS=.22; TOPZ=HB+HS+LN; XB=[-.86,.86]; HW=[.36,0.]; U_=6./.04/30/SLOW; XA=.050      # body radius, height, neck radius, length, shoulder; water depth; mist speed; swing of the plug
GAPX=[.60,.55]; BLK=.19; NS=dict(A=150,T=225); ON=[(20,400),(112,400)]      # body to bottle axis; block under Luna; who blows when
on=lambda shot,i,f:0. if shot=='A' else sm(ON[i][0],ON[i][0]+16,f)*(1-sm(ON[i][1]-10,ON[i][1],f))
VOL=lambda i:(math.pi*(RB-.04)**2*(HB-HW[i])+math.pi*HS*((RB-.04)**2+(RB-.04)*RN+RN**2)/3)*.04**3
FR=[343/(2*math.pi)*math.sqrt(math.pi*(RN*.04)**2/(VOL(i)*(LN+1.5*RN)*.04)) for i in(0,1)]; OM=[2*math.pi*f/30/SLOW for f in FR]
disp=lambda shot,i,f:XA*on(shot,i,f)*math.sin(OM[i]*f+i)
def hug(i,w0=lambda f:1.):      # both palms on the sides of the bottle
    k=1 if i==0 else -1; z0=.92+(BLK if i==0 else 0)
    def g(f,Sm): return {s:(np.array([XB[i]-k*.10,q*k*(RB+.005)*.965,z0]),(k*.9,-q*k*.1,.45),(0,-q*k,0),w0(f)) for s,q in(('l',1),('r',-1))}
    return g
def fed(f,Sm):      # Bob hugs the bottle, then throws his arms up
    w=1-sm(98,112,f); o=hug(1,lambda f:w)(f,Sm)
    if f>105: v=sm(105,122,f); o={s:(Sm+np.array([-.16,-q*.42,-.02]),(-.3,-q*.35,.9),(.2,0,-1.) if 0 else (-.4,0,.9),v) for s,q in(('l',1),('r',-1))}
    return o
fl=lambda f,x,y:(0.,np.array([0,0,1.])); flb=lambda f,x,y:(BLK,np.array([0,0,1.])); BX,LX=XB[1]+GAPX[1],XB[0]-GAPX[0]
LB_,LL_=-30.,-32.      # how far they bend to bring the lips to the rim
yw=lambda K_,a:(lambda f:(K_(f)[0]+a,)+tuple(K_(f)[1:]))      # the clips look aside: turn the head back
TAKES=dict(
 A=dict(N=NS['A'],cast=dict(Bob=dict(clip='shrug2',start=lambda i:12+max(0,i)*.15,x=BX,y=-.06,stand=(BX,-.06),aim=180,floor=fl,neck=.4,lift=lambda f:LB_-5-3*math.sin(f*.09)*sm(6,14,f)*(1-sm(84,96,f))+38*sm(92,112,f),keys=lambda f:(50*sm(106,122,f),16*(1-sm(92,108,f)),0),hold=fed))),
 T=dict(N=NS['T'],cast=dict(Luna=dict(clip='scare2',start=lambda i:150+max(0,i)*.10,x=LX,y=.05,stand=(LX,.05),aim=0,floor=flb,neck=.4,lift=LL_,keys=lambda f:(0,-4,0),hold=hug(0)),
                            Bob=dict(clip='shrug2',start=lambda i:12+max(0,i)*.04,x=BX,y=-.06,stand=(BX,-.06),aim=180,floor=fl,neck=.4,lift=lambda f:-2+(LB_-4)*sm(84,108,f),keys=lambda f:(14*(1-sm(84,100,f)),-4+20*sm(84,108,f),0),hold=hug(1,lambda f:sm(84,106,f))))))
for T_ in TAKES.values():
    for n_,c in T_['cast'].items(): c['keys']=yw(c['keys'],20 if n_=='Luna' else 26)
bn=((-1.2,-6.4,4.2),(0,-.2,1.2),300)
SHOTS={s:dict(N=NS[s],who=list(TAKES[s]['cast']),bounce=bn) for s in TAKES}
def lips(shot,n,f=-1):
    q=np.load(os.environ['MB_V2_WORK']+f'/v4/ep045/perf_{shot}.npz',allow_pickle=True); M=q[n+'_pose'][f][list(q[n+'_names']).index('head')]; return M[:3,3]+M[:3,1]*.03+M[:3,2]*.13
def prof(z):
    """how much of the plug's swing the air at height z has: all of it in the neck, fading above the mouth and in the wide body"""
    return 1/(1+((z-TOPZ)/(.7*RN))**2) if z>TOPZ else 1. if z>TOPZ-LN else (RN/max(RN,min(RB,RN+(TOPZ-LN-z)*(RB-RN)/HS)))**2
def set_(G):
    K=Kit(G); shot=G['shot']; K.park(); TT=range(K.F0,K.F0+K.T); L0=[0,1] if shot=='T' else [1]; gm=K.mat('bottle',(.94,.985,.965),rough=0,trans=1,ior=1.47); wt=K.mat('water',(.55,.80,.95),rough=0,trans=1,ior=1.333); wm=K.mat('foam',(.95,.95,.93),rough=.6,emit=((1,.98,.95),.25)); mm=K.mat('mist',(.97,.98,1.),rough=.5,emit=((.95,.97,1.),.55)); Ri=RB-.04; Ni=RN; No=RN+.035; k=6
    U0=np.array([(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)],float); F0=[(0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5)]
    if shot=='T': K.box('block',(.62,.70,BLK),(LX+.02,0,BLK/2),K.wood('blockw',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5),.015)
    for i,x in [(i,XB[i]) for i in L0]:
        s=1 if i==0 else -1; zs=[(RN+(RB-RN)*.5*(1+math.cos(math.pi*u)),HB+HS*u) for u in np.linspace(0,1,14)]
        out=[(0,0),(RB-.06,0),(RB-.015,.015),(RB,.07)]+[(r+.005*(j/13),z) for j,(r,z) in enumerate(zs)][0:13]+[(No,HB+HS+.02),(No,TOPZ-.10),(No+.022,TOPZ-.09),(No+.022,TOPZ-.012),(No+.01,TOPZ)]; inn=[(Ni+.005,TOPZ-.005),(Ni,TOPZ-.05),(Ni,HB+HS)]+[(r-.03*(1-j/13),z-.01) for j,(r,z) in list(enumerate(zs))[::-1][1:]]+[(Ri,.16),(Ri-.05,.09),(0,.08)]
        o=K.lathe(f'bottle{i}',tight(out+inn),gm,(x,0,0)); o.visible_shadow=False
        if HW[i]>0: w=K.lathe(f'waterb{i}',tight([(0,.075),(Ri-.048,.085),(Ri+.004,.158),(Ri+.004,HW[i]),(Ri-.04,HW[i]-.02),(0,HW[i]-.02)]),wt,(x,0,0)); w.visible_shadow=False
        zj=TOPZ+.030
        # foam beads carried by the air
        rn=np.random.default_rng(3+i); B=[]
        while len(B)<34:
            z=rn.uniform(TOPZ-LN-.04,TOPZ+.01) if len(B)<20 else rn.uniform(HW[i]+.25,HB); r=(RN-.018 if z>TOPZ-LN else RB-.14)*math.sqrt(rn.uniform(0,1)); q=rn.uniform(0,2*np.pi); B.append((r*math.cos(q),r*math.sin(q),z,rn.uniform(.0085,.013)))
        fr=[np.concatenate([U0*R+[x+a+.004*math.sin(f*.03+j),b,z+disp(shot,i,f)*prof(z)] for j,(a,b,z,R) in enumerate(B)]) for f in TT]; o=K.mesh(f'bead{i}',fr[0],[tuple(v+6*j for v in F) for j in range(len(B)) for F in F0],wm); K.anim(o,fr)
        if shot=='A': continue
        # mist: blown across, pushed in and out by the plug
        n=170; T0=[K.F0-60+j*(K.T+60)/ (n*1.0) for j in range(n)]; life=54; tr=[]
        for t0 in T0:
            a=np.array([-(RN+.055),rn.normal(0,.016),zj+rn.normal(0,.009)]); P={}; g=int(math.ceil(t0)); ex=rn.normal(0,.0016,2)
            for h in range(life):
                P[g+h]=a.copy(); c=on(shot,i,g+h)*math.exp(-(a[0]/RN)**4)*prof(max(a[2],TOPZ-.2)); w=XA*OM[i]*math.cos(OM[i]*(g+h)+i)*c*1.5; a=a+[U_*(1-.55*min(1,h/life)),ex[0],w+ex[1]]
                if a[2]<TOPZ and abs(a[0])>RN-.012: a[0]=math.copysign(RN-.012,a[0])      # the wall of the neck
            tr.append((P,rn.uniform(.0042,.0075)*(1 if ON[i][0]+4<t0<ON[i][1] else 0),g))
        fr=[]
        for f in TT:
            V=[]
            for P,R,g in tr: h=f-g; V.append(U0*R*min(1,h/3+.3)*(1-h/life)+[x+s*P[f][0],P[f][1],P[f][2]] if f in P else U0*0+[0,0,-5])
            fr.append(np.concatenate(V))
        o=K.mesh(f'mist{i}',fr[0],[tuple(v+6*j for v in F) for j in range(n) for F in F0],mm); K.anim(o,fr); o.visible_shadow=False
def faces(G,shot):
    face,b=G['face'],G['blink']; w=lambda *a:list(a); N=NS[shot]
    if shot=='A':
        face('Bob',dict(mouthPucker=w((1,.7),(14,1.),(88,1.),(98,.0)),cheekPuff=w((1,.3),(16,.9),(40,.6),(56,1.),(84,.9),(94,.0)),browDownLeft=w((1,.2),(60,.7),(110,.8),(N,.6)),browDownRight=w((1,.2),(60,.7),(110,.8),(N,.6)),eyeSquint=w((10,.2),(60,.6),(96,.2)),mouthFrown=w((98,.0),(116,.8)),jawOpen=w((98,.0),(112,.35),(126,.1),(138,.3)),eyeBlink=b([30,96,132])))
    else:
        face('Luna',dict(mouthPucker=w((1,.7),(16,.95),(N,.95)),cheekPuff=w((1,.1),(20,.35),(N,.35)),mouthSmile=w((1,.2),(N,.25)),browInnerUp=w((1,.3),(N,.4)),eyeBlink=b([34,92,150,204])))
        face('Bob',dict(browInnerUp=w((1,.4),(26,1.),(80,.7),(112,.3)),eyeWide=w((16,.0),(28,.8),(80,.3),(110,.1)),jawOpen=w((18,.0),(30,.5),(70,.2),(92,.0)),mouthSmile=w((40,.0),(70,.6),(94,.1)),mouthPucker=w((90,.0),(108,.95),(N,.95)),cheekPuff=w((100,.0),(114,.4),(N,.4)),eyeBlink=b([24,74,126,180])))
if __name__=='__main__': print('notes',[round(f) for f in FR],'top',TOPZ,'swing per frame',[round(o,2) for o in OM])
