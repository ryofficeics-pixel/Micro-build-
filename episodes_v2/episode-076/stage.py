"""Ep 76: a toy car rolls down a ramp at another one. Both carry magnets with like poles facing, so they never touch: the push goes through the gap, and the second car bounces off a third magnet the same way. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch
BOOKS=[]; DESK_Z=0.; TOP=0.; N=300; REL=34; SLOW=6.; H=.52; X0,XR=-3.15,-1.35; XE=2.75; LC=.86; HB=.16; RWH=.13; B0=.22; X2=.30      # ramp height, its ends; face of the end magnet; car length (magnet face to magnet face); wheels; base; place of car 2
MC,MM,MU=.022,.20,.010; KF=3*4e-7*math.pi*MM**2/(2*math.pi)/.04**5/MC      # car kg, magnet A m2, rolling drag; push = KF/d^4 in units/s^2, d between magnet middles
hz=lambda x:H*(1-sm(X0+.25,XR,x)); sl=lambda x:(hz(x+.01)-hz(x-.01))/.02; G=245.; MT=.10      # half the thickness of a magnet added on both sides
def solve():
    xa,xb=X0+.62,X2; va=vb=0.; O=[]; gm=9.; sub=400; dt=1/30/SLOW/sub
    for f in range(-39,N+6):
        O.append((xa,xb,xb-xa-LC,XE-xb-LC/2))
        if f<REL: continue
        for _ in range(sub):
            d=xb-xa-LC+MT; e=XE-(xb+LC/2)+MT; p=KF/d**4; q=KF/e**4; s=sl(xa); a=(-G*s/math.sqrt(1+s*s)-MU*G*np.sign(va)*(abs(va)>1e-3)-p/1.)/math.sqrt(1+s*s); b=p-q; b=0. if abs(vb)<1e-3 and abs(b)<MU*G else b-MU*G*np.sign(vb); va+=a*dt; vb+=b*dt; xa+=va*dt; xb+=vb*dt
    return O
SO=solve(); gaps=np.array(SO); HITS=[f-39 for f in range(40,len(SO)-1) for c in(2,3) if gaps[f,c]<gaps[f-1,c] and gaps[f,c]<=gaps[f+1,c] and gaps[f,c]<.8]
who=dict(Bob=('ep005:K',(-1.65,-1.95,0,-50),0),Luna=('ep009:U',(1.75,-1.95,0,-145),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(GG):
    K=Kit(GG); K.park(); TT=range(K.F0,K.F0+K.T); s=lambda f:SO[min(max(0,f+39),len(SO)-1)]; tr=K.wood('track',(.50,.31,.15),(.74,.52,.30),axis=0,rough=.45); wd=K.wood('stand',(.45,.27,.13),(.70,.48,.27),axis=2,rough=.5); ra=K.mat('carred',(.74,.05,.03),rough=.3,coat=.5); bl=K.mat('caryellow',(.90,.56,.05),rough=.3,coat=.5); st=K.mat('steel',(.75,.75,.77),rough=.2,metal=1); wh=K.mat('wheel',(.06,.06,.065),rough=.45); nR=K.mat('north',(.80,.03,.03),rough=.3,coat=.4); nB=K.mat('south',(.03,.16,.62),rough=.3,coat=.4)
    # track: a board bent up at the left, with two low rails
    xs=np.linspace(X0-.12,XE+.42,140); zs=np.array([float(hz(max(x,X0))) for x in xs])+B0
    def strip(nm,y0,y1,t0,t1,m):
        V=[]; [V.extend([(x,y0,z+t0),(x,y1,z+t0),(x,y1,z+t1),(x,y0,z+t1)]) for x,z in zip(xs,zs)]; n=len(xs); return K.mesh(nm,V,[(4*i+j,4*i+(j+1)%4,4*i+4+(j+1)%4,4*i+4+j) for i in range(n-1) for j in range(4)]+[(3,2,1,0),(4*n-4,4*n-3,4*n-2,4*n-1)],m,False)
    strip('board',-.42,.42,-.11,0,tr); strip('railf',-.42,-.36,0,.055,tr); strip('railb',.36,.42,0,.055,tr)
    for x in(-2.9,-1.2,.8,2.7): z=float(hz(x))+B0-.10; K.box(f'leg{x}',(.16,.72,z),(x,0,z/2),wd,.02)
    # end stop with its magnet
    zc=B0+RWH+HB; K.box('stop',(.26,.70,.80),(XE+.20,0,B0+.40),wd,.03); M=[('stopm',XE+.03,nB)]; o=K.cyl('stopmag',.16,.10,(XE+.05,0,zc),st,(0,math.pi/2,0)); K.cyl('stopface',.161,.018,(XE-.004,0,zc),nB,(0,math.pi/2,0))
    for nm,m,c in(('a',ra,0),('b',bl,1)):
        P=[(K.box(nm+'body',(LC-.24,.50,.22),(0,0,0),m,.05),(0,0,zc-B0)),(K.box(nm+'cab',(.30,.42,.24),(0,0,0),m,.06),(-.08 if c==0 else .0,0,zc-B0+.20)),(K.cyl(nm+'chim',.05,.22,(0,0,0),st),(.17 if c==0 else -.22,0,zc-B0+.21))]
        for d,fc in((-1,nB),(1,nR)) if c==0 else ((-1,nR),(1,nB)):
            for q,(r,h,off,mt) in enumerate(((.16,.10,LC/2-.055,st),(.161,.018,LC/2-.004,fc))): o=K.cyl(f'{nm}m{d}{q}',r,h,(0,0,0),mt); P.append((o,(d*off,0,zc-B0)))
        W=[(K.cyl(f'{nm}w{i}',RWH,.07,(0,0,0),wh),(x,y,RWH)) for i,(x,y) in enumerate((x,y) for x in(-.22,.22) for y in(-.29,.29))]; pin=[(K.box(f'{nm}s{i}',(.17,.075,.03),(0,0,0),st,.004),w) for i,(_,w) in enumerate(W)]
        import mathutils as mu
        for f in TT:
            x=s(f)[c]; z1,z2=float(hz(x-.22)),float(hz(x+.22)); th=math.atan2(z2-z1,.44); base=mu.Matrix.Translation((x,0,(z1+z2)/2+B0))@mu.Matrix.Rotation(-th,4,'Y')
            for o,off in P: MM_=base@mu.Matrix.Translation(off)@(mu.Matrix.Rotation(math.pi/2,4,'Y') if 'm' in o.name[1:3] and o.name[1]=='m' else mu.Matrix()); o.rotation_mode='QUATERNION'; o.location=MM_.to_translation(); o.rotation_quaternion=MM_.to_quaternion(); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_quaternion',frame=f)
            for L,ax in((W,1),(pin,0)):
                for o,off in L: MM_=base@mu.Matrix.Translation(off)@mu.Matrix.Rotation(x/RWH,4,'Y')@(mu.Matrix.Rotation(math.pi/2,4,'X') if ax else mu.Matrix()); o.rotation_mode='QUATERNION'; o.location=MM_.to_translation(); o.rotation_quaternion=MM_.to_quaternion(); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_quaternion',frame=f)
def faces(G_,shot): watch(G_,HITS[0],True)
if __name__=='__main__':
    print('closest approaches at',HITS,'gaps',[round(float(min(gaps[h+39,2:])),2) for h in HITS])
    for f in range(30,300,18): print(f,np.round(SO[f+39],2))
