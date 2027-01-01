"""Ep 95: a race down a ramp. Bob's jar is empty and light, Luna's is full of water: hers wins, because the water slides along without turning. Bob wants a rematch with a jar full of ice: now everything inside has to spin, and he loses again, but closer.
Scenes: E (empty against water), I (ice against water). Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; UP=np.array([0,0,1.]); NS=dict(E=230,I=230); SLOW=7.; G=245.; TH=math.radians(17.); R,LJ,W=.125,.36,.006; REL=80; TRAVEL=1.45; X1,X2=-.29,.29; YT,ZT=.02,.98; YS=.43      # slowed down; ramp angle; jar radius, length, wall; release; way; lanes (Bob, Luna); middle of the jar at the start; where the two stand
ms=2*math.pi*R*LJ*W*1.2; me=2*math.pi*R**2*W*1.2; mw=math.pi*(R-W)**2*(LJ-2*W); film=2*math.pi*R*LJ*.0012; Ij=ms+me/2      # masses: wall, both ends, water; the skin of water that the wall drags along
SH=dict(empty=(ms+me)/(ms+me+Ij),water=(ms+me+mw)/(ms+me+mw+Ij+film),ice=(ms+me+mw)/(ms+me+mw+Ij+mw/2)); HAS=dict(E='empty',I='ice')      # share of g sin(angle) that each jar gets
def solve(k):
    s=v=0.; O=[]; hit=None; sub=60; dt=1/30/SLOW/sub
    for f in range(-39,240):
        O.append(s)
        if f<REL: continue
        for _ in range(sub):
            v+=k*G*math.sin(TH)*dt; s+=v*dt
            if s>TRAVEL: s=TRAVEL; hit=hit or f; v=-v*.22 if v>1.5 else 0.
    return O,hit
RUN={k:solve(v) for k,v in SH.items()}; way=lambda k,f:RUN[k][0][int(min(max(0,f+39),len(RUN[k][0])-1))]
t_=np.array([0,-math.cos(TH),-math.sin(TH)]); n_=np.array([0,-math.sin(TH),math.cos(TH)]); C0=np.array([0,YT,ZT])      # down the ramp; away from it
jar=lambda x,k,f: C0+np.array([x,0,0])+t_*way(k,f)
def hold(x,k):
    def h(f,Sm):
        p=jar(x,k,min(f,REL)); q=sm(REL-1,REL+9,f); w=sm(6,22,f)*(1-sm(REL+12,REL+34,f)); return {s:(p+np.array([e*(.085+.03*q),.030+.05*q,R+.016+.09*q+.07*(1-sm(8,24,f))]),(-e*.20,-.96,-.12),(0,0,-1.),w) for s,e in(('l',1),('r',-1))}
    return h
WIN=RUN['water'][1]; CH=(WIN+14,WIN+34)
def cheer(f,Sm): u=sm(*CH,f)*(1-sm(214,229,f)*0); return {'l':(Sm+np.array([.20,-.14,.16+.035*math.sin((f-CH[0])*.45)*u]),(.05,-.15,1.),(-.9,-.3,0),u)}
def lunah(f,Sm): return hold(X2,'water')(f,Sm) if f<REL+36 else cheer(f,Sm)
f0=lambda f,x,y:(0.,UP)
yw=lambda K_,a:(lambda f:(K_(f)[0]+a,)+tuple(K_(f)[1:]))      # the clips look 35 degrees aside: turn the head back
bob=lambda s,**q:dict(dict(clip='shrug2',start=lambda i:12+max(0,i)*.25,x=X1-.06,y=YS,stand=(X1-.06,YS),aim=-88,floor=f0,neck=.4,curl=(16,24,18),hold=hold(X1,HAS[s]),lift=lambda f:-7+4*sm(REL+12,REL+34,f)),**q)
luna=lambda **q:dict(dict(clip='scare2',start=lambda i:150+max(0,i)*.22,x=X2+.06,y=YS,stand=(X2+.06,YS),aim=-92,floor=f0,neck=.4,curl=(16,24,18),hold=lunah,lift=lambda f:-6+5*sm(REL+12,REL+34,f)),**q)
TAKES=dict(
 E=dict(N=NS['E'],cast=dict(Bob=bob('E',keys=lambda f:(28*sm(20,34,f)*(1-sm(56,68,f))-2+40*sm(WIN+20,WIN+36,f),-6+4*sm(60,100,f)-9*sm(REL+10,REL+30,f)+12*sm(WIN+20,WIN+36,f),0)),Luna=luna(keys=lambda f:(60*sm(85,145,f)+4-34*sm(28,42,f)*(1-sm(56,68,f))-34*sm(WIN+26,WIN+42,f),-8-6*sm(REL+10,REL+30,f)+12*sm(WIN+10,WIN+26,f),0)))),
 I=dict(N=NS['I'],cast=dict(Bob=bob('I',keys=lambda f:(4-4*sm(30,50,f)+34*sm(WIN+26,WIN+42,f),-8+4*sm(60,100,f)-9*sm(REL+10,REL+30,f)+14*sm(WIN+24,WIN+40,f),0)),Luna=luna(keys=lambda f:(60*sm(85,145,f)+4-30*sm(WIN+20,WIN+36,f),-9-5*sm(REL+10,REL+30,f)+12*sm(WIN+10,WIN+26,f),0)))))
for T_ in TAKES.values():
    for c in T_['cast'].values(): c['keys']=yw(c['keys'],33)
bn=((-1.2,-6.4,4.2),(0,-.2,1.5),300)
SHOTS={s:dict(N=NS[s],who=['Bob','Luna'],bounce=bn) for s in TAKES}
def set_(G_):
    K=Kit(G_); shot=G_['shot']; K.park(); from mathutils import Matrix; TT=range(K.F0,K.F0+K.T); wx=K.wood('rampw',(.45,.27,.13),(.72,.50,.29),axis=1,rough=.42); wd=K.wood('dstand',(.18,.09,.04),(.38,.21,.10),axis=1,rough=.45); fe=K.mat('felt',(.50,.03,.03),rough=.95,bump=(420.,.35)); cl=K.mat('jarclear',(.97,.985,.98),rough=.02,trans=1,ior=1.47); wa=K.mat('water',(.98,.42,.16),rough=0,trans=1,ior=1.333); ic=K.mat('ice',(.80,.93,.98),rough=.30,coat=.3); ic2=K.mat('icecrack',(.97,.99,1.),rough=.6); rd=K.mat('redp',(.72,.04,.03),rough=.35,coat=.4); bl=K.mat('bluep',(.04,.16,.45),rough=.35,coat=.4); wh=K.mat('whitep',(.90,.89,.85),rough=.4)
    r=(TH,0,0); at=lambda u,h,x=0.: tuple(C0+np.array([x,0,0])+t_*u+n_*(h-R-.003))      # u down the ramp from the start, h above its board
    U0,U1=-.20,TRAVEL+R+.10; UL=U1-U0; K.box('ramp',(1.14,UL,.035),at((U0+U1)/2,-.0175),wx,.006,r)
    for i,x in enumerate((-.555,0,.555)): K.box(f'rail{i}',(.024,UL,.055),at((U0+U1)/2,.020,x),wd,.005,r)
    for i,u in enumerate((-.12,TRAVEL+.10)):
        for x in(-.52,.52): p=at(u,-.035,x); K.box(f'leg{i}{x}',(.05,.05,p[2]),(x,p[1],p[2]/2),wd,.006)
    K.box('stop',(1.10,.05,.20),at(TRAVEL+R+.045,.10),wd,.006,r); K.box('stopf',(1.04,.022,.17),at(TRAVEL+R+.012,.095),fe,.005,r)
    X=Matrix.Rotation(math.pi/2,4,'Y')
    for nm,x0,k,cm in(('bob',X1,HAS[shot],bl),('luna',X2,'water',rd)):
        q=[]; j=K.lathe('jar'+nm,tight([(0,-LJ/2),(R-.006,-LJ/2),(R,-LJ/2+.006),(R,LJ/2-.006),(R-.006,LJ/2),(0,LJ/2),(0,LJ/2-W),(R-W-.003,LJ/2-W),(R-W,LJ/2-W-.003),(R-W,-LJ/2+W+.003),(R-W-.003,-LJ/2+W),(0,-LJ/2+W)],mn=.03),cl,(0,0,0),128); j.data.transform(X); j.visible_shadow=False; q.append(j)
        for s in(-1,1): h=K.lathe(f'hoop{nm}{s}',[(R+.0003,s*(LJ/2-.035)-.013),(R+.003,s*(LJ/2-.035)-.012),(R+.003,s*(LJ/2-.035)+.012),(R+.0003,s*(LJ/2-.035)+.013)],cm,(0,0,0),128); h.data.transform(X); q.append(h)
        for i in range(4): b=K.box(f'mk{nm}{i}',(LJ-.12,.016,.0025),(0,0,0),wh if i else cm,.0008); b.data.transform(Matrix.Rotation(i*math.pi/2,4,'X')@Matrix.Translation((0,0,R+.0012))); q.append(b)
        fl=None
        if k!='empty':
            rw=R-W+.0008; fl=K.lathe('fill'+nm,tight([(0,-LJ/2+W-.0008),(rw-.003,-LJ/2+W-.0008),(rw,-LJ/2+W+.002),(rw,LJ/2-W-.002),(rw-.003,LJ/2-W+.0008),(0,LJ/2-W+.0008)],mn=.03),wa if k=='water' else ic,(0,0,0),128); fl.data.transform(X); fl.visible_shadow=k=='ice'
            if k=='ice':
                q.append(fl); rn=np.random.default_rng(3)
                for i in range(7): a=rn.uniform(0,6.28); xs=np.linspace(-.15,.15,26); b=K.tube(f'crack{i}',np.stack([xs,(rw+.0006)*np.cos(a+.35*np.sin(xs*22+i)+.1*np.cumsum(rn.normal(0,1,26))*.4),(rw+.0006)*np.sin(a+.35*np.sin(xs*22+i)+.1*np.cumsum(rn.normal(0,1,26))*.4)],1),.0016,ic2,6); q.append(b)
        for f in TT:
            p=jar(x0,k,f); s=way(k,f)
            for o in q: o.location=tuple(p); o.rotation_euler=(s/R+.5,0,0); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
            if k=='water': fl.location=tuple(p); fl.keyframe_insert('location',frame=f)
def faces(G_,shot):
    face,b=G_['face'],G_['blink']; w=lambda *a:list(a); N=NS[shot]; h=RUN[HAS[shot]][1]
    face('Bob',dict(mouthSmile=w((1,.7 if shot=='E' else .3),(REL+6,.9),(REL+30,.1),(h+20,.1),(N,.5 if shot=='I' else .1)),mouthPress=w((REL-20,.1),(REL-4,.6),(REL+12,.1)),browInnerUp=w((REL+14,.1),(REL+34,.8),(h+6,1.),(N,1.)),eyeWide=w((REL+10,.0),(REL+30,.9),(h,.5),(h+20,.3)),jawOpen=w((REL+14,.0),(REL+36,.35),(h+4,.55),(h+30,.2),(N,.25)),mouthFrown=w((h,.0),(h+24,.5 if shot=='E' else .1)),eyeBlink=b([22,58,98,148,188,216])))
    face('Luna',dict(mouthSmile=w((1,.4),(REL,.3),(WIN-10,.6),(WIN+12,1.),(N,1.)),mouthPress=w((REL-20,.1),(REL-4,.5),(REL+12,.0)),browInnerUp=w((REL+10,.1),(WIN,.8),(N,.6)),eyeWide=w((WIN-10,.0),(WIN+6,.6),(WIN+50,.1)),jawOpen=w((WIN-4,.0),(WIN+14,.5),(WIN+50,.3)),eyeBlink=b([30,70,112,160,202])))
if __name__=='__main__': print('shares',{k:round(v,2) for k,v in SH.items()},'frames',{k:v[1]-REL for k,v in RUN.items()},'foot',np.round(jar(0,'water',239),2))
