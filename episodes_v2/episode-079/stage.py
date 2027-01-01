"""Ep 79: Bob dips a nail wrapped in wire into a bowl of steel balls and lifts it: nothing. Luna closes the switch to a battery. Now he lifts a whole bunch. She opens the switch, and they all drop. Every ball is solved.
Scenes: N (no current), S (switch on, lift, switch off). Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; UP=np.array([0,0,1.]); NS=dict(N=150,S=300); BB=.34; XB,XL=-.56,1.17      # height of the bowl's block
SLOW=2.; NB=64; RB=.050; RN=.055; RD,HW=.31,.20; ZD=BB+.035; G=245.; QP=dict(N=0.,S=15.); ON,OFF=44,206      # balls (2 mm), nail, bowl; pole strength of the nail's tip in A m; switch frames
def tip(shot,f):      # height of the nail's lower end
    if shot=='N': return ZD+.52-.44*sm(8,34,f)+.44*sm(52,84,f)+.03*math.sin(max(0,f-88)*.75)*(1-sm(112,124,f))*sm(88,92,f)
    return ZD+.08+.44*sm(66,104,f)
cur=lambda f: float(np.clip((f-ON)/1.,0,1)*(1-np.clip((f-OFF)/1.,0,1)))
def solve(shot):
    c=os.environ.get('MB_V2_WORK','.')+f'/v4/ep079/solve_{shot}.npz'
    if os.path.exists(c): return np.load(c)['P']
    rn=np.random.default_rng(5); P=np.c_[rn.uniform(-.18,.18,(NB,2)),ZD+.1+RB+rn.uniform(0,1.1,NB)]; V=np.zeros((NB,3)); M=np.zeros((NB,3)); dt=1.2e-4; m=4/3*math.pi*(RB*.04)**3*7800; ns=int(round(1/30/SLOW/dt)); KN=5e6; CN=1500.; mu=.22; O=[]; I,J=np.triu_indices(NB,1); al=4*math.pi*(RB*.04)**3/(4e-7*math.pi)
    pz=np.array([.045,.085,.13,.21,.32]); pw=np.array([.42,.26,.16,.10,.06])*QP[shot]
    for f in range(-95,NS[shot]+6):
        if f>=-39: O.append(P.copy())
        for q in range(ns):
            ff=max(f+q/ns,-39); zt=tip(shot,ff) if f>-60 else 2.; zt=max(zt,2-(f+60)*.1) if f<-39 else zt; i_=cur(ff) if shot=='S' else 0.; A=np.zeros((NB,3)); A[:,2]=-G; vt=(tip(shot,ff+.05)-tip(shot,ff-.05))/.1*30*SLOW
            def push(n,ov,vr,fac=1.):      # contact with damping and sliding friction
                vn=np.sum(vr*n,1); fn=np.maximum(0,KN*ov-CN*vn); t=vr-vn[:,None]*n; s=np.linalg.norm(t,axis=1)+1e-9; return n*fn[:,None]-t*(np.minimum(mu*fn,CN*.6*s)/s)[:,None]
            r=P[I]-P[J]; d2=np.sum(r*r,1); k=np.nonzero(d2<(2*RB)**2)[0]
            if len(k): i,j=I[k],J[k]; d=np.sqrt(d2[k]); F=push(r[k]/d[:,None],2*RB-d,V[i]-V[j])*.5; np.add.at(A,i,F); np.add.at(A,j,-F)
            k=np.nonzero(P[:,2]<ZD+RB)[0]
            if len(k): A[k]+=push(np.tile([0,0,1.],(len(k),1)),ZD+RB-P[k,2],V[k])
            h=np.hypot(P[:,0],P[:,1]); k=np.nonzero((h>RD-RB)&(P[:,2]<ZD+HW+1.2))[0]
            if len(k): A[k]+=push(np.c_[-P[k,:2]/h[k,None],np.zeros(len(k))],h[k]-RD+RB,V[k])
            a=np.c_[P[:,:2],P[:,2]-np.maximum(P[:,2],zt+RN)]; d=np.linalg.norm(a,axis=1)+1e-9; k=np.nonzero(d<RN+RB)[0]
            if len(k): A[k]+=push(a[k]/d[k,None],RN+RB-d[k],V[k]-[0,0,vt])
            if i_>0:
                B=np.zeros((NB,3)); GB=np.zeros((NB,3,3))
                for z,w in zip(pz,pw):
                    r_=(P-[0,0,zt+z])*.04; d=np.linalg.norm(r_,axis=1)[:,None]; b=1e-7*w*i_; B+=b*r_/d**3; GB+=b*(np.eye(3)[None]/d[:,:,None]**3-3*r_[:,:,None]*r_[:,None,:]/d[:,:,None]**5)
                R=r*.04; d=np.sqrt(d2)*.04; d=np.maximum(d,2*RB*.04*.985); u=R/d[:,None]; mi,mj=M[I],M[J]; a_=1e-7/d**3; Bi=a_[:,None]*(3*np.sum(mj*u,1)[:,None]*u-mj); Bj=a_[:,None]*(3*np.sum(mi*u,1)[:,None]*u-mi); T=B.copy(); np.add.at(T,I,Bi); np.add.at(T,J,Bj)
                T*=np.minimum(1,.55/np.maximum(np.linalg.norm(T,axis=1),1e-9))[:,None]; M+=(al*T-M)*.25; F=np.einsum('nij,nj->ni',GB,M); x=np.sum(mi*u,1); y=np.sum(mj*u,1); w=(3e-7/d**4)[:,None]*(x[:,None]*mj+y[:,None]*mi+np.sum(mi*mj,1)[:,None]*u-5*(x*y)[:,None]*u); np.add.at(F,I,w); np.add.at(F,J,-w); F=F/m/.04; A+=F*np.minimum(1,40*G/np.maximum(np.linalg.norm(F,axis=1),1e-9))[:,None]
            else: M[:]=0
            V+=A*dt; V*=np.minimum(.99997,60/np.maximum(np.linalg.norm(V,axis=1),1e-9))[:,None]; P+=V*dt
    P=np.array(O,'f4'); os.makedirs(os.path.dirname(c),exist_ok=True); np.savez(c,P=P); return P
H1=.60      # Bob's hands above the nail's tip
SX,SZ,SL=.56,.84,.30; blade=lambda shot,f:1.05 if shot=='N' else 1.05*(1-sm(ON-8,ON,f)*(1-sm(OFF,OFF+6,f)))      # switch: hinge, height, length; how far it stands open
knob=lambda shot,f:np.array([SX+SL*math.cos(blade(shot,f)),0,SZ+.045+SL*math.sin(blade(shot,f))])
def dip(shot):
    def h(f,Sm): z=tip(shot,f)+H1; return {s:(np.array([-.014,k*(RN+.016),z+k*.055]),(.94,-k*.10,.05),(0,-k,0),1.) for s,k in(('l',1),('r',-1))}
    return h
def press(f,Sm): w=sm(ON-34,ON-16,f)*(1-sm(ON+22,ON+44,f))+sm(OFF-44,OFF-20,f)*(1-sm(OFF+30,OFF+54,f)); a=blade('S',f); return {'l':(knob('S',f)+np.array([.030*math.sin(a),0,.034*math.cos(a)+.004]),(-.96,0,-.22),(-.25*math.sin(a),0,-1.),w)}
f0=lambda f,x,y:(0.,UP)
yw=lambda K_,a:(lambda f:(K_(f)[0]+a,)+tuple(K_(f)[1:]))      # the clips look 35 degrees aside: turn the head back
bob=lambda s,**q:dict(dict(clip='shrug2',start=lambda i:12+max(0,i)*.3,x=XB,y=0,stand=(XB,0),aim=0,floor=f0,neck=.4,curl=(44,60,44),hold=dip(s)),**q)
luna=lambda **q:dict(dict(clip='scare2',start=lambda i:150+max(0,i)*.3,x=XL,y=.03,stand=(XL,.03),aim=180,floor=f0,neck=.4),**q)
TAKES=dict(
 N=dict(N=NS['N'],cast=dict(Bob=bob('N',lift=lambda f:-4-14*sm(8,34,f)*(1-sm(52,84,f)),keys=lambda f:(-50*sm(118,134,f),-6+6*sm(112,128,f),0)),Luna=luna(keys=lambda f:(56*sm(70,125,f),-9+4*sm(110,130,f),0)))),
 S=dict(N=NS['S'],cast=dict(Bob=bob('S',start=lambda i:12+max(0,i)*.25,lift=lambda f:-18+16*sm(66,104,f),keys=lambda f:(-46*sm(150,166,f)*(1-sm(192,202,f))-44*sm(262,278,f),-5+6*sm(110,126,f)-6*sm(OFF,OFF+8,f)+5*sm(256,272,f),0)),Luna=luna(start=lambda i:150+max(0,i)*.22,curl=(20,26,16),hold=press,lift=lambda f:-5,keys=lambda f:(64*sm(100,170,f),-10+8*sm(70,104,f)-3*sm(180,200,f)+3*sm(240,256,f),0)))))
for T_ in TAKES.values():
    for c in T_['cast'].values(): c['keys']=yw(c['keys'],33)
bn=((-1.2,-6.4,4.2),(0,-.2,1.5),300)
SHOTS={s:dict(N=NS[s],who=['Bob','Luna'],bounce=bn) for s in TAKES}
def set_(G_):
    K=Kit(G_); shot=G_['shot']; K.park(); TT=range(K.F0,K.F0+K.T); P=solve(shot); wd=K.wood('stand',(.45,.27,.13),(.70,.48,.27),axis=2,rough=.5); wx=K.wood('dstand',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); st=K.mat('steel',(.72,.72,.74),rough=.10,metal=1); ir=K.mat('nail',(.55,.55,.57),rough=.28,metal=1); cu=K.mat('enamel',(.72,.20,.07),rough=.18,metal=1); br=K.mat('brass',(.80,.56,.20),rough=.24,metal=1); bk=K.mat('black',(.03,.03,.033),rough=.45); red=K.mat('wred',(.75,.04,.03),rough=.4); blk=K.mat('wblk',(.02,.02,.022),rough=.4); wh=K.mat('china',(.90,.89,.86),rough=.15,coat=.6)
    K.box('blockb',(.74,.74,BB),(0,0,BB/2),wx,.03); w=.022; K.lathe('bowl',tight([(0,BB),(RD-.06,BB),(RD+w-.02,BB+.02),(RD+w,BB+.05),(RD+w,ZD+HW-.01),(RD+w/2,ZD+HW),(RD,ZD+HW-.01),(RD,ZD+.012),(RD-.012,ZD),(0,ZD)],mn=.03),wh,(0,0,0),96)
    for i in range(NB):
        o=K.lathe(f'ball{i}',[(0,-RB)]+[(RB*math.cos(t),RB*math.sin(t)) for t in np.linspace(-1.4,1.4,13)]+[(0,RB)],st,(0,0,0),28)
        for f in TT: o.location=[float(v) for v in P[min(max(0,f+39),len(P)-1)][i]]; o.keyframe_insert('location',frame=f)
    L=.82; mv=[K.lathe('nailbody',[(0,0),(.028,.008),(.047,.026),(RN,.058),(RN,L),(.13,L+.01),(.135,L+.026),(.13,L+.045),(0,L+.05)],ir,(0,0,0),40)]; rw=.0125; H=[]
    for lay,(a,b) in enumerate(((.20,.48),(.48,.23))):
        n=int(abs(b-a)/(2*rw)); t=np.linspace(0,n*2*math.pi,n*20); R=RN+rw+lay*rw*1.75; H+=[(R*math.cos(q),R*math.sin(q),a+(b-a)*q/(n*2*math.pi)) for q in t]
    mv.append(K.tube('coil',np.array(H),rw,cu,8))
    for f in TT:
        for o in mv: o.location=(0,0,tip(shot,f)); o.keyframe_insert('location',frame=f)
    # switch on its block, battery behind, wires
    K.box('blocks',(.62,.50,SZ-.05),(SX+.13,0,(SZ-.05)/2),wx,.03); K.box('swbase',(.52,.20,.05),(SX+.13,0,SZ-.025),bk,.01); [K.box(f'swj{s}{d}',(.05,.014,.075),(SX+(0 if s<0 else SL*.72),d*.020,SZ+.0375),br,.002) for s in(-1,1) for d in(-1,1)]; bl=K.box('blade',(SL-.04,.018,.040),(0,0,0),br,.003); [setattr(v,'co',v.co+K.V(((SL-.04)/2,0,0))) for v in bl.data.vertices]; hd=K.cyl('swhandle',.028,.12,(0,0,0),red,(0,0,0),.008); [setattr(v,'co',v.co+K.V((0,0,SL))) for v in hd.data.vertices]
    for f in TT:
        a=-blade(shot,f)
        for o,b in((bl,0),(hd,math.pi/2)): o.location=(SX,0,SZ+.045); o.rotation_euler=(0,b+a,0); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
    bx,by,bz=.34,.74,.03; r_=.17; K.cyl('cell',r_,.50,(bx,by,bz+.25),bk,bev=.015); K.cyl('cellband',r_+.002,.15,(bx,by,bz+.425),br,bev=.004); K.cyl('cellnub',.05,.035,(bx,by,bz+.515),st,bev=.005); K.box('cradle',(.46,.46,.03),(bx,by,.015),wx,.008)
    bez=lambda A,B,C,D,n=28: np.array([(1-t)**3*np.array(A)+3*(1-t)**2*t*np.array(B)+3*(1-t)*t*t*np.array(C)+t**3*np.array(D) for t in np.linspace(0,1,n)])
    K.tube('leadA',np.array([bez((RN+.03,0,tip(shot,f)+.24),(.26,-.05,tip(shot,f)+.24),(.34,-.02,SZ+.12),(SX-.03,0,SZ+.02)) for f in TT]),.011,red,8); K.tube('leadB',np.array([bez((.0,RN+.035,tip(shot,f)+.27),(.02,.34,tip(shot,f)+.30),(bx-.05,by-.02,1.00),(bx,by,bz+.53)) for f in TT]),.011,blk,8); K.tube('leadC',bez((SX+SL*.72,.03,SZ+.02),(SX+.25,.40,SZ+.10),(bx+.45,by+.05,.25),(bx+r_,by,bz+.06)),.011,red,8)
def faces(G_,shot):
    face,b=G_['face'],G_['blink']; w=lambda *a:list(a); N=NS[shot]
    if shot=='N':
        face('Bob',dict(mouthSmile=w((1,.3),(40,.5),(84,.1)),browDown=w((80,.0),(94,.6),(112,.5),(122,.1)),browInnerUp=w((110,.1),(128,1.),(N,1.)),mouthPress=w((84,.0),(96,.6),(112,.3)),jawOpen=w((116,.0),(132,.35),(N,.25)),eyeBlink=b([20,58,104,128]))); face('Luna',dict(mouthSmile=w((1,.3),(90,.7),(N,.9)),browInnerUp=w((80,.1),(110,.6)),eyeBlink=b([32,76,118])))
    else:
        face('Bob',dict(browInnerUp=w((40,.2),(74,.5),(104,1.),(OFF,.7),(OFF+6,1.),(N,.8)),eyeWide=w((66,.0),(96,.9),(160,.5),(OFF,.3),(OFF+5,1.),(OFF+44,.4)),jawOpen=w((70,.0),(98,.5),(150,.3),(OFF,.1),(OFF+6,.6),(OFF+40,.3),(N,.3)),mouthSmile=w((90,.2),(130,1.),(OFF,.8),(OFF+6,.1),(OFF+46,.9),(N,1.)),eyeBlink=b([24,62,118,154,192,244,272]))); face('Luna',dict(mouthSmile=w((1,.4),(100,.9),(180,.7),(OFF+10,1.),(N,1.)),browInnerUp=w((60,.1),(104,.7)),jawOpen=w((OFF,.0),(OFF+12,.3),(N,.25)),eyeBlink=b([20,70,128,178,236,280])))
if __name__=='__main__':
    s=sys.argv[1]; P=solve(s)
    for f in range(0,NS[s],20): print(f,'tip %.2f'%tip(s,f),'balls above the rim',int((P[f+39][:,2]>ZD+HW+.02).sum()),'top %.2f'%P[f+39][:,2].max())
