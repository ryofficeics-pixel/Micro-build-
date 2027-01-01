"""Ep 59: Bob tips the last pail into a glass: honey, dish soap, water and oil lie on each other like a cake. Luna lets a red ball go and it stops halfway down, on nothing but soap. Bob's steel ball goes straight to the floor. He puts his nose to the glass and knocks: the red ball only bobs.
Scenes: O (pouring the oil), G (the two balls), B (Bob at the glass). 4 times slower than life. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,glassware,layer,liquid
BOOKS=[]; DESK_Z=0.; TOP=0.; UP=np.array([0,0,1.]); SLOW=4.; RG,HG=.92,1.80; FLR=.14; NS=dict(O=190,G=240,B=150); R=.13; G2=9.81/.04/(30*SLOW)**2
LIQ=[('honey',1.42,80.,.36,(.96,.60,.12),1.49),('soap',1.06,4.,.36,(.10,.62,.22),1.38),('water',1.00,.01,.36,(.16,.50,.93),1.333),('oil',.92,.7,.32,(.98,.78,.16),1.47)]      # name, density, thickness (poise), depth in units, color, ior
BALL=[('red',1.03,.50,(.78,.03,.05)),('steel',7.8,-.50,(.86,.86,.88))]; REL=[34,118]; ZB=2.05
Z_=np.r_[0,np.cumsum([l[3] for l in LIQ])]+FLR; ZT=Z_[-1]
cap=lambda h:np.clip(h,0,2)**2*(3-np.clip(h,0,2))/4      # share of a ball below a level, h = depth / radius
def solve(n=NS['G']+8,sub=50):
    dt=1/30/SLOW/sub; r=R*4; vol=4.19*r**3; out=[]
    for (_,rho,_x,_c),f0 in zip(BALL,REL):
        z,v=ZB*4,0.; O=[]
        for f in range(0,n):
            O.append(z/4)
            if f<f0: continue
            for _ in range(sub):
                sh=cap((Z_*4-(z-r))/r); fr=np.maximum(np.diff(sh),0); rl=sum(a*l[1] for a,l in zip(fr,LIQ)); mu=sum(a*l[2] for a,l in zip(fr,LIQ)); sw=fr.sum()
                F=vol*(rl-rho)*981-6*math.pi*mu*r*v-.5*rl*.45*math.pi*r*r*v*abs(v)-12*v*sw; v+=F/(vol*(rho+.5*rl))*dt; z+=v*dt
                if z<FLR*4+r+.02: z=FLR*4+r+.02; v=max(0,-.2*v)
        out.append(O)
    return np.array(out)
SO=solve(); ENTER=[int(np.argmax(o<ZT+R)) for o in SO]; REST=float(SO[0,-1]); KN=[46,58,92,104]      # frames of Bob's knocks
def ball(shot,i,f):
    if shot=='G': return BALL[i][2],0.,SO[i,int(min(max(f,0),SO.shape[1]-1))]
    if i: return -.30,.10,FLR+R+.005
    return BALL[0][2]-.42,-.10,REST+sum(.030*math.exp(-(f-k)/22)*math.sin((f-k)*.30) for k in KN if f>=k)
HB,HL=.74,.98; fb=lambda f,x,y:(HB,UP); fu=lambda f,x,y:(HL,UP); f0=lambda f,x,y:(0.,UP); XB,XL=-1.07,1.10
RK,HK=.38,.72; T0,T1=14,104
def bucket(f):
    q=1.95*sm(8,34,f)*(1-sm(T1+4,T1+26,f)); e=sm(T1+14,T1+40,f); return np.array([-.54-.12*e,0,2.25+.05*e+.015*math.sin(f*.5)*(T0+14<f<T1)]),q      # tilts to the right
def lip(f): c,q=bucket(f); return c+np.array([RK*math.cos(q)+HK/2*math.sin(q),0,-RK*math.sin(q)+HK/2*math.cos(q)])
def pail(f,Sm):
    c,q=bucket(f); w=1-sm(150,172,f); return {s:(c+np.array([0,-k*(RK+.012),-.02]),(math.cos(q*.35),0,math.sin(q*.35)+.15),(0,k,0),w) for s,k in(('l',-1),('r',1))}
def drop(i,side):      # both hands hold a ball from the sides, then spring open
    def g(f,Sm):
        o=sm(REL[i]-2,REL[i]+3,f); w=1-sm(REL[i]+20,REL[i]+44,f); x=BALL[i][2]; return {s:(np.array([x+side*.03,-side*k*(R+.012+.12*o),ZB-.03]),(-side*.85,0,.5),(0,side*k,.25),w) for s,k in(('l',1),('r',-1))}
    return g
def knock(f,Sm):      # left hand on the glass, right knuckles knock
    p=min([abs(f-k) for k in KN]); b=.16*min(1,p/5.)**1.0; w=sm(18,38,f)*(1-sm(112,134,f)); return {'r':(np.array([-RG-.035-b,-.14,1.16]),(.55,.1,.80),(1,0,0),w),'l':(np.array([-RG*.90-.05,.40,1.25]),(.25,.15,.95),(.9,-.4,0),sm(4,24,f))}
yw=lambda K_,a:(lambda f:(K_(f)[0]+a,)+tuple(K_(f)[1:]))      # the clips look 35 degrees aside: turn the head back
TAKES=dict(
 O=dict(N=NS['O'],cast=dict(Bob=dict(clip='shrug2',start=lambda i:12+max(0,i)*.25,x=XB,y=0,stand=(XB,0),aim=0,floor=fb,neck=.4,hold=pail,keys=lambda f:(0,8-8*sm(120,150,f),0)),
                            Luna=dict(clip='scare2',start=lambda i:150+max(0,i)*.3,x=XL,y=.05,stand=(XL,.05),aim=180,floor=fu,neck=.4,keys=lambda f:(60*sm(70,125,f),-4+10*sm(120,150,f),0)))),
 G=dict(N=NS['G'],cast=dict(Luna=dict(clip='scare2',start=lambda i:150+max(0,i)*.25,x=XL,y=.05,stand=(XL,.05),aim=180,floor=fu,neck=.4,hold=drop(0,1),lift=lambda f:-15*(1-sm(REL[0]+20,REL[0]+44,f)),keys=lambda f:(60*sm(85,145,f),4+16*sm(REL[0],REL[0]+20,f)-10*sm(190,214,f),0)),
                            Bob=dict(clip='shrug2',start=lambda i:12+max(0,i)*.25,x=XB,y=0,stand=(XB,0),aim=0,floor=fb,neck=.4,hold=drop(1,-1),lift=lambda f:-13*(1-sm(REL[1]+20,REL[1]+44,f)),keys=lambda f:(0,0+20*sm(REL[0]+6,REL[0]+24,f)-18*sm(84,100,f)+22*sm(REL[1],REL[1]+14,f)-16*sm(190,214,f),0)))),
 B=dict(N=NS['B'],cast=dict(Bob=dict(clip='shrug2',start=lambda i:12+max(0,i)*.3,x=-1.50,y=0,stand=(-1.50,0),aim=0,floor=f0,neck=.4,curl=(30,46,26),hold=knock,lift=lambda f:-14*sm(1,24,f)+12*sm(112,134,f),keys=lambda f:(-44*sm(114,132,f),4+8*sm(1,24,f)-10*sm(112,132,f),0)),
                            Luna=dict(clip='scare2',start=lambda i:150+max(0,i)*.3,x=1.50,y=.25,stand=(1.50,.25),aim=190,floor=f0,neck=.4,keys=lambda f:(50*sm(70,125,f),4,0)))))
for T_ in TAKES.values():
    for c in T_['cast'].values(): c['keys']=yw(c['keys'],33)
bn=((-1.2,-6.4,4.2),(0,-.2,1.6),300)
SHOTS={s:dict(N=NS[s],who=['Bob','Luna'],bounce=bn) for s in TAKES}
OILH=lambda shot,f:.08+(.32-.08)*sm(T0+14,T1+6,f) if shot=='O' else .32
def set_(G):
    K=Kit(G); shot=G['shot']; K.park(); TT=range(K.F0,K.F0+K.T); glassware(K,'glass',(0,0,0),RG,HG); M={}
    LX=.22      # where the oil lands
    def wave(f,r,q):
        x,y=r*math.cos(q),r*math.sin(q)
        if shot=='G': return sum(.022*math.exp(-max(0,f-e)/20)*math.sin(9*math.hypot(x-b[2],y)-.6*(f-e))*math.exp(-1.0*math.hypot(x-b[2],y)) for e,b in zip(ENTER,BALL) if f>=e)
        if shot=='O': d=math.hypot(x-LX,y); return sm(T0+16,T0+26,f)*(1-sm(T1,T1+14,f))*.016*math.exp(-1.6*d)*math.sin(11*d-.55*f)
        return sum(.010*math.exp(-(f-k)/16)*math.sin(10*(x+RG)-.7*(f-k))*math.exp(-1.2*(x+RG)) for k in KN if f>=k)
    for i,(n,_,_,d,c,ior) in enumerate(LIQ):
        m=M[n]=K.mat(n,c,rough=0,trans=1,ior=ior)
        if i==0: liquid(K,n,(0,0,0),RG,HG,lambda f:LIQ[0][3],m)
        else: layer(K,n,(0,0,0),RG,HG,lambda f,i=i:Z_[i]-FLR,(lambda f,i=i:Z_[i+1]-FLR) if i<3 else (lambda f:Z_[3]-FLR+OILH(shot,f)),m,wave=wave if i==3 else None)
    if shot!='B': wd=K.wood('block',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); [K.box(f'block{s}',(.90,1.0,h),(s*1.43,.04,h/2),wd,.03) for s,h in((-1,HB),(1,HL))]
    if shot!='O':
        pr=[(R*math.cos(q),R*math.sin(q)) for q in np.linspace(-math.pi/2,math.pi/2,33)[1:-1]]
        for i,(n,_,x,c) in enumerate(BALL):
            o=K.lathe('ball'+n,[(0,-R)]+pr+[(0,R)],K.mat('ball'+n,c,rough=.20 if i else .3,metal=i,coat=0 if i else .4),(0,0,0),64)
            for f in TT: o.location=ball(shot,i,f); o.keyframe_insert('location',frame=f)
        return
    tin=K.mat('pail',(.03,.28,.55),rough=.3,coat=.5); p=K.lathe('pail',[(0,-HK/2),(RK-.05,-HK/2),(RK-.04,-HK/2+.01),(RK,HK/2-.02),(RK+.018,HK/2-.01),(RK+.010,HK/2),(RK-.016,HK/2-.01),(RK-.056,-HK/2+.03),(0,-HK/2+.03)],tin,(0,0,0),72); p.rotation_mode='XYZ'
    for f in TT: c,t=bucket(f); p.location=c; p.rotation_euler=(0,t,0); p.keyframe_insert('location',frame=f); p.keyframe_insert('rotation_euler',frame=f)
    # the stream: a bent rope of oil from the lip to the surface, its front falls, its tail follows
    n,m=26,14; F=[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(n-1) for j in range(m)]+[tuple(range(m))[::-1],tuple(range((n-1)*m,n*m))]; fr=[]; A,Z=T0+12,T1+2
    for f in TT:
        l=lip(f)+np.array([0,0,-.02]); s=Z_[3]+OILH('O',f)-.01; H=max(.05,l[2]-s); tf=math.sqrt(2*H/G2); vx=(LX-l[0])/tf; a=max(0,f-Z); b=min(tf,f-A); ok=b>a+.3; t=np.linspace(a,b,n) if ok else np.linspace(0,.01,n); V=[]
        for u in t:
            r=(.060*(1-sm(T1-26,T1+2,f)*.6))*(1+.9*u)**-.28; r*=1 if ok else .001; c=l+np.array([vx*u,0,-.5*G2*u*u]) if ok else np.array([0,0,-3.]); q=np.linspace(0,2*np.pi,m,endpoint=False); V.append(c+np.c_[r*np.cos(q),r*np.sin(q),0*q])
        fr.append(np.concatenate(V))
    o=K.mesh('stream',fr[0],F,M['oil']); K.anim(o,fr); o.visible_shadow=False
def faces(G,shot):
    face,b=G['face'],G['blink']; w=lambda *a:list(a); N=NS[shot]
    if shot=='O':
        face('Bob',dict(mouthPress=w((1,.3),(30,.6),(T1,.5),(T1+20,.0)),mouthSmile=w((T1,.1),(T1+30,.9),(N,1.)),browInnerUp=w((1,.2),(T1+30,.6)),eyeBlink=b([24,70,118,160]))); face('Luna',dict(mouthSmile=w((1,.3),(60,.5),(T1+20,.9)),browInnerUp=w((1,.3),(50,.8)),jawOpen=w((30,.0),(60,.25),(110,.05)),eyeBlink=b([36,92,146])))
    elif shot=='G':
        r0,r1=REL
        face('Luna',dict(browInnerUp=w((1,.3),(r0+16,1.),(N,.6)),eyeWide=w((r0,.1),(r0+20,1.),(r0+60,.5),(N,.3)),jawOpen=w((r0,.0),(r0+22,.5),(r0+64,.15),(N,.1)),mouthSmile=w((1,.4),(r0+20,.2),(r0+56,.9),(N,.9)),eyeBlink=b([16,72,128,176,222])))
        face('Bob',dict(browInnerUp=w((r0+6,.2),(r0+26,1.),(r1-6,.4),(r1+20,.3),(r1+44,1.)),eyeWide=w((r0+6,.1),(r0+26,.9),(r1-10,.2)),jawOpen=w((r0+6,.0),(r0+26,.4),(r1-16,.05),(r1+24,.0),(r1+44,.4),(N,.1)),mouthSmile=w((r0+50,.0),(r1-10,.6),(r1+20,.2),(N,.5)),eyeBlink=b([20,82,140,198])))
    else:
        face('Bob',dict(eyeWide=w((1,.2),(30,.7),(110,.4)),browInnerUp=w((1,.3),(40,.9),(N,.9)),mouthFunnel=w((20,.0),(44,.45),(104,.3),(116,.0)),jawOpen=w((108,.05),(124,.35),(N,.15)),mouthSmile=w((104,.1),(128,1.),(N,1.)),eyeBlink=b([22,76,116]))); face('Luna',dict(mouthSmile=w((1,.5),(60,.9),(N,1.)),eyeBlink=b([40,88,132])))
if __name__=='__main__': print('floors',Z_.round(2),'enter',ENTER,'red',SO[0,::20].round(2),'steel',SO[1,REL[1]::12].round(2),'lip',lip(60).round(2),'rim',HG)
