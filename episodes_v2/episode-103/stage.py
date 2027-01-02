"""Ep 103: two sealed glass tubes, in each a steel ball and a feather on a little trapdoor. The left one is full of air, the right one is pumped empty. Both doors open together: on the left the ball wins easily; on the right ball and feather fall side by side. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; N=354; SLOW=6.; G=245.; REL=90; XL,XR_=-1.22,1.22; RT=.66; Z0,Z1=.42,5.75; ZF=Z0+.10; ZD=5.02; RB=.17; VT=9.5; XB,XV=-.36,.12      # tube places, inner radius, bottom and top; felt; trapdoor; ball; feather's speed in air (0.38 m/s); ball and feather beside the axis
def solve():
    zb,vb=ZD+RB+.01,0.; zv=ZD+.10; vv=0.; za,va=zv,0.; T=0.; O=[]; sub=100; dt=1/30/SLOW/sub; hb=0
    for f in range(-39,N+6):
        k=min(1,max(0,(za-ZF-.05)/.25)); d=min(1,max(0,(f-REL)/14)); th=.55*math.sin(T*24+.0)*d*k+.10*(1-k); x=.13*math.sin(T*24-1.1)*d*k; O.append((zb,zv,za,x,th))
        if f<REL: continue
        for _ in range(sub):
            T+=dt; vb-=G*dt; zb+=vb*dt
            if zb<ZF+RB: zb=ZF+RB; vb=-.22*vb if vb<-3 else 0.
            vv-=G*dt; zv+=vv*dt
            if zv<ZF+.05: zv=ZF+.05; vv=0.
            v_=VT*(1+.22*math.sin(T*48)); va+=(-G+G*(va/v_)**2)*dt; za+=va*dt
            if za<ZF+.05: za=ZF+.05; va=0.
    return np.array(O)
SO=solve(); at=lambda f:SO[min(max(0,f+39),len(SO)-1)]
who=dict(Bob=('ep005:K',(-2.45,-1.5,0,-50),0),Luna=('ep009:U',(2.45,-1.55,0,-145),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.6),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def feather(K,nm,m,ms):
    """small white feather, 3.6 cm: shaft and barbs, lying along x, middle at 0"""
    g=np.random.default_rng(8); V=[]; F=[]; L=.90; sh=lambda u:np.array([(u-.5)*L,.05*math.sin(u*2.6)-.03,.10*(u-.5)**2*2-.03])
    for s in(-1,1):
        for i in range(150):
            u=.17+.81*i/149; w=.19*math.sin(math.pi*min(1,(u-.13)/.87)**.75)**.7+.012; p=sh(u); fl=u<.34; an=(.95 if not fl else 1.25)+g.normal(0,.03+.18*fl); l=w*(1.12 if fl else 1)*g.uniform(.94,1.03); d=np.array([math.cos(an),s*math.sin(an),0]); q=np.linspace(0,1,5); C=p+np.outer(q*l*1.15,d)+np.c_[np.zeros(5),np.zeros(5),(.05+.05*fl*g.normal())*q**2]; b=len(V); hw=.0036*(1-.6*q)
            for c,h in zip(C,hw): V+=[c-[h,0,0],c+[h,0,0]]
            F+=[(b+2*j,b+2*j+1,b+2*j+3,b+2*j+2) for j in range(4)]
    o=K.mesh('fe'+nm,V,F,m); P=np.array([sh(u) for u in np.linspace(0,.99,24)]); t=K.tube('fs'+nm,P,.0085,ms,8); return o,t
def set_(G_):
    K=Kit(G_); K.park(); bpy=K.bpy; TT=range(K.F0,K.F0+K.T); st=K.mat('steel',(.75,.75,.77),rough=.07,metal=1); al=K.mat('alu',(.62,.63,.65),rough=.28,metal=1); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); gl=K.mat('tubeglass',(.985,.99,.99),rough=0,trans=1,ior=1.46); wd=K.wood('postw',(.18,.09,.04),(.38,.21,.10),axis=0,rough=.45); fe=K.mat('felt',(.045,.10,.075),rough=.95); wf=K.mat('feather',(.93,.92,.89),rough=.8,sss=.3,sssr=(.05,.05,.05)); ws=K.mat('shaft',(.90,.86,.74),rough=.4); wh=K.mat('dial',(.90,.90,.87),rough=.5); bk=K.mat('ink',(.02,.02,.022),rough=.5); rd=K.mat('redm',(.72,.03,.02),rough=.3,coat=.4)
    K.box('base',(4.6,2.1,.16),(0,.1,.08),wd,.03); zm=(ZD+.0)
    for nm,x in(('L',XL),('R',XR_)):
        K.cyl('foot'+nm,RT+.16,Z0-.16,(x,0,.16+(Z0-.16)/2),al,bev=.03,n=96); K.cyl('head'+nm,RT+.16,.24,(x,0,Z1+.12),al,bev=.03,n=96); K.cyl('felt'+nm,RT-.03,ZF-Z0+.01,(x,0,(ZF+Z0)/2),fe,bev=.02,n=96)
        t=K.lathe('tube'+nm,tight([(RT,Z0-.03),(RT+.055,Z0-.03),(RT+.055,Z1+.03),(RT,Z1+.03),(RT,Z0-.03)]),gl,(x,0,0),96); t.visible_shadow=False
        # trapdoor: two leaves on a ring, held to the lid by two thin rods
        K.lathe('ring'+nm,tight([(RT-.075,ZD-.05),(RT-.012,ZD-.05),(RT-.012,ZD+.02),(RT-.075,ZD+.02),(RT-.075,ZD-.05)]),br,(x,0,0),96)
        for a in(.9,math.pi-.9): K.cyl(f'hang{nm}{a:.0f}',.012,Z1-ZD,(x+(RT-.045)*math.cos(a),(RT-.045)*math.sin(a),(Z1+ZD)/2),st,bev=.002)
        for s in(-1,1):
            r=RT-.085; a=np.linspace(-math.pi/2,math.pi/2,28); P=[(s*(r*math.cos(t_)-r),r*math.sin(t_)) for t_ in a if True]; V=[(p,q,z) for z in(-.012,.012) for p,q in P]+[(-s*r+s*.006,-r,-.012),(-s*r+s*.006,r,-.012),(-s*r+s*.006,-r,.012),(-s*r+s*.006,r,.012)]
            Q=[(q0,q1) for q0,q1 in P if abs(q1)<r*.999]; n=len(Q); V=[(a_-0,b_,z) for z in(-.012,.012) for a_,b_ in Q]; F=[tuple(range(n)),tuple(range(n,2*n))[::-1]]+[(i,n+i,n+(i+1)%n,(i+1)%n) for i in range(n)]
            o=K.mesh(f'leaf{nm}{s}',V,F,al,False); o.location=(x+s*r,0,ZD-.013)
            for f in TT: o.rotation_euler=(0,-s*1.45*min(1,max(0,(f-REL+.5)/5))**2*1.,0); o.keyframe_insert('rotation_euler',frame=f)
        b=K.lathe('ball'+nm,[(RB*math.cos(a),RB*math.sin(a)) for a in np.linspace(-math.pi/2,math.pi/2,48)],st,(0,0,0),64); fo=feather(K,nm,wf,ws)
        for f in TT:
            zb,zv,za,dx,th=at(f); b.location=(x+XB,-.02,zb); b.keyframe_insert('location',frame=f)
            for o in fo: o.location=(x+XV+(.4*dx if nm=='L' else 0),-.02+(.7*dx if nm=='L' else 0),za if nm=='L' else zv); o.rotation_euler=(0,th if nm=='L' else 0,1.4); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
    # pressure dials on the feet, and the closed pump tap of the empty tube
    for nm,x,a in(('L',XL,-2.2),('R',XR_,2.2)):
        o=K.cyl('dialb'+nm,.23,.10,(x,-RT-.20,.33),br,(math.pi/2,0,0),.02,n=64); K.cyl('dialf'+nm,.195,.012,(x,-RT-.255,.33),wh,(math.pi/2,0,0),.003,n=64)
        for i in range(9): t_=-2.2+4.4*i/8; q=K.box(f'dt{nm}{i}',(.012,.006,.035),(x+.165*math.sin(t_),-RT-.263,.33+.165*math.cos(t_)),bk,.001,rot=(0,t_,0))
        na=-a; q=K.box('needle'+nm,(.018,.008,.15),(x+.055*math.sin(na),-RT-.268,.33+.055*math.cos(na)),rd,.002,rot=(0,na,0))
    K.cyl('tap',.05,.30,(XR_+RT+.28,0,.30),br,(0,math.pi/2,0),.01); K.box('tapk',(.05,.24,.05),(XR_+RT+.36,0,.38),rd,.012)
def faces(G_,shot): watch(G_,60,True)
if __name__=='__main__': print([(f,)+tuple(SO[f+39].round(2)) for f in list(range(90,130,4))+list(range(130,194,8))]); print('steel ball lands',next(f for f in range(354) if at(f)[0]<ZF+RB+.01),'feather, no air',next(f for f in range(354) if at(f)[1]<ZF+.051),'feather, air',next(f for f in range(354) if at(f)[2]<ZF+.051))
