"""Ep 56: Bob's steel ball goes straight to the bottom. Luna comes paddling in a boat that is made of just as much steel as the ball. He drops the same ball into it: it dips, rocks, and carries both.
Scenes: D (Bob drops the ball in the water), R (Luna paddles up, he drops it in the boat). 4 times slower than life. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,tank,pool,loft,lay,rrect
BOOKS=[]; DESK_Z=0.; TOP=0.; UP=np.array([0,0,1.]); SLOW=4.; HX,HY,HT=2.60,1.02,.95; LV=.72; RB=.14; A0,A1,HB=(.92,.38),(1.05,.50),.42; NS=dict(D=165,R=225); G2=9.81/.04/(30*SLOW)**2      # glass tray, water height, ball, half sizes of hull at floor and rim, its height; gravity in units per frame2
MASS=7.85*4/3*math.pi*(RB*4)**3; WALL=MASS/7.85/((2*A0[0]*2*A0[1]+(A0[0]+A1[0]+A0[1]+A1[1])*2*HB)*16); MAN=4.5      # g; cm of sheet if the boat weighs as much as the ball; a 1.7 m, 70 kg person made 25 times smaller
half=lambda d:(A0[0]+(A1[0]-A0[0])*d/HB,A0[1]+(A1[1]-A0[1])*d/HB)
def draft(load):
    lo,hi=0.,HB
    for _ in range(40):
        m=(lo+hi)/2; u=np.linspace(0,m,30); a=np.array([4*np.prod(half(q)) for q in u]); v=float(((a[1:]+a[:-1])/2*np.diff(u)).sum())*64; lo,hi=(m,hi) if v<load else (lo,m)
    return lo
D1,D2=draft(MASS+MAN),draft(2*MASS+MAN); PITCH=MASS*(.76*4)/((2*A1[1]*4)*(2*A1[0]*4)**3/12+(MASS*2+MAN)*.5)      # how deep it floats with Luna, and with Luna and the ball; tilt from a ball near the bow (radian)
XH,ZH=HX-.34,1.16; FD=dict(D=44,R=138); X0,X1=-1.45,1.50; ARR=116; PER,TS=38,6      # where the ball is let go and when; boat start and end, arrives; frames a stroke, first stroke
def phase(f): q=(f-TS)/PER; return (int(q//1),q%1) if 0<=q<2.6 else (-1,1.)
def _way():
    x=[0.];v=0.
    for f in range(0,400): n,p=phase(f); v+=(1. if n>=0 and p<.5 else 0)-v/40; x.append(x[-1]+v)
    x=np.array(x); return x/x[ARR]*(X1-X0)+X0
_X=_way()
def boat(f):
    """x, height of the bottom, tilt (bow down = +)"""
    x=min(_X[int(min(max(f,0),399))],X1); t=f-HITB; n,p=phase(f); e=.012*math.sin(f*.16)*sm(1,20,f)*(1-sm(150,200,f)); z=LV-D1; q=.35*e*(1 if t<0 else math.exp(-t/20))
    if t>0: k=1-math.exp(-t/26)*math.cos(2*math.pi*t/27); z-=(D2-D1)*k; q+=PITCH*(1-math.exp(-t/30)*math.cos(2*math.pi*t/31))
    return x,z,q
def _fall(shot):
    z,v=ZH,0.; O=[]; hit={}; floor=.10+RB if shot=='D' else None
    for f in range(0,NS[shot]+2):
        O.append(z)
        if f<FD[shot]: continue
        for _ in range(20):
            sub=min(1,max(0,(LV-(z-RB))/(2*RB))) if shot=='D' else 0.; a=-G2*(1-sub/7.85)+.5*.47*math.pi*(RB*4)**2*sub*v*abs(v)*-1/MASS*4/1.; v+=a/20; z+=v/20
            if sub>0: hit.setdefault('water',f)
            if shot=='D' and z<floor: z=floor; v=-.25*v if v<-.01 else 0.; hit.setdefault('floor',f)
            if shot=='R' and z<LV-D1+.03+RB: z=LV-D1+.03+RB; hit.setdefault('boat',f+1)
        if 'boat' in hit: break
    return np.array(O+[z]*(400-len(O))),hit
HITB=10**6; BD,HD=_fall('D'); BR,HR=_fall('R'); HITB=HR['boat']
def carry(f):
    x,z,q=boat(f); c,s=math.cos(q),math.sin(q); return [[c,0,s,x],[0,1,0,0],[-s,0,c,z+.03],[0,0,0,1]]
def ball(shot,f):
    f=max(0,min(f,399))
    if shot=='D': return XH,0.,BD[f]
    if f<HITB: return XH,0.,BR[f]
    C=np.array(carry(f)); t=f-HITB; l=[XH-X1-.05*(1-math.exp(-t/9)),0,RB+.035*abs(math.sin(t*.35))*math.exp(-t/6),1]; return tuple((C@l)[:3])
fl=lambda f,x,y:(0.,UP)
def drop(shot):
    def g(f,Sm):      # both hands hold the ball from the sides and below, then spring open
        o=sm(FD[shot]-2,FD[shot]+3,f); w=1-sm(FD[shot]+22,FD[shot]+46,f); return {s:(np.array([XH+.03,-k*(RB+.012+.12*o),ZH-.03]),(-.85,0,.5),(0,k,.25),w) for s,k in(('l',1),('r',-1))}
    return g
def stick(f):
    """upper and lower hand on the match, in the boat's own frame"""
    n,p=phase(f); a=sm(0,.5,p); b=sm(.5,1,p); x=.52*(1-a)+.52*b if n>=0 else .30; l=.30*math.sin(math.pi*b) if n>=0 else .30*0
    if f>TS+2.6*PER-1: q=sm(TS+2.6*PER-1,TS+2.6*PER+20,f); x0=.52*(1-sm(0,.5,.6))+.52*sm(.5,1,.6); l0=.30*math.sin(math.pi*sm(.5,1,.6)); x=x0*(1-q)+.30*q; l=l0*(1-q)+.34*q
    return np.array([.27+.12*x,-.08,1.30+.35*l]),np.array([.12+.55*x,-.34,.94+.5*l])
