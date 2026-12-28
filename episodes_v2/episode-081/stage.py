"""Ep 81: a battery stands on a magnet; a bent copper wire balances on top and brushes the magnet below. Current runs down the wire through the magnet's field and is pushed sideways: it spins. The second motor has its magnet turned over and spins the other way. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,clips,curve,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; N=363; SLOW=2.; DX=1.28; REL=(119,205); RB,HB,RM,HM,ZB=.39,1.42,.42,.24,.08; ZN=ZB+HM+HB+.07; RW=.020      # motors; release frames; battery, magnet, board; top of the battery's nub; wire
VB,RO=1.45,.42; PHI=.33*math.pi*(RM*.04)**2; LEN=.20; MW=math.pi*(RW*.04)**2*LEN*8900; IW=MW*(.82*.04)**2*.72; FR=5.0e-5; CR=2.6e-6      # volts, ohms; flux of the magnet; wire's mass and inertia; rubbing and air drag
def solve(rel,sg):
    a=w=0.; O=[]
    for f in range(-39,N+6):
        O.append((sg*a,sg*w))
        if f<rel: continue
        for _ in range(60): dt=1/30/SLOW/60; i=(VB-PHI/(2*math.pi)*w)/RO; T=i*PHI/(2*math.pi); w+=(T-FR*(1 if w>0 else 0)-CR*w-.4e-6*w*w*.3)/IW*dt if T>FR or w>0 else 0; w=max(0,w); a+=w*dt
    return O
SO=[solve(REL[0],-1),solve(REL[1],1)]
who=dict(Bob=('ep005:K',(-2.45,-1.75,0,-50),0),Luna=('ep009:U',(2.45,-1.75,0,-145),0)); bn=((-1.2,-6.4,4.2),(0,-.2,1.3),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); wx=K.wood('dstand',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); cu=K.mat('copper',(.88,.40,.21),rough=.13,metal=1); nk=K.mat('nickel',(.78,.77,.75),rough=.10,metal=1); st=K.mat('steel',(.75,.75,.77),rough=.2,metal=1); bk=K.mat('cellblack',(.025,.025,.03),rough=.35,coat=.4); go=K.mat('cellgold',(.80,.52,.16),rough=.25,metal=1); rd=K.mat('mred',(.78,.04,.03),rough=.3,coat=.4); bu=K.mat('mblue',(.03,.14,.60),rough=.3,coat=.4)
    K.box('board',(4.3,1.5,ZB),(0,0,ZB/2),wx,.02); z0=RW+.004
    h=curve([(0,0,ZN+RW),(.07,0,ZN+RW+.02),(.20,0,ZN+.26),(.45,0,ZN+.44),(.75,0,ZN+.32),(.93,0,ZN-.10),(.95,0,ZN-.65),(.88,0,ZN-1.15),(.70,0,ZB+HM*.55),(RM+RW+.05,0,ZB+HM*.5)],70,9); h[0]=(0,0,ZN+RW); q=np.linspace(0,.75,12)[1:]; arc=np.stack([(RM+RW+.004)*np.cos(q),(RM+RW+.004)*np.sin(q),np.full(11,ZB+HM*.5)],1); H=np.concatenate([h,arc]); P=np.concatenate([(H*[-1,-1,1])[::-1],H[1:]])
    for i,s in enumerate((-1,1)):
        x=s*DX; tp,lo=(rd,bu) if i==0 else (bu,rd)
        for nm,m,a,b in(('lo',lo,0,HM/2),('hi',tp,HM/2,HM)): K.lathe(f'mag{nm}{i}',tight([(0,a),(RM-.015,a),(RM,a+.015),(RM,b-.015),(RM-.015,b),(0,b)]),nk,(x,0,ZB),72); K.lathe(f'band{nm}{i}',[(RM+.001,a+.022),(RM+.003,a+.026),(RM+.003,b-.026),(RM+.001,b-.022)],m,(x,0,ZB),72)
        zz=ZB+HM; K.lathe(f'cell{i}',tight([(0,0),(RB-.05,0),(RB,.03),(RB,HB*.66)]),bk,(x,0,zz),72); K.lathe(f'cellt{i}',tight([(RB,HB*.66),(RB,HB-.04),(RB-.04,HB),(.17,HB),(.15,HB-.0)]),go,(x,0,zz),72); K.lathe(f'nub{i}',[(.16,HB-.002),(.13,HB+.05),(.10,HB+.07),(.03,HB+.066),(0,HB+.062)],st,(x,0,zz),40)
        o=K.tube(f'wire{i}',P-[0,0,0],RW,cu,10); clips(K,f'tw{i}',(x,0,ZN+.10),12.,REL[i],.035,lift=7.)
        for f in TT:
            a,w=SO[i][min(max(0,f+39),len(SO[i])-1)]; k=min(1,abs(w)/20)*.012; o.location=(x,0,0); o.rotation_euler=(k*math.cos(a*.73),k*math.sin(a*.73),a+.10); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
def faces(G,shot): watch(G,REL[0]+8,True)
if __name__=='__main__':
    print('amps %.1f torque %.1e wire %.1f g'%(VB/RO,VB/RO*PHI/2/math.pi,MW*1000)); print([(f,'%.0f rad/s %.1f deg/frame'%(-SO[0][f+39][1],math.degrees(-SO[0][f+39][1])/30/SLOW)) for f in(50,60,75,100,150,250)])
