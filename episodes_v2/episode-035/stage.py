"""Ep 35: a siphon. A water-filled tube runs from a high glass over the rim into a low one; a clip opens and the water flows by itself. Flow solved, shown in real time. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); import props; from props import Kit,smooth as sm,glassware,liquid,curve
BOOKS=[]; DESK_Z=0.; TOP=0.; HB=1.30; XL,XR=-1.15,1.15; RL,HL=.72,1.65; RR,HR_=.80,1.55; L0=1.32; RT=.075; OUT=(1.12,1.42); IN=(-1.42,HB+.24); START=14
who=dict(Bob=('ep005:K',(2.85,-.95,0,150),0),Luna=('ep009:U',(-2.75,-.95,0,20),0)); bn=((-1.2,-6.4,4.2),(0,-.2,1.6),300)
SHOTS={s:dict(N=n,who=['Bob','Luna'],cast=who,bounce=bn) for s,n in(('H',130),('T',150),('E',108))}
def flow(shot,n=220):
    """water levels (units over each glass floor) and speed at the outlet (m/s): v = .62 sqrt(2 g h), h = high water level minus outlet"""
    u=.04; al,ar=math.pi*((RL-.03)*u)**2,math.pi*((RR-.03)*u)**2; at=math.pi*(RT*u)**2; l,r=L0*u,0.; O=[]
    if shot=='E': l,r=(L0-.70)*u,.56*u
    for f in range(-39,n-39):
        O.append((l/u,r/u,0.)); on=shot=='T' and f>=START
        if on:
            for _ in range(10):
                h=(HB+.14)*u+l-max(OUT[1]*u,.14*u+r); v=.62*math.sqrt(max(0,2*9.81*h))*min(1,(f-START+1)/5); l-=at*v/al/300; r+=at*v/ar/300
            O[-1]=(l/u,r/u,v)
    return np.array(O)
def set_(G):
    K=Kit(G); bpy=K.bpy; shot=G['shot']; K.park(); O=flow(shot); get=lambda f:O[min(max(f+39,0),len(O)-1)]; wt=K.mat('bluewater',(.16,.50,.93),rough=0,trans=1,ior=1.333)
    K.box('block',(1.9,1.8,HB),(XL,.05,HB/2),K.wood('blockwood',(.42,.24,.11),(.68,.46,.25),axis=0,rough=.55),.04)
    glassware(K,'glassL',(XL,0,HB),RL,HL); glassware(K,'glassR',(XR,0,0),RR,HR_); liquid(K,'waterL',(XL,0,HB),RL,HL,lambda f:get(f)[0],wt)
    wv=lambda f,r,a:.012*math.sin(r*26-f*1.5)*math.exp(-r*2.2)*min(1,get(f)[2]*3); liquid(K,'waterR',(XR,0,0),RR,HR_,lambda f:get(f)[1],wt,wave=wv,rings=16)
    P=curve([(IN[0],0,IN[1]),(-1.30,0,HB+.75),(-1.02,0,HB+1.35),(-.72,0,HB+1.86),(-.45,0,HB+2.13),(-.10,0,HB+2.18),(.24,0,HB+2.0),(.55,0,2.65),(.86,0,2.05),(1.06,0,1.72),(OUT[0],0,OUT[1])],150,21); pl=K.mat('softtube',(.95,.97,.96),rough=.03,trans=1,ior=1.40)
    a=K.tube('tubeO',P,RT+.030,pl,24); b=K.tube('tubeI',P,RT,pl,24); b.data.flip_normals(); c=K.tube('core',P[1:-1],RT+.002,wt,24)
    for o in(a,b,c): o.visible_shadow=False
    # falling stream, thinner as it speeds up
    a_=np.linspace(0,2*np.pi,20,endpoint=False); fr=[]; rng=np.random.default_rng(35)
    for f in range(K.F0,K.F0+K.T):
        l,r,v=get(f); on=v>.02; t=max(0,f-START)/30; z1=max(.14+r-.05,OUT[1]-(v*t+4.9*t*t)/.04) if on else OUT[1]-.01; V=[]
        for z in np.linspace(OUT[1]+.02,z1,36): s=max(0,OUT[1]-z)*.04; w=math.sqrt(max(v,.05)**2+19.62*s); R=RT*math.sqrt(max(v,.05)/w); g=s/.04; V+=[(OUT[0]+R*(1+.10*g*math.sin(9*z+f*2.1+2*q))*math.cos(q)+.02*g*math.sin(f*.9+z*3),R*(1+.10*g*math.cos(8*z+f*1.7+3*q))*math.sin(q),z) for q in a_]
        V=np.array(V); V[:,2]-=0 if on else 9; fr.append(V)
    o=K.mesh('stream',fr[0],[(i*20+j,i*20+(j+1)%20,(i+1)*20+(j+1)%20,(i+1)*20+j) for i in range(35) for j in range(20)],wt); o.visible_shadow=False; K.anim(o,fr)
    # air carried under by the stream
    am=K.mat('airbubble',(1,1,1),rough=0,trans=1,ior=.75); sp=[(0,-1)]+[(math.cos(q),math.sin(q)) for q in np.linspace(-1.4,1.4,9)]+[(0,1)]
    for i in range(16):
        rr=rng.uniform(.016,.04); L=rng.integers(13,24); ph=rng.integers(0,L); o=K.lathe(f'bub{i}',[(x*rr,z*rr) for x,z in sp],am,(0,0,-9),12); o.visible_shadow=False
        for f in range(K.F0,K.F0+K.T):
            j=(f+ph)//L; u=((f+ph)%L)/L; q=np.random.default_rng(i*997+j+99).uniform(0,1,3); l,r,v=get(f); dp=min(.55,r*.75)*(.5+.5*q[2]); ok=v>.1 and r>.12 and f-((f+ph)%L)>START+6; d=dp*math.sin(math.pi*min(1,u*1.0))**.7; rad=.05+.38*u*q[1]; o.location=(OUT[0]+rad*math.cos(6.28*q[0]),rad*math.sin(6.28*q[0]),.14+r-.05-rr-d if ok else -9); o.keyframe_insert('location',frame=f)
    # wooden clip on the down leg
    C=P[int(np.argmin(np.abs(P[:,2]-2.28)+9*(P[:,0]<0)))]; cl=K.wood('clip',(.62,.42,.22),(.84,.66,.42),axis=0,rough=.6,scale=2.); sp_=K.mat('spring',(.6,.6,.62),rough=.2,metal=1)
    E=[K.box(f'clip{s}',(.085,1.05,.16),(0,0,0),cl,.02) for s in(-1,1)]+[K.tube('clipspring',[(.07*math.cos(t),.0+t*.0,.10*math.sin(t)) for t in np.linspace(0,6.28,24)],.022,sp_,8)]
    def fall(f):
        """the opened clip drops: free fall with a small forward push, one small bounce, then it lies on the desk"""
        t=(f-START-1)/30; z0=C[2]-.09; T=math.sqrt(2*z0*.04/9.81); vb=9.81*T*.28; Tb=2*vb/9.81
        if t<=0: return 0.,0.,0.
        z=z0-4.905*t*t/.04 if t<T else max(0,(vb*(t-T)-4.905*(t-T)**2)/.04); q=min(t,T+Tb)/(T+Tb); return -1.05*q,z-z0,q
    for f in range(K.F0,K.F0+K.T):
        g=99 if shot=='E' else (f if shot=='T' else -39); op=0. if shot=='H' else (1. if shot=='E' else sm(START-6,START,f)); dy,dz,q=fall(g)
        for s,o in zip((-1,1),E): o.location=(C[0]+s*(.075+.055*op*(1-q)),-.42+dy,C[2]+dz); o.rotation_euler=(0,.42*(1-q),s*(.04-.10*op)+.5*q*0); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
        E[2].location=(C[0],-.44+dy,C[2]+dz); E[2].keyframe_insert('location',frame=f)
def faces(G,shot):
    face,eyes,blink=G['face'],G['eyes'],G['blink']; w=lambda *a:list(a); e=shot!='H'
    face('Bob',dict(browInnerUp=w((1,.3),(50,.8),(108,.5)),eyeWide=w((1,.1),(50,.6 if e else .1),(108,.3)),jawOpen=w((1,.02),(50,.2 if e else .05),(100,.05)),mouthSmile=w((1,.2),(70,.4),(108,.8)),eyeBlink=blink([22,74,108])))
    face('Luna',dict(browInnerUp=w((1,.2),(46,.5),(108,.3)),mouthSmile=w((1,.3),(50,.5),(100,.9)),eyeBlink=blink([12,62,98])))
if __name__=='__main__':
    O=flow('T')
    for f in(14,20,40,80,110,150): print(f,O[f+39].round(2))
