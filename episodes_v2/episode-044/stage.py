"""Ep 44: Bob wants to play a song on four equal glasses, but they all sound the same. Water goes in, a different depth in each, and now he and Luna are a band ("Mary had a little lamb"). Levels are solved so that each glass really has its note: (f0/f)^2 = 1 + B (depth/height)^4.
Scenes: E (all empty, Bob gives up), W (water goes in), M (the tune). Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,glassware,liquid,Pour
BOOKS=[]; DESK_Z=0.; TOP=0.; UP=np.array([0,0,1.]); RJ,HJ=.26,.90; XG=[-1.17,-.58,.58,1.17]; NOTE=[392.,440.,494.,587.]; F0=NOTE[3]; B_=1.25/5*(1000*RJ*.04)/(2500*.0007)      # glasses; notes left to right; water's share of the moving mass (glass wall .7 mm)
LEV=[(((F0/n)**2-1)/B_)**.25*(HJ-.10) for n in NOTE]; COL=[(.42,.68,.95),(.50,.86,.52),(.99,.80,.35),None]
Q=14; MARY=[(2,0),(1,1),(0,2),(1,3),(2,4),(2,5),(2,6),(1,8),(1,9),(1,10),(2,12),(3,13),(3,14)]      # glass, beat
TAPS=dict(E=[(2,22),(3,38),(2,54),(3,64),(2,72),(3,80)],W=[],M=[(g,20+Q*b) for g,b in MARY]); NS=dict(E=150,W=165,M=250); fl=lambda f,x,y:(0.,np.array([0,0,1.]))
DS=np.array([0,-1.,-.22]); DS/=np.linalg.norm(DS); LS=.44; PX=[-.875,.875]; PY=1.04
def tip(shot,g,f):
    """centre of the stick's ball: rests above the rim of glass g and drops on it at each tap"""
    T=[t for q,t in TAPS[shot] if q==g]; d=min([abs(f-t) for t in T]+[99]); pre=sum(.07*math.exp(-((f-t+7)/3.)**2) for t in T); z=HJ+.045+.17*(1-math.exp(-(d/3.4)**2))+pre; p=np.array([XG[g],RJ+.01,z])
    if shot=='E' and g>=2: u=sm(88,104,f); k=1 if g==3 else -1; p=p+u*np.array([k*.16,.16,.44+.03*math.sin(f*.5)*u])      # Bob throws his arms up
    if shot=='E' and g<2: p=p+np.array([0,.06,-.0+.10])
    if shot=='W': p=p+np.array([0,.08,.12])+(np.array([.05,.10,.42])*sm(8,24,f)*(1-sm(70,90,f)) if g==0 else 0)      # Luna: water, please!
    return p
def sdir(shot,g,f):
    d=DS.copy()
    if shot=='E' and g>=2: d=d+np.array([.5*(1 if g==3 else -1),.5,1.2])*sm(88,104,f)
    if shot=='W' and g==0: d=d+np.array([-.2,.6,1.5])*sm(8,24,f)*(1-sm(70,90,f))
    return d/np.linalg.norm(d)
def sticks(shot,a,b):      # glass under his left hand (a, larger x, he faces -y) and under his right (b)
    def g(f,Sm):
        o={}
        for s,q in(('l',a),('r',b)): d=sdir(shot,q,f); n=-UP+d*d[2]; n/=np.linalg.norm(n); o[s]=(tip(shot,q,f)-d*LS-n*.035,tuple(d),tuple(n),1.)
        return o
    return g
def who_(shot,nm,clip,st,**k): x=PX[0 if nm=='Luna' else 1]; a=1 if nm=='Luna' else 3; return dict(dict(clip=clip,start=st,x=x,y=PY,stand=(x,PY),aim=-90,floor=fl,neck=.4,curl=(62,74,50),hold=sticks(shot,a,a-1)),**k)
nod=lambda f:-2+4*math.cos((f-20)*2*math.pi/Q)*sm(6,20,f)
yw=lambda K_,a:(lambda f:(K_(f)[0]+a,)+tuple(K_(f)[1:]))      # the clips look 35 degrees aside: turn the head back
TAKES=dict(
 E=dict(N=NS['E'],cast=dict(Bob=who_('E','Bob','shrug2',lambda i:12+max(0,i)*.5,lift=lambda f:-7+10*sm(86,104,f),keys=lambda f:(14*math.sin(max(0,f-100)*.24)*sm(98,110,f),2-10*sm(86,104,f),0)),
                            Luna=who_('E','Luna','scare2',lambda i:150+max(0,i)*.4,lift=-4,keys=lambda f:(30*(sm(20,34,f)),0,0)))),
 W=dict(N=NS['W'],cast=dict(Bob=who_('W','Bob','shrug2',lambda i:30+max(0,i)*.5,lift=-5,keys=lambda f:(-32*(sm(8,22,f)-sm(54,70,f)),2,0)),
                            Luna=who_('W','Luna','scare2',lambda i:150+max(0,i)*.4,lift=-4,keys=lambda f:(-6,-10*(1-sm(50,66,f))+2,0)))),
 M=dict(N=NS['M'],cast=dict(Bob=who_('M','Bob','shrug2',lambda i:12+max(0,i)*.5,lift=-7,keys=lambda f:(-26*(sm(120,132,f)-sm(168,180,f)),nod(f),3*math.sin((f-20)*math.pi/Q))),
                            Luna=who_('M','Luna','scare2',lambda i:150+max(0,i)*.4,lift=-6,keys=lambda f:(26*(sm(60,74,f)-sm(104,118,f)),nod(f),-3*math.sin((f-20)*math.pi/Q))))))
