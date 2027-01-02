"""Ep 190: a cam-lifted hammer drops on a crystal between two plates; a spark jumps between two wired balls. Units: 1 = 4 cm; z 0 = desk."""
import sys,os,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,ride,rot,curve
BOOKS=[]; DESK_Z=0.; TOP=0.; N=600; PER=120; HIT0=64; FALL=5; PX,PZ=-1.38,1.78; CX,CZ=-2.23,1.68; RC=.38; TL,AR=.95,1.05; HX=PX+AR; PEG=.055      # hits at 64+120k; pivot; wheel; peg circle; tail and arm lengths
HITS=[HIT0+PER*k for k in range(-1,6)]
def peg(phi): return CX+RC*math.cos(phi),CZ+RC*math.sin(phi)
def push(phi):
    """tilt of the arm (head up = positive) while the peg presses on its tail, or None"""
    x,z=peg(phi); dx,dz=PX-x,PZ-z; d=math.hypot(dx,dz)
    if x>PX or d>TL or math.cos(phi)<-.35: return None
    a=math.atan2(dz,dx)+math.asin(min(1,(PEG+.05)/d)); return a if a>0 else None
g_=np.linspace(0,2*math.pi,7201); REL=next(-q for q in g_ if math.cos(-q)>-.35 and push(-q) is None and push(-q+.002) is not None); TMAX=push(REL+.001)
def phi(f): return REL-2*math.pi*(f-(HIT0-FALL))/PER
def tilt(f):
    k=math.floor((f-(HIT0-FALL))/PER); s=f-(HIT0-FALL)-k*PER
    if s<FALL: return TMAX*(1-(s/FALL)**2)
    if s<FALL+9: u=(s-FALL)/9; return .10*4*u*(1-u)
    if s<FALL+14: u=(s-FALL-9)/5; return .022*4*u*(1-u)
    p=push((phi(f)+math.pi)%(2*math.pi)-math.pi); return p or 0.
