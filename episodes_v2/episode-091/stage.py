"""Ep 91: Bob hangs a load on the long arm of his crane: it tips. Luna hangs three times the weight on the short arm, three times closer: level. Bob moves his load out, it tips again; Luna moves her iron out too, and the arm is level once more.
Scenes: T (it tips), W (the counterweight). Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,idle,smooth as sm,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; UP=np.array([0,0,1.]); NS=dict(T=150,W=330); SLOW=2.; G=245.; ZP=1.13; LONG,SHORT=.86,.40; HB=.038; XBB,XLL=-.54,.27; YS=.41      # the pin; arm lengths; half height of the arm; where the two stand, behind it
ML,MC,MA=100.,300.,60.; XA=.06; DROP=.20; ROPE=.24; STOP=math.radians(17)      # grams: load, iron, arm; middle of the arm's own mass; how far everything hangs below the pin; rope; how far it can tip
X0,X1=.42,.66; HK=dict(T=(16,40),W=(30,58)); OUT=(128,160); FOL=(206,240)
def load(shot,f): return X0 if shot=='T' else X0+(X1-X0)*sm(*OUT,f)      # how far out the load hangs (on the left)
bal=lambda x:(ML*x+MA*XA)/MC      # where the iron has to hang
def iron(f): return bal(X0)+(bal(X1)-bal(X0))*sm(*FOL,f)
def solve(shot):
    a=STOP if shot=='W' else -.0; w=0.; O=[]; sub=40; dt=1/30/SLOW/sub
    for f in range(-39,NS[shot]+6):
        O.append(a)
        for j in range(sub):
            t=f+j/sub; x=load(shot,t); ml=ML*(sm(HK['T'][1],HK['T'][1]+26,t) if shot=='T' else 1.); c=iron(t); mc=MC*sm(HK['W'][1],HK['W'][1]+24,t) if shot=='W' else 0.; free=MA*XA if shot=='T' else 0.      # an empty arm is level: a small block at the back does that
            I=ml*x*x+mc*c*c+MA*.20+8; T=G*((ml*x+MA*XA-mc*c-free*(1-ml/ML))*math.cos(a)-(ml+mc+MA)*DROP*math.sin(a)); w+=(T/I-w*60)*dt; a+=w*dt
            if a>STOP: a=STOP; w=-w*.2 if w>.5 else 0.
    return O
SO={s:solve(s) for s in NS}; at=lambda s,f:SO[s][int(min(max(0,f+39),len(SO[s])-1))]
rot=lambda x,z,a:(x*math.cos(a)+z*math.sin(a),-x*math.sin(a)+z*math.cos(a))      # a<0: the left end goes up
def onarm(shot,x,f,z=0.): u,v=rot(x,z,-at(shot,f)); return np.array([u,0,ZP+v])      # point on the arm, x measured to the right
def ring(shot,who,f):      # where the ring of the load / of the iron is
    if who=='load':
        p=onarm(shot,-load(shot,f),f,-HB-.02)
        if shot=='T': q=np.array([-X0,.09,ZP-.24]); u=sm(*HK['T'],f); return q*(1-u)+p*u+np.array([0,-.09*math.sin(math.pi*u),0])
        return p
    p=onarm(shot,iron(f),f,-HB-.02); q=np.array([iron(0)+.04,.09,ZP-.24]); u=sm(*HK['W'],f) if shot=='W' else 0.; return q*(1-u)+p*u+np.array([0,-.09*math.sin(math.pi*u),0])
def two(shot,who,w_):      # a hand on each side of the ring
    return lambda f,Sm: {s:(ring(shot,who,f)+np.array([k*.062,.012,-.006]),(-k*.30,-.90,.25),(-k,-.25,0),w_(f)) for s,k in(('l',1),('r',-1))}
f0=lambda f,x,y:(0.,UP)
yw=lambda K_,a:(lambda f:(K_(f)[0]+a,)+tuple(K_(f)[1:]))      # the clips look 35 degrees aside: turn the head back
bob=lambda **q:dict(dict(clip='shrug2',start=lambda i:12+max(0,i)*.28,x=XBB,y=YS,stand=(XBB,YS),aim=-90,floor=f0,neck=.4,curl=(40,52,38)),**q)
luna=lambda **q:dict(dict(clip='scare2',start=idle(.22),x=XLL,y=YS,stand=(XLL,YS),aim=-90,floor=f0,neck=.4,curl=(40,52,38)),**q)
wb=lambda f:1-sm(68,86,f); wb2=lambda f:sm(100,122,f)*(1-sm(168,186,f)); wl=lambda f:max(1-sm(82,100,f),sm(184,202,f)*(1-sm(262,282,f)))
TAKES=dict(
 T=dict(N=NS['T'],cast=dict(Bob=bob(hold=two('T','load',wb),lift=-6,keys=lambda f:(-4+22*sm(96,112,f),-8-4*sm(50,70,f)+10*sm(96,112,f),0)),Luna=luna(keys=lambda f:(56*sm(85,145,f)-38,-9+5*sm(110,130,f),0)))),
 W=dict(N=NS['W'],cast=dict(Bob=bob(start=lambda i:12+max(0,i)*.25,hold=two('W','load',wb2),lift=-6,keys=lambda f:(30-26*sm(92,108,f)+28*sm(176,194,f),-10+4*sm(60,100,f)-3*sm(150,170,f)+6*sm(250,270,f),0)),Luna=luna(square=-100,hold=two('W','iron',wl),lift=-5,keys=lambda f:(60*sm(85,145,f)-6-32*sm(96,112,f)+30*sm(184,200,f)-32*sm(268,288,f),-10-2*sm(60,80,f)+5*sm(262,282,f),0)))))
for T_ in TAKES.values():
    for c in T_['cast'].values(): c['keys']=yw(c['keys'],33)
bn=((-1.2,-6.4,4.2),(-.1,-.2,1.5),300)
SHOTS={s:dict(N=NS[s],who=['Bob','Luna'],bounce=bn) for s in TAKES}
def bars(L):      # square bars from point to point, as one mesh
    V=[];F=[]
    for p,q,w in L:
        p,q=np.array(p,float),np.array(q,float); d=q-p; d/=np.linalg.norm(d); u=np.cross(d,[0,1,0] if abs(d[1])<.9 else [1,0,0]); u/=np.linalg.norm(u); v=np.cross(d,u); n=len(V); V+=[e+w/2*(s*u+t*v) for e in(p,q) for s,t in((-1,-1),(1,-1),(1,1),(-1,1))]; F+=[tuple(n+i for i in t) for t in((3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7))]
    return np.array(V),F
def set_(G_):
    K=Kit(G_); shot=G_['shot']; K.park(); TT=range(K.F0,K.F0+K.T); ye=K.mat('crane',(.86,.50,.03),rough=.35,coat=.35); st=K.mat('steel',(.62,.63,.66),rough=.22,metal=1); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); ir=K.mat('iron',(.045,.05,.06),rough=.42,coat=.25); wx=K.wood('dstand',(.18,.09,.04),(.38,.21,.10),axis=0,rough=.45); ro_=K.mat('ropem',(.55,.42,.25),rough=.8)
    K.box('base',(.62,.50,.07),(0,0,.035),wx,.012); w=.055; zt=ZP-HB-.07; n=9; h=(zt-.02-.07)/n; L=[]; c=[(-w,-w),(w,-w),(w,w),(-w,w)]
    for sx in(-1,1):
        for sy in(-1,1): L.append(((sx*w,sy*w,.06),(sx*w,sy*w,zt),.015))
    for i in range(n):
        for j in range(4): a,b=c[j],c[(j+1)%4]; L+=[((*a,.07+i*h),(*b,.07+i*h),.009),((*(a if i%2 else b),.07+i*h),(*(b if i%2 else a),.07+(i+1)*h),.0085)]
    K.mesh('mast',*bars(L),ye,False); K.box('plate',(.20,.15,.016),(0,0,zt),st,.004); K.mesh('vee',*bars([((s*.035,y,zt),(0,y,ZP+.01),.016) for s in(-1,1) for y in(-.062,.062)]),st,False)
    L=[]; y=.038; m=20; xs=np.linspace(-LONG,SHORT,m+1)
    for sy in(-1,1):
        L+=[((-LONG,sy*y,-HB+.006),(SHORT,sy*y,-HB+.006),.0125),((-LONG,sy*y,HB-.006),(SHORT,sy*y,HB-.006),.0125)]
        for i in range(m): L.append(((xs[i],sy*y,-HB+.006 if i%2 else HB-.006),(xs[i+1],sy*y,HB-.006 if i%2 else -HB+.006),.008))
    for i in range(m+1): L.append(((xs[i],-y,HB-.006),(xs[i],y,HB-.006),.008))
    arm=[K.mesh('arm',*bars(L),ye,False),K.cyl('pin',.013,.16,(0,0,0),br,(math.pi/2,0,0),.003),K.box('tail',(.05,.07,.06),(0,0,0),ye,.008)]; [setattr(v,'co',v.co+K.V((SHORT-.015,0,0))) for v in arm[2].data.vertices]
    def hung(nm,parts,who):      # ring over the arm's lower bars, rope, thing below: always straight down
        for f in TT:
            p=ring(shot,who,f)
            for o in parts: o.location=tuple(p); o.keyframe_insert('location',frame=f)
    ld=[K.lathe('load',tight([(0,0),(.088,0),(.094,.006),(.094,.185),(.088,.192),(.030,.196),(.018,.215),(.012,.235),(0,.238)],mn=.03),br,(0,0,0),64),K.cyl('lrope',.0065,ROPE,(0,0,0),ro_),K.cyl('lring',.026,.090,(0,0,0),st,(math.pi/2,0,0),.004)]
    for v in ld[0].data.vertices: v.co.z-=ROPE+.225
    for v in ld[1].data.vertices: v.co.z-=ROPE/2
    for v in ld[2].data.vertices: v.co.z+=.006
    hung('load',ld,'load')
    iw=[K.box('slab1',(.21,.24,.16),(0,0,0),ir,.012),K.box('slab2',(.21,.24,.16),(0,0,0),ir,.012),K.cyl('irope',.011,ROPE,(0,0,0),ro_),K.cyl('iring',.030,.090,(0,0,0),st,(math.pi/2,0,0),.004)]
    for v in iw[0].data.vertices: v.co.z-=ROPE+.07
    for v in iw[1].data.vertices: v.co.z-=ROPE+.235
    for v in iw[2].data.vertices: v.co.z-=ROPE/2
    for v in iw[3].data.vertices: v.co.z+=.006
    if shot=='W': hung('iron',iw,'iron')
    else:
        for o in iw: o.location=(.66,-.02,ROPE+.318)
        iw[2].hide_render=iw[3].hide_render=True
    for f in TT:
        for o in arm: o.location=(0,0,ZP); o.rotation_euler=(math.pi/2 if o.name.startswith('pin') else 0,-at(shot,f),0); o.keyframe_insert('rotation_euler',frame=f)
def faces(G_,shot):
    face,b=G_['face'],G_['blink']; w=lambda *a:list(a); N=NS[shot]
    if shot=='T':
        face('Bob',dict(mouthSmile=w((1,.5),(40,.5),(56,.0)),browInnerUp=w((44,.1),(62,1.),(N,1.)),eyeWide=w((44,.0),(60,1.),(100,.3)),jawOpen=w((44,.0),(62,.55),(96,.2),(116,.35),(N,.2)),mouthFrown=w((60,.0),(100,.5)),eyeBlink=b([20,72,104,134]))); face('Luna',dict(mouthSmile=w((1,.3),(56,.2),(100,.9),(N,1.)),browInnerUp=w((44,.1),(60,.8)),eyeBlink=b([30,66,112])))
    else:
        face('Luna',dict(mouthPress=w((20,.1),(44,.7),(62,.2)),mouthSmile=w((60,.2),(96,1.),(150,.9),(172,.3),(206,.2),(250,1.),(N,1.)),browInnerUp=w((60,.1),(96,.6),(160,.8),(200,.2),(262,.7)),browDown=w((196,.0),(212,.4),(244,.0)),eyeBlink=b([22,66,110,158,204,252,300]))); face('Bob',dict(browInnerUp=w((40,.2),(80,1.),(120,.2),(158,.3),(174,1.),(N,.8)),eyeWide=w((56,.0),(80,.8),(110,.1),(160,.0),(172,1.),(210,.3)),jawOpen=w((56,.0),(82,.4),(110,.1),(160,.0),(174,.55),(210,.15),(262,.35)),mouthSmile=w((70,.1),(96,.9),(150,.7),(170,.0),(236,.3),(262,1.),(N,1.)),eyeBlink=b([30,92,132,182,228,276,312])))
if __name__=='__main__':
    for s in NS: print(s,[(f,round(math.degrees(at(s,f)),1)) for f in range(0,NS[s],12)])
    print('iron at',round(bal(X0),3),round(bal(X1),3))
