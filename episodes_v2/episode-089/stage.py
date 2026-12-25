"""Ep 89: the middle wheel turns two others that it doesn't touch, through round belts. The small one on the right goes round twice as often; the belt on the left is crossed, so that wheel turns the other way. Red sleeves on the belts show that a belt has the same speed everywhere. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; N=300; ZC=2.75; RA,RB,RC=.80,.40,.80; D=2.05; T0,PER=40,96; BR_=.036      # wheel middles' height, belt radii: middle, right, left; distance; start, frames per turn of the middle wheel; belt thickness
ang=lambda f: 2*math.pi/PER*(max(0,f-T0)-10*(1-math.exp(-max(0,f-T0)/10)))      # positive = clockwise as seen from the front
def path(kind,n=240):
    """closed belt line (x,y,z), evenly spaced, in the direction in which it runs"""
    t=[]
    if kind=='open':
        th=math.acos((RA-RB)/D); arc=lambda c,r,a,b:[(c+r*math.cos(q),0.,r*math.sin(q)) for q in np.linspace(a,b,200)]; P=arc(0,RA,th-1e-6,th)+arc(D,RB,th,-th)+arc(0,RA,-th,th-2*math.pi); P=P[199:]
    else:
        th=math.acos((RA+RC)/D); A=[(RA*math.cos(q),0.,RA*math.sin(q)) for q in np.linspace(th,2*math.pi-th,200)]; C=[(D+RC*math.cos(q),0.,RC*math.sin(q)) for q in np.linspace(math.pi-th,th-math.pi,200)]
        side=lambda p,q,s:[tuple(np.array(p)*(1-u)+np.array(q)*u+np.array([0,s*.06*math.sin(math.pi*u)**2,0])) for u in np.linspace(0,1,60)[1:-1]]
        P=A+side(A[-1],C[0],-1)+C+side(C[-1],A[0],1); P=[(-x,y,z) for x,y,z in P]
    P=np.array(P+[P[0]]); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; L=s[-1]; return P,s,L
def at(pt,q):
    P,s,L=pt; q=np.mod(q,L); return np.stack([np.interp(q,s,P[:,i]) for i in range(3)],-1)
who=dict(Bob=('ep005:K',(-1.35,-1.8,0,-55),0),Luna=('ep009:U',(1.45,-1.85,0,-145),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.2),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); wa=K.wood('wheelw',(.62,.40,.20),(.86,.64,.38),axis=0,rough=.42); wd=K.wood('dstand',(.18,.09,.04),(.38,.21,.10),axis=2,rough=.45); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); be=K.mat('belt',(.10,.065,.04),rough=.75); rd=K.mat('red',(.75,.03,.02),rough=.35,coat=.4); wh=K.mat('white',(.90,.88,.83),rough=.45)
    K.box('foot',(5.3,1.2,.16),(0,.5,.08),wd,.03)
    for i,x in enumerate((-D,0,D)): K.box(f'post{i}',(.30,.20,ZC+.1),(x,.62,(ZC+.1)/2+.14),wd,.03)
    def wheel(nm,x,R,ys,sgn,rate):      # ys: middles of the grooves
        a,b=min(ys)-.13,max(ys)+.13; g=[]
        for y in sorted(ys): g+=[(R+.075,y-.085)]+[(R-BR_+.09*(1-math.cos(q))*.8+.0,y+.075*math.sin(q)) for q in np.linspace(-1.35,1.35,13)]+[(R+.075,y+.085)]
        P=[(0,a+.05),(R*.80,a+.05),(R*.84,a),(R+.055,a),(R+.075,a+.02)]+g+[(R+.075,b-.02),(R+.055,b),(0,b)]; o=K.lathe('wheel'+nm,tight([(r,-y) for r,y in P[::-1]]),wa,(x,0,ZC),128,(math.pi/2,0,0)); o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons)); L=[(o,math.pi/2)]
        s=K.box('stripe'+nm,(R*1.5,.02,.11),(0,0,0),wh,.008); [setattr(v,'co',v.co+K.V((0,a+.045,0))) for v in s.data.vertices]; q=K.lathe('dot'+nm,[(0,-.035),(.125,-.035),(.135,-.02),(.135,.02),(0,.02)],rd,(0,0,0),48,(0,0,0)); 
        for v in q.data.vertices: x0,y0,z0=v.co; v.co=(x0+R*.60,a+.03+z0,y0)
        L+=[(s,0.),(q,0.)]; K.cyl('axle'+nm,.075,1.2,(x,.22,ZC),br,(math.pi/2,0,0),.015); K.cyl('cap'+nm,.12,.07,(x,a-.0,ZC),br,(math.pi/2,0,0),.02)
        for o_,rx in L:
            o_.location=(x,0,ZC)
            for f in TT: o_.rotation_euler=(rx,sgn*rate*ang(f)+.6,0); o_.keyframe_insert('rotation_euler',frame=f)
    YO,YX=-.14,.14; wheel('A',0,RA,(YO,YX),1,1.); wheel('B',D,RB,(YO,),1,RA/RB); wheel('C',-D,RC,(YX,),-1,RA/RC)
    for nm,kd,y in(('open','open',YO),('cross','cross',YX)):
        pt=path(kd); L=pt[2]; n=360; P=at(pt,np.linspace(0,L,n,endpoint=False))+[0,y,ZC]; P=np.concatenate([P,P[:1]]); K.tube('belt'+nm,P,BR_,be,10); k=9; sl=np.linspace(0,.17,9)
        for i in range(k): K.tube(f'mark{nm}{i}',np.array([at(pt,L*i/k+RA*ang(f)+sl)+[0,y,ZC] for f in TT]),BR_+.012,rd,12)
def faces(G,shot): watch(G,T0+4,True)
if __name__=='__main__':
    for k in('open','cross'):
        pt=path(k); L=pt[2]; q=at(pt,np.linspace(0,L,400)); d=np.linalg.norm(np.diff(q,axis=0),axis=1); jump=np.degrees(np.arccos(np.clip([(np.diff(q,axis=0)[i]/d[i])@(np.diff(q,axis=0)[i+1]/d[i+1]) for i in range(398)],-1,1))).max(); print(k,'length',round(L,2),'even',round(d.min()/d.max(),3),'sharpest bend deg',round(jump,1))
        x=-1 if k=='cross' else 1; p0,p1=at(pt,np.array([L*.0+0.,.02])); print('   turns',round(ang(300)/6.283,2))
