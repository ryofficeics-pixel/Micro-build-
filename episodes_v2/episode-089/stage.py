"""Ep 89: Bob cranks a big wheel. The pinwheel next to it does not care. Luna brings a belt: now one wheel turns the other without touching it, twice as fast. And when the belt is crossed, the pinwheel turns backward.
Scenes: N (no belt), B (belt), C (crossed belt). Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; UP=np.array([0,0,1.]); NS=dict(N=150,B=215,C=215); ZC=1.06; XA,XW=-.26,.44; RA,RB=.24,.12; D=XW-XA; BR_=.012; RK=.115; YK=-.20; XB,XL=-.68,1.10; T0,PER=16,62      # wheels: height, places, belt radii; belt thickness; crank radius, its front; start, frames per turn
ang=lambda f: 2*math.pi/PER*(max(0,f-T0)-12*(1-math.exp(-max(0,f-T0)/12)))      # positive = clockwise as seen from the front
def path(kind):
    """closed belt line (x,y,z) round both wheels, in the direction in which it runs; the big wheel is at 0"""
    if kind=='open':
        th=math.acos((RA-RB)/D); arc=lambda c,r,a,b:[(c+r*math.cos(q),0.,r*math.sin(q)) for q in np.linspace(a,b,200)]; P=arc(D,RB,th,-th)+arc(0,RA,-th,th-2*math.pi)
    else:
        th=math.acos((RA+RB)/D); A=[(RA*math.cos(q),0.,RA*math.sin(q)) for q in np.linspace(2*math.pi-th,th,200)]; C=[(D+RB*math.cos(q),0.,RB*math.sin(q)) for q in np.linspace(th-math.pi,math.pi-th,200)]
        side=lambda p,q,s:[tuple(np.array(p)*(1-u)+np.array(q)*u+np.array([0,s*.018*math.sin(math.pi*u)**2,0])) for u in np.linspace(0,1,60)[1:-1]]; P=A+side(A[-1],C[0],-1)+C+side(C[-1],A[0],1)
    P=np.array(P+[P[0]]); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; return P,s,s[-1]
def at(pt,q): P,s,L=pt; q=np.mod(q,L); return np.stack([np.interp(q,s,P[:,i]) for i in range(3)],-1)
knob=lambda f: np.array([XA+RK*math.sin(ang(f)+.6),YK,ZC+RK*math.cos(ang(f)+.6)])
def crank(f,Sm): return {'r':(knob(f)+np.array([-.022,-.012,-.004]),(.80,.42,.25),(.28,.45,-.1),1.)}
LOOP=lambda f: np.array([.66,-.02,1.20+.05*sm(70,92,f)])      # the belt in Luna's hands
def showbelt(f,Sm): w=sm(52,74,f); o=.145; return {s:(np.array([.69,-.02+k*(o+.004),1.20+.05*sm(70,92,f)]),(-.90,-k*.10,.30),(0,-k,0),w) for s,k in(('l',-1),('r',1))}
def circle(f,Sm): w=sm(104,122,f)*(1-sm(176,194,f)); a=-2*math.pi*(f-104)/40.; return {'l':(Sm+np.array([-.36,-.16+.0,-.10])+np.array([.085*math.sin(a),0,.085*math.cos(a)]),(-.75,-.30,.58),(.1,.9,.3),w)}
f0=lambda f,x,y:(0.,UP)
yw=lambda K_,a:(lambda f:(K_(f)[0]+a,)+tuple(K_(f)[1:]))      # the clips look 35 degrees aside: turn the head back
bob=lambda **q:dict(dict(clip='shrug2',start=lambda i:12+max(0,i)*.28,x=XB,y=.02,stand=(XB,.02),aim=-8,floor=f0,neck=.4,curl=(46,60,44),hold=crank,lift=-8),**q)
luna=lambda **q:dict(dict(clip='scare2',start=lambda i:150+max(0,i)*.25,x=XL,y=.03,stand=(XL,.03),aim=180,floor=f0,neck=.4),**q)
TAKES=dict(
 N=dict(N=NS['N'],cast=dict(Bob=bob(keys=lambda f:(6*sm(30,50,f)-46*sm(108,124,f)*(1-sm(140,150,f)*0),-3+5*sm(70,100,f)+3*sm(108,124,f),0)),Luna=luna(x=1.14,stand=(1.14,.03),curl=(46,60,44),hold=showbelt,keys=lambda f:(56*sm(85,145,f),-6-6*sm(56,70,f)+6*sm(84,98,f),0)))),
 B=dict(N=NS['B'],cast=dict(Bob=bob(keys=lambda f:(6,-3+5*sm(60,100,f),0)),Luna=luna(keys=lambda f:(60*sm(85,145,f)+36*sm(168,186,f),-7+5*sm(168,186,f),0)))),
 C=dict(N=NS['C'],cast=dict(Bob=bob(keys=lambda f:(6-50*sm(168,184,f),-3+5*sm(60,100,f),0)),Luna=luna(curl=(8,48,42),hold=circle,keys=lambda f:(60*sm(85,145,f),-7+3*sm(120,140,f),0)))))
for T_ in TAKES.values():
    for c in T_['cast'].values(): c['keys']=yw(c['keys'],33)
bn=((-1.2,-6.4,4.2),(0,-.2,1.5),300)
SHOTS={s:dict(N=NS[s],who=['Bob','Luna'],bounce=bn) for s in TAKES}
def set_(G):
    K=Kit(G); shot=G['shot']; K.park(); TT=range(K.F0,K.F0+K.T); wa=K.wood('wheelw',(.62,.40,.20),(.86,.64,.38),axis=0,rough=.42); wd=K.wood('dstand',(.18,.09,.04),(.38,.21,.10),axis=2,rough=.45); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); be=K.mat('belt',(.10,.065,.04),rough=.75); rd=K.mat('red',(.75,.03,.02),rough=.35,coat=.4); wh=K.mat('white',(.90,.88,.83),rough=.45)
    K.box('foot',(1.15,.46,.06),((XA+XW)/2,.16,.03),wd,.012); K.box('brace',(D,.05,.07),((XA+XW)/2,.20,.36),wd,.01)
    for i,x in enumerate((XA,XW)): K.box(f'post{i}',(.10,.08,ZC+.02),(x,.20,(ZC+.02)/2+.03),wd,.012)
    sg=dict(N=0.,B=RA/RB,C=-RA/RB)[shot]
    def spin(o,x,rx,rate,a0=.6):
        o.location=(x,0,ZC)
        for f in TT: o.rotation_euler=(rx,rate*ang(f)+a0,0); o.keyframe_insert('rotation_euler',frame=f)
    def wheel(nm,x,R,rate):
        a,b=-.045,.045; g=[(R+.024,-.027)]+[(R-BR_+.028*(1-math.cos(q))*.8,.024*math.sin(q)) for q in np.linspace(-1.35,1.35,13)]+[(R+.024,.027)]; P=[(0,a+.015),(R*.80,a+.015),(R*.85,a),(R+.018,a),(R+.024,a+.006)]+g+[(R+.024,b-.006),(R+.018,b),(0,b)]; o=K.lathe('wheel'+nm,tight([(r,-y) for r,y in P[::-1]],mn=.03),wa,(x,0,ZC),128,(math.pi/2,0,0)); spin(o,x,math.pi/2,rate)
        s=K.box('stripe'+nm,(R*1.5,.006,.034),(0,0,0),wh,.002); [setattr(v,'co',v.co+K.V((0,a+.014,0))) for v in s.data.vertices]; spin(s,x,0,rate); K.cyl('axle'+nm,.022,.26,(x,.08,ZC),br,(math.pi/2,0,0),.004)
    wheel('A',XA,RA,1.); wheel('B',XW,RB,sg)
    # crank on the big wheel
    ar=K.box('arm',(.050,.018,RK+.06),(0,0,0),br,.006); [setattr(v,'co',v.co+K.V((0,-.066,RK/2))) for v in ar.data.vertices]; spin(ar,XA,0,1.); kn=K.cyl('knob',.021,.15,(0,0,0),rd,(0,0,0),.006)
    for v in kn.data.vertices: x0,y0,z0=v.co; v.co=(x0,YK+.040+z0,y0+RK)
    spin(kn,XA,0,1.); K.cyl('hub',.030,.05,(XA,-.066,ZC),br,(math.pi/2,0,0),.006)
    # pinwheel on the small wheel's axle: eight folded paper sails
    RP=.235; cols=[K.mat(f'sail{i}',c,rough=.6) for i,c in enumerate([(.80,.05,.04),(.92,.62,.05),(.05,.36,.62),(.90,.88,.83)])]; n=8; V,F,MI=[],[],[]
    for i in range(n):
        q=2*math.pi*i/n; e=lambda a,r,y:(r*math.sin(a),y,r*math.cos(a)); m=9
        for j in range(m): u=j/(m-1); a=q+(2*math.pi/n)*.92*u; lift=-.060*math.sin(math.pi*min(1,u*1.0))*u; V+=[e(a,.020,-.105),e(a,RP*(.55+.1*u),-.105+lift),e(a,RP*(1-.16*u),-.105+lift*1.5)]
        b=i*m*3
        for j in range(m-1):
            for k in range(2): F.append((b+j*3+k,b+j*3+k+1,b+j*3+k+4,b+j*3+k+3)); MI.append(i%4)
    pw=K.mesh('pinwheel',V,F,cols[0]); [pw.data.materials.append(c) for c in cols[1:]]; pw.data.polygons.foreach_set('material_index',MI); spin(pw,XW,0,sg,.0); K.cyl('pin',.010,.16,(XW,-.09,ZC),br,(math.pi/2,0,0),.003); K.cyl('pincap',.026,.016,(XW,-.165,ZC),rd,(math.pi/2,0,0),.005)
    if shot=='N':      # the belt in Luna's hands, lying on a side table before that
        K.box('table',(.34,.44,.05),(.72,0,1.085-.025),wa,.010); K.box('tleg',(.07,.07,1.03),(.72,0,.515),wd,.01); K.box('tfoot',(.26,.30,.04),(.72,0,.02),wd,.01); t=np.linspace(0,2*math.pi,91); fr=[]
        for f in TT:
            u=sm(72,92,f); c=np.array([.69,-.02,1.085+.013+(.126)*u]); tilt=1.05*u; lx=.085+.045*u; ly=.150; p=np.stack([lx*np.cos(t),ly*np.sin(t),0*t],1); fr.append(c+np.stack([p[:,0]*math.cos(tilt),p[:,1],p[:,0]*math.sin(tilt)],1))
        K.tube('loop',np.array(fr),BR_,be,10); return
    pt=path('open' if shot=='B' else 'cross'); L=pt[2]; n=300; P=at(pt,np.linspace(0,L,n,endpoint=False))+[XA,0,ZC]; K.tube('beltline',np.concatenate([P,P[:1]]),BR_,be,10); sl=np.linspace(0,.055,8); k=7
    for i in range(k): K.tube(f'mark{i}',np.array([at(pt,L*i/k+RA*ang(f)+sl)+[XA,0,ZC] for f in TT]),BR_+.004,rd,12)
def faces(G,shot):
    face,b=G['face'],G['blink']; w=lambda *a:list(a); N=NS[shot]
    if shot=='N':
        face('Bob',dict(mouthSmile=w((1,.4),(40,.5),(60,.1)),browDown=w((44,.0),(62,.6),(96,.5),(108,.0)),browInnerUp=w((100,.1),(118,1.),(N,1.)),mouthPress=w((54,.0),(70,.5),(100,.2)),jawOpen=w((104,.0),(122,.35),(N,.2)),eyeBlink=b([26,66,106,134]))); face('Luna',dict(mouthSmile=w((1,.3),(54,.4),(92,1.),(N,1.)),browInnerUp=w((54,.1),(90,.9)),eyeBlink=b([20,64,112])))
    elif shot=='B':
        face('Bob',dict(mouthSmile=w((1,.3),(36,.9),(N,1.)),browInnerUp=w((20,.2),(36,.9),(N,.5)),eyeWide=w((20,.0),(36,.7),(110,.2)),jawOpen=w((22,.0),(40,.4),(N,.25)),eyeBlink=b([18,60,108,152,190]))); face('Luna',dict(mouthSmile=w((1,.5),(40,1.),(N,1.)),browInnerUp=w((20,.1),(40,.7)),jawOpen=w((160,.0),(180,.3)),eyeBlink=b([30,84,136,172,200])))
    else:
        face('Bob',dict(mouthSmile=w((1,.5),(24,.4),(40,.1),(150,.3),(182,.9),(N,1.)),browInnerUp=w((20,.2),(40,1.),(N,.8)),eyeWide=w((20,.0),(40,.9),(130,.4),(N,.3)),jawOpen=w((22,.0),(42,.5),(110,.2),(182,.35)),eyeBlink=b([16,64,112,160,196]))); face('Luna',dict(mouthSmile=w((1,.5),(60,.8),(120,1.),(N,1.)),browInnerUp=w((20,.1),(44,.9),(N,.5)),eyeWide=w((20,.0),(44,.6),(120,.2)),eyeBlink=b([26,74,128,180])))
if __name__=='__main__':
    for k in('open','cross'):
        pt=path(k); L=pt[2]; q=at(pt,np.linspace(0,L,400)); d=np.linalg.norm(np.diff(q,axis=0),axis=1); t=np.diff(q,axis=0)/d[:,None]; print(k,'length',round(L,2),'sharpest bend',round(np.degrees(np.arccos(np.clip((t[1:]*t[:-1]).sum(1),-1,1))).max(),1))
    print('turns',round(ang(215)/6.283,2))