def zap(f): return max([math.exp(-(f-h)/1.3) if 0<=f-h<5 else 0. for h in HITS])
who=dict(Bob=('ep005:K',(-2.95,-1.80,0,-35),0),Luna=('ep009:U',(2.45,-1.70,0,-150),0)); bn=((-1.2,-6.4,5.2),(0,-.2,1.6),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); wd=K.wood('base',axis=0); wz=K.wood('postw',axis=2); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); st=K.mat('steel',(.42,.42,.45),rough=.28,metal=1); blk=K.mat('ebon',(.025,.024,.025),rough=.35,coat=.3); hx=(math.pi/2,0,0)
    K.box('board',(5.0,1.5,.14),(-.33,0,.07),wd,.03)
    # crystal between two plates on an insulating foot
    K.cyl('foot',.46,.30,(HX,0,.29),blk,None,.03,56); K.cyl('plo',.42,.09,(HX,0,.485),br,None,.02,64); zc0,zc1=.53,1.30; q=[]; a=np.linspace(0,2*math.pi,6,endpoint=False)+.26
    for z,r in((zc0,.27),(zc0+.03,.29),(zc1-.20,.29),(zc1-.02,.17),(zc1,.15)): q+=[(r*math.cos(t),r*math.sin(t),z) for t in a]
    c=K.mesh('quartz',q,[tuple(range(6))[::-1],tuple(range(24,30))]+[(i*6+j,i*6+(j+1)%6,(i+1)*6+(j+1)%6,(i+1)*6+j) for i in range(4) for j in range(6)],K.mat('quartzm',(.93,.96,1.),rough=.02,trans=1,ior=1.54,bump=(3,.05)),False,(HX,0,0)); c.visible_shadow=False; bv=c.modifiers.new('b','BEVEL'); bv.width=.012; bv.segments=2
    dz=lambda f: -.012*max([math.exp(-abs(f-h)/2.) if f>=h else 0. for h in HITS]); pu=K.cyl('pup',.34,.10,(0,0,0),br,None,.02,64); K.key(pu,lambda f:((HX,0,zc1+.05+dz(f)),(0,0,0)))
    # hammer on its pivot; tail pressed down by the peg of the wheel
    P=(PX,0,PZ); arm=K.box('arm',(AR+TL,.13,.10),(PX+(AR-TL)/2,0,PZ),wd,.02); zh=zc1+.10; hd=[K.cyl('head',.21,PZ+.16-zh-.05,(HX,0,(PZ+.16+zh+.05)/2),st,None,.03,56),K.cyl('nose',.12,.10,(HX,0,zh+.05),st,None,.02,40)]; tp=K.box('tplate',(.50,.15,.02),(PX-TL+.25,0,PZ+.052),br,.005)
    ride(K,[arm,tp]+hd,lambda f: rot(P,(0,1,0),-tilt(f)))
    K.cyl('pin',.045,.62,P,br,hx,.01,24)
    for s in(-1,1): K.box(f'pp{s}',(.17,.13,PZ+.02),(PX,s*.20,(PZ+.02)/2+.10),wz,.02)
    W=[K.cyl('wheel',.53,.09,(0,0,0),wd,hx,.02,72),K.cyl('hub',.10,.16,(0,-.02,0),br,hx,.02,32),K.cyl('peg',PEG,.36,(RC,-.21,0),br,hx,.01,24),K.cyl('axl',.05,.62,(0,.28,0),br,hx,.01,24)]
    def Mw(f): m=rot((0,0,0),(0,1,0),-phi(f)); m[:3,3]=(CX,.26,CZ); return m
    ride(K,W,Mw); K.box('wpost',(.20,.16,CZ+.12),(CX,.47,(CZ+.12)/2+.10),wz,.02)
    # two balls on glass posts, wired to the plates
    ZB,RB,XG,GP=1.62,.17,1.35,.17; gl=K.mat('glassp',(.90,.96,.98),rough=.02,trans=1,ior=1.45); xs=(XG-GP/2-RB,XG+GP/2+RB)
    for i,x in enumerate(xs): K.lathe(f'bal{i}',[(RB*math.sin(t),-RB*math.cos(t)) for t in np.linspace(0,math.pi,40)],br,(x,0,ZB),64); o=K.cyl(f'gp{i}',.065,ZB-RB-.20,(x,0,(ZB-RB-.20)/2+.21),gl,None,.012,32); o.visible_shadow=False; K.cyl(f'gb{i}',.17,.09,(x,0,.18),br,None,.02,40); K.cyl(f'gt{i}',.08,.08,(x,0,ZB-RB),br,None,.015,32)
    red=K.mat('wred',(.62,.05,.03),rough=.4,coat=.3); bk=K.mat('wblk',(.02,.02,.022),rough=.4,coat=.3)
    K.tube('wr1',curve([(HX+.33,-.02,zc1+.05),(HX+.55,-.05,zc1+.10),(.40,-.08,1.22),(.85,-.05,1.42),(xs[0]-.15,0,ZB)],80,9),.024,red); K.tube('wr2',curve([(HX+.41,-.05,.485),(HX+.65,-.30,.32),(.6,-.46,.175),(1.4,-.40,.175),(1.95,-.18,.40),(2.02,-.03,1.2),(xs[1]+.15,0,ZB)],110,9),.024,bk)
    # the spark: a jagged thread, new shape each frame, and its light
    em=K.nt('zapm')[0]; t=em.node_tree; p=next(n for n in t.nodes if n.type=='BSDF_PRINCIPLED'); p.inputs['Base Color'].default_value=(0,0,0,1); p.inputs['Emission Color'].default_value=(.62,.70,1.,1); p.inputs['Emission Strength'].default_value=9.; fr=[]; m=15
    for f in TT:
        g=np.random.default_rng(900+int((f-4)//PER)); u=np.linspace(0,1,m); w=np.sin(math.pi*u); y=np.stack([xs[0]+RB*.93+(GP+RB*.14)*u,.05*w*g.uniform(-1,1,m),ZB+.02+w*(.045*g.uniform(-1,1,m)+.05*g.uniform(.2,1))],1); fr.append(y)          # one shape per hit: a shape that changes between frames smears
    o=K.tube('spark',np.array(fr),.013,em,6); o.visible_shadow=False
    for f in TT: o.hide_render=zap(f)<.03; o.keyframe_insert('hide_render',frame=f)
    P_=K.bpy.data.lights.new('zapL','POINT'); P_.color=(.60,.70,1.); P_.shadow_soft_size=.05; l=K.bpy.data.objects.new('zapL',P_); K.col.objects.link(l); l.location=(XG,-.30,ZB+.25); l.visible_camera=False; l.visible_glossy=False
    for f in TT: P_.energy=30*zap(f); P_.keyframe_insert('energy',frame=f)
def faces(G,shot): watch(G,186,True)
if __name__=='__main__': print('release',round(math.degrees(REL)),'lift',round(math.degrees(TMAX)),'hits',HITS,[(f,round(math.degrees(tilt(f)),1)) for f in range(120,192,6)])
