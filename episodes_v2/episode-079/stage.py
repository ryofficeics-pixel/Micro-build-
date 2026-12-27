"""Ep 79: a nail wrapped in wire is lowered into steel balls. Switch on: the balls become magnets themselves and cling. The nail lifts them. Switch off: they all let go at once. Every ball is solved. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; N=328; SLOW=2.; NB=85; RB=.062; RN=.10; RD,ZD,HW=.80,.10,.34; ON,OFF=132,246; G=245.; QP=24.      # balls and their radius (2.5 mm), nail radius, dish; switch frames; pole strength of the nail's tip in A m
tip=lambda f: 1.62-1.36*sm(74,120,f)+1.18*sm(150,208,f)      # height of the nail's lower end
cur=lambda f: float(np.clip((f-ON)/1.,0,1)*(1-np.clip((f-OFF)/1.,0,1)))
def solve():
    c=os.environ.get('MB_V2_WORK','.')+'/v4/ep079/solve.npz'
    if os.path.exists(c): return np.load(c)['P']
    rn=np.random.default_rng(5); P=np.c_[rn.uniform(-.42,.42,(NB,2)),ZD+RB+rn.uniform(0,1.0,NB)]; V=np.zeros((NB,3)); M=np.zeros((NB,3)); dt=1.2e-4; m=4/3*math.pi*(RB*.04)**3*7800; ns=int(round(1/30/SLOW/dt)); KN=5e6; CN=1500.; mu=.22; O=[]; I,J=np.triu_indices(NB,1); al=4*math.pi*(RB*.04)**3/(4e-7*math.pi)
    pz=np.array([.07,.13,.20,.34,.52]); pw=np.array([.42,.26,.16,.10,.06])*QP
    for f in range(-75,N+6):
        if f>=-39: O.append(P.copy())
        for q in range(ns):
            ff=f+q/ns; zt=tip(ff); i_=cur(ff); A=np.zeros((NB,3)); A[:,2]=-G; vt=(tip(ff+.05)-tip(ff-.05))/.1*30*SLOW
            def push(n,ov,vr,idx,fac=1.):      # contact with damping and sliding friction
                vn=np.sum(vr*n,1); fn=np.maximum(0,KN*ov-CN*vn); t=vr-vn[:,None]*n; s=np.linalg.norm(t,axis=1)+1e-9; return n*fn[:,None]-t*(np.minimum(mu*fn,CN*.6*s)/s)[:,None]
            r=P[I]-P[J]; d2=np.sum(r*r,1); k=np.nonzero(d2<(2*RB)**2)[0]
            if len(k): i,j=I[k],J[k]; d=np.sqrt(d2[k]); F=push(r[k]/d[:,None],2*RB-d,V[i]-V[j],k)*.5; np.add.at(A,i,F); np.add.at(A,j,-F)
            k=np.nonzero(P[:,2]<ZD+RB)[0]
            if len(k): A[k]+=push(np.tile([0,0,1.],(len(k),1)),ZD+RB-P[k,2],V[k],k)
            h=np.hypot(P[:,0],P[:,1]); k=np.nonzero((h>RD-RB)&(P[:,2]<ZD+HW+.8))[0]
            if len(k): A[k]+=push(np.c_[-P[k,:2]/h[k,None],np.zeros(len(k))],h[k]-RD+RB,V[k],k)
            a=np.c_[P[:,:2],P[:,2]-np.maximum(P[:,2],zt+RN)]; d=np.linalg.norm(a,axis=1)+1e-9; k=np.nonzero(d<RN+RB)[0]
            if len(k): A[k]+=push(a[k]/d[k,None],RN+RB-d[k],V[k]-[0,0,vt],k)
            if i_>0:
                B=np.zeros((NB,3)); GB=np.zeros((NB,3,3))
                for z,w in zip(pz,pw):
                    r_=(P-[0,0,zt+z])*.04; d=np.linalg.norm(r_,axis=1)[:,None]; b=1e-7*w*i_; B+=b*r_/d**3; GB+=b*(np.eye(3)[None]/d[:,:,None]**3-3*r_[:,:,None]*r_[:,None,:]/d[:,:,None]**5)
                R=r*.04; d=np.sqrt(d2)*.04; d=np.maximum(d,2*RB*.04*.985); u=R/d[:,None]; mi,mj=M[I],M[J]; a_=1e-7/d**3; Bi=a_[:,None]*(3*np.sum(mj*u,1)[:,None]*u-mj); Bj=a_[:,None]*(3*np.sum(mi*u,1)[:,None]*u-mi); T=B.copy(); np.add.at(T,I,Bi); np.add.at(T,J,Bj)
                T*=np.minimum(1,.55/np.maximum(np.linalg.norm(T,axis=1),1e-9))[:,None]; M+=(al*T-M)*.25; F=np.einsum('nij,nj->ni',GB,M); x=np.sum(mi*u,1); y=np.sum(mj*u,1); w=(3e-7/d**4)[:,None]*(x[:,None]*mj+y[:,None]*mi+np.sum(mi*mj,1)[:,None]*u-5*(x*y)[:,None]*u); np.add.at(F,I,w); np.add.at(F,J,-w); F=F/m/.04; A+=F*np.minimum(1,40*G/np.maximum(np.linalg.norm(F,axis=1),1e-9))[:,None]
            else: M[:]=0
            V+=A*dt; V*=np.minimum(.99997,60/np.maximum(np.linalg.norm(V,axis=1),1e-9))[:,None]; P+=V*dt
    P=np.array(O,'f4'); os.makedirs(os.path.dirname(c),exist_ok=True); np.savez(c,P=P); return P
who=dict(Bob=('ep005:K',(-1.85,-1.7,0,-50),0),Luna=('ep009:U',(1.95,-1.85,0,-145),0)); bn=((-1.2,-6.4,4.2),(0,-.2,1.6),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G_):
    K=Kit(G_); K.park(); TT=range(K.F0,K.F0+K.T); P=solve(); wd=K.wood('stand',(.45,.27,.13),(.70,.48,.27),axis=2,rough=.5); wx=K.wood('dstand',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); st=K.mat('steel',(.72,.72,.74),rough=.10,metal=1); ir=K.mat('nail',(.55,.55,.57),rough=.28,metal=1); cu=K.mat('enamel',(.72,.20,.07),rough=.18,metal=1); br=K.mat('brass',(.80,.56,.20),rough=.24,metal=1); bk=K.mat('black',(.03,.03,.033),rough=.45); red=K.mat('wred',(.75,.04,.03),rough=.4); blk=K.mat('wblk',(.02,.02,.022),rough=.4); wh=K.mat('china',(.90,.89,.86),rough=.15,coat=.6)
    K.box('board',(4.9,1.7,.08),(.35,.25,.04),wx,.02); w=.05; K.lathe('dish',tight([(0,.08),(RD+w-.03,.08),(RD+w,.11),(RD+w,ZD+HW-.02),(RD+w/2,ZD+HW),(RD,ZD+HW-.02),(RD,ZD),(0,ZD)]),wh,(0,0,0),96)
    for i in range(NB):
        o=K.lathe(f'ball{i}',[(0,-RB)]+[(RB*math.cos(t),RB*math.sin(t)) for t in np.linspace(-1.4,1.4,13)]+[(0,RB)],st,(0,0,0),28)
        for f in TT: o.location=[float(v) for v in P[min(max(0,f+39),len(P)-1)][i]]; o.keyframe_insert('location',frame=f)
    # nail, coil, carriage: all built with the nail's lower end at z 0
    L=2.05; mv=[K.lathe('nailbody',[(0,-0.0),(.05,.013),(.085,.045),(RN,.10),(RN,L),(.24,L+.02),(.25,L+.05),(.24,L+.09),(0,L+.10)],ir,(0,0,0),40)]; rw=.026; H=[]
    for lay,(a,b) in enumerate(((.52,1.62),(1.62,.62))):
        n=int(abs(b-a)/(2*rw)); t=np.linspace(0,n*2*math.pi,n*20); R=RN+rw+lay*rw*1.75; H+=[(R*math.cos(q),R*math.sin(q),a+(b-a)*q/(n*2*math.pi)) for q in t]
    mv.append(K.tube('coil',np.array(H),rw,cu,8)); mv+=[K.box('arm',(.42,1.15,.20),(0,0,0),wx,.03),K.box('sleeve',(.44,.40,.42),(0,0,0),wd,.03),K.cyl('knob',.09,.16,(0,0,0),br,(0,math.pi/2,0))]; of=[(0,0,0),(0,0,0),(0,.40,1.83),(0,.95,1.83),(.30,.95,1.83)]; K.box('mast',(.24,.20,4.3),(0,.95,2.15),wd,.02)
    for f in TT:
        for o,q in zip(mv,of): o.location=(q[0],q[1],q[2]+tip(f)); o.keyframe_insert('location',frame=f)
    # battery, switch, wires
    bx,by,bz=1.95,.62,.08+.34; K.cyl('cell',.33,1.10,(bx,by,bz),bk,(0,math.pi/2,0),.03); K.cyl('cellband',.333,.34,(bx+.36,by,bz),br,(0,math.pi/2,0)); K.cyl('cellnub',.10,.06,(bx+.58,by,bz),st,(0,math.pi/2,0)); [K.box(f'cradle{s}',(.10,.80,.22),(bx+s*.35,by,.19),wx,.02) for s in(-1,1)]
    sx,sy,sz=1.62,-.28,.08; K.box('swbase',(.95,.34,.08),(sx,sy,sz+.04),bk,.015); [K.box(f'swj{s}{d}',(.10,.025,.17),(sx+s*.32,sy+d*.035,sz+.16),br,.004) for s in(-1,1) for d in(-1,1)]; bl=K.box('blade',(.70,.03,.075),(0,0,0),br,.006); [setattr(v,'co',v.co+K.V((.33,0,0))) for v in bl.data.vertices]; hd=K.cyl('swhandle',.045,.26,(0,0,0),red,(0,math.pi/2,0),.01); [setattr(v,'co',v.co+K.V((0,0,.80))) for v in hd.data.vertices]
    for f in TT:
        a=-1.05*(1-sm(ON-7,ON,f)*(1-sm(OFF,OFF+5,f)))
        for o,b in((bl,0),(hd,math.pi/2)): o.location=(sx-.32,sy,sz+.19); o.rotation_euler=(0,b+a,0); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
    bez=lambda A,B,C,D,n=24: np.array([(1-t)**3*np.array(A)+3*(1-t)**2*t*np.array(B)+3*(1-t)*t*t*np.array(C)+t**3*np.array(D) for t in np.linspace(0,1,n)])
    K.tube('leadA',np.array([bez((RN+.03,0,tip(f)+.52),(.62,-.10,tip(f)+.40),(.95,sy,.55),(sx-.36,sy,sz+.11)) for f in TT]),.022,red,8); K.tube('leadB',np.array([bez((RN+.06,.02,tip(f)+.64),(.75,.45,tip(f)+.75),(1.0,by,.95),(bx-.56,by,bz)) for f in TT]),.022,blk,8); K.tube('leadC',bez((sx+.36,sy,sz+.11),(sx+.85,sy,sz+.10),(bx+1.0,by-.1,bz-.05),(bx+.60,by,bz)),.022,red,8)
def faces(G_,shot): watch(G_,ON+30,True)