XL=-.22
def paddle(f,Sm):
    u,l=stick(f); d=(u-l)/np.linalg.norm(u-l); o=np.array([XL,0,0]); return {'l':(u+o-d*.02,(.75,-.55,.15),(.3,0,-1.)),'r':(l+o+np.array([-.02,.02,0]),(.55,-.80,.1),(.80,-.35,-.2))}
yw=lambda K_,a:(lambda f:(K_(f)[0]+a,)+tuple(K_(f)[1:]))      # the clips look 35 degrees aside: turn the head back
XB=HX+.27
TAKES=dict(
 D=dict(N=NS['D'],cast=dict(Bob=dict(clip='shrug2',start=lambda i:12+max(0,i)*.4,x=XB,y=0,stand=(XB,0),aim=180,floor=fl,neck=.4,hold=drop('D'),lift=lambda f:-9-6*sm(FD['D']+10,FD['D']+34,f)+8*sm(96,126,f),keys=lambda f:(42*sm(108,128,f),2+22*sm(FD['D'],FD['D']+16,f)-20*sm(108,128,f),0)),
                            Luna=dict(clip='scare2',start=lambda i:150+max(0,i)*.3,x=.95,y=1.52,stand=(.95,1.52),aim=-50,floor=fl,neck=.4,keys=lambda f:(60*sm(70,120,f),0+10*sm(FD['D'],FD['D']+16,f),0)))),
 R=dict(N=NS['R'],cast=dict(Luna=dict(clip='scare2',start=lambda i:150+max(0,i)*.2,x=XL,y=.05,stand=(XL,.05),aim=0,floor=fl,neck=.4,curl=(46,60,40),hold=paddle,carry=carry,lift=lambda f:-1-5*math.cos(2*math.pi*phase(f)[1])*(phase(f)[0]>=0)*sm(1,10,f)+3*sm(FD['R']+12,FD['R']+30,f),keys=lambda f:(56*sm(60,120,f),-2+12*sm(FD['R']-4,FD['R']+12,f)*(1-sm(178,198,f)),0)),
                            Bob=dict(clip='shrug2',start=lambda i:12+max(0,i)*.3,x=XB,y=0,stand=(XB,0),aim=180,floor=fl,neck=.4,hold=drop('R'),lift=lambda f:-9-5*sm(FD['R']+10,FD['R']+30,f)+9*sm(190,212,f),keys=lambda f:(0,-8*sm(20,50,f)+8*sm(90,120,f)+2+16*sm(FD['R']-10,FD['R']+10,f)-12*sm(184,204,f),0)))))
