"""Ep 151: a small and a big balloon on one pipe with a closed tap. The tap opens: the small one empties itself into the big one. Rubber pressure law and the flow through the tap are solved. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch
BOOKS=[]; DESK_Z=0.; TOP=0.; N=330; OPEN=(112,124); R0=.30; RA,RB=.68,.98; XS=(-1.38,1.30); ZP=1.02; ZN=1.52; PK=7.; FL=.0030      # tap turns; radius of an empty balloon; start radii; places; pipe height; nozzle tops; rubber (kPa); flow per frame at 1 kPa
press=lambda r:PK*((R0/r)-(R0/r)**7) if r>R0 else 0.      # kPa: thin rubber ball, first rises steeply, then falls as it grows
def solve():
    a,b=RA**3,RB**3; O=[]
    for f in range(N+4):
        O.append((a**(1/3),b**(1/3)))
        for _ in range(20):
            q=FL*sm(*OPEN,f)*math.copysign(math.sqrt(abs(press(a**(1/3))-press(b**(1/3)))),press(a**(1/3))-press(b**(1/3)))/20; a-=q; b+=q
    return np.array(O)
SOL=solve(); rad=lambda i,f:float(SOL[min(max(int(f),0),N+3),i])
who=dict(Bob=('ep005:K',(-2.55,-1.75,0,-55),0),Luna=('ep009:U',(2.75,-1.75,0,-142),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.2),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def prof(r,n=56):
    """outline of a balloon of radius r on a nozzle (z 0 = nozzle top): a ball, drawn out into the neck"""
    P=[(.112,-.20),(.128,-.19),(.128,-.165),(.112,-.15),(.108,-.02)]; t0=math.asin(min(.95,.105/r))
    for t in np.linspace(t0,math.pi,n): z=r*(1-math.cos(t)); s=max(0,math.cos(t)); P.append((r*math.sin(t) if t<math.pi-1e-6 else 1e-4,z*(1+.0*s)+.16*r*(1-s**5)))
    return P
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); wd=K.wood('base',(.40,.22,.10),(.62,.40,.21),axis=0,rough=.5); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); st=K.mat('steel',(.75,.75,.77),rough=.2,metal=1); re=K.mat('taped',(.78,.05,.03),rough=.3,coat=.5); wh=K.mat('dialw',(.92,.91,.87),rough=.5); bk=K.mat('dialb',(.03,.03,.035),rough=.4)
    K.box('base',(4.3,1.2,.16),(0,0,.08),wd,.03)
    for x in XS: K.cyl(f'leg{x}',.09,ZP-.16,(x,0,.16+(ZP-.16)/2),br,None,.01,40); K.lathe(f'foot{x}',[(0,.16),(.26,.16),(.26,.20),(.12,.25),(.09,.30)],br,(0,0,0),48).location=(x,0,0)
    K.cyl('pipe',.085,XS[1]-XS[0],((XS[0]+XS[1])/2,0,ZP),br,(0,math.pi/2,0),.01,40)
    for i,x in enumerate(XS):
        K.lathe(f'elbow{i}',[(0,-.13),(.09,-.12),(.13,-.06),(.14,0),(.13,.06),(.10,.12),(.095,ZN-ZP),(.08,ZN-ZP+.01),(0,ZN-ZP)],br,(x,0,ZP),48)
        c=(.72,.03,.025) if i==0 else (.03,.16,.62); m=K.mat(f'rubber{i}',c,rough=.14,coat=.6,sss=.15,sssr=(.3,.05,.03) if i==0 else (.05,.1,.3),alpha=.88); V=[]; k=72
        for f in TT:
            P=prof(rad(i,f)); V.append([(p*math.cos(a),p*math.sin(a),z) for p,z in P for a in np.linspace(0,2*math.pi,k,endpoint=False)])
        n=len(prof(1.)); o=K.mesh(f'balloon{i}',V[0],[(q*k+j,q*k+(j+1)%k,(q+1)*k+(j+1)%k,(q+1)*k+j) for q in range(n-1) for j in range(k)],m,True); o.location=(x,0,ZN); K.anim(o,V)
        # pressure gauge on each side of the tap
        gx=-.68 if i==0 else .42; K.cyl(f'gstem{i}',.04,.30,(gx,0,ZP+.20),br,None,.006,24); gz=ZP+.62; K.cyl(f'gcase{i}',.34,.14,(gx,-.02,gz),st,(math.pi/2,0,0),.02,64); K.cyl(f'gface{i}',.30,.012,(gx,-.094,gz),wh,(math.pi/2,0,0),.002,64)
        an=lambda p:math.radians(135-270*p/4.)      # 0..4 kPa over 270 degrees
        for j in range(9):
            a=an(j*.5); L=.075 if j%2==0 else .045; K.box(f'tick{i}{j}',(.014,.006,L),(gx-math.sin(a)*(.275-L/2),-.103,gz+math.cos(a)*(.275-L/2)),bk,0,(0,-a,0))
        h=K.box(f'needle{i}',(.022,.008,.27),(0,0,0),re,0); [setattr(v.co,'z',v.co.z+.095) for v in h.data.vertices]; K.key(h,lambda f,i=i,gx=gx,gz=gz:((gx,-.112,gz),(0,-an(press(rad(i,f))),0))); K.cyl(f'hub{i}',.03,.03,(gx,-.115,gz),bk,(math.pi/2,0,0),.004,24)
    K.cyl('tapbody',.17,.30,(-.04,0,ZP),br,(math.pi/2,0,0),.02,48); h=K.box('taphandle',(.50,.07,.12),(0,0,0),re,.03); K.key(h,lambda f:((-.04,-.20,ZP),(0,math.pi/2*(1-sm(*OPEN,f)),0))); K.cyl('tapaxle',.05,.14,(-.04,-.17,ZP),st,(math.pi/2,0,0),.006,24)
def faces(G,shot): watch(G,OPEN[1]+16,True)
if __name__=='__main__': print([(f,round(rad(0,f),3),round(rad(1,f),3),round(press(rad(0,f)),2),round(press(rad(1,f)),2)) for f in(100,130,150,170,190,210,230,250,280,329)])
