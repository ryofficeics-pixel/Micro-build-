"""Ep 35: a glass full of water too heavy for Bob. Luna hangs a tube full of water over its rim, takes her hand off the lower end, and the water climbs out by itself (a siphon).
Scenes: H (Bob pushes in vain), T (Luna lets go, the low glass fills). Flow solved from the levels, shown SLOW times slower. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,glassware,liquid,curve
BOOKS=[]; DESK_Z=0.; TOP=0.; SLOW=3.; HB=.55; XL,XR=-.80,1.02; RL,HL=.72,1.65; RR,HR_=.47,.80; L0=1.25; RT=.075; OUT=(XR+.20,.95); START=54; NS=dict(H=150,T=196); pi=math.pi; fl=lambda f,x,y:(0.,np.array([0,0,1.]))
def flow():
    """frames 1..N of T: water depths in both glasses (units), speed at the outlet (m/s): v = .62 sqrt(2 g h), h = high water level minus outlet"""
    u=.04; al,ar=pi*((RL-.03)*u)**2,pi*((RR-.03)*u)**2; at=pi*(RT*u)**2; l,r=L0*u,0.; O=[]; s=0.
    for f in range(1,NS['T']+1):
        v=0.
        if f>=START:
            for _ in range(10): h=(HB+.14)*u+l-OUT[1]*u; v=.62*math.sqrt(max(0,2*9.81*h))*min(1,(f-START+1)/8); dt=1/30/SLOW/10; l-=at*v/al*dt; r+=at*v/ar*dt; s+=v*dt/u
        O.append((l/u,r/u,v,s))
    return np.array(O)
FL=flow(); at_=lambda shot,f:FL[min(max(int(f),1),NS['T'])-1] if shot=='T' else (L0,0.,0.,0.)
def cover(f,Sm):      # Luna's palm closes the lower end from below, then drops away
    a=START-6; d=.30*sm(a,a+9,f); w=1-sm(a+8,a+34,f); return {'l':((OUT[0]+.02+.25*d,.0,OUT[1]-.005-d),(-1.,0,-.05),(0,0,1.),w)}
TAKES=dict(
 H=dict(N=NS['H'],cast=dict(Bob=dict(clip='push1',start=lambda i:125+5*math.sin(max(0,i)*2*math.pi/48),x=-2.1,y=0,heading=0,floor=fl,lift=6,push=dict(x=XL-RL-.012,z=.98,gap=.17,y=0,stuck=1,hold=.8)),
                            Luna=dict(clip='dir2',start=lambda i:70+max(0,i)*.5,x=1.62,y=-.25,stand=(1.62,-.25),aim=-155,floor=fl,neck=.4,keys=lambda f:(0,-4,4*sm(60,80,f))))),
 T=dict(N=NS['T'],cast=dict(Luna=dict(clip='shrug2',start=lambda i:12+max(0,i)*.5,x=1.66,y=.02,stand=(1.66,.02),aim=180,floor=fl,neck=.4,lift=lambda f:-28+28*sm(START+4,START+36,f),keys=lambda f:(0,-16+14*sm(START+30,START+60,f),0),hold=cover),
                            Bob=dict(clip='scare2',start=lambda i:150+max(0,i)*.72,x=-2.15,y=-.35,stand=(-2.15,-.35),aim=-22,floor=fl,neck=.4,keys=lambda f:(0,8,0)))))
bn=((-1.2,-6.4,4.2),(0,-.2,1.6),300)
SHOTS={s:dict(N=NS[s],who=['Bob','Luna'],bounce=bn) for s in TAKES}
def set_(G):
    K=Kit(G); K.park(); shot=G['shot']; get=lambda f:at_(shot,f); wt=K.mat('bluewater',(.16,.50,.93),rough=0,trans=1,ior=1.333)
    K.box('block',(1.75,1.6,HB),(XL,.05,HB/2),K.wood('blockwood',(.42,.24,.11),(.68,.46,.25),axis=0,rough=.55),.04)
    glassware(K,'glassL',(XL,0,HB),RL,HL); wl=lambda f,r,a:(.010*math.sin(r*13-f*.55)*math.exp(-r*1.2) if shot=='H' else 0.); liquid(K,'waterL',(XL,0,HB),RL,HL,lambda f:get(f)[0],wt,wave=wl)
    glassware(K,'glassR',(XR,0,0),RR,HR_)
    if shot=='H': return
    wv=lambda f,r,a:.014*math.sin(r*26-f*.7)*math.exp(-r*2.2)*min(1,get(f)[2]*3); liquid(K,'waterR',(XR,0,0),RR,HR_,lambda f:get(f)[1],wt,wave=wv,rings=16)
    zr=HB+HL; P=curve([(XL+.12,0,HB+.22),(XL+.22,0,HB+.9),(XL+.38,0,zr-.25),(XL+.56,0,zr+.12),(XL+.80,0,zr+.30),(XL+1.10,0,zr+.20),(XL+1.40,0,zr-.16),(OUT[0]-.14,0,1.48),(OUT[0],0,1.15),(OUT[0],0,OUT[1])],170,21); pl=K.mat('softtube',(.95,.97,.96),rough=.03,trans=1,ior=1.40)
    a=K.tube('tubeO',P,RT+.030,pl,24); b=K.tube('tubeI',P,RT,pl,24); b.data.flip_normals(); c=K.tube('core',P[1:-1],RT+.002,wt,24)
    for o in(a,b,c): o.visible_shadow=False
    # small air bubbles that ride with the water show that it moves
    D=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; am=K.mat('airbubble',(1,1,1),rough=0,trans=1,ior=.75); sp=[(0,-1)]+[(math.cos(q),math.sin(q)) for q in np.linspace(-1.4,1.4,9)]+[(0,1)]; rng=np.random.default_rng(35)
    for i in range(22):
        rr=rng.uniform(.018,.034); o=K.lathe(f'rider{i}',[(x*rr,z*rr) for x,z in sp],am,(0,0,-9),12); o.visible_shadow=False; off=i/22*D[-1]; dy=rng.uniform(-.025,.025); dz=rng.uniform(-.02,.02)
        def pos(f,off=off,dy=dy,dz=dz):
            s=(off+get(f)[3]/1.)%D[-1]; return ((float(np.interp(s,D,P[:,0])),dy,float(np.interp(s,D,P[:,2]))+dz) if .10<s<D[-1]-.03 else (0,0,-9)),None
        K.key(o,pos)
    # falling stream, thinner as it speeds up
    a_=np.linspace(0,2*pi,20,endpoint=False); fr=[]
    for f in range(K.F0,K.F0+K.T):
        l,r,v,_=get(f); on=v>.02; t=max(0,f-START)/30/SLOW; z1=max(.14+r-.05,OUT[1]-(v*t+4.9*t*t)/.04) if on else OUT[1]-.01; V=[]
        for z in np.linspace(OUT[1]+.02,z1,36): s=max(0,OUT[1]-z)*.04; w=math.sqrt(max(v,.05)**2+19.62*s); R=RT*math.sqrt(max(v,.05)/w); g=s/.04; V+=[(OUT[0]+R*(1+.10*g*math.sin(9*z+f*.7+2*q))*math.cos(q)+.02*g*math.sin(f*.3+z*3),R*(1+.10*g*math.cos(8*z+f*.6+3*q))*math.sin(q),z) for q in a_]
        V=np.array(V); V[:,2]-=0 if on else 9; fr.append(V)
    o=K.mesh('stream',fr[0],[(i*20+j,i*20+(j+1)%20,(i+1)*20+(j+1)%20,(i+1)*20+j) for i in range(35) for j in range(20)],wt); o.visible_shadow=False; K.anim(o,fr)
    for i in range(14):      # air carried under by the stream
        rr=rng.uniform(.012,.030); L=rng.integers(36,60); ph=rng.integers(0,L); o=K.lathe(f'bub{i}',[(x*rr,z*rr) for x,z in sp],am,(0,0,-9),12); o.visible_shadow=False
        def pos(f,i=i,L=L,ph=ph,rr=rr):
            j=(f+ph)//L; u=((f+ph)%L)/L; q=np.random.default_rng(i*997+j+99).uniform(0,1,3); l,r,v,_=get(f); dp=min(.45,r*.75)*(.5+.5*q[2]); ok=v>.1 and r>.12 and f-((f+ph)%L)>START+14; d=dp*math.sin(pi*u)**.7 if u>0 else 0.; rad=.04+.24*u*q[1]; return ((OUT[0]+rad*math.cos(6.28*q[0]),rad*math.sin(6.28*q[0]),.14+r-.05-rr-d) if ok else (0,0,-9)),None
        K.key(o,pos)
def faces(G,shot):
    face,b=G['face'],G['blink']; w=lambda *a:list(a); N=NS[shot]; t=START
    if shot=='H':
        face('Bob',dict(browDownLeft=w((1,.7),(N,.8)),browDownRight=w((1,.7),(N,.8)),eyeSquint=w((1,.6),(40,.8),(80,.4),(110,.8)),mouthPress=w((1,.7),(70,.2),(96,.8)),jawOpen=w((60,.0),(76,.30),(92,.0),(130,.0),(144,.25)),cheekPuff=w((1,.4),(60,.5),(76,.0),(100,.5)),eyeBlink=b([22,70,118])))
        face('Luna',dict(browInnerUp=w((1,.3),(60,.6)),mouthPress=w((1,.3),(70,.1)),mouthSmile=w((60,.0),(120,.5)),eyeBlink=b([16,66,121])))
    else:
        face('Luna',dict(mouthSmile=w((1,.4),(t,.5),(t+40,1.),(N,1.)),jawOpen=w((t+8,.0),(t+26,.22),(t+60,.05),(t+96,.2)),browOuterUpLeft=w((t,.1),(t+20,.5)),eyeBlink=b([22,t+14,t+70,t+120])))
        face('Bob',dict(browInnerUp=w((1,.3),(t+6,.9),(N,.6)),eyeWide=w((t,.0),(t+12,.75),(t+70,.2)),jawOpen=w((t+2,.0),(t+16,.45),(t+60,.12),(t+100,.3)),mouthSmile=w((t+50,.0),(t+96,.9),(N,1.)),eyeBlink=b([18,46,t+44,t+104])))
if __name__=='__main__':
    for f in(50,56,70,100,150,196): print(f,FL[f-1].round(2))
    print('drop cm',round((HB+.14+L0-OUT[1])*4,1))
