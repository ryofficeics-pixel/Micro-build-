"""Ep 90: two water cylinders joined by a hose, one three times as wide as the other. 100 g of brass on the narrow piston lifts 800 g of iron on the wide one. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,tight,clips
BOOKS=[]; DESK_Z=0.; TOP=0.; N=300; R1,R2=.30,.90; X1,X2=-1.25,.80; F0=.34; H1,H2=2.10,.55; REL=44; M1,M2=100.,800.      # inner radii, places, floor of the water, water depths at the start; release; grams
T1,T2=.16,.20; L1,L2=2.02,.62; TOP1,TOP2=F0+H1+T1+.22,F0+H2+T2+.46      # piston thickness, rod length, top of each glass
A1,A2=math.pi*(R1*4)**2,math.pi*(R2*4)**2; FR=.9; RES=.0165      # areas (cm2); seal friction (g/cm2); how much the hose slows the flow
def solve():
    q=0.; O=[]      # water moved, cm3
    for f in range(-39,N+6):
        O.append((H1-q/A1/4,H2+q/A2/4))
        if f>=REL:
            for _ in range(20):
                z1,z2=(H1*4-q/A1),(H2*4+q/A2); dp=(M1/A1+z1)-(M2/A2+z2)-FR; q+=max(0.,dp)/RES/30/20*min(1,(f-REL+1)/14)*.040
                if H1-q/A1/4<.22: q=(H1-.22)*4*A1
    return O
SO=solve(); lev=lambda f:SO[min(max(0,f+39),len(SO)-1)]
who=dict(Bob=('ep005:K',(-2.35,-1.75,0,-45),0),Luna=('ep009:U',(2.30,-1.8,0,-145),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.2),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); wx=K.wood('dstand',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); st=K.mat('steel',(.66,.67,.70),rough=.2,metal=1); ir=K.mat('iron',(.045,.05,.06),rough=.42,coat=.25); ru=K.mat('rubber',(.02,.02,.022),rough=.55); gl=K.mat('tubeglass',(.97,.99,.985),rough=0,trans=1,ior=1.47); wa=K.mat('water',(.98,.42,.16),rough=0,trans=1,ior=1.333); rd=K.mat('red',(.75,.03,.02),rough=.35,coat=.4); wh=K.mat('white',(.90,.88,.83),rough=.5)
    K.box('board',(4.7,2.1,.14),(-.15,.05,.07),wx,.03)
    for x,R,top,i in((X1,R1,TOP1,1),(X2,R2,TOP2,2)):
        K.lathe(f'foot{i}',tight([(0,.14),(R+.20,.14),(R+.22,.16),(R+.22,F0+.08),(R+.20,F0+.10),(R+.075,F0+.10),(R+.075,F0-.02),(0,F0-.02)]),br,(x,0,0),96)
        g=K.lathe(f'glass{i}',tight([(R,F0),(R+.07,F0),(R+.07,top-.02),(R+.05,top),(R+.02,top),(R,top-.02),(R,F0)]),gl,(x,0,0),96); g.visible_shadow=False
        # water: closed body that follows the piston
        n=96; a=np.linspace(0,2*math.pi,n,endpoint=False); r_=[0.001,R-.02,R+.004,R+.006,R+.006,R+.004,R-.02,.001]; fr=[]
        for f in TT: h=lev(f)[i-1]; z_=[F0-.01,F0-.01,F0-.004,F0+.02,F0+h-.02,F0+h-.004,F0+h,F0+h]; fr.append(np.stack([np.stack([x+r*np.cos(a),r*np.sin(a),0*a+z],1) for r,z in zip(r_,z_)]).reshape(-1,3))
        o=K.mesh(f'water{i}',fr[0],[(k*n+j,k*n+(j+1)%n,(k+1)*n+(j+1)%n,(k+1)*n+j) for k in range(7) for j in range(n)],wa); K.anim(o,fr); o.visible_shadow=False
        T,L,rr,pr=(T1,L1,.075,.44) if i==1 else (T2,L2,.16,.82); P=[(K.lathe(f'piston{i}',tight([(0,0),(R-.012,0),(R-.004,.02),(R-.004,T-.02),(R-.012,T),(0,T)]),ru,(0,0,0),96),0.),(K.cyl(f'prod{i}',rr,L,(0,0,0),st,bev=.01),T+L/2),(K.lathe(f'plate{i}',tight([(0,0),(pr-.02,0),(pr,.015),(pr,.055),(pr-.02,.07),(0,.07)]),st,(0,0,0),96),T+L)]; t=T+L+.07
        if i==1: P+=[(K.lathe('small',tight([(0,0),(.27,0),(.285,.015),(.285,.60),(.27,.615),(.12,.63),(.09,.68),(.13,.76),(.10,.82),(0,.84)]),br,(0,0,0),64),t)]
        else: P+=[(K.lathe('heavy',tight([(0,0),(.73,0),(.75,.02),(.75,.84),(.73,.86),(.28,.87),(.20,.94),(.26,1.04),(.20,1.11),(0,1.13)]),ir,(0,0,0),96),t),(K.box('needle',(.62,.03,.035),(0,0,0),rd,.008),T+L+.035)]
        for f in TT:
            z=F0+lev(f)[i-1]
            for o,d in P: o.location=(x+(1.05 if o.name.startswith('needle') else 0),0,z+d); o.keyframe_insert('location',frame=f)
    # scale beside the wide piston: one line per millimeter-and-a-half of a centimeter
    zp=F0+H2+T2+L2+.035; K.box('scalepost',(.36,.05,1.5),(X2+1.42,.10,zp-.0),wh,.01); [K.box(f'tk{i}',(.20 if i%2 else .30,.012,.016),(X2+1.42,.07,zp-.4+.125*i),ru,.002) for i in range(9)]; K.box('scalefoot',(.10,.10,zp-.7),(X2+1.42,.14,(zp-.7)/2+.13),st,.01)
    # hose from foot to foot, in front
    t=np.linspace(0,1,60)[:,None]; P0,P1,P2,P3=[np.array(q) for q in((X1,-R1-.20,.26),(X1+.05,-1.55,.24),(X2-.45,-1.9,.24),(X2,-R2-.20,.26))]; C=(1-t)**3*P0+3*(1-t)**2*t*P1+3*(1-t)*t*t*P2+t**3*P3; ho=K.mat('hose',(.98,.42,.16),rough=.03,trans=1,ior=1.36); K.tube('hose',C,.095,ho,20); [K.cyl(f'nip{i}',.13,.16,(x,-r-.24,.26),br,(math.pi/2,0,0),.02) for i,x,r in((1,X1,R1),(2,X2,R2))]
    clips(K,'tw',(X1,0,F0+H1+T1+L1+.07+.78),7.2,REL,.12)
def faces(G,shot): watch(G,REL+20,True)
if __name__=='__main__': print('pressures',round(M1/A1,1),round(M2/A2,1),'area ratio',A2/A1); print([(f,round(lev(f)[0],2),round((lev(f)[1]-H2)*40,1)) for f in(0,44,60,80,100,130,160,200,250,299)])
