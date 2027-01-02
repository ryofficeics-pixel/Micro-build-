"""Ep 65: Bob fishes for a floating ice cube with a bare string: it comes up alone. Luna tosses two handfuls of salt on it. A minute later the ice has melted and frozen again round the string, and Bob lifts the whole cube.
Scenes: A (the string comes up alone), S (Luna tosses salt), E (the cube comes up). 2.5 times slower than life. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,idle,smooth as sm,glassware,liquid
BOOKS=[]; DESK_Z=0.; TOP=0.; UP=np.array([0,0,1.]); NS=dict(A=150,S=140,E=250); SLOW=2.5; G1=981/4/SLOW**2      # fall in units/s^2 of film time
RG,HG=1.16,1.25; FLR=.14; LW=.94; WZ=FLR+LW; C=.86; RS=.032; LS=.095; NR=14      # bowl, water, cube, rope thickness, link, links
HB,HL=.45,.45; XB,XL=-1.98,1.66; RL=1.85; LIFT=(34,92); LA=dict(A=(26,64),S=(900,901),E=LIFT)
up=lambda shot,f:sm(*LA[shot],f)
def hands(shot,f): return np.array([-1.49-.10*up(shot,f),-.34+.03*up(shot,f),HB+1.15+.24*up(shot,f)+.012*math.sin(f*.13)])      # the front fist on the rod; the rod runs past his right side and its tip is over the glass
def rod(shot,f): a=.265+.47*up(shot,f)+.010*math.sin(f*.11); c=(.34-.03*up(shot,f))/(RL-.1); q=math.sqrt(1-c*c); return hands(shot,f),np.array([math.cos(a)*q,c,math.sin(a)*q])
def tip(shot,f): h,d=rod(shot,f); b=.10*(up(shot,f) if shot=='E' else 0); return h+d*(RL-.1)+np.array([.3*b,0,-b])
def solve(shot):
    n=NR; M=40.; sub=20; dt=1/30/sub; g=G1; X=np.zeros((n,3)); zc=WZ-.917*C+C/2; q=np.array([0.,0.,zc]); vq=np.zeros(3); top=q[2]+C/2; t0=tip(shot,-39)
    X[:,2]=np.maximum(t0[2]-np.arange(n)*LS,top+RS); X[:,0]=t0[0]; k=int(np.argmax(X[:,2]<=top+RS)) or n-1; s=np.arange(n-k)*LS; X[k:,0]=min(t0[0],.34)-s; X[k:,2]=top+RS; X[:,1]=.02*np.sin(np.arange(n)*.5); P=X.copy(); O=[]; fz=None
    for f in range(-39,NS[shot]+8):
        O.append((X.copy(),q.copy()))
        for j in range(sub):
            t=f+j/sub; v=(X-P)/dt*.994; v[:,2]-=g*dt; P=X.copy(); X=X+v*dt; q0=q.copy(); sb=np.clip((WZ-(q[2]-C/2))/C,0,1); aq=np.array([-3*q[0]*(sb>.05),-3*q[1]*(sb>.05),g*(sb/.917-1)])-vq*(3.*sb+.25); vq=vq+aq*dt; q=q+vq*dt
            if shot=='E' and f>=-6 and fz is None: fz=np.where((X[:,0]-q[0]<.06)&(X[:,2]<q[2]+C/2+.09))[0]; off=X[fz]-q
            for it in range(40):
                X[0]=tip(shot,t)
                if fz is not None: X[fz]=q+off
                w=np.ones(n); w[0]=0
                if fz is not None: w[fz]=1/M
                for par in(0,1):
                    i=np.arange(par,n-1,2); D=X[i+1]-X[i]; l=np.maximum(np.linalg.norm(D,axis=1),1e-9); wa,wb=w[i],w[i+1]; c=((l-LS)/l/np.maximum(wa+wb,1e-9))[:,None]*D; both=(wa<.5)&(wb<.5); c[both]=0; X[i]+=c*wa[:,None]; X[i+1]-=c*wb[:,None]
                if fz is not None: dq=(X[fz]-(q+off)); s_=dq[np.argmax(np.abs(dq).sum(1))]; q=q+s_; X[fz]=q+off
                tp=q[2]+C/2+RS; on=(np.abs(X[:,0]-q[0])<C/2+RS)&(np.abs(X[:,1]-q[1])<C/2)&(X[:,2]<tp)&(X[:,2]>q[2])
                if fz is not None: on[fz]=False
                X[on,2]=tp; P[on,:2]+=(X[on,:2]-P[on,:2])*.35
            vq=(q-q0)/dt
    return O,fz
_C={}
def sim(shot):
    if shot not in _C: _C[shot]=solve(shot)
    return _C[shot]
# the salt: two cupped hands throw it at frame TH; every grain flies its own arc on to the cube
TH=50; NG=420; GR=np.random.default_rng(4); gr=.50*np.sqrt(GR.uniform(0,1,NG)); ga=GR.uniform(0,6.283,NG); gt=TH+GR.uniform(-1.5,2.5,NG); gl=GR.uniform(13,17,NG); gm=GR.normal(0,1,(NG,3))*[.045,.060,.018]
def cup(f):      # middle of her hands
    a=sm(16,38,f); b=sm(TH-7,TH+4,f); return np.array([XL-.42+.10*a-.30*b,0,HL+1.08-.22*a+.62*b])
def toss(f,Sm):
    c=cup(f); w=1-sm(TH+10,TH+26,f); v=sm(TH+22,TH+36,f)*(1-sm(122,138,f))
    if v>w: r=.05*math.sin(f*.75); return {s:(Sm+np.array([-.36,-k*.012,-.16+k*r]),(-.75,k*.15,.6),(0,k,0),v) for s,k in(('l',1),('r',-1))}      # brushes the salt off
    o=.05*sm(TH-2,TH+4,f); return {s:(c+np.array([0,-k*(.055+o),-.045]),(-.85,k*.25,.35+.5*sm(TH-6,TH+3,f)),(-.1,k*.30,.95),w) for s,k in(('l',1),('r',-1))}
def clap(f,Sm):
    w=sm(104,120,f)*(1-sm(226,244,f)); g=.008+.11*(.5+.5*math.cos((f-104)*.62)); return {s:(Sm+np.array([-.36,-k*g,.02]),(-.55,k*.1,.85),(0,k,0),w) for s,k in(('l',1),('r',-1))}
def fish(shot):
    def g(f,Sm):
        h,d=rod(shot,f); n=np.array([d[2]*.87*-1*0,0,0]); R_={}
        for s,k,o in(('l',1,0.),('r',-1,-.25)): R_[s]=(h+d*o+UP*.028,(.55,-k*.75,.35),(.15,-k*.45,-.88))
        return R_
    return g
fb=lambda f,x,y:(HB,UP); fu=lambda f,x,y:(HL,UP)
yw=lambda K_,a:(lambda f:(K_(f)[0]+a,)+tuple(K_(f)[1:]))      # the clips look 35 degrees aside: turn the head back
bob=lambda shot,**q:dict(dict(clip='shrug2',start=lambda i:12+max(0,i)*.3,x=XB,y=0,stand=(XB,0),aim=-50,floor=fb,neck=.4,curl=(58,74,46),hold=fish(shot)),**q)
luna=lambda **q:dict(dict(clip='scare2',start=idle(.3),x=XL,y=.05,stand=(XL,.05),aim=180,floor=fu,neck=.4,keys=lambda f:(56*sm(70,125,f),-12+12*sm(116,136,f),0)),**q)
TAKES=dict(
 A=dict(N=NS['A'],cast=dict(Bob=bob('A',lift=lambda f:-4+8*up('A',f),keys=lambda f:(-44*sm(112,130,f),-4+14*up('A',f),0)),Luna=luna())),
 S=dict(N=NS['S'],cast=dict(Luna=luna(curl=(24,30,18),hold=toss,lift=lambda f:-6*sm(10,38,f)-6*sm(TH-7,TH+4,f)+12*sm(TH+14,TH+34,f),keys=lambda f:(56*sm(70,125,f),-10-8*sm(16,38,f)+6*sm(TH-4,TH+6,f)+10*sm(TH+14,TH+34,f),0)),Bob=bob('S',lift=-4,keys=lambda f:(0,0-6*sm(20,40,f)+6*sm(TH+10,TH+24,f),0)))),
 E=dict(N=NS['E'],cast=dict(Bob=bob('E',lift=lambda f:-5+15*up('E',f),keys=lambda f:(-46*sm(170,190,f),-4+10*up('E',f)-2*sm(170,190,f),0)),Luna=luna(start=idle(.25),hold=clap,keys=lambda f:(60*sm(85,145,f),-12+8*sm(*LIFT,f)+4*sm(150,170,f),0)))))
for T_ in TAKES.values():
    for n_,c in T_['cast'].items(): c['keys']=yw(c['keys'],63 if n_=='Bob' else 33)      # Bob stands turned to us and looks to the ice
bn=((-1.2,-6.4,4.2),(0,-.2,1.9),300)
SHOTS={s:dict(N=NS[s],who=['Bob','Luna'],bounce=bn) for s in TAKES}
def set_(G):
    K=Kit(G); shot=G['shot']; K.park(); TT=range(K.F0,K.F0+K.T); SO,FZ=sim(shot); s=lambda f:SO[min(max(0,f+39),len(SO)-1)]; OUT=next((f for f in range(1,NS[shot]) if s(f)[1][2]-C/2>WZ),9999) if shot=='E' else 9999
    for sd,h,x in((-1,HB,XB-.04),(1,HL,XL+.06)): K.box(f'block{sd}',(.86,1.0,h),(x,.03,h/2),K.wood(f'blk{sd}',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5),.03)
    rip=lambda f,r,q:sum(a*math.exp(-max(0,f-t)/20)*math.sin(7*r-.5*(f-t))*min(1,(f-t)/4) for t,a in(((TH+15,.008),) if shot=='S' else ((OUT-4,.028),)) if f>t); glassware(K,'glass',(0,0,0),RG,HG); wt=K.mat('water',(.80,.94,.98),rough=0,trans=1,ior=1.333)
    lv=lambda f:LW-.09*sm(OUT-16,OUT,f); liquid(K,'water',(0,0,0),RG,HG,lv,wt,wave=rip)
    ic=K.mat('ice',(.90,.96,1.),rough=.03,trans=1,ior=1.31,bump=(6.,.12)); ob=K.box('icecube',(C,C,C),(0,0,0),ic,.09,seg=5); core=K.mat('core',(.96,.98,1.),rough=.4,alpha=.35); rn=np.random.default_rng(2); V=[];F=[]
    for i in range(70):      # little bubbles frozen in the middle
        p=rn.normal(size=3)*[.10,.10,.13]; h=rn.uniform(.006,.018); m=len(V); V+=[tuple(p+np.array(d)*h*(1,1,2.2)) for d in((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1))]; F+=[(m+a,m+b,m+c) for a,b,c in((0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5))]
    bu=K.mesh('icebubbles',V,F,K.mat('bub',(.99,.99,.99),rough=0,trans=1,ior=.76)); fc=K.mesh('frostpatch',*(lambda a:([(0,0,.010)]+[(.36*r*(1+.12*math.sin(3*t+1)+.07*math.sin(7*t))*math.cos(t),.36*r*(1+.12*math.sin(3*t+1)+.07*math.sin(7*t))*math.sin(t),.010*(1-r**2)) for r in(.4,.75,1.) for t in a],[(0,1+j,1+(j+1)%40) for j in range(40)]+[(1+40*i+j,1+40*i+(j+1)%40,41+40*i+(j+1)%40,41+40*i+j) for i in(0,1) for j in range(40)]))(np.linspace(0,2*math.pi,40,endpoint=False)),core)
    for f in TT:
        X,q=s(f); w=.05*math.exp(-max(0,f-OUT)/60)*math.sin((f-OUT)*.10)*(f>OUT); bb=.02*math.sin(f*.06)*(1-(sm(LIFT[0],LIFT[0]+10,f) if shot=='E' else 0)); k=dict(A=0,S=.3*sm(TH+20,TH+80,f),E=1)[shot]
        for o,dz in((ob,0),(bu,0),(fc,C/2+.002)): o.location=(q[0],q[1],q[2]+dz); o.rotation_euler=(bb,bb*.6,.5+w*5); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
        fc.scale=(max(.001,k),)*2+(1,); fc.location.z-=.05*(k<.02); fc.keyframe_insert('scale',frame=f); fc.keyframe_insert('location',frame=f)
    st=K.mat('string',(.82,.10,.08),rough=.85,sss=.1); from props import curve; P=np.array([s(f)[0] for f in TT]); m=220; u=np.linspace(0,1,P.shape[1]); U=np.linspace(0,1,m); from scipy.interpolate import CubicSpline; Q=np.array([CubicSpline(u,p)(U) for p in P]); K.tube('string',Q,RS*.8,st,10)
    # the rod: a bamboo skewer with a cork grip, bends under the load
    bm=K.mat('bamboo',(.66,.44,.18),rough=.45,coat=.3,noise=(9.,(.48,.28,.10),5.)); ck=K.mat('cork',(.55,.36,.20),rough=.9,noise=(40.,(.36,.21,.11),6.)); W=[];Y=[]
    for f in TT:
        h,d=rod(shot,f); e=tip(shot,f); u=np.linspace(0,1,24)[:,None]; a=h-d*.40; W.append(a+(h+d*(RL-.1)-a)*u+(e-(h+d*(RL-.1)))*u**2.2); Y.append(a+d*np.linspace(0,.52,6)[:,None])
    K.tube('rod',np.array(W),.026,bm,12); K.tube('grip',np.array(Y),.040,ck,14); me=K.mat('steel',(.72,.72,.74),rough=.22,metal=1); rg=K.tube('ring',np.array([(.05*math.cos(t),0,.05*math.sin(t)) for t in np.linspace(0,2*math.pi,33)]),.012,me,8); K.key(rg,lambda f:(tip(shot,f)-[0,0,.0],None))
    if shot=='S':      # the salt
        B=np.array([(x,y,z) for x in(-1,1) for y in(-1,1) for z in(-1,1)])*.014; FB=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]; fr=[]; ph=rn.uniform(0,3,NG); g=G1/900; q0=s(TH+16)[1]; tg=np.c_[gr*np.cos(ga)+q0[0],gr*np.sin(ga),np.full(NG,q0[2]+C/2+.014)]; onc=(np.abs(tg[:,0]-q0[0])<C/2-.03)&(np.abs(tg[:,1])<C/2-.03); tg[~onc,2]=WZ-.05
        c_=np.array([cup(min(t,TH+1)) for t in gt])+gm+[0,0,.02]; V0=(tg-c_)/gl[:,None]; V0[:,2]+=.5*g*gl; c,s_=np.cos(ph),np.sin(ph); R_=np.stack([np.stack([c,-s_],1),np.stack([s_,c],1)],1); BB=np.concatenate([np.einsum('nij,kj->nki',R_,B[:,:2]),np.repeat(B[None,:,2:],NG,0)],2)
        for f in TT:
            t=f-gt; fly=np.clip(t,0,gl); p=c_+V0*fly[:,None]; p[:,2]-=.5*g*fly**2; h=t<0; p[h]=(np.array(cup(f))+gm+[0,0,.02])[h]; z1=s(f)[1][2]+C/2+.014; ld=t>=gl; p[ld&onc,2]=z1; sc=np.where(ld,np.where(onc,1-.55*np.clip((t-gl-6)/70,0,1),np.clip(1-(t-gl)/3,.01,1)),1); fr.append((BB*sc[:,None,None]+p[:,None]).reshape(-1,3))
        o=K.mesh('salt',fr[0],[tuple(v+8*i for v in p) for i in range(NG) for p in FB],K.mat('saltm',(.96,.96,.96),rough=.4,trans=.3),False); K.anim(o,fr)
    # drips from the hanging cube
    q_=K.lathe('b',[(0,-1)]+[(math.cos(t),math.sin(t)) for t in np.linspace(-1.35,1.35,9)]+[(0,1)],None,(0,0,-9),18); U_=np.array([v.co[:] for v in q_.data.vertices]); F0=[tuple(p.vertices) for p in q_.data.polygons]; K.bpy.data.objects.remove(q_); dr=[] if shot!='E' else [(OUT+3,.10,.06),(OUT+9,-.14,.055),(OUT+17,.05,.05),(OUT+30,-.05,.05),(OUT+48,.12,.048),(OUT+70,-.02,.045)]; fr=[]
    for f in TT if dr else []:
        L=[]
        for t0,x,r in dr:
            q=s(int(max(t0,min(f,t0))))[1]; b=s(f)[1][2]-C/2; gk=min(1,max(0,(f-t0+14)/14)); t=max(0,f-t0)/30; z=(b-r*.7 if f<=t0 else q[2]-C/2-r*.7-.5*G1*t*t); ok=f>t0-14 and z>FLR+lv(f); L.append(U_*r*(gk if ok else .01)*[1,1,1.15]+[x,.05,z if ok else FLR+.3])
        fr.append(np.concatenate(L))
    if dr: o=K.mesh('drips',fr[0],[tuple(v+len(U_)*j for v in p) for j in range(len(dr)) for p in F0],wt); K.anim(o,fr)
def faces(G,shot):
    face,b=G['face'],G['blink']; w=lambda *a:list(a); N=NS[shot]
    if shot=='A':
        face('Bob',dict(mouthSmile=w((1,.7),(40,.6),(64,.0)),browInnerUp=w((1,.3),(56,.5),(72,1.),(N,1.)),jawOpen=w((50,.0),(68,.45),(100,.1)),mouthFrown=w((70,.0),(92,.8),(N,.7)),eyeWide=w((40,.1),(66,.8),(100,.2)),eyeBlink=b([18,80,112,138]))); face('Luna',dict(mouthSmile=w((1,.3),(70,.7),(N,1.)),browInnerUp=w((60,.1),(90,.7)),eyeBlink=b([30,78,126])))
    elif shot=='S':
        face('Luna',dict(mouthSmile=w((1,.4),(TH,.7),(N,1.)),mouthPress=w((16,.0),(40,.5),(TH+4,.0)),browInnerUp=w((1,.2),(TH+6,.9),(N,.4)),eyeBlink=b([12,TH+24,112]))); face('Bob',dict(browInnerUp=w((1,.4),(TH+6,1.),(N,.6)),eyeSquint=w((TH+4,.0),(TH+12,.7),(TH+40,.0)),jawOpen=w((TH,.05),(TH+10,.3),(N,.1)),eyeBlink=b([20,TH+13,100])))
    else:
        a,c=LIFT
        face('Bob',dict(mouthPress=w((a,.1),(a+24,.8),(c-16,.6),(c,.0)),browDown=w((a,.1),(a+24,.6),(c-20,.3),(c-6,.0)),browInnerUp=w((c-16,.0),(c+2,1.),(N,.7)),eyeWide=w((c-16,.1),(c+2,1.),(160,.4)),jawOpen=w((c-16,.0),(c+4,.65),(c+50,.3),(N,.25)),mouthSmile=w((c-6,.0),(c+24,1.),(N,1.)),eyeBlink=b([16,62,130,172,210])))
        face('Luna',dict(mouthSmile=w((1,.4),(c,1.),(N,1.)),jawOpen=w((c-20,.0),(c,.4),(c+50,.2)),browInnerUp=w((a,.2),(c,1.),(N,.5)),eyeBlink=b([24,80,150,206])))
if __name__=='__main__':
    for sh in sys.argv[1:] or('A','S','E'):
        O,fz=sim(sh); print(sh,'tip',tip(sh,1).round(2),tip(sh,140).round(2),'cube low',[round(float(O[f+39][1][2]-C/2),2) for f in range(1,NS[sh],24)],'x',[round(float(O[f+39][1][0]),2) for f in range(1,NS[sh],24)],'end of string',[tuple(O[f+39][0][-1].round(2)) for f in(1,60,120)],'frozen',None if fz is None else len(fz),'water',round(WZ,2))
