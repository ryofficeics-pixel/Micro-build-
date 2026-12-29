"""Ep 142: an Archimedes screw. A red spiral in a sloping glass tube has its foot in a tub of blue water. The handle turns, a pool of water rides up in every turn of the spiral and spills into a glass at the top. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,ride,rot,tight,tank,pool,glassware,liquid,rrect
BOOKS=[]; DESK_Z=0.; TOP=0.; N=525; AL=math.radians(28); R=.42; R0=.085; P_=.72; TH=.05; L=4.6; S0=np.array([-2.4,0.,.62]); GO=112; REV=30.; SLOW=3.      # slope; inside radius of the tube, radius of the shaft, rise per turn, blade thickness, tube length, foot of the axis; handle starts, frames per turn, slowing of the falling water
E1=np.array([math.cos(AL),0,math.sin(AL)]); E2=np.array([0,1.,0]); E3=np.array([-math.sin(AL),0,math.cos(AL)])
TUB=(-1.7,0.,0.); THX,THY,TH_,LV0=1.12,.85,1.02,.90; GX,GR,GH,GZ=2.02,.52,1.05,.92      # tub: centre, half sizes, height, first water level; glass at the top: x, radius, height, height of its stand
def turns(f):      # turns made so far; a soft start
    t=max(0.,f-GO); a=24.; return (t*t/(2*a) if t<a else t-a/2)/REV
def pocket(dx=.028):
    """the largest pool that stays in one turn of the still spiral (blade: s = P_*angle/2pi); returns its surface (s,y,z' along E1,E2,E3) and volume. It keeps its shape and only slides up the tube as the spiral turns"""
    s=np.arange(-1.6*P_,2.2*P_,dx); q=np.arange(-R-2*dx,R+2.5*dx,dx); S,Y,Z=np.meshgrid(s,q,q,indexing='ij'); r=np.hypot(Y,Z); ph=np.arctan2(Y,Z)/(2*math.pi); u=(S/P_-ph)%1.; pitch=np.cos(np.arctan2(P_/(2*math.pi),np.maximum(r,.05))); bl=(np.minimum(u,1-u)*P_)*pitch-TH/2+.004; dom=np.minimum(np.minimum(R+.004-r,r-R0+.004),bl); hz=S*math.sin(AL)+Z*math.cos(AL)
    seed=tuple(int(np.argmin(np.abs(a-b))) for a,b in((s,P_*.5+.09),(q,0.),(q,-R+.07)))
    def flood(h):
        ok=(dom>0)&(hz<h); m=np.zeros_like(ok); m[seed]=ok[seed]; n=0
        while True:
            g=m.copy()
            for ax in range(3): g|=np.roll(m,1,ax)|np.roll(m,-1,ax)
            g&=ok; c=int(g.sum())
            if c==n: return g
            m,n=g,c
    lo=hz[seed]+.03; hi=lo+1.2
    for _ in range(12):
        h=(lo+hi)/2; g=flood(h); leak=g[:3].any() or g[-3:].any() or g.any(axis=(1,2)).sum()*dx>1.75*P_
        lo,hi=(lo,h) if leak else (h,hi)
    b=hz[seed]; h=b+(lo-b)*.86; g=flood(h); w=g.copy()
    for ax in range(3): w|=np.roll(g,1,ax)|np.roll(g,-1,ax)
    F=np.where(w,np.minimum(dom,(h-hz)),-dx*.5); F=np.clip(F,-dx,dx)
    # surface nets
    I=F>0; n=np.array(F.shape); c=np.stack(np.meshgrid(*[np.arange(k-1) for k in n],indexing='ij'),-1).reshape(-1,3); K8=[(a,b_,d) for a in(0,1) for b_ in(0,1) for d in(0,1)]; val=np.stack([F[c[:,0]+a,c[:,1]+b_,c[:,2]+d] for a,b_,d in K8],1); mix=(val>0).any(1)&(val<=0).any(1); c,val=c[mix],val[mix]; acc=np.zeros((len(c),3)); cnt=np.zeros(len(c))
    for i in range(8):
        for j in range(i+1,8):
            if sum(abs(x-y) for x,y in zip(K8[i],K8[j]))!=1: continue
            e=(val[:,i]>0)!=(val[:,j]>0); t=np.where(e,val[:,i]/np.where(e,val[:,i]-val[:,j],1),0); acc+=np.where(e[:,None],np.array(K8[i])+(np.array(K8[j])-np.array(K8[i]))*t[:,None],0); cnt+=e
    V=c+acc/cnt[:,None]; idx=-np.ones(n,int); idx[c[:,0],c[:,1],c[:,2]]=np.arange(len(c)); Q=[]
    for ax in range(3):
        a1,a2=(ax+1)%3,(ax+2)%3; sl=[slice(1,-1)]*3; A=np.argwhere(np.take(I,range(0,n[ax]-1),ax)!=np.take(I,range(1,n[ax]),ax)); e1=np.eye(3,dtype=int)[a1]; e2=np.eye(3,dtype=int)[a2]; A=A[(A[:,a1]>0)&(A[:,a2]>0)]; f=[idx[tuple((A-d).T)] for d in(e1*0,e1,e1+e2,e2)]; ins=I[tuple(A.T)]; f=np.stack(f,1); Q.append(np.where(ins[:,None],f,f[:,::-1]))
    Q=np.concatenate(Q); Q=Q[(Q>=0).all(1)]; return V*dx+[s[0],q[0],q[0]],Q,g.sum()*dx**3
PV_,PF_,VOL=pocket(); SM=PV_[:,0].max(); SL=PV_[:,0].min(); NP=16
S_IN=-P_      # a whole number of turns, so every pool sits on the blade
sk=lambda k,f:S_IN+P_*(turns(f)-k)                      # how far pool k has moved
past=lambda sh:float(np.interp(L-sh,[SL,SL+(SM-SL)*.35,SL+(SM-SL)*.65,SM],[1.,.72,.22,0.]))      # share of a pool already over the lip
OUT_=np.array([sum(past(sk(k,f)) for k in range(NP))*VOL for f in range(-60,N+61)]); ker=np.hanning(15); ker/=ker.sum(); OUT_=np.convolve(np.pad(OUT_,7,mode='edge'),ker,'valid'); FL=np.gradient(OUT_)
flow=lambda f:float(np.interp(f+60,np.arange(len(FL)),FL)); LIP=S0+L*E1-(R-.05)*E3; GG=245./(30*SLOW)**2; V0=.045
def lvl(f): return float(np.interp(f+60-8,np.arange(len(OUT_)),OUT_))/(math.pi*(GR-.05)**2)
def tub(f): return LV0-.9*float(np.interp(f+60,np.arange(len(OUT_)),OUT_))/(4*THX*THY)
FIRST=next(f for f in range(1,N) if flow(f)>.15*max(FL))
who=dict(Bob=('ep005:K',(-2.35,-1.75,0,-35),0),Luna=('ep009:U',(2.45,-1.65,0,-150),0)); bn=((-1.2,-6.4,4.2),(0,-.2,1.4),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); wa=K.mat('water',(.06,.42,.95),rough=.02,trans=.5,ior=1.33,coat=.3); re=K.mat('screw',(.80,.09,.04),rough=.35,coat=.4); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); st=K.mat('steel',(.68,.69,.71),rough=.2,metal=1); wd=K.wood('base',(.36,.20,.09),(.58,.37,.19),axis=0,rough=.5); wz=K.wood('postw',(.36,.20,.09),(.58,.37,.19),axis=2,rough=.5); gl=K.mat('glass',(.97,.99,.985),rough=0,trans=1,ior=1.47); cu=K.mat('tub',(.86,.84,.78),rough=.35,coat=.5)
    W=lambda s,y,z:S0+np.outer(s,E1)+np.outer(y,E2)+np.outer(z,E3); eul=(0,math.pi/2-AL,0); ax=lambda s:tuple(S0+s*E1)
    # tub of water
    tank(K,'tub',THX,THY,TH_,TUB,.07,.10,cu).visible_shadow=True; pool(K,'pool',THX,THY,tub,wa,TUB,.10,None,lambda f,x,y:.007*math.sin(5*x-.35*f)*math.cos(4*y+.21*f)*sm(GO,GO+20,f))
    # glass tube, open at both ends
    w=.05; g=K.lathe('tube',tight([(R,0),(R+w,0),(R+w,L),(R,L),(R,0)]),gl,tuple(S0),96,eul); g.visible_shadow=False
    # the spiral on its shaft
    tn=np.linspace(-.0,(L-.12)/P_,int((L-.12)/P_*44)); rr=np.linspace(R0-.02,R-.012,7); k=len(rr); V=[]
    for d in(-1,1):
        for t in tn: V.append(W(np.full(k,t*P_+.06+d*TH/2),rr*math.sin(2*math.pi*(t+.06/P_)),rr*math.cos(2*math.pi*(t+.06/P_))))
    V=np.concatenate(V); m=len(tn); F=[]
    for d in(0,1):
        o=d*m*k; F+=[tuple(o+x for x in((i*k+j,i*k+j+1,(i+1)*k+j+1,(i+1)*k+j) if d else (i*k+j,(i+1)*k+j,(i+1)*k+j+1,i*k+j+1))) for i in range(m-1) for j in range(k-1)]
    F+=[(i*k+k-1,(i+1)*k+k-1,m*k+(i+1)*k+k-1,m*k+i*k+k-1) for i in range(m-1)]+[tuple(range(k))+tuple(range(m*k+k-1,m*k-1,-1)),tuple(range((m-1)*k,m*k))[::-1]+tuple(range(m*k+(m-1)*k,2*m*k))]
    sc=K.mesh('screw',V,F,re); b=sc.modifiers.new('e','EDGE_SPLIT'); b.split_angle=.7
    O=[sc,K.cyl('shaft',R0,L+.80,ax((L+.80)/2),st,eul,.015,32),K.cyl('hub',.15,.14,ax(L+.76),br,eul,.02,40),K.cyl('knob',.10,.34,tuple(S0+(L+1.0)*E1+.46*E3),K.mat('knobw',(.06,.06,.065),rough=.35,coat=.4),eul,.03,40)]
    arm=K.box('arm',(.09,.13,.60),(0,0,0),br,.02); arm.location=S0+(L+.80)*E1+.23*E3; arm.rotation_euler=(0,-AL,0); O.append(arm); K.bpy.context.view_layer.update()
    ride(K,O,lambda f:rot(S0,E1,2*math.pi*turns(f)))
    # the pools
    n=len(PV_); fr=[]
    for f in TT:
        A=[]
        for q in range(NP):
            s=PV_[:,0]+sk(q,f); c=np.clip(s,.0,L-.004); ok=s.min()<L-.01 and s.max()>.01; A.append(W(c,PV_[:,1],PV_[:,2]) if ok else np.tile(S0+E1*(.02 if s.max()<=.01 else L-.2),(n,1)))
        fr.append(np.concatenate(A))
    o=K.mesh('pools',W(*(np.concatenate([PV_+[P_*q,0,0] for q in range(NP)]).T)),np.concatenate([PF_+q*n for q in range(NP)]),wa); o.visible_shadow=False; K.anim(o,fr)
    # water leaving the lip and falling into the glass
    m_,k=54,18; fr=[]; q_=np.linspace(0,2*math.pi,k,endpoint=False)
    for f in TT:
        zs=GZ+.14+max(lvl(f),.0)-.03; tf=math.sqrt(2*(LIP[2]-zs)/GG); C=[]
        for i in range(m_):
            t=tf*(i/(m_-1))**.75; e=f-t; v=math.sqrt(V0**2+(GG*t)**2); r=math.sqrt(max(0.,flow(e))/(math.pi*v)); r=0. if r<.018 else min(r,.17); r*=min(1,i*.34+.2)*(1+.07*math.sin(4*t-1.1*f)); c=LIP+np.array([V0*t-.03,0,-.5*GG*t*t]); a=math.atan2(GG*t,V0+.02); C.append(np.stack([c[0]+r*np.cos(q_)*math.sin(a),c[1]+r*np.sin(q_)*1.15,c[2]+r*np.cos(q_)*math.cos(a)],1))
        fr.append(np.concatenate(C))
    o=K.mesh('stream',fr[-1],[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(m_-1) for j in range(k)],wa); o.visible_shadow=False; K.anim(o,fr)
    glassware(K,'cup',(GX,0,GZ),GR,GH,gl); liquid(K,'cupw',(GX,0,GZ),GR,GH,lvl,wa,wave=lambda f,r,a:.018*math.exp(-1.6*r)*math.sin(11*r-1.0*f)*sm(FIRST+6,FIRST+14,f))
    K.box('stand',(1.30,1.30,.12),(GX,0,GZ-.06),wd,.025); K.box('standfoot',(1.10,1.10,.12),(GX,0,.06),wd,.025); K.box('standp',(.46,.46,GZ-.20),(GX,0,.10+(GZ-.20)/2),wz,.03)
    # the arm that carries the tube
    sp=2.75; c=S0+sp*E1; K.lathe('collar',[(R+w-.004,-.13),(R+w+.06,-.13),(R+w+.075,-.11),(R+w+.075,.11),(R+w+.06,.13),(R+w-.004,.13)],br,tuple(c),96,eul); K.box('carm',(.16,.80,.14),(c[0],R+w+.40,c[2]),br,.02); K.box('cpost',(.30,.26,c[2]+.22),(c[0],R+w+.80,(c[2]+.22)/2),wz,.025); K.box('cfoot',(1.3,.95,.13),(c[0],R+w+.72,.065),wd,.025)
    for a in(0,math.pi/2): K.box(f'spider{int(a>0)}',(.045,.05,2*R+.02),ax(L-.05 if a else L-.055),st,.008,(0,-AL,0) if not a else (0,0,0)) if not a else K.box('spider1',(.05,2*R+.02,.045),ax(L-.05),st,.008,(0,-AL,0))
def faces(G,shot): watch(G,FIRST,True)
if __name__=='__main__':
    print('pool volume',round(VOL,4),'ml',round(VOL*64,1),'verts',len(PV_),'s range',PV_[:,0].min().round(2),PV_[:,0].max().round(2),'first water out',FIRST,'glass depth at end',round(lvl(N),2),'of',GH-.14,'tub',LV0,round(tub(N),2)); print('lip',LIP.round(2),'rim of the glass',GZ+GH,'max r',round(math.sqrt(max(FL)/math.pi/V0),3)); print('first pool at lip, turns',round(turns(FIRST),2),'lift cm',round((LIP[2]-LV0)*4,1))
