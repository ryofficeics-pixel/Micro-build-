"""Ep 75: Bob spins a sewing needle on a floating slice of cork: it stops anywhere. Luna strokes the needle with a magnet, always the same way, puts it back and lets go. It swings round by itself and stops where the compass points: north.
Scenes: P (Bob spins it), M (the magnet), C (it finds north). Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm
BOOKS=[]; DESK_Z=0.; TOP=0.; UP=np.array([0,0,1.]); NS=dict(P=170,M=150,C=255); NORTH=math.radians(32); HB=.66; RD,HD=.50,.22; LV=HB+.155; RC,TC=.17,.055; LN=.64; REL=26; XB,XL=-.90,.90      # block, dish, water height, cork, needle
M_=.0035; BH=25e-6; MN=.35e-3; MC=math.pi*(RC*.04)**2*TC*.04*200; I_=MN*(LN*.04)**2/12+MC*(RC*.04)**2*2.; W2=M_*BH/I_; CD=.34*2*math.sqrt(W2)
def solve(a0,sub=40):
    a,w=a0,0.; O=[]
    for f in range(-39,NS['C']+6):
        O.append(a)
        if f<REL: continue
        for _ in range(sub): dt=1/30/sub; w+=(-W2*math.sin(a-NORTH)-CD*w)*dt; a+=w*dt
    return O
SM=solve(NORTH+math.radians(155)); HIT=[(22,.36),(92,.29)]      # Bob's pushes: frame, speed (rad a frame)
def turn(shot,f):
    if shot=='C': return SM[min(max(0,f+39),len(SM)-1)]
    a=math.radians(184)
    for t,w in HIT: a-=0 if f<t else w*17*(1-math.exp(-(f-t)/17.))
    return a
bobb=lambda shot,f:.004*math.sin(f*.19)+(sum(.006*math.exp(-(f-t)/18)*math.sin((f-t)*.6) for t,_ in HIT if f>=t) if shot=='P' else .006*math.exp(-max(0,f-REL)/18)*math.sin(max(0,f-REL)*.6))
def spin(f,Sm):      # right hand flicks the end of the needle, left hand on the rim of the dish
    R_={'l':(np.array([-.50,.20,HB+HD+.022]),(.75,-.45,-.15),(.1,0,-1.),sm(2,16,f)*(1-sm(148,164,f)))}; w=0; y=.14; z=.0
    for t,_ in HIT: u=sm(t-14,t-4,f)*(1-sm(t+12,t+30,f)); w=max(w,u); y-=.30*sm(t-4,t+3,f)*(1-sm(t+26,t+34,f)); z+=.14*sm(t+3,t+12,f)*(1-sm(t+26,t+34,f))
    R_['r']=(np.array([-.37,y,LV+.085+z]),(.93,.1,-.25),(0,-1.,0),w); return R_
ST=[(14,42),(54,82),(94,122)]      # strokes along the needle
HX,HY,ZN=0.,.0,.80; MH=.40      # needle on its rest, magnet length
def magnet(f):      # lower end of the magnet
    x,z=-.29,.0
    for i,(a,b) in enumerate(ST):
        if f<a: break
        u=sm(a,b,f); x=-.29+.58*u; z=0.; nx=ST[i+1][0] if i<2 else 140; v=sm(b,nx,f); z=.26*math.sin(math.pi*v) if i<2 else .16*v; x-=.58*v if i<2 else .25*v
    z+=.18*(1-sm(1,ST[0][0]-2,f)); return np.array([HX+x,HY,ZN+.022+z])
def stroke(f,Sm): p=magnet(f); return {s:(p+np.array([k*.082,.0,MH*(.58+.14*k)]),(-k*.25,-.80,.15),(-k,0,0)) for s,k in(('l',1),('r',-1))}
def let_go(f,Sm):      # her hands on the two ends of the needle, then off
    o=sm(REL-3,REL+5,f); w=1-sm(REL+16,REL+40,f); a=turn('C',0); R_={}
    for s,k in(('l',-1),('r',1)): R_[s]=(np.array([.30+.16*o,k*.10*(1+1.6*o),LV+.10+.10*o]),(-.92,-k*.12,-.28),(-.1,-k*.55,-.8),w)
    return R_
def point(f,Sm): w=sm(150,168,f)*(1-sm(236,252,f)*0); return {'l':(Sm+np.array([.52*math.cos(NORTH),.52*math.sin(NORTH)+.15,.03+.006*math.sin(f*.4)]),(math.cos(NORTH),math.sin(NORTH),.08),(.3,-.55,-.75),w)}
f0=lambda f,x,y:(0.,UP)
yw=lambda K_,a:(lambda f:(K_(f)[0]+a,)+tuple(K_(f)[1:]))      # the clips look 35 degrees aside: turn the head back
bob=lambda **q:dict(dict(clip='shrug2',start=lambda i:12+max(0,i)*.3,x=XB,y=.03,stand=(XB,.03),aim=0,floor=f0,neck=.4),**q)
luna=lambda **q:dict(dict(clip='scare2',start=lambda i:150+max(0,i)*.3,x=XL,y=.05,stand=(XL,.05),aim=180,floor=f0,neck=.4),**q)
TAKES=dict(
 P=dict(N=NS['P'],cast=dict(Bob=bob(curl=(14,20,12),hold=spin,lift=lambda f:-20*sm(2,14,f)+18*sm(146,162,f),keys=lambda f:(-46*sm(148,162,f),-4+8*sm(146,160,f),0)),Luna=luna(x=1.02,stand=(1.02,.05),keys=lambda f:(56*sm(70,125,f),-11+6*sm(130,150,f),0)))),
 M=dict(N=NS['M'],cast=dict(Luna=luna(x=0.,y=.45,stand=(0.,.45),aim=-90,curl=(40,52,30),hold=stroke,lift=-4,keys=lambda f:(56*sm(70,125,f)-33,-16+10*sm(126,142,f),0)),Bob=bob(x=-1.02,stand=(-1.02,.02),keys=lambda f:(0,-4,0)))),
 C=dict(N=NS['C'],cast=dict(Luna=luna(start=lambda i:150+max(0,i)*.25,curl=(20,28,16),hold=let_go,lift=lambda f:-20*(1-sm(REL+10,REL+34,f)),keys=lambda f:(60*sm(85,145,f),-12+4*sm(REL+10,REL+34,f)+6*sm(196,214,f),0)),Bob=bob(start=lambda i:12+max(0,i)*.25,curl=(8,46,40),hold=point,lift=lambda f:-9*sm(40,70,f)*(1-sm(140,158,f)),keys=lambda f:(18*sm(160,176,f)*(1-sm(192,206,f))-50*sm(194,210,f),-3+8*sm(146,162,f),0)))))
for T_ in TAKES.values():
    for c in T_['cast'].values(): c['keys']=yw(c['keys'],33)
bn=((-1.2,-6.4,4.2),(0,-.2,1.5),300)
SHOTS={s:dict(N=NS[s],who=['Bob','Luna'],bounce=bn) for s in TAKES}
def set_(G):
    K=Kit(G); shot=G['shot']; K.park(); TT=range(K.F0,K.F0+K.T); wx=K.wood('block',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); st=K.mat('needle',(.75,.75,.77),rough=.16,metal=1); rd=K.mat('tipred',(.75,.04,.03),rough=.35,coat=.3); ik=K.mat('inkp',(.03,.03,.04),rough=.6); q_=lambda d:K.V(tuple(d)).to_track_quat('Z','Y')
    r_=.0125; nd=K.lathe('needle_',[(0,-LN/2),(r_*.6,-LN/2+.012),(r_,-LN/2+.08),(r_,LN/2-.17),(r_*.6,LN/2-.06),(0,LN/2)],st,(0,0,0),16); tp=K.lathe('needletip',[(0,LN/2+.003),(r_*.8,LN/2-.06),(r_*1.2,LN/2-.17),(r_*1.2,LN/2-.18),(0,LN/2-.18)],rd,(0,0,0),16); eye=K.cyl('eye',.005,r_*2.6,(0,0,0),ik,bev=.001)
    def lay(f,c,a):      # needle along direction a (red end) with its middle at c
        for o in(nd,tp): o.rotation_mode='QUATERNION'; o.rotation_quaternion=q_((math.cos(a),math.sin(a),0)); o.location=c; o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_quaternion',frame=f)
        eye.location=(c[0]-math.cos(a)*(LN/2-.04),c[1]-math.sin(a)*(LN/2-.04),c[2]); eye.keyframe_insert('location',frame=f)
    if shot=='M':
        K.box('rest',(1.0,.34,ZN-.02),(0,.02,(ZN-.02)/2),wx,.03); K.box('felt',(.80,.20,.014),(0,0,ZN-.014),K.mat('feltm',(.05,.22,.14),rough=.95),.004)
        for f in TT: p=magnet(f); z=p[2]-ZN-.022; k=math.exp(-max(0,z)/.02); lay(f,(.010*k*sum(sm(a,a+4,f)*(1-sm(b,b+4,f)) for a,b in ST),0,ZN+r_),0.)
        sil=K.mat('magwhite',(.86,.87,.88),rough=.25,metal=.3,coat=.3)
        for nm,z,m in(('magA',MH*.25,rd),('magB',MH*.75,sil)):
            o=K.box(nm,(.13,.085,MH/2),(0,0,0),m,.008); K.key(o,lambda f,z=z:(magnet(f)+np.array([0,0,z]),None))
        return
    K.box('blockd',(.92,.92,HB),(0,0,HB/2),wx,.03); en=K.mat('enamel',(.88,.88,.85),rough=.18,coat=.6); wt=K.mat('water',(.85,.95,.98),rough=0,trans=1,ior=1.333); ck=K.mat('cork',(.58,.38,.21),rough=.9,bump=(60.,.25))
    K.lathe('dish',[(0,.012),(.30,.012),(.31,0),(.33,0),(.42,.04),(RD,HD-.012)],en,(0,0,HB),96); K.lathe('dishin',[(RD+.012,HD),(RD-.012,HD-.008),(.405,.065),(.31,.030),(0,.028)],en,(0,0,HB),96); K.lathe('rim',[(RD-.008,HD-.012),(RD+.018,HD-.014),(RD+.024,HD),(RD+.012,HD+.010),(RD-.010,HD)],K.mat('rimblue',(.04,.10,.34),rough=.25,coat=.5),(0,0,HB),96)
    lv=LV-HB; rw=.405+(RD-.012-.405)*(lv-.065)/(HD-.073)+.008; n,k=72,26; a=np.linspace(0,2*math.pi,n,endpoint=False); rr=np.r_[1e-3,np.linspace(.03,rw,k)]; ev=[t for t,_ in HIT] if shot=='P' else [REL]; fr=[]
    for f in TT: h=sum(.0045*math.exp(-(f-t)/24)*np.sin(22*rr-.75*(f-t))*min(1,(f-t)/3) for t in ev if f>t)+.0008*np.sin(18*rr-.2*f); fr.append(np.stack([np.outer(rr,np.cos(a)),np.outer(rr,np.sin(a)),np.repeat((LV+h)[:,None],n,1)],-1).reshape(-1,3))
    m=len(rr); ex=np.concatenate([np.stack([r*np.cos(a),r*np.sin(a),np.full(n,HB+z)],1) for r,z in[(rw,lv-.004),(.40,.063),(.308,.027),(1e-3,.026)]]); fr=[np.concatenate([q,ex]) for q in fr]; o=K.mesh('water_',fr[0],[((i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n,i*n+j) for i in range(m+3) for j in range(n)],wt); K.anim(o,fr)
    c=K.cyl('corkdisc',RC,TC,(0,0,0),ck,bev=.006)
    for f in TT: q=turn(shot,f); z=LV+TC*.28+bobb(shot,f); c.location=(0,0,z); c.rotation_euler=(0,0,q); c.keyframe_insert('location',frame=f); c.keyframe_insert('rotation_euler',frame=f); lay(f,(0,0,z+TC/2+r_),q)
    # compass in front, on its own low block
    br=K.mat('brass',(.80,.56,.20),rough=.24,metal=1); pap=K.mat('dialp',(.90,.88,.81),rough=.6); cx,cy,s=-.02,-.86,.46; zc=.42; K.box('blockc',(.74,.62,zc),(cx,cy,zc/2),wx,.03); K.lathe('case',[(r*s,z*s) for r,z in[(0,0),(.60,0),(.66,.04),(.68,.10),(.68,.26),(.64,.30),(.60,.28),(.60,.12),(0,.12)]],br,(cx,cy,zc),96); K.lathe('dial',[(0,.135*s),(.595*s,.135*s),(.595*s,.125*s)],pap,(cx,cy,zc),96); K.lathe('cglass',[(0,.262*s),(.60*s,.262*s),(.60*s,.272*s),(0,.272*s)],K.mat('cg',(.98,.99,.99),rough=0,trans=1,ior=1.45),(cx,cy,zc),64).visible_shadow=False; K.cyl('pivot',.03*s,.10*s,(cx,cy,zc+.18*s),br,bev=.004)
    for i in range(24): t=NORTH+i*math.pi/12; L=(.13 if i%6==0 else .07)*s; r=.55*s-L/2; K.box(f'ct{i}',(L,(.022 if i%6==0 else .010)*s,.002),(cx+r*math.cos(t),cy+r*math.sin(t),zc+.137*s),ik,.0005,(0,0,t))
    for w,L,mm in((0,.43*s,rd),(math.pi,.43*s,K.mat('white',(.86,.86,.84),rough=.4))):
        o=K.mesh(f'cn{w:.0f}',[(0,-.055*s,0),(L,0,0),(0,.055*s,0),(0,-.055*s,.014*s),(L,0,.014*s),(0,.055*s,.014*s)],[(0,2,1),(3,4,5),(0,1,4,3),(1,2,5,4)],mm,False)
        for f in TT: o.location=(cx,cy,zc+.205*s); o.rotation_euler=(0,0,NORTH+w+.03*math.sin(f*.09)*math.exp(-max(0,f)/200)); o.keyframe_insert('rotation_euler',frame=f)
def faces(G,shot):
    face,b=G['face'],G['blink']; w=lambda *a:list(a); N=NS[shot]
    if shot=='P':
        face('Bob',dict(mouthSmile=w((1,.3),(30,.8),(66,.3),(80,.1),(100,.6),(136,.1)),browDown=w((60,.0),(78,.6),(90,.5),(104,.1),(134,.5),(150,.1)),browInnerUp=w((130,.1),(154,1.),(N,1.)),mouthPress=w((70,.0),(82,.6),(96,.2)),jawOpen=w((20,.0),(32,.3),(60,.1),(146,.05),(160,.4),(N,.3)),eyeBlink=b([16,58,86,124,158]))); face('Luna',dict(mouthSmile=w((1,.3),(80,.8),(N,.9)),browInnerUp=w((60,.1),(100,.6)),eyeBlink=b([30,76,120,160])))
    elif shot=='M':
        face('Luna',dict(mouthPress=w((1,.2),(20,.5),(120,.3)),mouthSmile=w((1,.3),(90,.5),(132,1.),(N,1.)),eyeBlink=b([46,86,128]))); face('Bob',dict(browInnerUp=w((1,.2),(50,.8),(N,.7)),jawOpen=w((30,.05),(60,.25),(N,.15)),eyeWide=w((30,.0),(60,.4)),eyeBlink=b([24,70,112,142])))
    else:
        face('Luna',dict(mouthPress=w((1,.3),(REL,.4),(REL+20,.0)),mouthSmile=w((REL+10,.3),(110,.9),(N,1.)),browInnerUp=w((60,.2),(120,.7)),eyeBlink=b([20,80,140,200,240]))); face('Bob',dict(eyeWide=w((REL,.1),(REL+22,.9),(130,.6),(164,.9),(N,.5)),browInnerUp=w((REL,.2),(REL+24,1.),(N,.9)),jawOpen=w((REL+4,.0),(REL+26,.45),(120,.25),(158,.6),(200,.35),(N,.3)),mouthSmile=w((140,.1),(170,.8),(206,1.),(N,1.)),eyeBlink=b([16,66,118,172,216])))
if __name__=='__main__':
    print('period %.1f s'%(2*math.pi/math.sqrt(W2)),[(f,round(math.degrees(SM[f+39]-NORTH))) for f in range(20,250,15)]); print([(f,round(math.degrees(turn('P',f))%360)) for f in range(20,170,12)])
