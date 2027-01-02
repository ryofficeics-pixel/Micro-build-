"""Ep 67: Luna and Bob pull a copper wire down over a block of ice, one on each side: not a scratch. Two heavy nuts do it in an hour (time lapse): the wire walks down through the ice and falls out below. Bob feels for the cut, and there is none: the ice closed again behind the wire.
Scenes: A (both pull), T (time lapse, one hour in six seconds), C (Bob looks for the cut). Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,idle,smooth as sm
BOOKS=[]; DESK_Z=0.; TOP=0.; UP=np.array([0,0,1.]); NS=dict(A=150,T=230,C=230); Z0,H,HX,HY=.95,.72,.52,.62; RW=.016; IN,OUT=8,176; G_=245/900      # block: bottom, height, half width, half depth; wire radius (0.6 mm)
WX=HX+.055; LA=.44; NZ0=.40; HP=.30; XB,XL=-1.06,1.06      # the wire hangs down beside the block; length to the toggles; to the nuts; height of their steps
def top(shot,f):      # height of the wire where it crosses the ice
    a=Z0+H+RW
    if shot=='A': return a
    if shot=='C': return RW+.46
    if f<OUT: return a-(H+RW*2)*min(1,max(0,f-IN)/(OUT-IN))
    return max(.46,Z0-RW-.5*G_*(f-OUT)**2)
LAND=next(f for f in range(OUT,NS['T']) if top('T',f)<=.46)
PU=[(18,50),(60,112)]; press=lambda f:max(sm(a,a+12,f)*(1-sm(b-6,b,f)) for a,b in PU)
tog=lambda f:Z0+H-LA-.022*press(f)      # height of the wooden handles
def pull(sd):
    def g(f,Sm):
        w=sm(2,10,f)*(1-sm(114,132,f)); z=tog(f)+.004*press(f)*math.sin(f*1.2); y=-sd; return {s:(np.array([sd*(WX+.02),k*y*-.13*-1,z+.028]),(-sd*.92,0,.25),(-sd*.2,0,-1),w) for s,k in(('l',1),('r',-1))}
    return g
def feel(f,Sm):      # Bob's palms slide over the top, along the place where the cut should be, then push
    a=sm(8,26,f)*(1-sm(108,120,f)); b=sm(112,128,f)*(1-sm(176,194,f)); y=.20*math.sin((f-26)*.115)*sm(20,34,f)
    if b>a or f>110: p=sm(128,140,f)*(1-sm(168,178,f)); return {s:(np.array([-HX-.012,-k*.20*-1,Z0+.42+.004*p*math.sin(f*1.1)]),(.12,-k*.1,.97),(1.,0,0),max(b,.0)) for s,k in(('l',1),('r',-1))}
    return {'l':(np.array([-.36,y+.16,Z0+H+.014]),(.85,-.25,0),(.0,0,-1.),a),'r':(np.array([-.38,y-.14,Z0+H+.014]),(.85,.25,0),(.0,0,-1.),a)}
fp=lambda f,x,y:(HP,UP)
yw=lambda K_,a:(lambda f:(K_(f)[0]+a,)+tuple(K_(f)[1:]))      # the clips look 35 degrees aside: turn the head back
bob=lambda **q:dict(dict(clip='shrug2',start=lambda i:12+max(0,i)*.3,x=XB,y=0,stand=(XB,0),aim=0,floor=fp,neck=.4),**q)
luna=lambda **q:dict(dict(clip='scare2',start=idle(.3),x=XL,y=.05,stand=(XL,.05),aim=180,floor=fp,neck=.4),**q)
TAKES=dict(
 A=dict(N=NS['A'],cast=dict(Bob=bob(curl=(56,70,40),hold=pull(-1),lift=lambda f:-5-9*press(f)+10*sm(114,132,f),keys=lambda f:(-46*sm(118,136,f),12+6*press(f)-10*sm(118,136,f),0)),
                            Luna=luna(curl=(56,70,40),hold=pull(1),lift=lambda f:-4-8*press(f)+9*sm(114,132,f),keys=lambda f:(56*sm(70,125,f)+26*sm(120,138,f),-12+14*sm(118,136,f),0)))),
 T=dict(N=NS['T'],cast=dict(Bob=bob(x=XB-.02,stand=(XB-.02,0),start=lambda i:12+max(0,i)*.4,lift=lambda f:-17-4*math.sin(f*.05)+17*sm(LAND-2,LAND+10,f),keys=lambda f:(5*math.sin(f*.07),4-20*sm(IN,OUT,f)-8*sm(OUT,LAND,f)+18*sm(LAND+20,LAND+36,f),0)),
                            Luna=luna(x=XL+.02,stand=(XL+.02,.05),start=idle(.28),lift=lambda f:-15+4*math.sin(f*.045+1)+15*sm(LAND-2,LAND+10,f),keys=lambda f:(58*sm(78,135,f)+5*math.sin(f*.06+2),-8-16*sm(IN,OUT,f)-6*sm(OUT,LAND,f)+22*sm(LAND+20,LAND+36,f),0)))),
 C=dict(N=NS['C'],cast=dict(Bob=bob(curl=(10,12,8),hold=feel,lift=lambda f:-19*sm(6,24,f)*(1-sm(108,120,f))-12*sm(118,138,f)*(1-sm(172,190,f)),keys=lambda f:(-44*sm(184,202,f),14+10*sm(10,28,f)*(1-sm(104,118,f))-12*sm(118,134,f)-4*sm(184,202,f),0)),
                            Luna=luna(keys=lambda f:(58*sm(70,125,f),-14+2*sm(112,130,f),0)))))
for T_ in TAKES.values():
    for c in T_['cast'].values(): c['keys']=yw(c['keys'],33)
bn=((-1.2,-6.4,4.2),(0,-.2,1.5),300)
SHOTS={s:dict(N=NS[s],who=['Bob','Luna'],bounce=bn) for s in TAKES}
SHOTS['T']['cast']=dict(Bob=('ep067:T',(-1.068-.05,.008,0,0),0),Luna=('ep067:T',(1.047+.15,.068,0,0),0))      # both stand back: the nuts (out to x .815) pass free of hands and bellies
def set_(G):
    K=Kit(G); shot=G['shot']; K.park(); TT=range(K.F0,K.F0+K.T); wd=K.wood('stand',(.45,.27,.13),(.70,.48,.27),axis=2,rough=.5); wx=K.wood('step',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); t_=lambda f:top(shot,f)
    for d in(-1,1): K.box(f'post{d}',(2*HX-.16,HY-.16,Z0),(0,d*(HY/2+.10),Z0/2),wd,.03); K.box(f'step{d}',(.86,1.0,HP),(d*1.28,.03,HP/2),wx,.03)
    ic=K.mat('ice',(.90,.96,1.),rough=.035,trans=1,ior=1.31,bump=(6.,.10)); K.box('iceblock',(2*HX,2*HY,H),(0,0,Z0+H/2),ic,.07,seg=5)
    rn=np.random.default_rng(6); FC=((0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5)); D=np.array([(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)],float); bm=K.mat('bub',(.99,.99,.99),rough=0,trans=1,ior=.76); F=lambda n:[tuple(6*i+a for a in t) for i in range(n) for t in FC]
    p=np.stack([rn.normal(0,.20,70).clip(-.40,.40),rn.normal(0,.22,70).clip(-.5,.5),Z0+H/2+rn.normal(0,.13,70).clip(-.28,.28)],1); h=rn.uniform(.004,.010,(70,1,1)); K.mesh('icebubbles',(p[:,None]+D*h*[1,1,2.2]).reshape(-1,3).tolist(),F(70),bm)
    m=170; q=np.stack([rn.uniform(-HX+.03,HX-.03,m),rn.normal(0,.005,m),rn.uniform(Z0+.03,Z0+H-.03,m)],1); r=rn.uniform(.003,.0065,m); fr=[]      # the faint sheet of tiny bubbles that the wire leaves behind
    for f in TT: k=np.where(t_(f)<q[:,2]-.02,1.,.01); fr.append((q[:,None]+D*(r*k)[:,None,None]).reshape(-1,3))
    o=K.mesh('trail',fr[0],F(m),bm); K.anim(o,fr) if shot=='T' else None
    cu=K.mat('copper',(.85,.36,.16),rough=.20,metal=1); st=K.mat('steel',(.70,.70,.72),rough=.24,metal=1); Ld=LA if shot=='A' else .30
    c=[(-WX+.05*(1-math.cos(t)),0,-.05+.05*math.sin(t)) for t in np.linspace(0,math.pi/2,9)]; side=[(-WX,0,-Ld+u*(Ld-.06)) for u in np.linspace(0,1,10)]; half=side+c; pts=half+[(x,0,0) for x in np.linspace(-WX+.10,WX-.10,12)]+[(-x,0,z) for x,_,z in half[::-1]]; w=K.tube('wire',np.array(pts),RW,cu,12)
    for f in TT: w.location=(0,0,t_(f)); w.keyframe_insert('location',frame=f)
    if shot=='A':      # wooden handles on both ends
        red=K.mat('red',(.70,.05,.03),rough=.35,coat=.4)
        for s in(-1,1):
            g=K.cyl(f'tog{s}',.036,.46,(0,0,0),red,(math.pi/2,0,0),.012,28)
            for f in TT: g.location=(s*(WX+.012),0,tog(f)); g.keyframe_insert('location',frame=f)
        return
    # two hex nuts, 3 cm across, hang on the wire, flat beside the ice
    ro,ri,th=.40,.215,.24; n=12; V=[]; Fh=[]; an=np.linspace(0,2*np.pi,72,endpoint=False); hx=lambda a:ro*.866/np.cos((a+np.pi/6)%(np.pi/3)-np.pi/6)
    L=[(ri+.02,-th/2,0),(0,-th/2,-.045),(0,-th/2+.045,0),(0,th/2-.045,0),(0,th/2,-.045),(ri+.02,th/2,0),(ri,th/2-.02,0),(ri,-th/2+.02,0)]
    for r0,x,dr in L:
        for a in an: r_=r0 if r0 else (min(hx(a),ro*.885) if dr else hx(a)); V.append((x,r_*math.cos(a),r_*math.sin(a)))
    k=72; Fh=[(i*k+j,i*k+(j+1)%k,((i+1)%8)*k+(j+1)%k,((i+1)%8)*k+j) for i in range(8) for j in range(k)]
    for s in(-1,1):
        nt=K.mesh(f'nut{s}',V,Fh,st); nt.modifiers.new('es','EDGE_SPLIT').split_angle=.7
        for f in TT: nt.location=(s*(WX+.05+th/2-.05),0,max(ro*.866,t_(f)-Ld-.02)); nt.keyframe_insert('location',frame=f)
def faces(G,shot):
    face,b=G['face'],G['blink']; w=lambda *a:list(a); N=NS[shot]
    if shot=='A':
        for n,d in(('Bob',0),('Luna',3)): face(n,dict(mouthPress=w((10,.1),(30+d,.9),(44,.8),(54,.2),(74+d,1.),(104,1.),(116,.1)),browDown=w((10,.1),(30+d,.8),(44,.8),(56,.3),(76,1.),(104,1.),(114,.0)),eyeSquint=w((12,.0),(30,.6),(54,.1),(78,.8),(104,.8),(114,.0)),jawOpen=w((106,.0),(120,.5),(N,.25)),browInnerUp=w((110,.0),(126,1.),(N,1.)),eyeBlink=b([8+d,58+d,114+d,138])))
    elif shot=='T':
        for n,d in(('Bob',0),('Luna',9)): face(n,dict(browInnerUp=w((1,.3),(60+d,.8),(OUT,.5),(LAND+6,1.),(N,.7)),eyeWide=w((1,.1),(40+d,.4),(OUT,.5),(LAND+4,1.),(N,.4)),jawOpen=w((1,.0),(80+d,.12),(LAND-2,.1),(LAND+6,.55),(N,.2)),mouthSmile=w((1,.2),(OUT,.4),(LAND+20,.9),(N,.9)),eyeBlink=b([20+d,58+d,96+d,138+d,LAND+12+d])))
    else:
        face('Bob',dict(browDown=w((10,.1),(40,.5),(100,.5),(112,.1),(136,.8),(168,.8),(180,.0)),mouthPress=w((112,.0),(138,.9),(168,.9),(180,.0)),browInnerUp=w((60,.1),(92,.7),(112,.2),(180,.1),(196,1.),(N,1.)),jawOpen=w((70,.05),(96,.35),(114,.0),(180,.05),(198,.45),(N,.3)),eyeWide=w((180,.0),(198,.8),(N,.5)),eyeBlink=b([16,62,104,146,186,214])))
        face('Luna',dict(mouthSmile=w((1,.4),(100,.8),(N,1.)),browInnerUp=w((60,.2),(150,.6)),eyeBlink=b([34,84,132,180,222])))
if __name__=='__main__':
    print('lands',LAND,'nut bottom at start',round(top('T',1)-.32-.346,2),'handle',round(tog(1),2))