for T_ in TAKES.values():
    for c in T_['cast'].values(): c['keys']=yw(c['keys'],33)
bn=((-1.2,-6.4,4.2),(0,-.2,1.3),300)
SHOTS={s:dict(N=NS[s],who=['Bob','Luna'],bounce=bn) for s in TAKES}
def set_(G):
    K=Kit(G); shot=G['shot']; R=shot=='R'; K.park(); TT=range(K.F0,K.F0+K.T); wt=K.mat('water',(.72,.92,.97),rough=0,trans=1,ior=1.333); st=K.mat('steel',(.74,.74,.75),rough=.14,metal=1); sh=K.mat('sheet',(.72,.73,.75),rough=.24,metal=1)
    tank(K,'tank',HX,HY,HT); fw=HD['water']+1 if not R else HITB
    def wave(f,x,y):
        q=.006*math.sin(3*x+.11*f)+.004*math.sin(5*y-2*x+.13*f)
        if not R and f>=fw: r=math.hypot(x-XH,y); t=f-fw; q+=.045*math.exp(-t/24)*math.exp(-.6*r)*math.sin(8*r-.55*t)*sm(-.4,.3,t*.07-r)
        if R:
            xb=boat(f)[0]; e=max(0,max(abs(x-xb)-A1[0],abs(y)-A1[1])); q*=min(1,e*3); v=min(1,(boat(f)[0]-boat(f-1)[0])*30); q+=.016*v*math.exp(-1.6*e)*math.sin(9*e-.6*f)
            if f>=fw: t=f-fw; q+=.030*math.exp(-t/26)*math.exp(-1.0*e)*math.sin(8*e-.45*t)*sm(-.4,.3,t*.07-e)
        return q
    def hole(f):
        x,z,_=boat(f); h=LV; d=h-z; e=-.006; return x,0,[(half(d)[0]+e,half(d)[1]+e,h)]+[(half(d*u)[0]+e,half(d*u)[1]+e,z+d*u) for u in(.66,.33,.0)]
    pool(K,'water',HX,HY,lambda f:LV,wt,hole=hole if R else None,wave=wave)
    pr=[(RB*math.cos(q),RB*math.sin(q)) for q in np.linspace(-math.pi/2,math.pi/2,41)[1:-1]]; A=K.lathe('ball',[(0,-RB)]+pr+[(0,RB)],st,(0,0,0),72)
    for f in TT: A.location=ball(shot,f); A.keyframe_insert('location',frame=f)
    if R:
        t=.016; L=[lay(rrect(A0[0]-.06,A0[1]-.06,.14),0),lay(rrect(*half(.02),.18),.02),lay(rrect(*half(HB*.5),.18),HB*.5),lay(rrect(*half(HB-.03),.18),HB-.03),lay(rrect(A1[0]+.030,A1[1]+.030,.21),HB-.03),lay(rrect(A1[0]+.040,A1[1]+.040,.22),HB-.01),lay(rrect(A1[0]+.025,A1[1]+.025,.21),HB),lay(rrect(A1[0]-t,A1[1]-t,.16),HB),lay(rrect(half(HB*.5)[0]-t,half(HB*.5)[1]-t,.16),HB*.5),lay(rrect(A0[0]-t,A0[1]-t,.16),.045),lay(rrect(A0[0]-.09,A0[1]-.09,.12),t)]
        b=loft(K,'boat',L,sh); b.data.materials.append(K.mat('hullred',(.70,.045,.03),rough=.35,coat=.4)); _n=len(L[0]); b.data.polygons.foreach_set('material_index',[1 if i<3*_n or i==(len(L)-1)*_n else 0 for i in range(len(b.data.polygons))])
        wm=K.wood('match',(.62,.42,.22),(.86,.66,.42),axis=2,rough=.55); hd=K.mat('matchhead',(.55,.05,.03),rough=.8); m=K.box('stick',(.065,.065,1.72),(0,0,0),wm,.006); h=K.lathe('stickhead',[(0,-.10),(.045,-.08),(.060,0),(.045,.08),(0,.10)],hd,(0,0,0),24)
        for o in(b,m,h): o.rotation_mode='QUATERNION'
        for f in TT:
            M=K.M.Matrix(carry(f)) if hasattr(K.M,'Matrix') else K.M(carry(f)); B=M@K.M.Translation((0,0,-.03)); b.matrix_world=B
            u,l=[q+[XL,0,0] for q in stick(f)]; d=(l-u)/np.linalg.norm(l-u); c=u+d*(1.72/2-.16); Q=K.V(d).to_track_quat('Z','Y').to_matrix().to_4x4(); m.matrix_world=M@K.M.Translation(c)@Q; h.matrix_world=M@K.M.Translation(u-d*.20)@Q
            for o in(b,m,h): o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_quaternion',frame=f)
        return
    # drops thrown up by the ball
    g=np.random.default_rng(6); n=16; vz=g.uniform(.030,.075,n); an=g.uniform(0,6.28,n); vr=g.uniform(.004,.016,n); q=K.lathe('b',[(0,-1),(.7,-.7),(1,0),(.7,.7),(0,1)],wt,(0,0,-9),14); U=np.array([v.co[:] for v in q.data.vertices]); F0=[tuple(p.vertices) for p in q.data.polygons]; K.bpy.data.objects.remove(q); Rr=g.uniform(.014,.032,n); fr=[]
    for f in TT:
        t_=f-fw; V=[]
        for i in range(n): z=LV+vz[i]*t_-.5*G2*t_*t_; r=RB*.8+vr[i]*t_; on=t_>0 and z>LV-.02; V.append(U*Rr[i]*(1 if on else .001)+([XH+r*math.cos(an[i])*.75,r*math.sin(an[i]),z] if on else [XH,0,.02]))
        fr.append(np.concatenate(V))
    o=K.mesh('drops',fr[0],[tuple(v+len(U)*j for v in p) for j in range(n) for p in F0],wt); K.anim(o,fr); o.visible_shadow=False
