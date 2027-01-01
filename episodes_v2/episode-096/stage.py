"""Ep 96: Bob lets a steel ball go as high as the loop: it falls off near the top. Luna points higher up. From half as high again the ball makes it all the way round, upside down, into the cup.
Scenes: H (too low), L (higher). Units: 1 = 4 cm; z 0 = desk. The track is worked out at four times its size and then made smaller."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; N=190; SLOW=5.; G=245.; RB=.15; RHO=1.05; ZL=1.25; RA,AN=1.5,math.radians(64); XEND=2.45; YO=.27      # ball; loop radius for the ball's middle; height of the lowest point of its path; ramp: arc and slope; end; half of the sideways shift through the loop
H1,H2=2.0*RHO,3.05*RHO; REL1=REL2=44; LOSS=.035; HTOP=3.35*RHO      # start heights above the lowest point; releases; energy lost per unit of way, as a share of g
ZEX=lambda x: -.26*(np.asarray(x)/XEND)**1.5      # the way out falls gently
def build():
    a=np.linspace(AN,0,120); arc=np.stack([-RA*np.sin(a),RA*(1-np.cos(a))],1); L=(HTOP-arc[0,1])/math.sin(AN); k=np.linspace(L,0,120)[:-1,None]; ramp=arc[0]+k*np.array([-math.cos(AN),math.sin(AN)]); f=np.linspace(0,2*math.pi,361)[1:]; loop=np.stack([RHO*np.sin(f),RHO*(1-np.cos(f))],1); xe=np.linspace(0,XEND,120)[1:]; ex=np.stack([xe,ZEX(xe)],1)
    P=np.concatenate([ramp,arc,loop,ex]); y=np.concatenate([np.full(len(ramp)+len(arc),YO),YO*np.cos(f/2),np.full(119,-YO)]); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; S0=s[len(ramp)+len(arc)-1]; return P,y,s,S0
PA,YA,SA_,S0=build(); S1=S0+2*math.pi*RHO; SEND=SA_[-1]
pos=lambda s:np.array([np.interp(s,SA_,PA[:,0]),np.interp(s,SA_,PA[:,1])]); yat=lambda s:float(np.interp(s,SA_,YA))
shigh=lambda h: float(np.interp(-h,-PA[:239,1],SA_[:239]))      # place on the ramp with height h
def solve(h,rel,rest):
    s,v=shigh(h),0.; air=0; p=pos(s); u=np.zeros(2); roll=0.; O=[]; ev=[]; sub=80; dt=1/30/SLOW/sub; y=YO
    for f in range(-39,N+6):
        O.append((p[0],y,ZL+p[1],roll,float(air)))
        if f<rel: continue
        for _ in range(sub):
            if not air:
                d=pos(min(SEND,s+.002))-pos(max(0,s-.002)); t=d/np.linalg.norm(d); v+=(-G*t[1]-np.sign(v)*LOSS*G*(1 if abs(v)>.05 else 0))*dt/1.4; s+=v*dt; roll+=v*dt/RB
                p=pos(s); y=yat(s)
                if s>=SEND: air=2; u=v*t; ev.append((f,'drops into the cup'))
                elif S0<s<S1:
                    ph=(s-S0)/RHO
                    if v*v/RHO+G*math.cos(ph)<0: air=1; u=v*t; ev.append((f,'leaves at %d deg'%math.degrees(ph))); yv=(yat(S0+4.6*RHO)-y)
            elif air==2:
                u[1]-=G*dt; p=p+u*dt; roll+=v*dt/RB*.5
                if p[0]>XEND+.42: p[0]=XEND+.42; u[0]=-.15*u[0]
                if p[1]<rest: p[1]=rest; u=np.zeros(2); v=0.
            else:      # in the air; the strand of the track that leads out lies below
                u[1]-=G*dt; p=p+u*dt; roll+=v*dt/RB; c=np.array([0,RHO]); q=p-c; r=np.linalg.norm(q); ph=math.atan2(q[0],-q[1])%(2*math.pi); y+=(-YO-y)*min(1,dt*16); n=None
                if p[0]>=0 and p[1]<=ZEX(p[0]): n=np.array([0,1.]); p[1]=float(ZEX(p[0])); tt=np.array([1.,0]); s_=S1+p[0]
                elif p[0]<0 and r>=RHO: n=-q/r; p=c-n*RHO; tt=np.array([math.cos(ph),math.sin(ph)]); s_=S0+ph*RHO
                if n is not None:
                    un=-(u@n); ut=u@tt; ev.append((f,'lands at x %.2f'%p[0]))
                    if un*.28>1.5: u=ut*.9*tt+un*.28*n
                    else: air=0; s=s_; v=ut*.9
    return O,ev
B1,E1=solve(H1,REL1,-.83); B2,E2=solve(H2,REL2,-.83); at=lambda O,f:O[min(max(0,f+39),len(O)-1)]
Q=.25; OZ=.70; UP=np.array([0,0,1.]); NS=dict(H=190,L=190); OX=.02
RUN=dict(H=B1,L=B2); W=lambda x,y,z: np.array([OX+Q*x,Q*y,OZ+Q*(z-ZL)])      # from the worked-out size to the real one
ball=lambda s,f: W(*at(RUN[s],f)[:3])
XB=dict(H=-.97,L=-1.06); XL=1.04
def let(s):      # finger and thumb on the ball, then away
    def h(f,Sm):
        p=ball(s,min(f,REL1)); q=sm(REL1-1,REL1+9,f); w=sm(6,22,f)*(1-sm(REL1+10,REL1+34,f)); return {'r':(p+np.array([-.046-.07*q,-.004,.024+.07*q+.05*(1-sm(8,24,f))]),(.90,.10,-.38),(.42,0,-.90),w)}
    return h
def point(f,Sm): w=sm(128,146,f)*(1-sm(176,190,f)*0); return {'l':(Sm+np.array([-.44,-.17,.10+.02*math.sin(f*.25)]),(-.95,-.12,.22),(0,-.25,-.97),w)}
def cheer(f,Sm): u=sm(146,164,f); return {'l':(Sm+np.array([-.10,-.24,.17+.035*math.sin((f-146)*.45)*u]),(-.10,-.05,1.),(-.9,.3,0),u)}
f0=lambda f,x,y:(0.,UP)
yw=lambda K_,a:(lambda f:(K_(f)[0]+a,)+tuple(K_(f)[1:]))      # the clips look 35 degrees aside: turn the head back
bob=lambda s,**q:dict(dict(clip='shrug2',start=lambda i:12+max(0,i)*.28,x=XB[s],y=.10,stand=(XB[s],.10),aim=-10,floor=f0,neck=.4,curl=(24,42,36),hold=let(s),lift=lambda f:-9+6*sm(REL1+10,REL1+34,f)),**q)
luna=lambda **q:dict(dict(clip='scare2',start=lambda i:150+max(0,i)*.25,x=XL,y=.06,stand=(XL,.06),aim=182,floor=f0,neck=.4),**q)
TAKES=dict(
 H=dict(N=NS['H'],cast=dict(Bob=bob('H',keys=lambda f:(8-46*sm(140,158,f),-4+4*sm(60,100,f)-8*sm(REL1+14,REL1+40,f)+12*sm(138,156,f),0)),Luna=luna(hold=point,curl=(4,60,54),keys=lambda f:(60*sm(85,145,f),-5-4*sm(REL1+20,REL1+50,f)+6*sm(124,140,f),0)))),
 L=dict(N=NS['L'],cast=dict(Bob=bob('L',keys=lambda f:(8-46*sm(160,176,f),4+2*sm(60,100,f)-14*sm(REL1+14,REL1+40,f)+14*sm(156,172,f),0)),Luna=luna(hold=cheer,curl=(50,64,46),keys=lambda f:(60*sm(85,145,f)+30*sm(160,176,f),-3-6*sm(REL1+20,REL1+50,f)+8*sm(150,166,f),0)))))
for T_ in TAKES.values():
    for c in T_['cast'].values(): c['keys']=yw(c['keys'],33)
bn=((-1.2,-6.4,4.2),(0,-.2,1.4),300)
SHOTS={s:dict(N=NS[s],who=['Bob','Luna'],bounce=bn) for s in TAKES}
def track():      # a channel swept along the path; the ball's middle is RB above its floor
    d=np.gradient(PA,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]; o=np.stack([d[:,1],-d[:,0]],1); C=[(-.215,-.085),(-.185,-.085),(-.185,-.002),(-.16,.004),(.16,.004),(.185,-.002),(.185,-.085),(.215,-.085),(.215,.045),(-.215,.045)]; k=len(C); V=[]
    for i in range(len(PA)):
        for a,b in C: q=PA[i]+o[i]*(RB+b); V.append((q[0],YA[i]+a,ZL+q[1]))
    n=len(PA); return np.array(V),[(i*k+j,(i+1)*k+j,(i+1)*k+(j+1)%k,i*k+(j+1)%k) for i in range(n-1) for j in range(k)]+[tuple(range(k)),tuple((n-1)*k+j for j in range(k))[::-1]]
def set_(G_):
    K=Kit(G_); shot=G_['shot']; K.park(); TT=range(K.F0,K.F0+K.T); wx=K.wood('tabletop',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.45); wd=K.wood('postw',(.18,.09,.04),(.38,.21,.10),axis=2,rough=.45); st=K.mat('steel',(.70,.70,.72),rough=.08,metal=1); re=K.mat('trackm',(.62,.05,.035),rough=.32,coat=.5); wh=K.mat('whitep',(.90,.89,.85),rough=.4); fe=K.mat('felt',(.05,.16,.36),rough=.9)
    ZT=.42; K.box('table',(1.72,.44,.045),(.02,.02,ZT-.0225),wx,.008); [K.box(f'leg{i}{j}',(.05,.05,ZT-.045),(.02+i*.80,.02+j*.17,(ZT-.045)/2),wd,.006) for i in(-1,1) for j in(-1,1)]
    V,F=track(); K.mesh('track',np.array([W(*v) for v in V]),F,re)
    def post(nm,x,y,z,w=.030): K.box(nm,(w,w,z-ZT),(x,y,(z+ZT)/2),wd,.004)
    for i,h in enumerate((HTOP-.12,H1,.95)):
        q=pos(shigh(h)+.6); p=W(q[0],YO,ZL+q[1]); post(f'pr{i}',p[0]+.012,p[1]+.085,p[2]+.02); K.box(f'ar{i}',(.022,.085,.018),(p[0]+.012,p[1]+.045,p[2]-.045),wd,.002)
    zt=W(0,0,ZL+2*RHO)[2]; post('pl',OX,.19,zt+.10,.036); K.box('al',(.022,.20,.020),(OX,.10,zt+.055),wd,.003); K.box('alb',(.024,.22,.018),(OX,.09,OZ-RB*Q-.032),wd,.003); pe=W(1.75,-YO,ZL); post('pe',pe[0],pe[1],OZ-.075,.026)
    cx=OX+Q*(XEND+.36); K.lathe('cup',tight([(0,0),(.100,0),(.106,.005),(.112,.120),(.109,.124),(.105,.120),(.099,.010),(0,.010)],mn=.03),st,(cx,-YO*Q,.443),64); K.cyl('cupfoot',.06,.022,(cx,-YO*Q,.431),wd,bev=.004)
    K.box('back',(.012,.17,.26),(OX+Q*(XEND+.42)+RB*Q+.008,-YO*Q,.66),fe,.003); K.box('backp',(.022,.03,.37),(OX+Q*(XEND+.42)+RB*Q+.026,-YO*Q,.605),wd,.004)
    r=RB*Q; o=K.lathe('ball',[(0,-r)]+[(r*math.cos(t),r*math.sin(t)) for t in np.linspace(-1.5,1.5,40)]+[(0,r)],st,(0,0,0),64)
    for f in TT: p=ball(shot,f); o.location=tuple(p); o.rotation_euler=(0,at(RUN[shot],f)[3],0); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
def faces(G_,shot):
    face,b=G_['face'],G_['blink']; w=lambda *a:list(a); N=NS[shot]
    if shot=='H':
        face('Bob',dict(mouthPress=w((14,.2),(36,.5),(54,.1)),mouthSmile=w((50,.2),(80,.6),(112,.5),(122,.0)),browInnerUp=w((100,.1),(120,1.),(N,1.)),eyeWide=w((104,.0),(118,.9),(150,.3)),jawOpen=w((104,.0),(120,.55),(150,.2),(166,.3)),mouthFrown=w((120,.0),(150,.4)),eyeBlink=b([20,62,98,138,172]))); face('Luna',dict(mouthSmile=w((1,.3),(110,.2),(136,.8),(N,1.)),browInnerUp=w((106,.1),(122,.8)),jawOpen=w((134,.0),(150,.3),(N,.2)),eyeBlink=b([30,74,126,164])))
    else:
        face('Bob',dict(mouthPress=w((14,.2),(36,.6),(54,.1)),eyeWide=w((74,.0),(96,1.),(150,.4)),browInnerUp=w((74,.1),(96,1.),(N,.6)),jawOpen=w((76,.0),(100,.45),(140,.3),(166,.45),(N,.3)),mouthSmile=w((110,.2),(140,.9),(N,1.)),eyeBlink=b([20,60,118,156,182]))); face('Luna',dict(mouthSmile=w((1,.4),(80,.3),(124,1.),(N,1.)),browInnerUp=w((80,.1),(110,.8)),jawOpen=w((120,.0),(146,.5),(N,.3)),eyeWide=w((84,.0),(104,.6),(150,.1)),eyeBlink=b([30,72,126,170])))
if __name__=='__main__':
    print(E1[:5],E2[:5])
    for s in NS: print(s,'start',np.round(ball(s,0),2),[(f,*np.round(ball(s,f)[[0,2]],2)) for f in range(44,190,10)])
