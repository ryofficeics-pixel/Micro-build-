"""Ep 20: Bob bounces on a rubber band. Units: 1 = 4 cm; z 0 = desk. Spring from the resting stretch, energy lost per swing QE; slow motion SLOW."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); import props; from props import Kit,smooth as sm
BOOKS=[]; DESK_Z=0.; TOP=0.; SLOW=3.; G_=245/900/SLOW**2; ST=1.25; ZB=8.6; LB=2.05; QE=.24      # resting stretch 5 cm; free loop length; share of energy lost per full swing
W=math.sqrt(G_/ST); ZR=ZB-.35-LB-ST      # height of his hands at rest
Zt=-math.log(1-QE)/(4*math.pi)
def path(shot):
    """height of the hands above the resting point for frames F0..: dropped from the slack band (D), or still swinging gently (H)"""
    F=np.arange(-39,260); z=np.zeros(len(F))
    if shot!='D': return lambda f:.10*math.sin(W*f)
    y,v=ST+.95,0.; t0=14
    for i,f in enumerate(F):
        if f>=t0:
            for s in range(40): a=-G_ if y>ST else -W*W*y-2*Zt*W*v; v+=a/40; y+=v/40
        z[i]=y
    return lambda f:float(z[int(min(max(f+39,0),len(z)-1))])
HAND=1.72; rc=('ep008:D',(0,0,ZR-.98,-70),0,'grip'); cy=lambda s:(lambda f,p=path(s):(0.,0.,p(f),.12*math.sin(f*.021)))
bn=((-1.6,-6.2,3.6),(.4,0,3.),300); lu=('ep009:U',(-1.5,-.75,0,20),0)
SHOTS=dict(H=dict(N=130,who=['Bob','Luna'],cast=dict(Bob=rc,Luna=lu),carry=dict(Bob=cy('H')),bounce=bn),
 D=dict(N=150,who=['Bob','Luna'],cast=dict(Bob=rc,Luna=lu),carry=dict(Bob=cy('D')),bounce=bn))
def set_(G):
    K=Kit(G); bpy=K.bpy; shot=G['shot']; K.park(); oak=K.wood('oak',(.33,.18,.08),(.55,.33,.16),0,rough=.45); st=K.mat('steel',(.62,.63,.66),rough=.22,metal=1); rb=K.mat('rubber',(.62,.20,.035),rough=.48,sss=.25,sssr=(.4,.12,.04),coat=.1)
    K.box('beam',(6.0,.62,.42),(0,0,ZB+.21),oak,.03)
    for i,x in enumerate((-2.75,2.75)): K.box(f'post{i}',(.5,.55,ZB),(x,0,ZB/2),oak,.03); K.box(f'foot{i}',(.8,2.2,.26),(x,0,.13),oak,.03)
    K.tube('hook',[(0,0,ZB+.02),(0,0,ZB-.12)]+[(0,.12*math.sin(a),ZB-.24+.12*math.cos(a)) for a in np.linspace(0,1.55*math.pi,18)],.034,st,10); ZH=ZB-.35
    l,r=K.fist('Bob','l'),K.fist('Bob','r'); q=np.arange(K.T)<26; l=np.where(q[:,None],l[26],l); r=np.where(q[:,None],r[26],r); mid=(l+r)/2; d=l-r; d/=np.linalg.norm(d,axis=1)[:,None]
    w=K.wood('match',(.62,.42,.22),(.80,.60,.36),0); u=np.linspace(-.48,.48,12); K.tube('Bob_stick',mid[:,None]+d[:,None]*u[None,:,None],.036,w,8)
    # closed loop: over the hook, down both sides, round the stick; bows out when slack, slims when stretched
    P=[]; s=np.linspace(0,1,26)
    for i in range(K.T):
        h=mid[i]; top=np.array([0,0,ZH+.02]); Lz=max(.2,top[2]-h[2]); sl=max(0.,LB-Lz); b=.045+.62*math.sqrt(max(0,sl)*LB)*.8; e=np.cross(d[i],[0,0,1.]); e/=np.linalg.norm(e); ax=np.array([0,1.,0]); pr=np.sin(np.pi*s)**.8
        A=top+(h-top)*s[:,None]+(ax*.035*(1-s)[:,None]+e*.05*s[:,None])+(e*b+d[i]*b*.45)*pr[:,None]*(1 if sl>0 else 0); B=top+(h-top)*s[:,None]-(ax*.035*(1-s)[:,None]+e*.05*s[:,None])-(e*b-d[i]*b*.3)*pr[:,None]*(1 if sl>0 else 0); P.append(np.concatenate([A,[h-np.array([0,0,.05])],B[::-1],[top+np.array([0,0,.03])],A[:1]]))
    K.tube('band',np.array(P),.028,rb,10); p=path(shot); ys=[p(f) for f in range(1,151)]
    print('BAND period frames',round(2*math.pi/W),'real s',round(2*math.pi/(W*30*SLOW),2),'lowest',round(min(ys),2),'at',1+int(np.argmin(ys)),'hands rest z',round(ZR,2),'mid',mid[45].round(2))
def faces(G,shot):
    face,eyes,blink=G['face'],G['eyes'],G['blink']; w=lambda *a:list(a); D=shot=='D'
    face('Bob',dict(browInnerUp=w((1,.5),(16,.6),(26,1),(80,.6),(150,.3)),eyeWide=w((1,.2),(16,.3),(24,1),(60,.6),(150,.2)),jawOpen=w((1,.03),(16,.05),(26,.40 if D else .1),(60,.2),(100,.12)),mouthSmile=w((1,.2),(30,.1),(70,.5),(150,1.)),eyeBlink=blink([8,60,104,138])))
    face('Luna',dict(browInnerUp=w((1,.2),(30,.8 if D else .4),(108,.3)),eyeWide=w((1,.1),(28,.6 if D else .2),(80,.2)),jawOpen=w((1,0),(30,.16 if D else .02),(70,.03)),mouthSmile=w((1,.4),(40,.4),(90,.95)),eyeBlink=blink([12,58,96,132])))
