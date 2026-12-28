"""Ep 136: a floating table (tensegrity): the top hangs from one short string in the middle and is kept level by three outer strings. A weight goes on it; then the middle string is cut. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,clips
BOOKS=[]; DESK_Z=0.; TOP=0.; N=470; PUT=(70,150); CUT=356; SLOW=4.; g_=245/(30*SLOW)**2; T_=.16; H=2.35; RA=1.18; HU=1.38; HL=.98      # plate thickness, underside of the top, radius of the outer strings, tip of the lower arm, tip of the upper arm (it is the lower one: the string between them pulls)
WR,WH=.34,.46
sag=lambda f:.012*sm(PUT[1]-4,PUT[1]+3,f)*(1+.8*math.exp(-max(0,f-PUT[1])/9)*math.cos(.7*(f-PUT[1])))*(f<CUT)      # the strings stretch a hair under the weight
FALL=HU-HL-.0      # after the cut the upper arm drops until the plates' hooks meet
def drop(f):
    if f<CUT: return sag(f)
    t=f-CUT; z=.5*g_*t*t+.012; m=H-T_-HL_TOP
    if z<m: return z
    t0=math.sqrt(2*(m-.012)/g_); v=.22*g_*t0; u=t-t0; return m-max(0,v*u-.5*g_*u*u)
HL_TOP=1.62      # height of the lower frame's own top: the falling plate comes to rest on it
def wz(f): return 2.6*(1-sm(*PUT,f))      # weight comes down on its hook
who=dict(Bob=('ep005:K',(-2.55,-1.1,0,-50),0),Luna=('ep009:U',(2.55,-1.1,0,-145),0)); bn=((-1.2,-6.4,4.2),(0,-.2,1.8),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); wd=K.wood('plate',(.45,.27,.13),(.72,.50,.29),axis=0,rough=.45); wl=K.wood('plate2',(.30,.16,.07),(.52,.32,.17),axis=0,rough=.45); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); C=[K.mat('red',(.78,.05,.03),rough=.6),K.mat('blue',(.03,.20,.66),rough=.6)]; q=(math.pi/2,0,0)
    # lower frame: plate, post on the left, arm to the middle; upper frame: plate, post on the right, arm to the middle underneath the lower arm
    K.cyl('plateL',1.42,T_,(0,0,T_/2),wl,None,.03,128); K.box('postL',(.17,.30,HL_TOP-T_),(-.62,0,(HL_TOP+T_)/2),wl,.02); K.box('armL',(.79,.28,.166),(-.62+.085+.235,0,HL_TOP-.087),wl,.02)
    up=[K.cyl('topplate',1.42,T_,(0,0,H+T_/2),wd,None,.03,128),K.box('topost',(.17,.30,H-(HL-.10)),(.62,0,(H+HL-.10)/2),wd,.02),K.box('toparm',(.79,.28,.166),(.62-.085-.235,0,HL-.013),wd,.02)]
    zU=HL_TOP-.17; zD=HL+.07      # string from the lower arm's underside down to the upper arm's top
    for o in up: z0=o.location.copy(); K.key(o,lambda f,z0=z0:((z0.x,z0.y,z0.z-drop(f)),None))
    K.lathe('eyeL',[(.0,-.05),(.045,-.03),(.05,0),(0,.02)],br,(0,0,zU),24); e=K.lathe('topeye',[(.0,.05),(.045,.03),(.05,0),(0,-.02)],br,None or (0,0,zD),24); K.key(e,lambda f:((0,0,zD-drop(f)),None))
    # the middle string: whole, then two ends
    m=24; P=[]; P2=[]
    for f in TT:
        a,b=zU-.03,zD-drop(f)+.03; c=(a+b)/2+.06; t=max(0,f-CUT)
        if t==0: u=np.linspace(0,1,m); P.append(np.c_[0*u,0*u,a+(c-a)*u]); P2.append(np.c_[0*u,0*u,b+(c-b)*u])
        else:
            L1=a-c_; u=np.linspace(0,1,m); sw=.5*math.exp(-t/22)*math.sin(.42*t); P.append(np.c_[L1*u*np.sin(sw*u),0*u,a-L1*u*np.cos(sw*u)]); r=.085; k=sm(0,10,t); th=u*3.6*k; z=np.cumsum(np.r_[0,np.cos(th[1:])])*L2/(m-1); x=np.cumsum(np.r_[0,np.sin(th[1:])])*L2/(m-1); P2.append(np.c_[x,0*u-.0,np.maximum(b+z,b-.02)])
        if t==0: c_=c; L2=c-b
    K.tube('midstring',np.array(P),.022,C[0],10); K.tube('midstring2',np.array(P2),.022,C[0],10)
    # three outer strings, slack after the cut
    for i in range(3):
        a=math.radians(90+120*i) if i else math.radians(90); x,y=RA*math.cos(a),RA*math.sin(a); L=H-T_; F=[]
        for f in TT:
            d=drop(f); h=L-d; ex=max(0,L-h-.02); u=np.linspace(0,1,40); bow=math.sqrt(max(0,ex)*L*.40); s=np.sin(np.pi*u); F.append(np.c_[x+bow*math.cos(a)*s,y+bow*math.sin(a)*s,T_+h*u-.10*bow*np.sin(2*np.pi*u)])
        K.tube(f'cord{i}',np.array(F),.020,C[1],8); K.cyl(f'studb{i}',.05,.05,(x,y,T_+.02),br,None,.01,24); s=K.cyl(f'topstud{i}',.05,.05,(x,y,H-.02),br,None,.01,24); K.key(s,lambda f,x=x,y=y:((x,y,H-.02-drop(f)),None))
    w=K.lathe('weight',[(0,0),(WR-.03,0),(WR,.03),(WR,WH-.03),(WR-.03,WH),(.10,WH),(.07,WH+.03),(.07,WH+.09),(.12,WH+.12),(.14,WH+.17),(.12,WH+.22),(0,WH+.24)],br,n=80); K.key(w,lambda f:((0,0,H+T_+wz(f)-(drop(f) if f>PUT[1] else 0)),None))
    # hook rod that lowers the weight, then opens and leaves
    st=K.mat('clipsteel',(.7,.7,.72),rough=.25,metal=1); hz=lambda f:H+T_+wz(f)+WH+.46+3.2*sm(PUT[1]+14,PUT[1]+60,f); r=K.cyl('cliprod',.03,7,(0,0,0),st); K.key(r,lambda f:((0,0,hz(f)+3.5),None)); y=K.box('clipyoke',(.12,.12,.10),(0,0,0),st,.02); K.key(y,lambda f:((0,0,hz(f)),None))
    for d in(-1,1):
        j=K.box(f'clipjaw{d}',(.12,.05,.36),(0,0,0),st,.012)
        for v in j.data.vertices: v.co.z-=.15
        K.key(j,lambda f,d=d:((0,d*.14,hz(f)),(d*(.04+.5*sm(PUT[1]+4,PUT[1]+12,f)),0,0)))
    # small scissors that cut the middle string: two blades that close at CUT, then draw back
    zc=(zU+zD)/2+.06
    an=np.linspace(0,2*math.pi,28,endpoint=False); q8=np.linspace(0,2*math.pi,8,endpoint=False); aim=math.radians(-45)
    for d in(-1,1):      # blade from the pivot (x 0) to the tip (x 1.2), handle ring behind the pivot
        P=[(-.42,-.13),(-.05,-.06),(1.15,.0),(1.22,.02),(.05,.075),(-.40,-.05)]; V=[(x,y+d*.013,z) for y in(-.011,.011) for x,z in P]; F=[tuple(range(6)),tuple(range(11,5,-1))]+[(i,i+6,(i+1)%6+6,(i+1)%6) for i in range(6)]
        n0=len(V); V+=[(-.60+(.20+.035*math.cos(b))*math.cos(a),d*.013+.035*math.sin(b),-.17+(.15+.035*math.cos(b))*math.sin(a)) for a in an for b in q8]; F+=[(n0+i*8+k,n0+((i+1)%28)*8+k,n0+((i+1)%28)*8+(k+1)%8,n0+i*8+(k+1)%8) for i in range(28) for k in range(8)]
        o=K.mesh(f'blade{d}',[(x,y,z*(-d)) for x,y,z in V],F,K.mat('blade',(.74,.76,.79),rough=.42,metal=.25),True); o.data.materials.append(C[1])
        for f in o.data.polygons:
            f.material_index=int(f.index>=8); f.use_smooth=f.index>=8
        r=lambda f:1.05+7.5*(1-sm(CUT-70,CUT-20,f))+7.5*sm(CUT+12,CUT+62,f); K.key(o,lambda f,d=d:((r(f)*math.cos(aim),r(f)*math.sin(aim),zc),(0,d*(.02+.20*(1-sm(CUT-9,CUT,f))),aim+math.pi)))
def faces(G,shot): watch(G,CUT-20,True)
if __name__=='__main__':
    print('gap between the arms',round((HL_TOP-.17-(HL+.07))*40,1),'mm; plate falls',round((H-T_-HL_TOP)*40+0,1),'mm; lands',round(math.sqrt(2*(H-T_-HL_TOP)/g_)+CUT,1)); print('upper arm bottom clearance after the fall',round(HL-.10-drop(N)-T_,2),'end drop',round(drop(N),3)); print('weight g',round(math.pi*(WR*4)**2*WH*4*8.5))
