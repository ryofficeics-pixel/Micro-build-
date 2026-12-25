"""Ep 12: a plastic ball 1.6 times Bob's weight, a steep plank and a long ruler, both up the same book. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); import props; from props import Kit,smooth as sm
W_=os.environ['MB_V2_WORK']+'/v4/'; TOP=0.; BOOKS=[]; DESK_Z=0.
RISE=1.0; LONG=7.5; TH=math.asin(RISE/LONG); STEEP=math.radians(45); RB=.80; XB=3.2      # book height, ruler (30 cm), ball radius (6.4 cm across), front edge of the book
OFF=math.sqrt(RB*RB-(.92-RB)**2)
TAKES=dict(S=dict(N=130,cast=dict(Bob=dict(clip='push4',start=94,speed=.17,x=0,y=0,aim=0,lift=27,push=dict(x=-1.45,z=.92,gap=.17,stuck=1,bend=.0,heave=lambda f:(.045*math.sin(f*.19)+.012*math.sin(f*.9),0,-.02*math.sin(f*.19+.6))),curl=(8,10,6),keys=lambda f:(-30+18*sm(70,95,f),54,0)))))
PX=lambda e,k:np.load(W_+f'{e}/perf_{k}.npz')['push_x']
pel=lambda e,k:(lambda D:D['Bob_pose'][40,list(D['Bob_names']).index('pelvis'),0,3])(np.load(W_+f'{e}/perf_{k}.npz',allow_pickle=True))
base=XB-LONG*math.cos(TH)      # foot of the long ramp
S0={'R':1.15,'T':3.05}      # where on the ramp (along it) his hips are when the shot starts
def ramp(s,h=0.): return base+s*math.cos(TH)-h*math.sin(TH),s*math.sin(TH)+h*math.cos(TH)
bn=((-.6,-5.2,3.0),(.6,0,1.2),320); RC=lambda k:('ep007:R',(ramp(S0[k],.045)[0],0,ramp(S0[k],.045)[1],0,math.degrees(TH)),0)
X0=XB-RISE/math.tan(STEEP); XS=X0-RB*math.tan(STEEP/2)-.05      # foot of the steep plank, ball centre when it touches
try: BX=XS-OFF-(PX('ep012','S')[0]-pel('ep012','S'))
except Exception: BX=0.
SHOTS=dict(S=dict(N=130,who=['Bob','Luna'],cast=dict(Bob=('ep012:S',(BX,0,0,0),0),Luna=('ep009:U',(3.95,.35,RISE,-90),0)),bounce=bn),
 R=dict(N=150,who=['Bob'],cast=dict(Bob=RC('R')),bounce=bn),T=dict(N=150,who=['Bob','Luna'],cast=dict(Bob=RC('T'),Luna=('ep009:U',(4.7,.45,RISE,-120),0)),bounce=((1.0,-5.2,3.4),(2.0,0,1.6),320)),B=props.B)
def set_(G):
    K=Kit(G); bpy=K.bpy; shot=G['shot']
    if shot=='B': K.closeup(); return
    K.park(); st=G['st']; G['place'](st['eraser'],1.0,-3.4,rz=.5)
    # the book: cloth cover, pages, gilt line
    cov=K.mat('cover',(.055,.16,.13),rough=.62,bump=(90,.25)); pg=K.mat('pages',(.74,.68,.54),rough=.85,noise=(2,(.80,.75,.62))); gilt=K.mat('gilt',(.72,.50,.18),rough=.3,metal=1); L_,D_=5.6,7.4; cx=XB+L_/2; cy=1.2; t=.075
    K.box('cover0',(L_,D_,t),(cx,cy,t/2),cov,.02); K.box('cover1',(L_,D_,t),(cx,cy,RISE-t/2),cov,.02); K.box('back',(L_,t,RISE),(cx,cy+D_/2,RISE/2),cov,.02); K.box('block',(L_-.24,D_-.16,RISE-2*t),(cx,cy+.04,RISE/2),pg,.01)
    for i in range(26): z=t+.02+(RISE-2*t-.04)*i/25; K.box(f'leaf{i}',(L_-.232,D_-.152,.006),(cx,cy+.04,z),pg,0)
    ball_m=K.mat('ball',(.50,.018,.025),rough=.20,coat=.8,sss=.08,sssr=(.2,.03,.02)); star=K.mat('stripe',(.88,.80,.62),rough=.25,coat=.8)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=128,ring_count=64,radius=RB); ball=bpy.context.object; ball.name='ball'; me=ball.data; me.materials.append(ball_m); me.materials.append(star); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    for p in me.polygons:      # two painted bands show that it rolls
        c=p.center.normalized(); 
        if abs(c.x)<.085 or .30<abs(c.x)<.34: p.material_index=1
    if shot=='S':
        w=K.wood('plank',axis=0); ln=RISE/math.sin(STEEP); x1=XB; x0=XB-ln*math.cos(STEEP); K.box('plank',(ln+.12,1.7,.09),((x0+x1)/2+.03*math.sin(STEEP),0,RISE/2-.045*math.cos(STEEP)+.02),w,.02,(0,-STEEP,0))
        print('BOB x',BX,'ball',XS); K.key(ball,lambda f:((XS+.012*math.sin(f*.19),0,RB+.006),(0,.015*math.sin(f*.19)+.4,.35)))
        return
    # 30 cm wooden ruler with marks
    w=K.wood('rulerw',(.52,.32,.14),(.76,.54,.30),axis=0,rough=.42); mx,mz=ramp(LONG/2-.05,0.); K.box('ruler',(LONG+.3,1.35,.085),(mx,0,mz),w,.02,(0,-TH,0)); ink=K.mat('ink',(.02,.018,.015),rough=.6)
    for i in range(0,301,2):
        s_=.05+i*.025; h=.16 if i%10 else .30; h=h*.7 if i%10 and i%5 else h; x,z=ramp(s_,.044); K.box(f'mk{i}',(.008 if i%10 else .013,h,.003),(x,-.67+h/2,z),ink,0,(0,-TH,0))
    px=PX('ep007','R'); p0=pel('ep007','R'); s_=S0[shot]+(px-p0)+OFF; i_=lambda f:min(max(f-1,0),len(px)-1)
    def fn(f): x,z=ramp(s_[i_(f)],.045+RB); return (x,0,z),(0,(s_[i_(f)]-s_[0])/RB-TH,0)
    print('RAMP deg',round(math.degrees(TH),2),'ball from',s_[0].round(2),'to',s_[-1].round(2),'of',LONG); K.key(ball,fn)
def faces(G,shot):
    face,eyes,blink=G['face'],G['eyes'],G['blink']; w=lambda *a:list(a)
    if shot=='B':
        face('Luna',dict(browOuterUpLeft=w((1,.1),(14,.9),(60,.7)),browDownRight=w((1,.1),(14,.35),(60,.2)),mouthSmileLeft=w((1,.1),(24,.6),(60,.9)),mouthSmileRight=w((1,.0),(30,.25),(60,.55)),eyeSquint=w((1,.1),(24,.3),(60,.3)),eyeBlink=blink([12,44]))); eyes('Luna',dict(gx=w((1,.8),(16,.8),(24,.0),(60,.0)),gy=w((1,-.2),(16,-.2),(24,.0),(60,.0)))); return
    q=1. if shot=='S' else .4
    face('Bob',dict(browDownLeft=w((1,.7*q),(150,.6*q)),browDownRight=w((1,.7*q),(150,.6*q)),eyeSquint=w((1,.6*q),(150,.4*q)),mouthPress=w((1,.6*q),(60,.8*q),(150,.2)),cheekPuff=w((1,.3*q),(40,.8*q),(80,.4*q),(110,.8*q)),mouthSmile=w((1,0),(60,0 if shot=='S' else .5),(150,0 if shot=='S' else .85)),eyeBlink=blink([30,75,118])))
    if 'Luna' in SHOTS[shot]['who']: face('Luna',dict(mouthSmile=w((1,.2),(60,.3),(150,.8)),browInnerUp=w((1,.4),(150,.4)),eyeBlink=blink([24,66,110])))