def faces(G,shot):
    face,b=G['face'],G['blink']; w=lambda *a:list(a); N=NS[shot]; F=FD[shot]
    if shot=='D':
        face('Bob',dict(mouthSmile=w((1,.5),(F,.6),(F+12,.0)),browInnerUp=w((1,.2),(F+14,.9),(N,.9)),jawOpen=w((F,.0),(F+14,.45),(90,.15)),mouthFrown=w((80,.0),(112,.9),(N,.9)),eyeBlink=b([16,74,120,150])))
        face('Luna',dict(mouthSmile=w((1,.4),(70,.5),(104,1.),(N,.9)),jawOpen=w((84,.0),(104,.35),(N,.1)),browInnerUp=w((1,.2),(60,.6)),eyeBlink=b([30,86,140])))
    else:
        face('Luna',dict(mouthSmile=w((1,.6),(F,.6),(F+14,.1),(F+44,1.),(N,1.)),eyeWide=w((F,.1),(F+12,1.),(F+44,.2)),browInnerUp=w((1,.2),(F+12,1.),(N,.5)),jawOpen=w((F,.05),(F+12,.6),(F+40,.3),(N,.25)),eyeBlink=b([24,70,118,172,206])))
        face('Bob',dict(browInnerUp=w((1,.6),(F,.6),(F+40,1.)),eyeWide=w((20,.1),(50,.8),(F,.4),(F+30,.9),(N,.5)),jawOpen=w((20,.0),(50,.4),(100,.1),(F+14,.5),(N,.4)),mouthSmile=w((F+20,.0),(F+56,1.),(N,1.)),eyeBlink=b([36,92,160,198])))
if __name__=='__main__': print('ball g',round(MASS,2),'sheet mm',round(WALL*10,3),'draft',round(D1,3),round(D2,3),'of',HB,'tilt deg',round(math.degrees(PITCH),1),HD,HR,'path',[(f,round(boat(f)[0],2)) for f in range(0,140,20)],'most it can carry in balls',round((draft.__call__(0) or 0)+(np.prod([2,2])*A1[0]*A1[1]*.9*HB*64-MASS-MAN)/MASS,1))
