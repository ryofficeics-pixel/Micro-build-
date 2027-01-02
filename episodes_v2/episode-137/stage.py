"""Ep 137: a glass teardrop (Prince Rupert's drop) lies on a steel block. A hammer swings down on its head and bounces off. Then scissors pinch the tip of its tail and the whole drop turns to powder. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch
BOOKS=[]; DESK_Z=0.; TOP=0.; N=470; G_=245.; TA=.92; RB=.22; LD=2.55; XN=-.86; HIT=128; SLOWH=4.; CUT=300; RUN=22; SLOWS=9.; NS=900      # block height; radius of the head, length of the drop, x of its nose; hammer lands, slowed 4 times; scissors close, frames the crack takes along the drop, slowing of the flying bits, number of bits
def rad(d):
    if d<RB: return RB*math.sqrt(max(0.,1-((RB-d)/RB)**2))
    u=min(1.,(d-RB)/.72); r=.030+(RB-.030)*(1-u*u*(3-2*u)); return r if u<1 else .030-.020*(d-RB-.72)/(LD-RB-.72)
ctr=lambda d:np.array([XN+d,0.,TA+RB+.40*max(0.,(d-.62)/(LD-.62))**2])
TIP=ctr(LD); PV=np.array([XN+RB,2.35,TA+2*RB+.36]); LH=2.35; TH0=math.radians(58)
def swing():
    th,w=TH0,0.; n=60; h=1/30/SLOWH/n; O=[TH0]
    while th>0:
        for _ in range(n):
            w-=1.3*G_/LH*math.cos(th)*h; th+=w*h
            if th<=0: break
        O.append(max(th,0.))
    v=-w*.30; th=0.; B=[]
    for _ in range(N):
        for _ in range(n):
            v-=1.3*G_/LH*math.cos(th)*h; th+=v*h
            if th<0: th=0.; v=-v*.3 if v<-.8 else 0.
        B.append(th)
    return O,B
DN,BO=swing(); GO=HIT-len(DN)+1
def th(f):
    if f<=GO: return TH0
    if f<=HIT: return DN[f-GO]
    b=BO[min(f-HIT-1,len(BO)-1)]; return b+(TH0-b)*sm(206,252,f)
front=lambda f:LD*(1-min(1.,max(0.,(f-CUT)/RUN)))      # how much of the drop is still whole, from the nose
who=dict(Bob=('ep005:K',(-2.55,-1.45,0,-55),0),Luna=('ep009:U',(-1.65,-1.95,0,-30),0)); bn=((-1.2,-6.4,4.2),(0,-.2,1.4),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); st=K.mat('anvil',(.33,.34,.36),rough=.30,metal=1); s2=K.mat('steel',(.66,.67,.69),rough=.18,metal=1); wd=K.wood('base',(.36,.20,.09),(.58,.37,.19),axis=0,rough=.5); hw=K.wood('handle',(.52,.30,.13),(.78,.54,.30),axis=1,rough=.45); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); gl=K.mat('drop',(.93,.985,.97),rough=0,trans=1,ior=1.51); po=K.mat('bits',(.93,.96,.97),rough=.18,trans=.55,ior=1.5); re=K.mat('grip',(.75,.06,.04),rough=.4,coat=.3)
    K.box('base',(2.7,1.9,.20),(-.25,0,.10),wd,.03); K.box('anvil',(1.75,1.15,TA-.20),(-.42,0,.20+(TA-.20)/2),st,.035)
    dc=1.18; c=ctr(dc); K.box('rest',(.12,.34,c[2]-rad(dc)-TA),(c[0],0,(c[2]-rad(dc)+TA)/2),br,.01)
    # the drop: rings from nose to tail tip; everything behind the running crack is gone
    dd=np.concatenate([RB*(1-np.cos(np.linspace(0,math.pi/2,16))),np.linspace(RB,LD,96)[1:]]); q=np.linspace(0,2*math.pi,40,endpoint=False); k=len(q); C=np.array([ctr(d) for d in dd]); R=np.array([max(rad(d),2e-4) for d in dd]); R[-1]=2e-4; V=[]
    def ring(c,r): return np.stack([np.full(k,c[0]),c[1]+r*np.cos(q),c[2]+r*np.sin(q)],1)
    full=np.concatenate([ring(c,r) for c,r in zip(C,R)])
    for f in TT:
        w=front(f)
        if w>=LD: V.append(full); continue
        P=[]
        for d,c,r in zip(dd,C,R): P.append(ring(c,r) if d<=w else ring(ctr(max(w,.0)),1e-4))
        V.append(np.concatenate(P)-(np.array([0,0,5.]) if w<=0 else 0))
    o=K.mesh('drop',full,[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(len(dd)-1) for j in range(k)],gl); o.visible_shadow=False; K.anim(o,V)
    # the bits: each starts where it was in the drop, when the crack gets there
    g=np.random.default_rng(3); dl=np.linspace(.01,LD-.01,600); wgt=np.array([rad(d)**1.6 for d in dl]); D_=g.choice(dl,NS,p=wgt/wgt.sum()); a=g.uniform(0,6.283,NS); rr=np.sqrt(g.uniform(0,1,NS))*.9; ra=np.array([rad(d) for d in D_]); P=np.array([ctr(d) for d in D_]); P[:,1]+=rr*ra*np.cos(a); P[:,2]+=rr*ra*np.sin(a); sz=np.minimum(g.uniform(.012,.046,NS),ra*.9+.004)
    v=g.normal(size=(NS,3)); v/=np.linalg.norm(v,axis=1)[:,None]; v[:,1]+=.6*rr*np.cos(a); v[:,2]+=.5*np.abs(v[:,2])+.25; v*=g.uniform(.02,.105,NS)[:,None]*(.5+ra/RB*.6)[:,None]; t0=CUT+RUN*(1-D_/LD); base=g.normal(size=(NS,6,3))*.35+np.array([(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,.7),(0,0,-.7)]); spin=g.normal(size=(NS,3))*.35; ang=np.zeros((NS,3)); gg=G_/(30*SLOWS)**2; done=np.zeros(NS,bool); W=[]
    for f in TT:
        on=f>=t0; mv=on&~done
        v[mv]*=.955; v[mv,2]-=gg; P[mv]+=v[mv]; ang[mv]+=spin[mv]
        fl=np.where((np.abs(P[:,0]+.42)<.875)&(np.abs(P[:,1])<.575),TA,np.where((np.abs(P[:,0]+.25)<1.35)&(np.abs(P[:,1])<.95),.20,0.)); hit=mv&(P[:,2]<fl+sz*.5)&(v[:,2]<0); near=hit&(fl-P[:,2]>.12); P[near,1]+=np.sign(P[near,1])*.02; hit&=~near
        P[hit,2]=(fl+sz*.5)[hit]; v[hit]*=[.35,.35,-.22]; done|=hit&(np.abs(v[:,2])<.006)
        cx,sx,cz,sz_=np.cos(ang[:,0]),np.sin(ang[:,0]),np.cos(ang[:,2]),np.sin(ang[:,2]); B=base*sz[:,None,None]; y=B[...,1]*cx[:,None]-B[...,2]*sx[:,None]; z=B[...,1]*sx[:,None]+B[...,2]*cx[:,None]; x=B[...,0]*cz[:,None]-y*sz_[:,None]; y=B[...,0]*sz_[:,None]+y*cz[:,None]; Q=np.stack([x,y,z],-1)+P[:,None]; Q[~on]=[0,0,-4.]; W.append(Q.reshape(-1,3))
    F=[(i*6+a_,i*6+b_,i*6+c_) for i in range(NS) for a_,b_,c_ in((0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5))]; o=K.mesh('bits',W[-1],F,po,False); o.visible_shadow=True; K.anim(o,W)
    # the hammer on its hinge behind the block
    def part(nm,o,fn):
        for v_ in o.data.vertices: v_.co=fn(*v_.co)
        K.key(o,lambda f:(tuple(PV),(-th(f),0,0)))
    part('h',K.cyl('hhandle',.075,LH-.1,(0,0,0),hw,None,.02,32),lambda x,y,z:(x,-(z+(LH-.1)/2),y)); part('c',K.cyl('hhead',.21,.72,(0,0,0),s2,None,.035,64),lambda x,y,z:(x,y-LH,z)); part('r',K.cyl('hband',.09,.35,(0,0,0),re,None,.02,32),lambda x,y,z:(x,-(z+.5),y))
    K.cyl('pin',.05,.62,tuple(PV),br,(0,math.pi/2,0),.01,24)
    for d in(-1,1): K.box(f'post{d}',(.14,.30,PV[2]+.18),(PV[0]+d*.20,PV[1],(PV[2]+.18)/2),wd,.02)
    K.box('postfoot',(1.0,.9,.14),(PV[0],PV[1],.07),wd,.02)
    # small scissors that pinch the tip of the tail, as in Ep 136
    an=np.linspace(0,2*math.pi,28,endpoint=False); q8=np.linspace(0,2*math.pi,8,endpoint=False); aim=math.radians(-20); zc=TIP[2]-.01; tx=TIP[0]-.10
    for d in(-1,1):
        P_=[(-.42,-.13),(-.05,-.06),(1.15,.0),(1.22,.02),(.05,.075),(-.40,-.05)]; V_=[(x,y+d*.013,z) for y in(-.011,.011) for x,z in P_]; F_=[tuple(range(6)),tuple(range(11,5,-1))]+[(i,i+6,(i+1)%6+6,(i+1)%6) for i in range(6)]
        n0=len(V_); V_+=[(-.60+(.20+.035*math.cos(b))*math.cos(a_),d*.013+.035*math.sin(b),-.17+(.15+.035*math.cos(b))*math.sin(a_)) for a_ in an for b in q8]; F_+=[(n0+i*8+j,n0+((i+1)%28)*8+j,n0+((i+1)%28)*8+(j+1)%8,n0+i*8+(j+1)%8) for i in range(28) for j in range(8)]
        o=K.mesh(f'blade{d}',[(x,y,z*(-d)) for x,y,z in V_],F_,K.mat('blade',(.74,.76,.79),rough=.42,metal=.25),True); o.data.materials.append(re)
        for f in o.data.polygons: f.material_index=int(f.index>=8); f.use_smooth=f.index>=8
        r=lambda f:1.05+7.5*(1-sm(CUT-66,CUT-20,f))+7.5*sm(CUT+34,CUT+84,f); K.key(o,lambda f,d=d:((tx+r(f)*math.cos(aim),r(f)*math.sin(aim),zc),(0,d*(.02+.20*(1-sm(CUT-9,CUT,f))),aim+math.pi)))
def faces(G,shot): watch(G,HIT-40,True)
if __name__=='__main__':
    print('hammer let go',GO,'lands',HIT,'bounces deg',round(math.degrees(max(BO)),1),'tail tip',TIP.round(2),'head mm',RB*80,'drop length mm',LD*40,'head bottom',round(PV[2]-.36,2),'top of the drop',round(TA+2*RB,2))
