"""Ep 203: a bell beats under a glass jar while the air is pumped out and let in again; a slack balloon and a gauge show how much air is left. Units: 1 = 4 cm; z 0 = desk."""
import sys,os,math,runpy,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,ride,rot,curve
BOOKS=[]; DESK_Z=0.; TOP=0.; N=600; _S=runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)),'edit_spec.py')); P,T0,air=_S['P'],_S['T0'],_S['air']; XJ,ZP=-.55,.42; RJ=1.22      # strikes; jar position, top of the plate, jar radius
def beat(f):
    """hammer: 0 = on the bell, 1 = drawn back"""
    s=(f-T0)%P; return sm(0,5,s) if s<11 else 1-((s-11)/5)**2
def stroke(f):
    """pump handle, 0 down .. 1 up"""
    return .5-.5*math.cos(2*math.pi*(f-140)/30) if 140<=f<=230 else 0.
who=dict(Bob=('ep005:K',(-2.60,-1.75,0,-35),0),Luna=('ep009:U',(2.75,-1.75,0,-150),0)); bn=((-1.2,-6.4,5.2),(0,-.2,1.6),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); wd=K.wood('base',axis=0); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); st=K.mat('steel',(.5,.5,.53),rough=.25,metal=1); blk=K.mat('blk',(.02,.02,.022),rough=.4,coat=.3); rub=K.mat('rubr',(.06,.06,.065),rough=.7)
    K.cyl('drum',1.42,ZP-.10,(XJ,0,(ZP-.10)/2),wd,None,.04,96); K.cyl('plate',1.50,.10,(XJ,0,ZP-.05),br,None,.025,96); K.lathe('seal',[(RJ-.06,0),(RJ+.06,0),(RJ+.06,.03),(RJ-.06,.03),(RJ-.06,0)],rub,(XJ,0,ZP),96)
    # glass jar with a knob
    z0,H,w=ZP+.032,1.55,.045; a=np.linspace(0,math.pi/2,26); out=[(RJ,0),(RJ,.03)]+[(RJ,H-.03)]+[(RJ*math.cos(t),H+.95*math.sin(t)) for t in a]; inn=[((RJ-w)*math.cos(t),H+(.95-w)*math.sin(t)) for t in a[::-1]]+[(RJ-w,H-.03),(RJ-w,.03),(RJ-w,0),(RJ,0)]
    j=K.lathe('jar',out+inn,K.mat('glass',(.97,.99,.985),rough=0,trans=1,ior=1.35),(XJ,0,z0),128); j.visible_shadow=False
    zt=z0+H+.95; K.lathe('knob',[(0,-.02),(.10,-.02),(.07,.05),(.07,.09),(.15,.15),(.17,.23),(.13,.31),(0,.34)],br,(XJ,0,zt),48)
    # bell on a post, hammer on a springy arm, driven from a small box
    xb,zb=XJ-.28,ZP+1.02; K.cyl('bpost',.045,1.10,(xb,0,ZP+.55),st,None,.01,24); prof=[(.0,.02),(.12,.0),(.26,-.05),(.36,-.14),(.42,-.27),(.44,-.34),(.41,-.34),(.385,-.26),(.33,-.16),(.24,-.08),(.11,-.035),(0,-.02)]; bl=K.lathe('bell',prof[::-1],br,(0,0,0),96); K.key(bl,lambda f:((xb,0,zb+.14),(0,.020*math.exp(-((f-T0)%P)/3.)*math.cos(2.2*((f-T0)%P)),0))); K.cyl('nut',.07,.08,(xb,0,zb+.19),st,None,.02,6)
    xh=xb+.66; K.box('mbox',(.30,.34,.34),(xh+.04,0,ZP+.17),blk,.03); K.cyl('coil',.11,.20,(xh+.04,0,ZP+.43),K.mat('cu',(.72,.30,.12),rough=.3,metal=1,bump=(40,.25)),None,.01,40); PV=np.array([xh,0,ZP+.42]); L=zb-.16-PV[2]
    ham=[K.cyl('rod',.022,L,(xh,0,PV[2]+L/2),st,None,.005,16),K.lathe('ball',[(.085*math.sin(t),-.085*math.cos(t)) for t in np.linspace(0,math.pi,24)],st,(xh,0,PV[2]+L),32)]; hit=-math.asin((.66-.44-.083)/L); ride(K,ham,lambda f: rot(PV,(0,1,0),hit+.30*beat(f)))
    # slack balloon that swells as the air thins
    q=K.lathe('balloon',[(.02,-1.22),(.07,-1.20),(.06,-1.12),(.05,-1.08)]+[(math.sin(t)*(1-.10*(1-math.cos(t))/2*0),-math.cos(t)) for t in np.linspace(.12,math.pi,48)],K.mat('rubberb',(.78,.05,.04),rough=.22,coat=.4,sss=.15),(0,0,0),72); xl,yl=XJ+.66,.10
    def rb(f): return .215*min(1.72,max(.05,air(f))**(-1/4.5))
    K.key(q,lambda f:((xl,yl,ZP+.10+1.0*rb(f)+.05),(0,0,0)))
    for f in TT: r=rb(f); q.scale=(r,r,r*(1.02+.05*(1.72-r/.215))); q.keyframe_insert('scale',frame=f)
    K.tube('tie',np.array([np.linspace((xl,yl,ZP+.005),(xl,yl,ZP+.15+1.0*rb(f)-1.18*rb(f)*1.05),5) for f in TT]),.012,K.mat('cord',(.7,.6,.4),rough=.9))
    # pump with a T handle, pipe to the plate, gauge, valve
    xp=1.75; K.box('pbase',(.95,1.0,.12),(xp,0,.06),wd,.03); K.lathe('pump',[(0,.12),(.36,.12),(.36,.20),(.27,.24),(.27,1.55),(.32,1.58),(.32,1.68),(.07,1.70),(0,1.70)],br,(xp,0,0),64); hz=lambda f:1.80+.62*stroke(f); h=[K.cyl('prod',.045,1.7,(0,0,-.84),st,None,.01,24),K.cyl('phan',.065,.80,(0,0,.04),wd,(0,math.pi/2,0),.03,32)]
    def Mp(f): m=np.eye(4); m[:3,3]=(xp,0,hz(f)); return m
    ride(K,h,Mp)
    K.tube('pipe',curve([(XJ+1.38,-.25,.18),(XJ+1.62,-.25,.18),(1.20,-.18,.26),(xp-.26,-.05,.40)],50,7),.045,rub)
    xg,zg=.98,1.02; hx=(math.pi/2,0,0); K.cyl('gst',.04,zg-.30,(xg,.10,(zg-.30)/2+.03),br,None,.01,24); K.cyl('gft',.24,.07,(xg,.10,.035),wd,None,.02,40); K.cyl('gbody',.34,.16,(xg,.10,zg),br,hx,.03,72); K.cyl('gface',.30,.01,(xg,.018,zg),K.mat('face',(.88,.86,.80),rough=.6),hx,.003,72); ink=K.mat('ink',(.02,.02,.022),rough=.6)
    for i in range(9): t=math.radians(-120+30*i); K.box(f'tk{i}',(.018,.006,.06),(xg+.245*math.sin(t),.011,zg+.245*math.cos(t)),ink,.002,(0,t,0))
    nd=[K.box('ndl',(.022,.006,.26),(0,0,.09),K.mat('nred',(.70,.04,.03),rough=.4),.002),K.cyl('nhub',.035,.02,(0,-.004,0),br,hx,.004,24)]
    def Mg(f): m=rot((0,0,0),(0,1,0),math.radians(-118+236*air(f)+1.5*math.sin(.8*f)*(.04<air(f)<.96))); m[:3,3]=(xg,.002,zg); return m
    ride(K,nd,Mg); K.tube('gpipe',curve([(XJ+1.36,.22,.20),(xg-.06,.26,.20),(xg,.24,.5),(xg,.20,zg-.1)],40,7),.03,br)
    v=[K.cyl('vst',.035,.16,(0,0,-.08),br,None,.008,20),K.box('vwing',(.26,.05,.11),(0,0,.03),K.mat('vred',(.65,.05,.03),rough=.35,coat=.3),.02)]; an=lambda f: math.radians(90*(sm(364,378,f)-sm(440,456,f)))
    def Mv(f): m=rot((0,0,0),(0,0,1),an(f)); m[:3,3]=(XJ-1.02,-.98,ZP+.12); return m
    ride(K,v,Mv)
def faces(G,shot): watch(G,176,True)
if __name__=='__main__': print([(f,round(air(f),2)) for f in(120,150,180,200,226,300,378,400,424,500)],'hits',[T0+P*k for k in range(5)])
