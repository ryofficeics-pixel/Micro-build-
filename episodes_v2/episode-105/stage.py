"""Ep 105: Luna's and Bob's dolls ride a cart down a ramp into a stop. Luna's doll wears a belt and stays; Bob's has none, keeps going and lands on a cushion. Then both wear belts: both stay.
Scenes: N (Bob's doll has no belt), B (two belts). Cart and doll are worked out at four times their size, then made smaller by Q. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; N=200; NS=dict(N=175,B=165); UP=np.array([0,0,1.]); Q=.25; TZ=.72; SLOW=5.; G=245.; REL=44; RWH=.24; CL=2.05; DK=.62; XSTOP=.55      # wheel radius; cart length; deck height; front of the cart when it meets the stop
H1=.90; XR0,XR1=-4.45,-2.55      # ramp: height, from, to (place of the cart's middle)
PW,PH,HR=.40,.60,.205; CUS=(XSTOP+.62,XSTOP+3.05,.42)      # peg: body width, height, head; cushion x from, to, height
def ramp(x): u=min(1,max(0,(XR1-x)/(XR1-XR0))); return H1*(u*u*(2-u)) , -H1*(4*u-3*u*u)/(XR1-XR0)*(x<XR1)
def boxes(xf): return [(-9.,xf,-9.,DK,3e6,.22),(XSTOP,XSTOP+.40,-9.,.50,3e6,.3),(CUS[0],CUS[1],-9.,CUS[2],1.2e5,.75),(-9.,9.,-9.,0.,3e6,.3)]
def hull():      # outline points beside the peg's middle (z from its foot)
    P=[(x,0) for x in np.linspace(-PW/2,PW/2,13)]+[(s*(PW/2-.045*(z/PH)**2),z) for s in(-1,1) for z in np.linspace(.06,PH,8)]; c=PH+HR*.80; return np.array(P+[(HR*math.cos(a),c+HR*math.sin(a)) for a in np.linspace(-.9,math.pi+.9,18)])
def solve():
    H=hull(); cm=np.array([0,.42]); L=H-cm; M=5.; I=M*.085; s=XR0; v=0.; xc=XR0; O=[]; sub=160; dt=1/30/SLOW/sub; off=.52; x=np.array([0.,0.]); u=np.zeros(2); th=om=0.; free=False; hit=None; lean=lv=0.; vmax=0.; near=9.
    for f in range(-39,N+6):
        zc,sl=ramp(xc); a=math.atan(sl)
        if not free: x=np.array([xc+off*math.cos(a)-(DK+cm[1])*math.sin(a),zc+(DK+cm[1])*math.cos(a)+off*math.sin(a)]); th=a
        O.append((xc,zc,a,x[0],x[1],th,lean))
        if f<REL: continue
        for _ in range(sub):
            xf=xc+CL/2; ac=0.
            if xc<XR1+.02 and v>=0: sl=ramp(xc)[1]; ac=-G*sl/(1+sl*sl)/1.12
            d=xf-XSTOP
            if d>0: ac=-(16000.*d+(150. if v>0 else 900.)*v); hit=hit or f
            elif xc>XR1: ac=-7.*np.sign(v) if abs(v)>.01 else 0.
            v+=ac*dt; xc+=v*dt; vmax=max(vmax,v)
            lv+=(-ac*.55-900*lean-26*lv)*dt; lean+=lv*dt
            if not free and xc>-1.60: free=True; x=np.array([xc+off,DK+cm[1]]); u=np.array([v,0.]); th=om=0.
            if free:
                F=np.array([0,-G*M]); T=0.; c,s_=math.cos(th),math.sin(th); W=x+np.c_[L[:,0]*c-L[:,1]*s_,L[:,0]*s_+L[:,1]*c]
                for x0,x1,z0,z1,k,mu in boxes(xf):
                    q=(W[:,0]>x0)&(W[:,0]<x1)&(W[:,1]<z1)
                    if not q.any(): continue
                    for w in W[q]:
                        p=(z1-w[1],w[0]-x0,x1-w[0]); j=int(np.argmin(p)); n=((0,1),(-1,0),(1,0))[j]; n=np.array(n,float); r=w-x; vp=u+om*np.array([-r[1],r[0]])-(np.array([v,0]) if x0==-9. and z1==DK else 0); vn=vp@n; kk=k/4; fn=max(0,kk*p[j]-(.9 if k>1e6 else .55)*2*math.sqrt(kk*M/4)*vn); t=vp-vn*n; ft=-mu*fn*t/(np.linalg.norm(t)+.4); f_=fn*n+ft; F+=f_; T+=r[0]*f_[1]-r[1]*f_[0]
                u=u+F/M*dt; om+=T/I*dt; om*=1-.6*dt; x=x+u*dt; th+=om*dt
    return np.array(O),hit,vmax
CM=.42; SO,HIT,VM=solve(); at=lambda f:SO[int(min(max(0,f+39),len(SO)-1))]; ROOT=np.array([0,0,TZ])
POST=np.array([(XR0-.80)*Q,0,TZ+(H1+DK+.72)*Q])      # top of the cart's rear post before the start
def start(f,Sm): o=sm(REL-2,REL+5,f); return {'r':(POST+np.array([-.030-.09*o,.030,.0+.03*o]),(.15,-.93,.25),(1,0,-.1),1-sm(REL+8,REL+32,f))}
def ohno(f,Sm): w=sm(HIT+4,HIT+18,f); return {s:(Sm+np.array([k*.185,-.075,.265]),(-k*.25,.35,.9),(-k,.05,-.1),w) for s,k in(('l',1),('r',-1))}
def hooray(f,Sm): w=sm(HIT+14,HIT+34,f); b=.02*math.sin((f-HIT)*.45); return {s:(Sm+np.array([k*.30,-.14,.32+b]),(k*.1,0,1.),(-k*.3,-.95,0),w) for s,k in(('l',1),('r',-1))}
f0=lambda f,x,y:(0.,UP)
yw=lambda K_,a:(lambda f:(K_(f)[0]+a,)+tuple(K_(f)[1:]))      # the clips look 35 degrees aside: turn the head back
luna=lambda **q:dict(dict(clip='scare2',start=lambda i:150+max(0,i)*.23,floor=f0,neck=.4,curl=(40,52,40),x=-1.06,y=.41,stand=(-1.06,.41),aim=-84,hold=start,lift=-3),**q)
bob=lambda **q:dict(dict(clip='shrug2',start=lambda i:12+max(0,i)*.27,floor=f0,neck=.4,curl=(16,22,16),x=.56,y=.44,stand=(.56,.44),aim=-100),**q)
TAKES=dict(
 N=dict(N=NS['N'],cast=dict(Luna=luna(keys=lambda f:(60*sm(85,145,f)-20*(1-sm(REL,REL+14,f))+34*sm(REL+4,HIT,f),-6-5*sm(REL,HIT,f)+5*sm(HIT+20,HIT+40,f),0)),Bob=bob(hold=ohno,keys=lambda f:(-30+38*sm(REL+12,HIT+22,f),-14+4*sm(60,100,f)-6*sm(HIT,HIT+14,f)+20*sm(HIT+18,HIT+34,f),0)))),
 B=dict(N=NS['B'],cast=dict(Luna=luna(keys=lambda f:(60*sm(85,145,f)-20*(1-sm(REL,REL+14,f))+34*sm(REL+4,HIT,f),-6-5*sm(REL,HIT,f)+8*sm(HIT+20,HIT+40,f),0)),Bob=bob(hold=hooray,curl=(54,68,54),keys=lambda f:(-30+18*sm(REL+12,HIT,f)-8*sm(HIT+30,HIT+46,f),-14+4*sm(60,100,f)+12*sm(HIT+16,HIT+32,f),0)))))
for T_ in TAKES.values():
    for c in T_['cast'].values(): c['keys']=yw(c['keys'],33)
bn=((-1.2,-6.4,4.2),(-.2,-.2,1.5),300)
SHOTS={s:dict(N=NS[s],who=['Bob','Luna'],bounce=bn) for s in TAKES}
def set_(G_):
    K=Kit(G_); shot=G_['shot']; K.park(); root=K.bpy.data.objects.new('mroot',None); K.col.objects.link(root); root.location=tuple(ROOT); root.scale=(Q,Q,Q); had=set(K.bpy.data.objects); TT=range(K.F0,K.F0+K.T); wl=K.wood('dollw',(.66,.45,.25),(.88,.68,.44),axis=2,rough=.42); wx=K.wood('dstand',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); wd=K.wood('postw',(.18,.09,.04),(.38,.21,.10),axis=0,rough=.45); st=K.mat('steel',(.75,.75,.77),rough=.14,metal=1); rd=K.mat('redm',(.55,.57,.60),rough=.28,metal=.6,coat=.4); bl=K.mat('bluem',(.03,.15,.55),rough=.35,coat=.4); ye=K.mat('yell',(.90,.50,.03),rough=.35,coat=.4); ru=K.mat('rubber',(.02,.02,.022),rough=.6); cu=K.mat('cushion',(.55,.60,.68),rough=.95,sss=.2,sssr=(.05,.05,.05),bump=(110.,.2)); bt=K.mat('belt',(.70,.04,.02),rough=.6); gn=K.mat('greenm',(.05,.34,.08),rough=.35,coat=.4); ht=K.mat('hatw',(.90,.89,.86),rough=.3,coat=.4); bk=K.mat('ink',(.02,.02,.022),rough=.35)
    n=60; xs=np.linspace(XR0-1.25,XR1+.02,n); V=[]
    for x in xs:
        z=(ramp(x)[0] if x>XR0 else H1)+.012; V+=[(x,-.62,z),(x,.62,z),(x,.62,.0),(x,-.62,.0)]
    K.mesh('ramp',V,[(4*i+j,4*i+4+j,4*i+4+(j+1)%4,4*i+(j+1)%4) for i in range(n-1) for j in range(4)]+[(3,2,1,0),tuple(4*(n-1)+j for j in range(4))],wx,False)
    K.box('stop',(.36,1.3,.50),(XSTOP+.22,0,.25),wd,.03); K.box('pad',(.05,1.1,.30),(XSTOP+.02,0,.30),ru,.012)
    def at_(o,f,x,z,a): o.location=(x,o.location.y,z); o.rotation_euler=(o.rotation_euler.x,-a,o.rotation_euler.z); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
    # cart, built with its middle above x = 0, z = 0 on the ground
    dk=K.box('deck',(CL,1.0,.16),(0,0,0),rd,.035); [setattr(v,'co',v.co+K.V((0,0,DK-.08))) for v in dk.data.vertices]; cart=[dk]
    for x in(-.62,.62):
        a_=K.box(f'axb{x}',(.12,.86,.14),(0,0,0),wd,.015); [setattr(v,'co',v.co+K.V((x,0,DK-.23))) for v in a_.data.vertices]; cart.append(a_)
    wh=[]
    for x in(-.62,.62):
        for s in(-1,1):
            w=K.cyl(f'wh{x}{s}',RWH,.12,(0,s*.52,0),ye,(math.pi/2,0,0),.025,n=64); h=K.cyl(f'hb{x}{s}',.05,.03,(0,s*.59,0),st,(math.pi/2,0,0),.008); p=[K.cyl(f'dot{x}{s}{k}',.026,.012,(0,s*.583,0),bk,(math.pi/2,0,0),.003) for k in range(3)]; wh.append((x,s,w,h,p))
    # peg people: body turned, round head, face forward (+x)
    def peg(nm,m,hm):
        k=20; z=np.linspace(0,PH,k); b=K.lathe('body'+nm,tight([(0,0)]+[(PW/2-.045*(q/PH)**2,q) for q in z]+[(PW/2-.075,PH+.02),(0,PH+.02)]),m,(0,0,0),64); c=PH+HR*.80; h=K.lathe('head'+nm,[(HR*math.cos(a),c+HR*math.sin(a)) for a in np.linspace(-math.pi/2,math.pi/2,40)],wl,(0,0,0),64); o=[b,h]
        for s in(-1,1): e=K.lathe(f'eye{nm}{s}',[(.021*math.cos(a),.021*math.sin(a)) for a in np.linspace(-1.57,1.57,12)],bk,(0,0,0),16); d=np.array([math.cos(.36)*math.cos(.1),s*math.sin(.36),math.sin(.1)])*HR*.985; [setattr(v,'co',v.co+K.V((d[0],d[1],c+d[2]))) for v in e.data.vertices]; o.append(e)
        q=HR*1.10; o.append(K.lathe('hat'+nm,[(0,c+q*.98)]+[(q*math.sin(a),c+q*.98*math.cos(a)) for a in np.linspace(.12,1.33,18)]+[(q*1.24,c+q*.19),(q*1.25,c+q*.15),(q*1.20,c+q*.13),(q*.93,c+q*.16)],hm,(0,0,0),64))
        for q in o: [setattr(v,'co',v.co-K.V((0,0,CM))) for v in q.data.vertices]
        return o
    A=peg('A',gn,ye); B=peg('B',bl,ht); bp=K.box('bpost',(.07,.62,.92),(0,0,0),wd,.015); [setattr(v,'co',v.co+K.V((-.80,0,DK+.44))) for v in bp.data.vertices]; cart.append(bp)
    # belt round the peg behind: from the post, round its front, back to the post
    r=PW/2+.006; a=np.linspace(-math.pi/2,math.pi/2,28); lp=[(-.80+.03,-.215,0)]+[(-.52+r*math.cos(q),r*math.sin(q),0) for q in a]+[(-.80+.03,.215,0)]; V=[]
    for k_,(x,y,_) in enumerate(lp): nx,ny=(math.cos(a[min(max(k_-1,0),27)]),math.sin(a[min(max(k_-1,0),27)])); V+=[(x,y,DK+.34),(x,y,DK+.46),(x+.014*nx,y+.014*ny,DK+.46),(x+.014*nx,y+.014*ny,DK+.34)]
    m=len(lp); V0=list(V); be=K.mesh('belt',V,[(4*i+j,4*i+4+j,4*i+4+(j+1)%4,4*i+(j+1)%4) for i in range(m-1) for j in range(4)]+[(3,2,1,0),tuple(4*(m-1)+j for j in range(4))],bt); cart.append(be); sh=1.04; extra=[K.mesh('belt2',[(x+sh,y,z) for x,y,z in V],[tuple(q.vertices) for q in be.data.polygons],bt)]; b2=K.box('bpost2',(.07,.62,.92),(0,0,0),wd,.015); [setattr(v,'co',v.co+K.V((-.80+sh,0,DK+.44))) for v in b2.data.vertices]; extra.append(b2)
    def lean_(f): return min(.14,max(-.10,at(f)[6]))
    def snug(f,dx):      # the arc round the front leans with the rider; the two ends stay on the post, so the straps between them stretch
        L=lean_(f); c,s_=math.cos(L),math.sin(L); return [(x+dx,y,z) if k//4 in(0,m-1) else (-.52+dx+(x+.52)*c+(z-DK)*s_,y,DK+(z-DK)*c-(x+.52)*s_) for k,(x,y,z) in enumerate(V0)]
    K.anim(be,[snug(f,0.) for f in TT]); K.anim(extra[0],[snug(f,sh) for f in TT])
    n1,n2=40,26; land=next(f for f in range(HIT,N) if at(f)[4]<CUS[2]+.32); px,pz=at(NS['N']-1)[3],0; fr=[]; X=np.linspace(CUS[0],CUS[1],n1); Y=np.linspace(-.75,.75,n2)
    for f in TT:      # cushion: plump, with a dent under the one who landed
        q=sm(land-3,land+3,f)*(shot=='N'); V=[]
        for x in X:
            for y in Y:
                e=max(abs((x-(CUS[0]+CUS[1])/2)/((CUS[1]-CUS[0])/2)),0); g=abs(y)/.75; ed=max(0,1-e**5)**.4*max(0,1-g**5)**.4; h=(CUS[2]+.03)*(.42+.58*ed)-.045*q*math.exp(-((x-px)/.55)**2-(y/.30)**2); V.append((x,y,h))
        V+=[(x,y,.02) for x in X for y in Y]; fr.append(np.array(V))
    o0=n1*n2; F=[(i*n2+j,(i+1)*n2+j,(i+1)*n2+j+1,i*n2+j+1) for i in range(n1-1) for j in range(n2-1)]; ed=[i*n2 for i in range(n1)]+[(n1-1)*n2+j for j in range(1,n2)]+[i*n2+n2-1 for i in range(n1-2,-1,-1)]+[j for j in range(n2-2,0,-1)]; F+=[(ed[(i+1)%len(ed)],ed[i],ed[i]+o0,ed[(i+1)%len(ed)]+o0) for i in range(len(ed))]
    c_=K.mesh('cushion',fr[0],F,cu); K.anim(c_,fr)
    for f in TT:
        xc,zc,a_,x,z,th,le=at(f); c,s_=math.cos(a_),math.sin(a_); zz=zc+.012 if xc<XR1 else zc
        for o in cart: at_(o,f,xc,zz,a_)
        for o in extra: at_(o,f,xc,zz-(9. if shot=='N' else 0),a_)
        for wx_,s,w,h,p in wh:
            X0=xc+wx_*c-RWH*s_; Z0=zz+wx_*s_+RWH*c; at_(w,f,X0,Z0,0); at_(h,f,X0,Z0,0)
            for k_,o in enumerate(p): ph=-xc/RWH+k_*2.094; at_(o,f,X0+.14*math.cos(ph),Z0+.14*math.sin(ph),0)
        t=a_-min(.14,max(-.10,le)); bz=DK
        for Qq,bx in((B,-.52),(A,.52)):
            X0=xc+bx*c-bz*s_; Z0=zz+bx*s_+bz*c; loose=Qq is A and shot=='N'
            for o in Qq: at_(o,f,*((x,z+zz-zc,th) if loose and x<xc+.6 else (x,z,th) if loose else (X0-CM*math.sin(t),Z0+CM*math.cos(t),t)))
    x0,x1=(XR0-1.35)*Q,(CUS[1]+.25)*Q; D=.21; tp=K.wood('tablew',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); tl=K.wood('tablel',(.45,.27,.13),(.70,.48,.27),axis=2,rough=.5)
    tb=[K.box('tab',(x1-x0,2*D,.045),((x0+x1)/2,0,TZ-.0225),tp,.006),K.box('apron',(x1-x0-.10,.025,.07),((x0+x1)/2,-D+.04,TZ-.08),tp,.004)]+[K.box(f'leg{sx}{sy}',(.05,.05,TZ-.045),((x0+.07) if sx<0 else (x1-.07),sy*(D-.04),(TZ-.045)/2),tl,.006) for sx in(-1,1) for sy in(-1,1)]
    for o in set(K.bpy.data.objects)-had-set(tb):
        if o.parent is None: o.parent=root
def faces(G_,shot):
    face,b=G_['face'],G_['blink']; w=lambda *a:list(a); N=NS[shot]; h=int(HIT)
    face('Luna',dict(mouthSmile=w((1,.4),(h-4,.5),(h+6,.1 if shot=='N' else .7),(h+40,.5 if shot=='N' else 1.),(N,.6 if shot=='N' else 1.)),eyeWide=w((h-4,.0),(h+6,.8),(h+36,.2)),browInnerUp=w((h-4,.1),(h+8,.8),(N,.5)),jawOpen=w((h-4,.0),(h+6,.4),(h+40,.15),(N,.2)),eyeBlink=b([26,64,h+18,h+54])))
    if shot=='N': face('Bob',dict(mouthSmile=w((1,.6),(h-6,.7),(h+4,.0)),eyeWide=w((h-2,.1),(h+6,1.),(h+50,.5)),jawOpen=w((h-2,.1),(h+8,.8),(h+50,.4),(N,.3)),browInnerUp=w((h-2,.1),(h+8,1.),(N,1.)),mouthFrown=w((h+10,.0),(h+40,.6)),eyeBlink=b([20,60,h+26,h+66])))
    else: face('Bob',dict(mouthPress=w((1,.3),(h-4,.8),(h+4,.0)),browInnerUp=w((1,.5),(h-4,.9),(N,.6)),eyeWide=w((h-10,.2),(h+4,.7),(h+30,.1)),mouthSmile=w((h,.0),(h+18,1.),(N,1.)),jawOpen=w((h,.0),(h+18,.5),(N,.35)),eyeBlink=b([20,58,h+22,h+60])))
if __name__=='__main__': print('hit',HIT,'speed',round(VM,1),'post',POST.round(2)); print([(f,)+tuple((at(f)[[0,3,4]]*Q).round(2))+(round(math.degrees(at(f)[5])),) for f in range(40,175,8)])
