"""Ep 135: a paper-thin road over a gap. Alone it sags to the bottom under a truck; hung on two strings over towers it carries the truck across. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch
BOOKS=[]; DESK_Z=0.; TOP=0.; N=480; HX=1.75; DK=1.05; DW=.46; ZT=2.62; ZL=1.52; XE=2.62; NH=9; YA=1.35; TOPB=DK      # half span, road height, half width, tower top, lowest point of the cable, anchors; rows: bare strip in front (y 0), suspended bridge behind (y YA)
GO=(150,300); go2=(250,430)      # truck on the bare strip; truck on the hung road
xa=lambda f:-2.55+1.72*sm(*GO,f)      # stops where the bare strip has sagged
xb=lambda f:-2.55+5.1*(lambda u:u*u*(3-2*u))(min(1,max(0,(f-go2[0])/(go2[1]-go2[0]))))
def sagA(x,f):
    """bare strip: hangs under its own weight a little, and deep under the truck (chosen depth: until the truck is stuck in the dip)"""
    X=xa(f); u=np.clip((np.asarray(x)+HX)/(2*HX),0,1); own=.10*np.sin(np.pi*u); p=(X+HX)/(2*HX); 
    if p<=0: return own
    p=min(max(p,.02),.98); load=.80*min(1,p*(1-p)*4.2)*np.where(u<p,np.sin(np.pi/2*u/p),np.sin(np.pi/2*(1-u)/(1-p))); return own+load
def sagB(x,f):
    X=xb(f); return .045*np.exp(-((np.asarray(x)-X)/.55)**2)*np.clip(1-(np.asarray(x)/HX)**2,0,1)*(abs(X)<HX+.4)
cab=lambda x,f:ZL+(ZT-ZL)*(np.asarray(x)/HX)**2-sagB(x,f)
who=dict(Bob=('ep005:K',(-2.75,-1.55,0,-40),0),Luna=('ep009:U',(2.75,-1.55,0,-140),0)); bn=((-1.2,-6.4,4.2),(0,-.2,1.8),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def truck(K,nm,col,y,fx,z0):
    """toy truck: body, load, cab, wheels; fx(f) = place, z0(x,f) = road height"""
    m=K.mat(nm+'m',col,rough=.28,coat=.7); dk=K.mat(nm+'t',(.025,.025,.028),rough=.6); gl=K.mat(nm+'g',(.10,.16,.20),rough=.08,coat=1.); st=K.mat(nm+'s',(.7,.7,.72),rough=.25,metal=1); P=[(K.box(nm+'bed',(.52,.34,.07),(0,0,0),m,.015),(-.10,0,.17)),(K.box(nm+'load',(.40,.27,.18),(0,0,0),st,.02),(-.13,0,.30)),(K.box(nm+'cab',(.21,.33,.27),(0,0,0),m,.045),(.24,0,.29)),(K.box(nm+'win',(.11,.335,.10),(0,0,0),gl,.02),(.27,0,.345)),(K.box(nm+'wind',(.02,.26,.10),(0,0,0),gl,.008),(.342,0,.345))]; r=.09
    W=[(K.cyl(f'{nm}wh{i}{d}',r,.07,(0,0,0),dk,None,.02,36),K.cyl(f'{nm}hub{i}{d}',.04,.08,(0,0,0),st,None,.008,20),x,d) for i,x in enumerate((-.24,.22)) for d in(-1,1)]
    def pose(f):
        X=fx(f); a,b=z0(X-.24,f),z0(X+.22,f); th=math.atan2(b-a,.46); return X,(a*.22+b*.24)/.46,th
    for o,(x,yy,z) in P: K.key(o,lambda f,x=x,yy=yy,z=z:((lambda X,Z,t:((X+x*math.cos(t)-z*math.sin(t),y+yy,Z+x*math.sin(t)+z*math.cos(t)),(0,-t,0)))(*pose(f))))
    for wh,hb,x,d in W:
        for o in(wh,hb): K.key(o,lambda f,x=x,d=d:((lambda X,Z,t:((X+x*math.cos(t)-r*math.sin(t),y+d*.17,Z+x*math.sin(t)+r*math.cos(t)),(math.pi/2,0,0)))(*pose(f))))
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); wd=K.wood('bank',(.40,.22,.10),(.62,.40,.21),axis=0,rough=.5); tw=K.wood('tower',(.50,.30,.14),(.76,.53,.30),axis=2,rough=.45); rd=K.mat('road',(.62,.60,.55),rough=.75); wl=K.mat('line',(.93,.92,.88),rough=.7); sg=K.mat('string',(.74,.05,.03),rough=.65); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1)
    for d in(-1,1): K.box(f'bank{d}',(1.35,YA+1.35,DK-.02),(d*(HX+.10+.675),YA/2,(DK-.02)/2),wd,.03)
    x=np.linspace(-HX-.75,HX+.75,140); h=.012
    def strip(nm,y,s,w,m,dz=0):
        F=[]
        for f in TT:
            z=DK+.0-np.where(np.abs(x)<HX,s(x,f),0)+dz; F.append(np.concatenate([np.c_[x,np.full(140,y+e*w),z+q] for e,q in((-1,0),(1,0),(1,-2*h),(-1,-2*h))]))
        n=140; f_=[(a*n+i,a*n+i+1,((a+1)%4)*n+i+1,((a+1)%4)*n+i) for a in range(4) for i in range(n-1)]+[(0,n,2*n,3*n),(4*n-1,3*n-1,2*n-1,n-1)]; o=K.mesh(nm,F[0],f_,m,False); K.anim(o,F); return o
    strip('roadA',0,sagA,.34,rd,h*1.2); strip('roadB',YA,sagB,DW,rd,h*1.2)
    for nm,y,s in(('lineA',0,sagA),('lineB',YA,sagB)): strip(nm,y,s,.018,wl,h*1.2+.004)
    # towers, cables, hangers, anchors
    for d in(-1,1):
        for e in(-1,1): K.box(f'tower{d}{e}',(.16,.13,ZT+.06),(d*(HX+.02),YA+e*(DW+.12),(ZT+.06)/2),tw,.02)
        K.box(f'beam{d}',(.13,2*DW+.35,.14),(d*(HX+.02),YA,ZT-.04),tw,.02); K.box(f'beamlow{d}',(.12,2*DW+.20,.10),(d*(HX+.02),YA,DK-.10),tw,.02)
        for e in(-1,1): K.cyl(f'anchor{d}{e}',.05,.14,(d*XE,YA+e*(DW+.12),DK+.04),br,None,.012,24)
    hx=np.linspace(-HX,HX,NH+2)[1:-1]
    for e in(-1,1):
        y=YA+e*(DW+.12); F=[]
        for f in TT: u=np.linspace(-HX,HX,61); z=cab(u,f)+.10; F.append(np.r_[[(-XE,y,DK+.07)],np.c_[u,np.full(61,y),z],[(XE,y,DK+.07)]])
        K.tube(f'cable{e}',np.array(F),.024,sg,8)
        for i,hx_ in enumerate(hx): K.tube(f'hang{e}{i}',np.array([[(hx_,y,float(cab(hx_,f))+.10),(hx_,y,float(DK-sagB(hx_,f))-.03),(hx_,y-e*.13,float(DK-sagB(hx_,f))-.035)] for f in TT]),.011,sg,6)
    truck(K,'truckA',(.03,.20,.62),0,xa,lambda X,f:DK+h*1.2-(float(sagA(X,f)) if abs(X)<HX else 0)); truck(K,'truckB',(.80,.42,.02),YA,xb,lambda X,f:DK+h*1.2-(float(sagB(X,f)) if abs(X)<HX else 0))
def faces(G,shot): watch(G,GO[1]-60,True)
if __name__=='__main__':
    print('bare strip deepest',round(max(float(sagA(x,N).max()) for x in[np.linspace(-HX,HX,99)]),2),'of',DK); print('truck b x at',[(f,round(xb(f),2)) for f in range(250,481,30)]); r=(ZT-ZL)/(2*HX); print('cable sag share',round(r,2),'pull at the tower / weight carried',round(math.sqrt(1/4+(1/(8*r))**2),2))
