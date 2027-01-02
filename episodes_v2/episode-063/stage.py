"""Ep 63: Bob wants his peeled egg in the bottle and presses on it with both hands: it is too fat. Luna sweeps ice off her platform into the bowl around the bottle. The hot, damp air inside cools, presses less, and the air outside pushes the egg through the neck, out from under Bob's hands.
Scenes: P (Bob presses), I (Luna sweeps ice), E (the egg goes in). 2 times slower than life. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,idle,smooth as sm,glassware,liquid,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; UP=np.array([0,0,1.]); NS=dict(P=150,I=150,E=250); N=NS['E']; SLOW=2.; EA,EB=.70,.565; RN,ZN0,ZL=.485,3.55,4.75; RB,FL=1.30,.26; WL=.62; DF=.14      # egg half length and width; neck; bottle; water in the bowl
RD,HD=2.25,.95; ZP=4.32; G2=9.81/.04/(30*SLOW)**2      # bowl; height of the two platforms; fall per frame^2
def rin(z):
    """inside radius of the bottle at height z above the desk; the lip is rounded"""
    z=np.asarray(z,float); lip=RN+.16*np.clip((z-(ZL-.16))/.16,0,1)**2; sh=RN+(RB-RN)*(.5+.5*np.cos(np.pi*np.clip((z-2.35)/(ZN0-2.35),0,1))); return np.where(z>ZL,9.,np.where(z>ZN0,lip,np.where(z>2.35,sh,RB)))
s_=np.linspace(-1,1,121); PR=EB*np.sqrt(np.clip(1-s_**2,0,1))*(1+.13*s_)      # egg outline, thin end down
def squeeze(z):
    """egg with its middle at z: outline inside the bottle, keeping its volume by growing longer"""
    ax=1.
    for _ in range(6): Z=z+s_*EA*ax; r=np.minimum(PR,rin(Z)-.004); ax=.5*ax+.5*min(1.6,ax*(PR**2).sum()/(r**2).sum()/ax)
    return Z,r,ax
KE,MU,CV=5.2e6,.30,900.; AN=math.pi*(RN*4)**2; MG=60*981.      # stiffness of the white (g, cm, s), rubbing, damping
def forces(z): Z=z+s_*EA; d=np.maximum(0,PR-(rin(Z)))*4; ds=(s_[1]-s_[0])*EA*4; return .5*KE*(d**2).sum()*ds,KE*d.sum()*ds
def solve(tau=4.2,n=N+45,sub=60):
    zs=np.linspace(3.,6.,1201); U,Nn=np.array([forces(z) for z in zs]).T; dU=np.gradient(U,zs*4); z=ZL+.60; v=0.; dt=1/30/SLOW/sub; O=[]; T0,TC=358.,276.; st=0; V0=math.pi*(RB*4)**2*9.; b=0; th=0.; om=0.; pg=[]
    for f in range(-39,n-39):
        O.append((z,th)); t=max(0,(f-6)/30/SLOW); T=TC+(T0-TC)*math.exp(-t/tau); es=lambda T:611.2*math.exp(17.67*(T-273.15)/(T-29.65)); q=.45; Pi=(101325-q*es(T0))*T/T0+min(q*es(T0)*T/T0,es(T)); dP=max(0,101325-Pi)*10; pg.append(dP/1e4)      # dry air shrinks, vapour turns to water
        for _ in range(sub):
            if st==0:
                g=np.interp(z,zs,dU); nn=np.interp(z,zs,Nn); F=-dP*AN-MG-g; fr=MU*nn+CV*12*abs(v); drive=F
                if abs(v)<.02 and abs(drive)<MU*nn+(2.0e4 if f<6 else 0): v=0
                else: s=np.sign(v) if abs(v)>.02 else np.sign(drive); v+=(F-s*MU*nn-CV*min(40,1+nn/2e4)*v)/60*dt
                z+=v*dt/4
                if z<ZN0-EA*.8: st=1
            else:
                lo=FL+EA+(EB-EA)*math.sin(min(th,math.pi/2))**2; v-=981*dt; z+=v*dt/4
                if z<lo:
                    z=lo; v=-.32*v if v<-30 else 0; b+=1
                    if b==1: om=1.2
                    om+=(6.*math.sin(min(th,math.pi/2)+.12)*math.cos(min(th,math.pi/2))*10-2.2*om)*dt if v==0 else 0
                th=min(th+om*dt,math.pi/2+.0); om*=(0 if th>=math.pi/2 else 1)
    return np.array(O),np.array(pg)
SO,PG=solve(); POP=int(np.argmax(SO[:,0]<ZN0))-39; at=lambda f:SO[min(max(0,int(f)+39),len(SO)-1)]; Z0E=float(at(0)[0])
fp=lambda f,x,y:(ZP,UP); XB,XL=-.94,1.28; PR_=[(14,54),(64,112)]; LETGO=POP-26
press=lambda f:max(sm(a,a+12,f)*(1-sm(b-6,b,f)) for a,b in PR_)
def top(z,k): return np.array([-.30,k*.17,z+EA*.85+.012])      # where his palms lie on the egg
def hug(shot):
    def g(f,Sm):
        if shot=='P': w=sm(2,12,f)*(1-sm(114,130,f)); z=Z0E-.018*press(f)+.05*(1-press(f))*(1-sm(8,14,f)); o=0
        else: w=1-sm(LETGO+14,LETGO+40,f); z=at(min(f,LETGO))[0]+.34*sm(LETGO,LETGO+12,f); o=.14*sm(LETGO,LETGO+12,f)
        return {s:(top(z,k)+np.array([-.10*o/.14 if o else 0,k*o,0]),(.85,-k*.25,.15 if not o else .6),(.25,0,-1),w) for s,k in(('l',1),('r',-1))}
    return g
# the broom: two strokes; head at (XS, yb), handle leans back to her
XS=1.28; ST=[(16,46),(70,100)]; LG=1.48; LH=1.46
def yb(f):
    y=.16
    for a,b in ST: y=y-.86*sm(a,b,f)+.86*sm(b+4,b+20,f)
    return y
def head(f): l=.10*max(sm(b+2,b+8,f)*(1-sm(b+14,b+21,f)) for a,b in ST); return np.array([XS,yb(f),ZP+.10+l])
rest=lambda f:(yb(f)+.70)/.86      # 1 = broom near her, 0 = pushed out
def top_hand(f): h=head(f); y=.54+.02*rest(f); return np.array([XS,y,h[2]+math.sqrt((LG-.25*rest(f))**2-(y-h[1])**2)])      # the grip slides a little, always in front of her
def stick(f): h=head(f); d=top_hand(f)-h; n=np.linalg.norm(d); return h,d/n,n
def sweep(f,Sm):
    h,v,n=stick(f); w=1.; return {'l':(h+v*(n-.13-.11*rest(f))+[0,.03,0],(-.8,-.1,.35),(.1,-.6,-.8),w),'r':(h+v*n+[0,.03,0],(.8,-.1,.35),(-.1,-.6,-.8),1-sm(100,116,f))}      # after the last stroke one hand keeps the broom
# the ice: size, x, y at the start, which stroke takes it
SZ=.32; CU=[(.96,-.10,0),(1.33,-.16,0),(1.66,-.08,0),(1.10,-.14,1),(1.50,-.10,1)]; EDGE=-.74; rn=np.random.default_rng(7); RT=rn.uniform(-.5,.5,(5,3))
def falls():
    O=[]
    for i,(x,y,st) in enumerate(CU):
        P=[]; yy=y; z=zz=ZP+SZ/2; vy=vz=0.; a=0.; b,c=0.,0.; go=0; zf=WL-.03
        for f in range(-39,NS['I']+8):
            if not go:
                n=min(yy,yb(f)-.05-SZ/2) if f>=ST[st][0]-6 else yy; vy=n-yy; yy=n
                if yy<EDGE: go=f; vy=min(vy,-.022)
            elif not b:
                vz-=G2; z+=vz; yy+=vy; a+=.085
                if z<=zf: b=f; c=min(.30,-vz*1.1); vz=0
            if not b: zz=z
            if b: t=f-b; zz=zf-c*math.sin(t*.32)*math.exp(-t/9); yy=max(yy+vy*math.exp(-t/6)*.6,-1.72 if x<1.2 else -1.52); aa=a+(round(a/(math.pi/2))*math.pi/2+.12-a)*sm(0,14,t)
            else: aa=a
            P.append((x,yy,zz,aa,b))
        O.append(P)
    return O
FA=falls(); HIT=[max(p[4] for p in P) for P in FA]
yw=lambda K_,a:(lambda f:(K_(f)[0]+a,)+tuple(K_(f)[1:]))      # the clips look 35 degrees aside: turn the head back
TAKES=dict(
 P=dict(N=NS['P'],cast=dict(Bob=dict(clip='shrug2',start=lambda i:12+max(0,i)*.3,x=XB,y=0,stand=(XB,0),aim=0,floor=fp,neck=.4,curl=(14,18,10),hold=hug('P'),lift=lambda f:-22*sm(2,14,f)-5*press(f)+24*sm(114,132,f),keys=lambda f:(-44*sm(118,136,f),12-10*sm(116,134,f),0)),
                            Luna=dict(clip='scare2',start=idle(.3),x=XL,y=.15,stand=(XL,.15),aim=184,floor=fp,neck=.4,keys=lambda f:(56*sm(70,125,f),-10+10*sm(116,136,f),0)))),
 I=dict(N=NS['I'],cast=dict(Luna=dict(clip='scare2',start=idle(.3),x=XS-.24,y=1.04,stand=(XS-.24,1.04),aim=-90,floor=fp,neck=.4,curl=(60,74,44),hold=sweep,lift=lambda f:-26*sm(.05,.75,(.16-yb(f))/.86)*(1-sm(112,130,f)),keys=lambda f:(56*sm(70,125,f)-50*sm(118,138,f),-10+14*sm(116,134,f),0)),
                            Bob=dict(clip='shrug2',start=lambda i:12+max(0,i)*.3,x=XB-.1,y=.1,stand=(XB-.1,.1),aim=-8,floor=fp,neck=.4,keys=lambda f:(0,10,0)))),
 E=dict(N=NS['E'],cast=dict(Bob=dict(clip='shrug2',start=lambda i:12+max(0,i)*.25,x=XB,y=0,stand=(XB,0),aim=0,floor=fp,neck=.4,curl=(14,18,10),hold=hug('E'),lift=lambda f:-26+18*sm(LETGO,LETGO+14,f)-9*sm(POP+14,POP+34,f)*(1-sm(178,200,f))+8*sm(178,200,f),keys=lambda f:(-46*sm(186,206,f),14+12*sm(POP+14,POP+30,f)*(1-sm(178,196,f))-8*sm(186,206,f),0)),
                            Luna=dict(clip='scare2',start=idle(.25),x=XL,y=.15,stand=(XL,.15),aim=184,floor=fp,neck=.4,lift=lambda f:-8*sm(POP,POP+20,f)*(1-sm(178,200,f)),keys=lambda f:(60*sm(85,145,f),-8-10*sm(POP,POP+20,f)+18*sm(178,200,f),0)))))
for T_ in TAKES.values():
    for c in T_['cast'].values(): c['keys']=yw(c['keys'],33)
bn=((-1.2,-6.4,8.2),(0,-.2,5.4),300)
SHOTS={s:dict(N=NS[s],who=['Bob','Luna'],bounce=bn) for s in TAKES}
def set_(G):
    K=Kit(G); shot=G['shot']; K.park(); TT=range(K.F0,K.F0+K.T)
    glassware(K,'dish',(0,0,0),RD,HD); hits=[h for h in HIT] if shot=='I' else []
    def rip(f,r,q):
        x,y=r*math.cos(q),r*math.sin(q); w=.018*math.exp(-max(0,f-POP-10)/20)*math.sin(6*r-.5*(f-POP))*(f>POP+10) if shot=='E' else 0.
        for (cx,_,_),h in zip(CU,hits):
            if f>=h: d=math.hypot(x-cx,y+1.3); w+=.030*math.exp(-(f-h)/16)*math.sin(7*d-.6*(f-h))*math.exp(-1.1*d)
        return w
    liquid(K,'water',(0,0,0),RD,HD,lambda f:WL-DF,K.mat('water',(.74,.91,.98),rough=0,trans=1,ior=1.333),wave=rip)
    # bottle: outside up, over the lip, inside down
    from scipy.interpolate import CubicSpline; L_=np.array([(.075,-.34),(.095,-.27),(.16,-.225),(.235,-.185),(.272,-.13),(.282,-.075),(.270,-.032),(.238,-.004),(.195,.005),(.140,-.010)]); u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(L_,axis=0),axis=1))]; LIP=[(RN+a,ZL+b) for a,b in CubicSpline(u,L_)(np.linspace(0,u[-1],46)[:-1])]      # a rounded bead, no sharp edge
    zz=np.concatenate([np.linspace(ZN0-1.2,ZN0,26),np.linspace(ZN0+.1,ZL-.16,6),np.linspace(ZL-.13,ZL-.01,6)]); w=.075; inn=[(float(rin(z)),z) for z in zz[::-1]]+[(RB,2.0),(RB,FL+.30),(RB-.06,FL+.12),(RB-.22,FL+.02),(.001,FL)]; out=[(.001,DF+.02),(RB-.25,DF+.02),(RB,DF+.08),(RB+w,DF+.28),(RB+w,2.0)]+[(float(rin(z))+w,z) for z in zz[:32] if z<ZL-.36]+LIP
    bo=K.lathe('bottle',tight(out+inn),K.mat('bottleglass',(.93,.985,.965),rough=0,trans=1,ior=1.47),(0,0,0)); bo.visible_shadow=False
    ic=K.mat('ice',(.84,.96,1.),rough=.24,trans=.82,ior=1.31,coat=.9,emit=((.45,.78,1.),.07))
    if shot=='I':
        for i,(x,y,st) in enumerate(CU):
            o=K.box(f'ice{i}',(SZ,SZ*.96,SZ),(0,0,0),ic,.045)
            for f in TT: q=FA[i][min(max(f+39,0),len(FA[i])-1)]; u=min(1,q[3]/1.2); o.location=q[:3]; o.rotation_euler=(q[3],.25*RT[i,1]*u,RT[i,2]*.5); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
    if shot=='E':
        r2=np.random.default_rng(5); n=9
        for i in range(n):
            a=i*2*math.pi/n+.25*r2.uniform(-1,1); s=r2.uniform(.27,.34); o=K.box(f'ice{i}',(s,s*r2.uniform(.85,1.05),s*.95),(1.82*math.cos(a),1.82*math.sin(a),WL-.03),ic,.045); b=r2.uniform(-.25,.25,2); c=r2.uniform(0,3)
            for f in TT: j=rip(f,1.8,a); o.location.z=WL-.03+j+.006*math.sin(f*.09+i); o.rotation_euler=(b[0]+.03*math.sin(f*.07+i),b[1]+j*2,c); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
    eg=K.mat('eggwhite',(.93,.91,.86),rough=.24,sss=.35,sssr=(.35,.28,.2),coat=.35); na=64; an=np.linspace(0,2*np.pi,na,endpoint=False); ca,sa=np.cos(an),np.sin(an); fr=[]
    for f in TT:
        z,th=at(f) if shot=='E' else (Z0E,0.)
        if shot=='P': z-=.018*press(f)
        Z,r,_=squeeze(z) if z>ZN0-1.2 else (z+s_*EA,PR,1.); r=np.maximum(r,.002); L=np.stack([r[:,None]*ca,r[:,None]*sa,np.repeat((Z-z)[:,None],na,1)],2).reshape(-1,3)
        if shot=='E' and f>POP: w=.05*math.exp(-(f-POP)/9)*math.cos((f-POP)*1.1); L=L*[1-w,1-w,1+2*w]
        c,s=math.cos(th),math.sin(th); fr.append(np.c_[L[:,0]*c+L[:,2]*s,L[:,1],-L[:,0]*s+L[:,2]*c]+[.35*math.sin(th),0,z])
    k=len(s_); o=K.mesh('egg',fr[0],[(i*na+j,i*na+(j+1)%na,(i+1)*na+(j+1)%na,(i+1)*na+j) for i in range(k-1) for j in range(na)],eg); K.anim(o,fr)
    # two platforms on legs, one each side of the neck
    wd=K.wood('leg',(.45,.27,.13),(.70,.48,.27),axis=2,rough=.5); wp=K.wood('plank',(.45,.27,.13),(.70,.48,.27),axis=1,rough=.5)
    for s in(-1,1):
        for i in range(5): K.box(f'plank{s}{i}',(.52,1.96,.12),(s*(1.00+.54*i),.24,ZP-.06),wp,.012)
        for j,y in enumerate((-.52,1.0)): K.box(f'leg{s}{j}',(.22,.22,ZP-.12),(s*2.95,y,(ZP-.12)/2),wd,.015); K.box(f'joist{s}{j}',(2.5,.16,.16),(s*2.10,y,ZP-.20),wd,.012)
        K.box(f'brace{s}',(.14,1.5,.14),(s*2.95,.24,1.2),wd,.012)
    if shot=='I':      # the broom
        hb=K.box('bhead',(.92,.13,.10),(0,0,0),wd,.02); br=K.box('bristle',(.88,.10,.12),(0,0,0),K.mat('bristle',(.78,.62,.30),rough=.85,bump=(90.,.6)),.01); ha=K.cyl('handle',.030,LH,(0,0,0),K.mat('handle',(.70,.06,.04),rough=.3,coat=.5))
        for f in TT:
            h,v,_=stick(f); ang=-math.acos(v[2]); hb.location=h+[0,0,.05]; br.location=h-[0,0,.04]; m=h+v*(LH/2+.06); ha.location=m; ha.rotation_euler=(ang,0,0)
            for q in(hb,br): q.keyframe_insert('location',frame=f)
            ha.keyframe_insert('location',frame=f); ha.keyframe_insert('rotation_euler',frame=f)
def faces(G,shot):
    face,b=G['face'],G['blink']; w=lambda *a:list(a); N=NS[shot]
    if shot=='P':
        face('Bob',dict(mouthPress=w((10,.1),(28,.9),(48,.9),(58,.2),(78,1.),(104,1.),(116,.1)),browDown=w((10,.1),(28,.8),(48,.8),(58,.3),(78,1.),(104,1.),(116,.0)),eyeSquint=w((12,.0),(28,.6),(54,.1),(78,.8),(104,.8),(114,.0)),jawOpen=w((108,.0),(122,.4),(N,.2)),browInnerUp=w((110,.0),(126,1.),(N,1.)),mouthFrown=w((112,.0),(130,.6),(N,.6)),eyeBlink=b([8,60,114,138]))); face('Luna',dict(mouthSmile=w((1,.3),(60,.7),(N,1.)),browInnerUp=w((60,.1),(110,.6)),eyeBlink=b([30,78,126])))
    elif shot=='I':
        face('Luna',dict(mouthSmile=w((1,.5),(50,.7),(108,1.),(N,1.)),browInnerUp=w((1,.2),(110,.6)),mouthPress=w((14,.1),(26,.5),(48,.1),(74,.5),(100,.0)),eyeBlink=b([10,56,112,136]))); face('Bob',dict(browInnerUp=w((1,.4),(50,.9)),jawOpen=w((40,.05),(56,.3),(N,.15)),eyeBlink=b([24,66,118])))
    else:
        a,p=LETGO,POP
        face('Bob',dict(browDown=w((1,.6),(a-10,.6),(a,.0)),mouthPress=w((1,.6),(a-10,.6),(a,.0)),browInnerUp=w((a-4,.0),(a+6,1.),(N,.8)),eyeWide=w((a-4,.0),(a+6,1.),(p+40,.8),(N,.4)),jawOpen=w((a-2,.0),(a+8,.6),(p+10,.8),(p+40,.4),(N,.25)),mouthSmile=w((p+20,.0),(p+60,.9),(N,1.)),eyeBlink=b([20,60,140,176,214])))
        face('Luna',dict(mouthSmile=w((1,.5),(a,.4),(p+30,1.),(N,1.)),browInnerUp=w((a,.2),(p,1.),(N,.5)),jawOpen=w((a,.0),(p+4,.5),(p+50,.2)),eyeBlink=b([34,76,150,200])))
if __name__=='__main__': print('through at',POP,'let go',LETGO,'ice lands',HIT,'rest',[tuple(np.round(P[-1][:3],2)) for P in FA],'egg top',round(Z0E+EA,2))
