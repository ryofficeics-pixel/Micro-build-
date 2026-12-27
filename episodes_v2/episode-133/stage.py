"""Ep 133: loose wedge stones make an arch, loose square stones a flat row. Both wooden forms under them are lowered; then a brass weight drops on the arch. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,clips
BOOKS=[]; DESK_Z=0.; TOP=0.; N=520; LOW=(136,210); REL=316; SLOW=4.; g_=245/(30*SLOW)**2; R1,R2,D,NS=.90,1.32,.95,9; XA,XF=-1.15,1.42; ZB=.16; ZS=ZB+.72; ZF=ZB+1.30; W=.38; DROP=.46      # arch radii, depth, number of stones; places of arch and flat row; board top, spring line, underside of the flat row, square stone, way the forms go down
WR,WH=.27,.42; HOVER=.42; ztop=ZS+R2-WR*WR/2/R2*.6
low=lambda f:DROP*sm(*LOW,f)
def weight(f):
    if f<REL: return HOVER
    t=f-REL; h=HOVER-.5*g_*t*t
    if h>0: return h
    t0=math.sqrt(2*HOVER/g_); v=.16*g_*t0; u=t-t0; h=v*u-.5*g_*u*u; return max(0.,h)
who=dict(Bob=('ep005:K',(-2.95,-1.35,0,-55),0),Luna=('ep009:U',(2.95,-1.35,0,-145),0)); bn=((-1.2,-6.4,4.2),(0,-.2,1.6),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G):
    K=Kit(G); K.park(); wd=K.wood('board',(.40,.22,.10),(.62,.40,.21),axis=0,rough=.5); fo=K.wood('form',(.62,.42,.22),(.84,.64,.40),axis=0,rough=.55); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); T=[K.mat(f'stone{i}',c,rough=.85,noise=(5.,d,8),bump=(14,.5)) for i,(c,d) in enumerate((((.44,.40,.34),(.60,.56,.48)),((.36,.34,.31),(.52,.49,.44)),((.50,.43,.33),(.64,.57,.45))))]; key=K.mat('keystone',(.55,.22,.13),rough=.85,noise=(5.,(.70,.34,.20),8),bump=(14,.5))
    K.box('board',(5.35,1.45,ZB),(.12,0,ZB/2),wd,.03)
    def prism(nm,P,m,at):
        q=len(P); o=K.mesh(nm,[(x,y,z) for y in(-D/2,D/2) for x,z in P],[tuple(range(q)),tuple(range(q,2*q))[::-1]]+[(i,i+q,(i+1)%q+q,(i+1)%q) for i in range(q)],m,False,at); b=o.modifiers.new('b','BEVEL'); b.width=.016; b.segments=2; b.angle_limit=.6; return o
    e=.004; da=math.pi/NS
    for i in range(NS):
        a0,a1=math.pi-i*da,math.pi-(i+1)*da; an=np.linspace(a0,a1,7); f=lambda r:[(r*math.cos(a)+(e/2)*math.sin((a0+a1)/2)*(1 if a>(a0+a1)/2 else -1)*0,r*math.sin(a)) for a in an]; prism(f'wedge{i}',f(R1)+f(R2)[::-1],key if i==NS//2 else T[(i*2)%3],(XA,0,ZS))
    for d in(-1,1): K.box(f'pier{d}',(.52,D+.06,ZS-ZB),(XA+d*(R1+.27),0,(ZS+ZB)/2),T[1],.03); K.box(f'post{d}',(.26,D+.06,ZF+W-ZB),(XF+d*(2*W+.14),0,(ZF+W+ZB)/2),T[1],.03)
    for i in range(4): o=K.box(f'cube{i}',(W-.004,D,W),(0,0,0),T[(i*2+1)%3],.018); K.key(o,lambda f,i=i:((XF+(i-1.5)*W,0,ZF+W/2-low(f)),None))
    # the two forms on their rods
    an=np.linspace(0,math.pi,40); o=prism('formarch',[((R1-.006)*math.cos(a),(R1-.006)*math.sin(a)) for a in an][::-1]+[(R1-.006,-.10),(-R1+.006,-.10)],fo,(0,0,0)); K.key(o,lambda f:((XA,0,ZS-low(f)),None)); o2=K.box('formflat',(4*W-.03,D-.05,.14),(0,0,0),fo,.015); K.key(o2,lambda f:((XF,0,ZF-.07-low(f)),None))
    for nm,x,zt in(('a',XA,ZS-.10),('f',XF,ZF-.14)):
        h=zt-ZB; hb=.13
        for d in(-1,1): K.cyl(f'sleeve{nm}{d}',.085,hb,(x+d*.42,0,ZB+hb/2),br,None,.012,32)
        for d in(-1,1): r=K.cyl(f'rod{nm}{d}',.05,h+.12,(0,0,0),br,None,.01,24); K.key(r,lambda f,d=d,x=x,zt=zt,h=h:((x+d*.42,0,zt-low(f)-(h+.12)/2),None))
    w=K.lathe('weight',[(0,0),(WR-.03,0),(WR,.03),(WR,WH-.03),(WR-.03,WH),(.10,WH),(.07,WH+.03),(.07,WH+.09),(.12,WH+.12),(.14,WH+.17),(.12,WH+.22),(0,WH+.24)],br,n=80); K.key(w,lambda f:((XA,0,ztop+weight(f)),None)); clips(K,'clip',(XA,0,ztop+HOVER+WH+.17),11.,REL,grip=.14)
def faces(G,shot): watch(G,REL-120,True)
if __name__=='__main__':
    print('forms down at',LOW,'weight lands at',round(REL+math.sqrt(2*HOVER/g_),1),'weight g',round(math.pi*(WR*4)**2*WH*4*8.5)); rho=2.4; ma=rho*D*4*math.pi*((R2*4)**2-(R1*4)**2)/2; print('arch g',round(ma)); k=(R1+R2)/2; print('span cm',R1*8,'arch top',round(ZS+R2,2),'rod floor clearance',round(ZS-.10-DROP-ZB,2),round(ZF-.14-DROP-ZB,2))
