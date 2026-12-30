"""Ep 179: a stick pushed into a jar of rice; the rice is pressed tight; the stick then lifts the whole jar. Units: 1 = 4 cm; z 0 = desk."""
import sys,os,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,glassware
BOOKS=[]; DESK_Z=0.; TOP=0.; N=580; REL=136; R,H=.98,1.95; ZF=.14; LV=1.62; SK=.90; P0,P1=258,290; UP=374; LS=2.7; ZBM=5.75       # jar; rice level; how much is left of the level after pressing; pressing; lift; stick; beam
def level(f): return LV*(1-(1-SK)*sm(P0+8,P1,f))
def lift(f): return 1.02*sm(UP,UP+44,f)+.012*math.sin(.10*(f-UP))*sm(UP+30,UP+60,f)
def spin(f): return .10*math.sin(.035*(f-UP))*sm(UP+10,UP+60,f)
def tip(f): return ZF+.16+(2.05)*(1-sm(REL,REL+46,f))+.010*math.sin(.09*f)*(1-sm(REL,REL+40,f))          # lower end of the stick above the jar's foot
def press(f): return level(f)+ZF+.02+3.2*(1-sm(P0-30,P0+6,f))+3.4*sm(P1+10,P1+44,f)
who=dict(Bob=('ep005:K',(-2.25,-1.60,0,-30),0),Luna=('ep009:U',(2.25,-1.60,0,-150),0)); bn=((-1.2,-6.4,5.2),(0,-.2,1.6),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); wd=K.wood('base',axis=0); wz=K.wood('postw',axis=2); st=K.wood('stickw',(.36,.17,.06),(.56,.30,.13),axis=2,rough=.6); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); co=K.mat('cord',(.62,.52,.36),rough=.9); rg=np.random.default_rng(6)
    jar=glassware(K,'jar',(0,0,0),R,H,wall=.05); K.key(jar,lambda f:((0,0,.026+lift(f)),(0,0,spin(f)))); K.cyl('mat',1.35,.02,(0,0,.010),K.mat('matm',(.10,.24,.42),rough=.8),None,.004,72)
    # rice: grains against the glass and on top, a plain core behind them
    ri=R-.05-.012; core=K.lathe('core',[(0,0),(ri-.085,0),(ri-.085,LV-.07),(.10,LV-.09),(0,LV-.09)],K.mat('corem',(.42,.38,.29),rough=1.),(0,0,0),64)
    th,ph=np.meshgrid(np.linspace(0,math.pi,6),np.linspace(0,2*math.pi,7,endpoint=False),indexing='ij'); D=np.stack([np.sin(th)*np.cos(ph)*.030,np.sin(th)*np.sin(ph)*.030,np.cos(th)*.092],-1).reshape(-1,3); FS=np.array([(i*7+j,(i+1)*7+j,(i+1)*7+(j+1)%7,i*7+(j+1)%7) for i in range(5) for j in range(7)])
    def rotm(z,x): z=z/np.linalg.norm(z); x=x-z*(x@z); x/=np.linalg.norm(x); return np.stack([x,np.cross(z,x),z],1)
    V=[];F=[];n=0
    def put(p,ax,nm):
        nonlocal n; s=rg.uniform(.88,1.12); V.append((D*s)@rotm(ax,nm).T+p); F.append(FS+n); n+=len(D)
    rows=int(LV/.050)
    for i in range(rows):
        m=int(2*math.pi*ri/.125)
        for j in range(m):
            for q in range(2):
                a=2*math.pi*(j+rg.uniform(-.45,.45))/m; z=min(LV-.03,max(.035,(i+.5)*.050+rg.uniform(-.03,.03))); r=ri-.033-q*.045; t=rg.uniform(-1,1)*(.9 if i else .2); e=np.array([math.cos(a),math.sin(a),0]); ta=np.array([-math.sin(a),math.cos(a),0]); put(e*r+[0,0,z],ta*math.cos(t)+np.array([0,0,1])*math.sin(t)+e*rg.uniform(-.08,.08)*(q==1),e)
    for i in range(1500):
        r=(ri-.05)*math.sqrt(rg.uniform(.012,1)); a=rg.uniform(0,6.283); t=rg.uniform(0,3.14); put(np.array([r*math.cos(a),r*math.sin(a),LV-.045+.035*rg.uniform(-1,1)]),np.array([math.cos(t),math.sin(t),rg.uniform(-.25,.25)]),np.array([0,0,1.]))
    rice=K.mesh('rice',np.concatenate(V),np.concatenate(F),K.mat('ricem',(.86,.82,.70),rough=.45,coat=.25,sss=.25,sssr=(.10,.08,.05))); 
    for o in(core,rice):
        K.key(o,lambda f:((0,0,.02+ZF+.004+lift(f)),(0,0,spin(f))))
        for f in TT: o.scale=(1,1,level(f)/LV); o.keyframe_insert('scale',frame=f)
    # stick with an eye, on a cord from the beam
    s=[K.lathe('stick',[(0,0),(.05,.0),(.10,.06),(.115,.12),(.115,LS-.03),(.09,LS),(0,LS)],st,(0,0,0),40),K.lathe('eye',[(0,LS-.02),(.05,LS-.01),(.05,LS+.08),(.025,LS+.12),(0,LS+.13)],br,(0,0,0),24)]; zs=lambda f:.02+tip(f)+lift(f)
    for o in s: K.key(o,lambda f:((0,0,zs(f)),(0,0,spin(f))))
    K.tube('cord',np.array([np.linspace((0,0,zs(f)+LS+.11),(0,0,ZBM),6) for f in TT]),.022,co)
    # presser: a wooden ring round the stick, on two rods
    pr=K.lathe('ring',[(.20,0),(.80,0),(.82,.02),(.82,.12),(.80,.14),(.20,.14),(.18,.12),(.18,.02),(.20,0)],wd,(0,0,0),72); K.key(pr,lambda f:((0,0,.02+press(f)),(0,0,0)))
    for q in(-1,1): o=K.cyl(f'rod{q}',.035,4.2,(0,0,0),br,None,.008,20); K.key(o,lambda f,q=q:((q*.55,0,.02+press(f)+.13+2.1),(0,0,0)))
    for q in(-1,1): K.box(f'post{q}',(.20,.20,ZBM),(q*1.95,1.05,ZBM/2+.10),wz,.02); K.box(f'pf{q}',(.70,1.4,.12),(q*1.95,.80,.06),wd,.02); K.box(f'arm{q}',(.16,1.21,.16),(q*1.95,.515,ZBM+.05),wz,.02)
    K.box('beam',(4.2,.20,.18),(0,0,ZBM+.09),wd,.02)
def faces(G,shot): watch(G,UP+12,True)
if __name__=='__main__': print([(f,round(level(f),2),round(tip(f),2),round(press(f),2),round(lift(f),2)) for f in(1,150,185,234,262,280,292,320,360,390,420,470)])
