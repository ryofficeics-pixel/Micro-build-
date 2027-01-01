"""Ep 74: Bob twists the lid of a little jar with all he has: stuck. Luna tips a pail of hot water over the lid, only the lid. Bob takes the same grip, and now it turns. He lifts it off: sweets!
Scenes: T (Bob strains), W (hot water), O (it opens). Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; UP=np.array([0,0,1.]); NS=dict(T=150,W=150,O=225); RJ,HJ,RL,HL,ZL=.30,1.06,.262,.145,.985; HS=.36; XB,XL=-.43,1.02; G2=.045      # jar, lid, height of the lid's lower edge, Luna's step
AS=12e-6; GROW=2*RL*.04*AS*(65-22)*1000      # how much wider a 65 C lid is, mm
S1,S2,LF=(24,46),(58,80),(94,122)      # two turns, then the lid comes off
def lid(shot,f):      # turn (rad) and place of the lid
    if shot!='O': return 0.,np.array([0,0,ZL])
    a=math.radians(38)*sm(*S1,f)+math.radians(38)*sm(*S2,f); u=sm(*LF,f); return a,np.array([-.13*u,0,ZL+.016*a+.46*u])
STR=[(20,52),(66,104)]; strain=lambda f:max(sm(a,a+12,f)*(1-sm(b-6,b,f)) for a,b in STR)
def grip(c,a,o=0.):      # both palms on the lid's edge, turned by a; o: opened by so much
    R=RL+.014+o; return {s:(c+np.array([-math.sin(a)*k*R,math.cos(a)*k*R,.06+.5*o]),(math.cos(a)*.97,math.sin(a)*.97,.22),(math.sin(a)*k,-math.cos(a)*k,0)) for s,k in(('l',1),('r',-1))}
A0=math.radians(-16)
def twist(f,Sm):
    q=grip(np.array([0,0,ZL]),A0+math.radians(1.1)*strain(f)*math.sin(f*1.5)+math.radians(4)*strain(f)); w=sm(2,14,f)*(1-sm(106,118,f)); v=sm(112,126,f); sh=.045*math.sin(f*1.15)
    if v>w: return {s:(Sm+np.array([.36,k*.15,-.12+k*sh]),(.6,k*.1,-.35),(0,-k*.35,-.9),v) for s,k in(('l',1),('r',-1))}      # shakes his sore hands
    return {s:(*p,w) for s,p in q.items()}
def open_(f,Sm):
    a,c=lid('O',f); b=sm(*S1,f)*(1-sm(S1[1]+1,S2[0]-1,f))+sm(*S2,f); back=math.sin(math.pi*min(1,max(0,(f-S1[1])/(S2[0]-S1[1])))); q=grip(c,A0+math.radians(38)*b,.05*back); return {s:(*p,sm(2,14,f)) for s,p in q.items()}
RK,HK=.25,.44; T0,T1=26,92
def pail(f): q=-1.9*sm(8,T0+10,f)*(1-sm(T1+2,T1+24,f)); e=sm(T1+12,T1+36,f); return np.array([.36+.16*e,0,1.66-.10*e+.008*math.sin(f*.5)]),q
def lip(f): c,q=pail(f); return c+np.array([-RK*math.cos(q)+HK/2*math.sin(q),0,RK*math.sin(q)+HK/2*math.cos(q)])
def hold_pail(f,Sm): c,q=pail(f); return {s:(c+np.array([0,k*(RK+.012),-.02]),(-math.cos(q*.35),0,-math.sin(q*.35)+.15),(0,-k,0),1.) for s,k in(('l',-1),('r',1))}
f0=lambda f,x,y:(0.,UP); fs=lambda f,x,y:(HS,UP)
yw=lambda K_,a:(lambda f:(K_(f)[0]+a,)+tuple(K_(f)[1:]))      # the clips look 35 degrees aside: turn the head back
bob=lambda **q:dict(dict(clip='shrug2',start=lambda i:12+max(0,i)*.3,x=XB,y=0,stand=(XB,0),aim=0,floor=f0,neck=.4),**q)
luna=lambda **q:dict(dict(clip='scare2',start=lambda i:150+max(0,i)*.3,x=XL,y=.05,stand=(XL,.05),aim=180,floor=f0,neck=.4),**q)
TAKES=dict(
 T=dict(N=NS['T'],cast=dict(Bob=bob(curl=(26,34,20),hold=twist,lift=lambda f:-15+5*strain(f)+12*sm(108,122,f),keys=lambda f:(-46*sm(122,138,f)+7*strain(f)*math.sin(f*.5),2-8*strain(f)+6*sm(112,126,f),0)),Luna=luna(keys=lambda f:(56*sm(70,125,f),-9+6*sm(110,130,f),0)))),
 W=dict(N=NS['W'],cast=dict(Luna=luna(x=.87,stand=(.87,0),y=0,floor=fs,hold=hold_pail,lift=-6,keys=lambda f:(56*sm(70,125,f),-16+12*sm(T1+8,T1+30,f),0)),Bob=bob(x=-1.02,stand=(-1.02,.10),y=.10,keys=lambda f:(-44*sm(124,140,f),-2-4*sm(20,50,f)+8*sm(120,140,f),0)))),
 O=dict(N=NS['O'],cast=dict(Bob=bob(curl=(26,34,20),hold=open_,lift=lambda f:-15+3*sm(*S1,f)+14*sm(*LF,f),keys=lambda f:(-48*sm(168,186,f),0+4*sm(*S1,f)-12*sm(128,146,f)*(1-sm(160,178,f)),0)),Luna=luna(start=lambda i:150+max(0,i)*.25,keys=lambda f:(60*sm(85,145,f),-9+10*sm(*LF,f),0)))))
for T_ in TAKES.values():
    for c in T_['cast'].values(): c['keys']=yw(c['keys'],33)
bn=((-1.2,-6.4,4.2),(0,-.2,1.5),300)
SHOTS={s:dict(N=NS[s],who=['Bob','Luna'],bounce=bn) for s in TAKES}
def heap(n=64,r=.060,seed=2):      # sweets dropped into the jar and shaken down
    g=np.random.default_rng(seed); R=RJ-.045; P=np.stack([g.uniform(-.18,.18,n),g.uniform(-.18,.18,n),np.linspace(.12,2.2,n)],1); r_=r*g.uniform(.94,1.0,n)
    for it in range(2600):
        P[:,2]-=.004 if it<2300 else .0008
        for _ in range(3):
            D=P[:,None]-P[None]; d=np.linalg.norm(D,axis=2)+np.eye(n)*9; o=np.maximum(0,(r_[:,None]+r_[None])-d); P+=(D/d[:,:,None]*(o*.42)[:,:,None]).sum(1); h=np.hypot(P[:,0],P[:,1]); k=np.minimum(1,(R-r_)/np.maximum(h,1e-6)); P[:,:2]*=k[:,None]; P[:,2]=np.maximum(P[:,2],.06+r_)
    return P,r_
def set_(G):
    K=Kit(G); shot=G['shot']; K.park(); TT=range(K.F0,K.F0+K.T); wx=K.wood('step',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); wt=K.mat('water',(.88,.96,.99),rough=0,trans=1,ior=1.333)
    # dish, jar with neck, sweets
    K.lathe('dish',[(0,0),(.40,0),(.46,.03),(.52,.085),(.50,.09),(.44,.045),(.38,.022),(0,.020)],K.mat('enamel',(.88,.88,.85),rough=.18,coat=.6),(0,0,0),96); K.lathe('dishrim',[(.50,.090),(.515,.082),(.53,.088),(.515,.098),(.50,.090)],K.mat('rimblue',(.04,.10,.34),rough=.25,coat=.5),(0,0,0),96)
    B=.024; gl=K.mat('jarglass',(.97,.99,.985),rough=0,trans=1,ior=1.47); N_=RL-.022; K.lathe('jar',tight([(0,B),(RJ-.03,B),(RJ-.006,B+.012),(RJ,B+.045),(RJ,.80),(RJ-.012,.87),(N_+.006,.94),(N_,.97),(N_,HJ),(N_-.010,HJ+.008),(N_-.022,HJ),(N_-.022,.96),(RJ-.036,.865),(RJ-.020,.80),(RJ-.020,B+.065),(RJ-.035,B+.048),(0,B+.045)],mn=.03),gl,(0,0,0),96).visible_shadow=False
    P,r_=heap(); cs=[(.75,.04,.05),(.95,.62,.05),(.06,.42,.16),(.92,.90,.86),(.10,.25,.62)]; ms=[K.mat(f'sweet{i}',c,rough=.25,coat=.5,sss=.2,sssr=(.04,.025,.016)) for i,c in enumerate(cs)]
    for i,(p,r) in enumerate(zip(P,r_)):
        if p[2]+B<.92-r: K.lathe(f'sw{i}',[(0,-r)]+[(r*math.cos(t),r*math.sin(t)) for t in np.linspace(-1.35,1.35,11)]+[(0,r)],ms[(i*7)%5],(p[0],p[1],p[2]+B),24)
    # lid: painted steel, ribbed edge, stripes so that a turn can be seen
    a=np.linspace(0,2*math.pi,241)[:-1]; h=HL; pr=[(RL-.012,0),(RL,.008),(RL,.026),(RL-.004,.036),(RL-.004,h-.045),(RL,h-.035),(RL,h-.018),(RL-.010,h),(RL-.045,h+.005),(RL-.058,h-.008),(.10,h-.008),(.003,h-.008)]; V=[]
    for j,(r,z) in enumerate(pr): q=r+(.0035*np.cos(48*a) if 0<j<8 and j not in(3,4) else 0); V.append(np.stack([q*np.cos(a),q*np.sin(a),np.full(240,z)],1))
    rd=K.mat('lidred',(.70,.04,.03),rough=.28,coat=.6); wh=K.mat('lidwhite',(.90,.89,.85),rough=.3,coat=.5); nq=(len(pr)-1)*240; o=K.mesh('lid',np.concatenate(V).tolist(),[(j*240+i,j*240+(i+1)%240,(j+1)*240+(i+1)%240,(j+1)*240+i) for j in range(len(pr)-1) for i in range(240)],rd); o.data.materials.append(wh); o.data.polygons.foreach_set('material_index',[1 if (i//20)%2 else 0 for j in range(len(pr)-1) for i in range(240)])
    K.key(o,lambda f:(lid(shot,f)[1],(0,0,lid(shot,f)[0]))); inn=K.lathe('lidin',[(RL-.012,.001),(RL-.016,h-.015),(0,h-.015)],K.mat('lidinm',(.80,.78,.72),rough=.35,metal=.6),(0,0,0),64); K.key(inn,lambda f:(lid(shot,f)[1],(0,0,lid(shot,f)[0])))
    wl=.018 if shot!='T' else 0      # hot water left in the dish
    if shot=='O': K.lathe('pool',[(0,.022+wl),(.405+wl,.022+wl)],wt,(0,0,0),64)
    if shot!='W': return
    K.box('step',(.86,1.0,HS),(.87+.02,.02,HS/2),wx,.03); tin=K.mat('pail',(.03,.28,.55),rough=.3,coat=.5); p=K.lathe('pail',[(0,-HK/2),(RK-.035,-HK/2),(RK-.028,-HK/2+.008),(RK,HK/2-.014),(RK+.013,HK/2-.007),(RK+.007,HK/2),(RK-.012,HK/2-.007),(RK-.040,-HK/2+.022),(0,-HK/2+.022)],tin,(0,0,0),72); K.key(p,lambda f:(pail(f)[0],(0,pail(f)[1],0)))
    zt=ZL+HL-.006; n,m=24,14; F=[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(n-1) for j in range(m)]+[tuple(range(m))[::-1],tuple(range((n-1)*m,n*m))]; fr=[]; A,Z=T0+6,T1
    for f in TT:
        l=lip(f)+np.array([0,0,-.014]); H=max(.03,l[2]-zt); tf=math.sqrt(2*H/G2); vx=-l[0]/tf; a_=max(0,f-Z); b=min(tf,f-A); ok=b>a_+.3; t=np.linspace(a_,b,n) if ok else np.linspace(0,.01,n); V=[]
        for u in t: r=.050*(1-.5*sm(Z-26,Z+2,f))*(1+.3*u)**-.4*(1+.07*math.sin(u*2.3-f*1.9)); r=r if ok else .001; c_=l+np.array([vx*u,0,-.5*G2*u*u]) if ok else np.array([0,0,-3.]); q=np.linspace(0,2*np.pi,m,endpoint=False); V.append(c_+np.c_[r*np.cos(q),r*np.sin(q)*1.3,0*q])
        fr.append(np.concatenate(V))
    o=K.mesh('stream',fr[0],F,wt); K.anim(o,fr); o.visible_shadow=False
    # a film spreads over the lid, runs down its edge and the glass in streaks, and fills the dish
    LA=A+int(math.sqrt(2*.5/G2)); nr,na=18,96; an=np.linspace(0,2*np.pi,na,endpoint=False); g=np.random.default_rng(5); ph=g.uniform(0,6.28,6); lob=sum(np.cos((i+2)*an+ph[i])/(i+2) for i in range(5)); fr=[]
    for f in TT:
        k=sm(LA,LA+9,f); e=1-.75*sm(Z+4,Z+30,f); rr=np.linspace(0,1,nr)[:,None]*(RL-.004)*np.clip(k*1.15+.10*lob*k*(1-k)*3,1e-3,1); hh=(.007+.005*np.sin(24*rr-.9*f)*np.exp(-5*rr))*e*k+.0006; fr.append(np.stack([rr*np.cos(an),rr*np.sin(an),zt+hh],-1).reshape(-1,3))
    o=K.mesh('film',fr[0],[(i*na+j,(i+1)*na+j,(i+1)*na+(j+1)%na,i*na+(j+1)%na) for i in range(nr-1) for j in range(na)],wt); K.anim(o,fr)
    prof=np.array([(RL-.004,zt+.004),(RL+.006,zt-.012),(RL+.006,ZL+.01),(RL-.002,ZL-.012),(RL-.012,.955),(RJ-.006,.885),(RJ+.003,.83),(RJ+.003,.50),(RJ+.003,.12),(RJ+.002,.06),(RJ+.03,.035)]); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(prof,axis=0),axis=1))]
    for i in range(26):
        a0=i*2*math.pi/26+g.normal(0,.06); t0=LA+7+g.uniform(0,9); v=g.uniform(.05,.085); wb=g.uniform(0,6.28); w0=g.uniform(.008,.016); dry=Z+g.uniform(6,20); ns,k_=46,8; fr=[]; q=np.linspace(0,2*np.pi,k_,endpoint=False)
        for f in TT:
            fo=min(d[-1],max(0,(f-t0))*v); ba=min(fo,max(0,(f-dry))*v*.55); s=np.linspace(ba,max(fo,ba+1e-3),ns); r=np.interp(s,d,prof[:,0]); z=np.interp(s,d,prof[:,1]); aa=a0+.10*np.sin(5*s+wb)+.03*np.sin(13*s-f*.25+wb); wd_=w0*(1+.45*np.sin(16*s-f*.9+wb))*np.minimum(1,(fo-s)*30+.35)*(1 if f>t0 else .01); C=np.stack([r*np.cos(aa),r*np.sin(aa),z],1); tn=np.stack([-np.sin(aa),np.cos(aa),0*aa],1); nn=np.stack([np.cos(aa),np.sin(aa),0*aa],1)
            fr.append((C[:,None]+tn[:,None]*(wd_[:,None]*np.cos(q))[...,None]+nn[:,None]*(wd_[:,None]*.42*np.sin(q))[...,None]).reshape(-1,3))
        o=K.mesh(f'run{i}',fr[0],[(a*k_+b,a*k_+(b+1)%k_,(a+1)*k_+(b+1)%k_,(a+1)*k_+b) for a in range(ns-1) for b in range(k_)],wt); K.anim(o,fr); o.visible_shadow=False
    nr=14; fr=[]
    for f in TT: k=sm(LA+16,LA+40,f); lv=.020+.020*sm(LA+18,Z+20,f); R_=(.38+.03*(lv-.02)/.02)*max(k,.002); rr=np.linspace(.0,1,nr)[:,None]*R_; fr.append(np.stack([rr*np.cos(an),rr*np.sin(an),np.full((nr,na),lv)+.0025*np.sin(26*rr-.8*f)*k*(1-sm(Z+10,Z+50,f))-.02*(k<.01)],-1).reshape(-1,3))
    o=K.mesh('pool',fr[0],[(i*na+j,(i+1)*na+j,(i+1)*na+(j+1)%na,i*na+(j+1)%na) for i in range(nr-1) for j in range(na)],wt); K.anim(o,fr)
def faces(G,shot):
    face,b=G['face'],G['blink']; w=lambda *a:list(a); N=NS[shot]
    if shot=='T':
        face('Bob',dict(mouthPress=w((16,.1),(30,1.),(48,1.),(56,.2),(74,1.),(102,1.),(108,.0)),browDown=w((16,.1),(30,.9),(48,.9),(58,.3),(74,1.),(102,1.),(110,.0)),eyeSquint=w((18,.0),(32,.7),(50,.6),(60,.1),(76,.9),(102,.9),(110,.0)),cheekPuff=w((70,.0),(84,.7),(100,.8),(106,.0)),jawOpen=w((104,.0),(112,.6),(122,.2),(136,.45),(N,.3)),browInnerUp=w((106,.0),(124,1.),(N,1.)),eyeBlink=b([12,58,108,128,146]))); face('Luna',dict(mouthSmile=w((1,.3),(70,.6),(N,.8)),browInnerUp=w((60,.1),(100,.7)),eyeBlink=b([26,74,118])))
    elif shot=='W':
        face('Luna',dict(mouthPress=w((1,.2),(T0,.5),(T1,.2)),mouthSmile=w((1,.3),(T1,.5),(T1+26,1.),(N,1.)),eyeBlink=b([18,60,106,140]))); face('Bob',dict(browInnerUp=w((10,.2),(44,1.),(N,.8)),eyeWide=w((20,.0),(44,.7),(N,.3)),jawOpen=w((26,.0),(46,.35),(100,.1),(N,.2)),eyeBlink=b([22,70,112,138])))
    else:
        face('Bob',dict(mouthPress=w((10,.1),(26,.9),(34,.3),(44,.0)),browDown=w((10,.1),(26,.8),(36,.1)),browInnerUp=w((30,.0),(44,1.),(80,.6),(120,1.),(N,.7)),eyeWide=w((30,.0),(42,.9),(70,.3),(LF[1]-6,.6),(140,.9),(N,.4)),jawOpen=w((32,.0),(44,.4),(70,.1),(LF[1],.4),(142,.6),(176,.35),(N,.35)),mouthSmile=w((44,.1),(80,.5),(130,.9),(176,1.),(N,1.)),eyeBlink=b([16,52,88,132,164,198]))); face('Luna',dict(mouthSmile=w((1,.5),(60,.8),(110,1.),(N,1.)),browInnerUp=w((40,.2),(100,.7)),eyeBlink=b([34,86,138,190])))
if __name__=='__main__': print('lid wider by %.3f mm'%GROW,'lip',lip(50).round(2),'handles',grip(np.array([0,0,ZL]),A0)['l'][0].round(2))