for T_ in TAKES.values():
    for c in T_['cast'].values(): c['keys']=yw(c['keys'],33)
bn=((-1.2,-6.4,4.2),(0,-.2,1.0),300)
SHOTS={s:dict(N=NS[s],who=['Bob','Luna'],bounce=bn) for s in TAKES}
PW=[Pour(6.0+.3*i,2.2,24,24+[86,66,52][i],LEV[i],rs=.042) for i in range(3)]
def set_(G):
    K=Kit(G); shot=G['shot']; K.park(); TT=range(K.F0,K.F0+K.T); al=K.mat('alu',(.80,.81,.83),rough=.22,metal=1)
    for i,x in enumerate(XG):
        glassware(K,f'glass{i}',(x,0,0),RJ,HJ,wall=.030,floor=.10)
        if i==3 or shot=='E': continue
        tp=[t for g,t in TAPS[shot] if g==i]
        def wave(f,r,q,tp=tp): return sum(.008*math.exp(-(f-t)/16)*math.cos(2*q+.5*math.pi)*math.exp(-(RJ-r)*6)*math.cos(2.2*(f-t)+20*(RJ-r)) for t in tp if f>=t)
        m=K.mat(f'dye{i}',COL[i],rough=0,trans=1,ior=1.333); liquid(K,f'water{i}',(x,0,0),RJ,HJ,PW[i].level if shot=='W' else lambda f,d=LEV[i]:d,m,wall=.030,floor=.10,wave=PW[i].wave if shot=='W' else wave,rings=12)
        if shot=='W':
            n0=set(K.bpy.data.objects.keys()); PW[i].stream(K,f'stream{i}',m,.10)
            for o in K.bpy.data.objects:
                if o.name not in n0 and o.type=='MESH': o.location.x+=x
    wd=K.wood('stick',(.55,.34,.16),(.80,.56,.32),rough=.45); rb=K.mat('ball',(.72,.08,.05),rough=.4,coat=.3)
    for g in range(4):
        sk=K.lathe(f'stick{g}',[(0,0),(.020,0),(.024,.02),(.026,.62),(.020,.66),(0,.66)],wd,(0,0,0),14); bl=K.lathe(f'sball{g}',[(.052*math.cos(t) if abs(math.cos(t))>1e-6 else 0,.052*math.sin(t)) for t in np.linspace(-math.pi/2,math.pi/2,14)],rb,(0,0,0),20)
        for o in(sk,bl): o.rotation_mode='QUATERNION'
        for f in TT:
            p,d=tip(shot,g,f),sdir(shot,g,f); q=K.V(-d).to_track_quat('Z','Y')
            for o in(sk,bl): o.location=p; o.rotation_quaternion=q; o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_quaternion',frame=f)
def faces(G,shot):
    face,b=G['face'],G['blink']; w=lambda *a:list(a); N=NS[shot]
    if shot=='E':
        face('Bob',dict(mouthSmile=w((1,.8),(36,.5),(60,.0)),browInnerUp=w((30,.1),(60,.6),(86,.2)),browDownLeft=w((60,.0),(90,.8),(N,.8)),browDownRight=w((60,.0),(90,.8),(N,.8)),mouthFrown=w((50,.0),(80,.6),(N,.8)),jawOpen=w((84,.0),(96,.5),(112,.15),(124,.4),(N,.1)),eyeBlink=b([26,70,118])))
        face('Luna',dict(mouthSmile=w((1,.4),(90,.5),(N,.8)),browInnerUp=w((40,.1),(70,.5)),eyeBlink=b([34,88,130])))
    elif shot=='W':
        face('Luna',dict(mouthSmile=w((1,.6),(N,1.)),jawOpen=w((6,.0),(16,.35),(34,.05)),browOuterUpLeft=w((1,.3),(60,.5)),eyeBlink=b([30,80,134])))
        face('Bob',dict(browInnerUp=w((1,.3),(40,.8),(N,.6)),eyeWide=w((20,.0),(44,.5),(N,.3)),jawOpen=w((26,.0),(48,.3),(90,.05)),mouthSmile=w((60,.0),(110,.7),(N,.9)),eyeBlink=b([24,76,128])))
    else:
        face('Bob',dict(mouthSmile=w((1,.7),(60,1.),(N,1.)),jawOpen=w((20,.0),(48,.35),(80,.1),(132,.4),(170,.1),(216,.45)),browInnerUp=w((1,.3),(N,.4)),eyeBlink=b([30,86,142,196])))
        face('Luna',dict(mouthSmile=w((1,.7),(60,1.),(N,1.)),jawOpen=w((40,.0),(70,.3),(110,.05),(150,.35),(200,.1)),eyeSquint=w((1,.1),(80,.4)),eyeBlink=b([44,98,156,210])))
if __name__=='__main__': print('B',round(B_,2),'levels',[round(l,2) for l in LEV],'pours',[(round(p.ta),round(p.tb)) for p in PW])
