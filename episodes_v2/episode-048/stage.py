"""Ep 48: Bob conducts three metronomes, but none of them follows him. Luna puts their board on two cans and gives it a nudge: each swing now pushes the board, the board pushes the others, and soon they tick as one. Solved after Pantaleone (2002).
Scenes: U (board flat on the desk, no agreement), T (on the cans). Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm
BOOKS=[]; DESK_Z=0.; TOP=0.; UP=np.array([0,0,1.]); SC=.56; RC=.66; ZB=2*RC; TB=.14; XM=[-1.42,0.,1.42]; NS=dict(U=160,T=330); NF=330      # the whole machine is built SC times smaller
OM=2*math.pi*200/60/2      # 200 ticks a minute
DEL=np.array([.004,0.,-.004]); MU=.10; T0=math.radians(22.5); AMP=.95      # small differences between them; the clockwork; board travel in units per radian
def solve(BE,DEL=DEL):      # BE: how much one swing moves the board
    th=np.radians([31.,-24.,8.]); w=np.array([0.,.0,.55]); dt=1/30/60*OM; O=[]
    def acc(th,w):
        # th'' + (1+d) sin th + mu((th/T0)^2-1) th' - be cos th (sum sin th)'' = 0, linear in th''
        s,c=np.sin(th),np.cos(th); F=-(1+DEL)*s-MU*((th/T0)**2-1)*w; A=np.eye(3)-BE*np.outer(c,c); return np.linalg.solve(A,F-BE*c*(s*w*w).sum())
    for f in range(-39,NF+2):
        O.append(np.r_[th,-AMP*BE*3*np.sin(th).sum()])
        for _ in range(60): w=w+acc(th,w)*dt; th=th+w*dt
    return np.array(O)
SOL=dict(U=solve(0.,np.array([.05,0.,-.04])),T=solve(.045))
so=lambda shot,f:SOL[shot][min(max(int(f)+39,0),len(SOL[shot])-1)]
def ticks(shot,a,b):
    """(frame, which) of every tick between frames a and b: each time a pendulum passes the middle"""
    o=[]
    for f in range(a,b):
        for i in range(3):
            p,q=SOL[shot][f+39,i],SOL[shot][f+40,i]
            if p*q<=0 and p!=q: o.append((f+p/(p-q),i))
    return o
fl=lambda f,x,y:(0.,UP); PB,PL=(-1.95,-.30),(1.74,0.); AB=-22.; d_=lambda a:np.array([math.cos(math.radians(a)),math.sin(math.radians(a)),0.])
def beat(shot):      # two hands beat time; in U strictly, then he throws them up; in T he swings along with the middle one
    F,L=d_(AB),d_(AB+90)
    def g(f,Sm):
        if shot=='U': u=math.cos(f*2*math.pi/18); w=sm(-10,2,f); g_=sm(100,114,f); amp=1.
        else: u=so('T',f)[1]/.42; w=sm(150,172,f); g_=0.; amp=.5+.5*sm(190,240,f)
        o={}
        for s,k in(('l',1),('r',-1)):
            p=Sm+F*.36+L*k*(.20+.07*abs(u)*amp)+UP*(-.02+.15*u*amp)+(L*.13*u*amp if shot=='T' else 0); p=p*(1-g_)+(Sm+F*.10+L*k*.40+UP*(.30+.05*math.sin(f*.7)))*g_; d=F*(1-g_)+UP*(.25+g_*.8); o[s]=(p,tuple(d/np.linalg.norm(d)),tuple((-UP*.8-L*k*.5)*(1-g_)+(F*.9)*g_),w)
        return o
    return g
def nudge(f,Sm):      # Luna's palms on the end of the board, then she claps along
    w=1-sm(54,66,f); x=(2.375+so('T',f)[3])*SC+.012; o={s:(np.array([x,k*.13,(ZB+TB*.5)*SC]),(-.35,0,1.),(-1,0,0),w) for s,k in(('l',-1),('r',1))}
    if f>60:
        v=sm(64,80,f); u=abs(so('T',f)[1])/.42; o={s:(Sm+np.array([-.30,k*(.030+.10*u),-.06]),(-.5,0,.85),(0,-k,0),v) for s,k in(('l',-1),('r',1))}
    return o
def won(f,Sm): return {s:(Sm+np.array([-.05,k*.30,-.44]),(0,0,-1.),(0,-k,0),0.) for s,k in(('l',-1),('r',1))}
yw=lambda K_,a:(lambda f:(K_(f)[0]+a,)+tuple(K_(f)[1:]))      # the clips look 35 degrees aside: turn the head back
nod=lambda f:6*(so('T',f)[1]/.42)
TAKES=dict(
 U=dict(N=NS['U'],cast=dict(Bob=dict(clip='shrug2',start=lambda i:12+max(0,i)*.5,x=PB[0],y=PB[1],stand=PB,aim=AB,floor=fl,neck=.4,curl=(50,60,40),hold=beat('U'),lift=lambda f:-7+2*math.cos(f*2*math.pi/18)*(1-sm(96,110,f))+8*sm(100,116,f),keys=lambda f:(-20*sm(108,122,f)+14*math.sin(f*.06)*(1-sm(96,108,f)),4-12*sm(100,114,f),0)),
                            Luna=dict(clip='scare2',start=lambda i:150+max(0,i)*.4,x=PL[0],y=PL[1],stand=PL,aim=190,floor=fl,neck=.4,keys=lambda f:(0,2+3*math.sin(f*.1),0)))),
 T=dict(N=NS['T'],cast=dict(Bob=dict(clip='shrug2',start=lambda i:12+max(0,i)*.3,x=PB[0],y=PB[1],stand=PB,aim=AB,floor=fl,neck=.4,curl=(50,60,40),hold=beat('T'),lift=lambda f:-3-4*sm(150,180,f),keys=lambda f:(-8*(sm(60,80,f)-sm(120,140,f)),4-6*sm(200,230,f),nod(f)*sm(170,200,f))),
                            Luna=dict(clip='scare2',start=lambda i:150+max(0,i)*.2,x=PL[0],y=PL[1],stand=PL,aim=180,floor=fl,neck=.4,hold=nudge,lift=lambda f:-24+20*sm(54,74,f),keys=lambda f:(20*sm(80,100,f),2-4*sm(80,100,f),-.7*nod(f)*sm(170,200,f))))))
for T_ in TAKES.values():
    for c in T_['cast'].values(): c['keys']=yw(c['keys'],33)
bn=((-1.2,-6.4,4.2),(0,-.2,1.2),300)
SHOTS={s:dict(N=NS[s],who=['Bob','Luna'],bounce=bn) for s in TAKES}
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); shot=G['shot']; old=set(o.name for o in K.bpy.data.objects); ZB=0. if shot=='U' else 2*RC; wd=K.wood('board',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); al=K.mat('can',(.72,.73,.75),rough=.25,metal=1); cc=[K.mat('canred',(.55,.03,.03),rough=.3,metal=.6),K.mat('cangreen',(.03,.30,.16),rough=.3,metal=.6)]; st=K.mat('steel',(.75,.75,.76),rough=.2,metal=1); dk=K.mat('dark',(.03,.028,.026),rough=.7); cr=K.mat('cream',(.86,.80,.66),rough=.6); mv=[]; cans=[]
    b=K.box('board',(4.75,1.35,TB),(0,0,0),wd,.03); mv.append((b,np.array([0,0,ZB+TB/2])))
    for j,x in enumerate((-1.35,1.35) if shot=='T' else ()):
        r=RC; o=K.lathe(f'can{j}',[(0,-1.12),(r-.10,-1.12),(r-.08,-1.17),(r-.05,-1.17),(r-.01,-1.08),(r,-1.0),(r,1.0),(r-.01,1.08),(r-.05,1.17),(r-.08,1.17),(r-.10,1.12),(0,1.12)],cc[j],(0,0,0),72); e=K.lathe(f'canend{j}',[(0,-1.125),(r-.10,-1.125),(r-.08,-1.175),(r-.05,-1.175),(r-.035,-1.15)],al,(0,0,0),72); tb=K.box(f'cantab{j}',(.34,.16,.02),(0,0,0),al,.008); s_=[K.box(f'canstripe{j}{q}',(.02,2.0,.10),(0,0,0),cr,.004) for q in range(3)]; cans.append((x,o,e,tb,s_))
    col=[(.62,.05,.04),(.86,.58,.06),(.03,.33,.36)]; H=2.05; w0,w1,d0,d1=.58,.24,.50,.24; rods=[]
    for i,x in enumerate(XM):
        m=K.mat(f'met{i}',col[i],rough=.3,coat=.6); V=[(s*w,t*d,z) for w,d,z in((w0,d0,.06),(w1,d1,H)) for s,t in((-1,-1),(1,-1),(1,1),(-1,1))]; o=K.mesh(f'met{i}',V,[(3,2,1,0),(4,5,6,7)]+[(j,(j+1)%4,4+(j+1)%4,4+j) for j in range(4)],m,False); md=o.modifiers.new('b','BEVEL'); md.width=.05; md.segments=4; mv.append((o,np.array([x,0,ZB+TB])))
        fy=lambda z:-(d0+(d1-d0)*(z-.06)/(H-.06)); wx=lambda z:w0+(w1-w0)*(z-.06)/(H-.06); z0,z1=.42,H-.14; p=K.mesh(f'metface{i}',[(-wx(z0)+.10,fy(z0)-.006,z0),(wx(z0)-.10,fy(z0)-.006,z0),(wx(z1)-.07,fy(z1)-.006,z1),(-wx(z1)+.07,fy(z1)-.006,z1)],[(0,1,2,3)],dk,False); mv.append((p,np.array([x,0,ZB+TB])))
        for q in range(7): z=.72+q*.16; g=K.box(f'metline{i}{q}',(.16 if q%2 else .24,.006,.018),(0,fy(z)-.010,z),cr,0); mv.append((g,np.array([x,fy(z)-.010,ZB+TB+z])))
        for s,t in((-1,-1),(1,-1),(1,1),(-1,1)): g=K.cyl(f'metfoot{i}{s}{t}',.07,.07,(0,0,0),dk); mv.append((g,np.array([x+s*(w0-.12),t*(d0-.10),ZB+TB+.035])))
        rd=K.box(f'rod{i}',(.034,.014,1.62),(0,0,0),st,.003); [setattr(v,'co',v.co+K.V((0,0,.81))) for v in rd.data.vertices]; wg=K.mesh(f'weight{i}',[(sx*(.13 if zz else .09),y,zz*.20+1.02) for zz in(0,1) for sx,y in((-1,-.045),(1,-.045),(1,.03),(-1,.03))],[(3,2,1,0),(4,5,6,7)]+[(j,(j+1)%4,4+(j+1)%4,4+j) for j in range(4)],K.mat('brassw',(.86,.60,.20),rough=.3,metal=.6),False); md=wg.modifiers.new('b','BEVEL'); md.width=.015; md.segments=2; pv=K.cyl(f'pivot{i}',.05,.06,(0,0,0),st,rot=(math.pi/2,0,0)); mv.append((pv,np.array([x,-d0-.03,ZB+TB+.46]))); rods.append((x,rd,wg,np.array([x,-d0-.05,ZB+TB+.46])))
    for f in TT:
        s=so(shot,f); dx=s[3] if shot=='T' else 0.
        for o,p in mv: o.location=p+[dx,0,0]; o.keyframe_insert('location',frame=f)
        for x,o,e,tb,s_ in cans:
            a=dx/2/RC
            for q in(o,e): q.rotation_mode='XYZ'; q.rotation_euler=(math.pi/2,a,0); q.location=(x+dx/2,0,RC); q.keyframe_insert('location',frame=f); q.keyframe_insert('rotation_euler',frame=f)
            tb.rotation_euler=(math.pi/2,a+.4,0); tb.location=(x+dx/2,-1.14,RC); tb.keyframe_insert('location',frame=f); tb.keyframe_insert('rotation_euler',frame=f)
            for j,q in enumerate(s_): u=a+.5+j*2.1; q.rotation_euler=(0,u+math.pi/2,0); q.location=(x+dx/2+RC*math.sin(u),0,RC+RC*math.cos(u)); q.rotation_euler=(0,u-math.pi/2,0); q.keyframe_insert('location',frame=f); q.keyframe_insert('rotation_euler',frame=f)
        for i,(x,rd,wg,p) in enumerate(rods):
            for o in(rd,wg): o.location=p+[dx,0,0]; o.rotation_euler=(.12,s[i],0); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
    E=K.bpy.data.objects.new('machine',None); K.col.objects.link(E); E.scale=(SC,)*3
    for o in list(K.bpy.data.objects):
        if o.name not in old and o is not E and o.parent is None and o.type=='MESH': o.parent=E
def faces(G,shot):
    face,b=G['face'],G['blink']; w=lambda *a:list(a); N=NS[shot]
    if shot=='U':
        face('Bob',dict(browDownLeft=w((1,.3),(50,.8),(100,.9),(120,.3)),browDownRight=w((1,.3),(50,.8),(100,.9),(120,.3)),mouthPress=w((1,.3),(60,.6),(98,.0)),browInnerUp=w((104,.0),(122,.9)),jawOpen=w((98,.0),(112,.55),(126,.2),(140,.4)),mouthFrown=w((60,.0),(112,.7),(N,.7)),eyeBlink=b([24,70,118,150])))
        face('Luna',dict(mouthSmile=w((1,.3),(110,.4),(N,.8)),browInnerUp=w((1,.3),(80,.7)),eyeBlink=b([40,92,138])))
    else:
        face('Luna',dict(mouthPress=w((1,.3),(50,.3),(60,.0)),mouthSmile=w((40,.2),(90,.7),(220,1.),(N,1.)),jawOpen=w((200,.0),(236,.35),(N,.25)),browInnerUp=w((1,.2),(190,.6)),eyeBlink=b([30,84,140,196,262,310])))
        face('Bob',dict(browInnerUp=w((1,.5),(120,.8),(190,1.),(250,.4)),eyeWide=w((110,.1),(190,.7),(250,.2)),mouthFrown=w((1,.5),(90,.3),(140,.0)),mouthSmile=w((140,.0),(200,.5),(236,1.),(N,1.)),jawOpen=w((150,.0),(196,.3),(214,.1),(244,.5),(290,.3)),eyeBlink=b([26,88,146,204,258,312])))
if __name__=='__main__':
    for n in('U','T'):
        SO=SOL[n]; th=SO[:,:3]; v=np.gradient(th,axis=0)*30/OM; ph=np.unwrap(np.arctan2(-v,th),axis=0)
        for f in range(1,NF,28): print(n,f,'behind the middle one by',[round(float(np.degrees((ph[f+39,i]-ph[f+39,1]+np.pi)%(2*np.pi)-np.pi))) for i in(0,2)],'deg; board mm',round(float(np.abs(SO[f+15:f+39,3]).max()*40*SC),1))
