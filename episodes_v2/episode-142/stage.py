"""Ep 142: an Archimedes screw. Bob cranks it the wrong way: the glass in Luna's hands stays empty. Then the other way: a pool of water rides up in every turn of the spiral and spills into the glass.
Scenes: A (wrong way), B (right way). The screw is worked out in its own units and made larger by Q; it stands on a table. Units: people 1.7 tall; z 0 = floor."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,idle,smooth as sm,ride,rot,tight,tank,pool,glassware,liquid
BOOKS=[]; DESK_Z=0.; TOP=0.; UP=np.array([0,0,1.]); NS=dict(A=170,B=330); N=NS['B']; MB=.5; Q=.22; TZ=.60; YT=-.03; AL=math.radians(28); R=.42; R0=.085; P_=.72; TH=.05; L=4.6; S0=np.array([-2.4,0.,.62]); REV=30.; SLOW=1.3      # slope; inside radius of the tube, radius of the shaft, rise per turn, blade thickness, tube length, foot of the axis; frames per turn, slowing of the falling water
E1=np.array([math.cos(AL),0,math.sin(AL)]); E2=np.array([0,1.,0]); E3=np.array([-math.sin(AL),0,math.cos(AL)])
TUB=(-1.7,0.,0.); THX,THY,TH_,LV0=1.12,.85,1.02,.90; GX,GR,GH,GZ=2.02,.52,1.05,1.20      # tub: centre, half sizes, height, first water level; glass in Luna's hands: x, radius, height, its bottom
def turns(shot,f):      # turns made so far; A: backwards from frame 22; B: has been turning for a while
    if shot=='A': t=max(0.,f-22); a=20.; u=(t*t/(2*a) if t<a else t-a/2); e=max(0.,f-116); return -(u-(e*e/40 if e<20 else e-10))/REV
    return max(0.,f+52)/REV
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
sk=lambda k,f:S_IN+P_*(turns('B',f)-k)                      # how far pool k has moved
past=lambda sh:float(np.interp(L-sh,[SL,SL+(SM-SL)*.35,SL+(SM-SL)*.65,SM],[1.,.72,.22,0.]))      # share of a pool already over the lip
OUT_=np.array([sum(past(sk(k,f)) for k in range(NP))*VOL for f in range(-60,N+61)]); ker=np.hanning(15); ker/=ker.sum(); OUT_=np.convolve(np.pad(OUT_,7,mode='edge'),ker,'valid'); FL=np.gradient(OUT_)
flow=lambda f:float(np.interp(f+60,np.arange(len(FL)),FL)); LIP=S0+L*E1-(R-.05)*E3; GG=9.8/Q/(30*SLOW)**2; V0=.045
def lvl(f): return float(np.interp(f+60-8,np.arange(len(OUT_)),OUT_))/(math.pi*(GR-.05)**2)
def tub(f): return LV0-.9*float(np.interp(f+60,np.arange(len(OUT_)),OUT_))/(4*THX*THY)
FIRST=next(f for f in range(1,N) if flow(f)>.15*max(FL))
W=lambda p:np.array([0,YT,TZ+.0004])+Q*np.asarray(p)
def knob(shot,f): a=2*math.pi*turns(shot,f); r=E3*math.cos(a)+np.cross(E1,E3)*math.sin(a); return W(S0+(L+1.43)*E1+.46*r)
def bob_h(shot):
    def h(f,Sm): g=1-sm(140,160,f) if shot=='A' else 1.; return {'l':(knob(shot,f)+Q*.10*E3+.016*E3+.012*E1,tuple(-E1*.96+np.array([0,-.10,0])),tuple(-E3),g)}
    return h
CP=W([GX,0,GZ+.52])      # the glass, where she holds it
def luna_h(f,Sm): b=.0015*math.sin(f*.13); return {k:(CP+[d*(GR*Q+.010),.022,b],(-d*.30,-.95,.05),(-d,-.10,0),1.) for k,d in(('l',1),('r',-1))}
f0=lambda f,x,y:(0.,UP)
yw=lambda K_,a:(lambda f:(K_(f)[0]+a,)+tuple(K_(f)[1:]))      # the clips look 35 degrees aside: turn the head back
bob=lambda **q:dict(dict(clip='shrug2',start=lambda i:12+max(0,i)*.20,floor=f0,neck=.4,curl=dict(l=(46,58,40),r=(14,18,12)),x=1.075,y=.10,stand=(1.075,.10),aim=-152),**q)
luna=lambda **q:dict(dict(clip='scare2',start=idle(.21),floor=f0,neck=.4,curl=(24,30,20),x=.36,y=.44,stand=(.36,.44),aim=-92,hold=luna_h),**q)
sway=lambda shot,f:1.5*math.sin(2*math.pi*turns(shot,f))      # his body goes with the crank a little
TAKES=dict(
 A=dict(N=NS['A'],cast=dict(Bob=bob(square=-178,hold=bob_h('A'),lift=lambda f:-3+sway('A',f),keys=lambda f:(-10+8*sm(112,126,f),-6+8*sm(60,100,f)-3*sm(84,100,f),0)),Luna=luna(lift=0,keys=lambda f:(60*sm(85,145,f)+4+20*sm(122,138,f),-12-4*sm(70,90,f)+12*sm(122,138,f),0)))),
 B=dict(N=NS['B'],cast=dict(Bob=bob(square=-178,hold=bob_h('B'),lift=lambda f:-3+sway('B',f),keys=lambda f:(-10,-6+8*sm(60,100,f)+3*sm(FIRST,FIRST+14,f),0)),Luna=luna(lift=0,keys=lambda f:(60*sm(85,145,f)-14+18*sm(FIRST-14,FIRST,f)+16*sm(FIRST+84,FIRST+100,f),-6-9*sm(FIRST-14,FIRST,f)*(1-sm(FIRST+84,FIRST+100,f)),0)))))
for T_ in TAKES.values():
    for c in T_['cast'].values(): c['keys']=yw(c['keys'],33)
bn=((-1.2,-6.4,4.2),(0,-.2,1.5),300)
SHOTS={s_:dict(N=NS[s_],who=['Bob','Luna'],bounce=bn) for s_ in TAKES}
def set_(G):
    K=Kit(G); shot=G['shot']; K.park(); TT=range(K.F0,K.F0+K.T); root=K.bpy.data.objects.new('sroot',None); K.col.objects.link(root); root.scale=(Q,)*3; root.location=(0,YT,TZ+.0004); had=set(K.bpy.data.objects); LV=lvl if shot=='B' else (lambda f:0.); TB=tub if shot=='B' else (lambda f:LV0); wa=K.mat('water',(.06,.42,.95),rough=.02,trans=.5,ior=1.33,coat=.3); re=K.mat('screw',(.80,.09,.04),rough=.35,coat=.4); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); st=K.mat('steel',(.68,.69,.71),rough=.2,metal=1); wd=K.wood('base',(.36,.20,.09),(.58,.37,.19),axis=0,rough=.5); wz=K.wood('postw',(.36,.20,.09),(.58,.37,.19),axis=2,rough=.5); gl=K.mat('glass',(.97,.99,.985),rough=0,trans=1,ior=1.47); cu=K.mat('tub',(.86,.84,.78),rough=.35,coat=.5)
    W=lambda s,y,z:S0+np.outer(s,E1)+np.outer(y,E2)+np.outer(z,E3); eul=(0,math.pi/2-AL,0); ax=lambda s:tuple(S0+s*E1)
    # tub of water
    tank(K,'tub',THX,THY,TH_,TUB,.07,.10,cu).visible_shadow=True; pool(K,'pool',THX,THY,TB,wa,TUB,.10,None,lambda f,x,y:.007*math.sin(5*x-.35*f)*math.cos(4*y+.21*f)*(1.))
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
    O=[sc,K.cyl('shaft',R0,L+1.20,ax((L+1.20)/2),st,eul,.015,32),K.cyl('hub',.15,.14,ax(L+1.16),br,eul,.02,40),K.cyl('knob',.10,.34,tuple(S0+(L+1.40)*E1+.46*E3),K.mat('knobw',(.06,.06,.065),rough=.35,coat=.4),eul,.03,40)]
    arm=K.box('arm',(.09,.13,.60),(0,0,0),br,.02); arm.location=S0+(L+1.20)*E1+.23*E3; arm.rotation_euler=(0,-AL,0); O.append(arm); K.bpy.context.view_layer.update()
    ride(K,O,lambda f:rot(S0,E1,2*math.pi*turns(shot,f)))
    # the pools
    n=len(PV_); fr=[]
    for f in TT:
        A=[]
        for q in range(NP):
            s=PV_[:,0]+(sk(q,f) if shot=='B' else -9.); c=np.clip(s,.0,L-.004); ok=s.min()<L-.01 and s.max()>.01; A.append(W(c,PV_[:,1],PV_[:,2]) if ok else np.tile(S0+E1*(.02 if s.max()<=.01 else L-.2),(n,1)))
        fr.append(np.concatenate(A))
    o=K.mesh('pools',W(*(np.concatenate([PV_+[P_*q,0,0] for q in range(NP)]).T)),np.concatenate([PF_+q*n for q in range(NP)]),wa); o.visible_shadow=False; K.anim(o,fr)
    # water leaving the lip and falling into the glass
    m_,k=54,18; fr=[]; q_=np.linspace(0,2*math.pi,k,endpoint=False)
    for f in TT:
        zs=GZ+.14+max(LV(f),.0)-.03; tf=math.sqrt(2*(LIP[2]-zs)/GG); C=[]
        for i in range(m_):
            t=tf*(i/(m_-1))**.75; e=f-t if shot=='B' else -50.; v=math.sqrt(V0**2+(GG*t)**2); r=math.sqrt(max(0.,flow(e))/(math.pi*v)); r=0. if r<.018 else min(r,.17); r*=min(1,i*.34+.2)*(1+.07*math.sin(4*t-1.1*f)); c=LIP+np.array([V0*t-.03,0,-.5*GG*t*t]); a=math.atan2(GG*t,V0+.02); C.append(np.stack([c[0]+r*np.cos(q_)*math.sin(a),c[1]+r*np.sin(q_)*1.15,c[2]+r*np.cos(q_)*math.cos(a)],1))
        fr.append(np.concatenate(C))
    o=K.mesh('stream',fr[-1],[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(m_-1) for j in range(k)],wa); o.visible_shadow=False; K.anim(o,fr)
    glassware(K,'cup',(GX,0,GZ),GR,GH,gl); liquid(K,'cupw',(GX,0,GZ),GR,GH,LV,wa,wave=lambda f,r,a:.018*math.exp(-1.6*r)*math.sin(11*r-1.0*f)*sm(FIRST+6,FIRST+14,f))
    # the arm that carries the tube
    sp=2.75; c=S0+sp*E1; K.lathe('collar',[(R+w-.004,-.13),(R+w+.06,-.13),(R+w+.075,-.11),(R+w+.075,.11),(R+w+.06,.13),(R+w-.004,.13)],br,tuple(c),96,eul); K.box('carm',(.16,.56,.14),(c[0],R+w+.28,c[2]),br,.02); K.box('cpost',(.30,.26,c[2]+.22),(c[0],R+w+.60,(c[2]+.22)/2),wz,.025); K.box('cfoot',(1.3,.50,.13),(c[0],R+w+.53,.065),wd,.025)
    for a in(0,math.pi/2): K.box(f'spider{int(a>0)}',(.045,.05,2*R+.02),ax(L-.05 if a else L-.055),st,.008,(0,-AL,0) if not a else (0,0,0)) if not a else K.box('spider1',(.05,2*R+.02,.045),ax(L-.05),st,.008,(0,-AL,0))
    for o in set(K.bpy.data.objects)-had:
        if o.parent is None: o.parent=root
    tp=K.wood('tablew',(.40,.22,.10),(.62,.40,.21),axis=0,rough=.5); tl=K.wood('tablel',(.40,.22,.10),(.62,.40,.21),axis=2,rough=.5); K.box('tab',(1.18,.50,.04),(-.12,.0,TZ-.02),tp,.006); [K.box(f'tleg{a}{b}',(.05,.05,TZ-.04),(-.12+a*.54,b*.20,(TZ-.04)/2),tl,.006) for a in(-1,1) for b in(-1,1)]
def faces(G,shot):
    face,b=G['face'],G['blink']; w=lambda *a:list(a); N=NS[shot]; f1=FIRST
    if shot=='A': face('Bob',dict(mouthPress=w((20,.1),(50,.7),(110,.6),(122,.0)),browInnerUp=w((90,.2),(124,1.),(N,1.)),mouthFrown=w((118,.0),(138,.6),(N,.5)),eyeBlink=b([26,74,120,148]))); face('Luna',dict(mouthSmile=w((1,.5),(60,.5),(96,.0)),browInnerUp=w((1,.3),(90,.5),(116,1.),(N,.8)),mouthPucker=w((90,.0),(112,.5),(N,.3)),eyeWide=w((110,.0),(128,.4),(N,.2)),eyeBlink=b([30,82,134])))
    else: face('Bob',dict(mouthPress=w((1,.4),(f1-20,.6),(f1,.0)),mouthSmile=w((f1-6,.2),(f1+16,1.),(N,1.)),jawOpen=w((f1,.0),(f1+14,.35),(f1+50,.15),(N,.2)),eyeWide=w((f1-4,.1),(f1+12,.6),(f1+50,.1)),browInnerUp=w((1,.2),(f1+12,.7),(N,.5)),eyeBlink=b([24,80,140,f1+30,f1+90]))); face('Luna',dict(mouthSmile=w((1,.3),(f1-10,.5),(f1+12,1.),(N,1.)),eyeWide=w((f1-20,.1),(f1+6,.9),(f1+50,.2)),jawOpen=w((f1,.0),(f1+10,.45),(f1+44,.1)),browInnerUp=w((1,.3),(f1+8,.9),(N,.4)),eyeBlink=b([34,92,150,f1+36,f1+84])))
if __name__=='__main__':
    print('pool volume',round(VOL,4),'litres a turn',round(VOL*Q**3*1000,3),'first water out',FIRST,'glass depth at end',round(lvl(N),2),'of',GH-.14,'tub',LV0,round(tub(N),2)); print('lip',W(LIP).round(3),'rim of the glass',W([GX,0,GZ+GH]).round(3),'hold',CP.round(3)); K_=np.array([knob('B',f) for f in range(1,31)]); print('knob',K_.min(0).round(2),K_.max(0).round(2))
