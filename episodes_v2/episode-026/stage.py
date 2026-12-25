"""Ep 26: two paper cups lying on their sides, a tight string between them. Bob talks into one, Luna listens at the other. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); import props; from props import Kit,smooth as sm,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; XC=1.45; RB,RM,HC=.62,.86,1.95; ZA=.93      # bottom and mouth radius, length; axis height: both cups rest in a book-end cradle
who=dict(Bob=('ep005:K',(-XC-HC-.55,-.10,0,-42),0),Luna=('ep009:U',(XC+HC+.62,-.15,0,-132),0)); bn=((-1.2,-6.,3.4),(0,-.2,1.3),300)
SHOTS={s:dict(N=n,who=['Bob','Luna'],cast=who,bounce=bn) for s,n in(('H',150),('T',150))}
TALK=[(18,36),(42,58),(66,92),(104,120)]
def voice(f): return max(sm(a,a+4,f)*(1-sm(b-5,b,f)) for a,b in TALK)
def set_(G):
    K=Kit(G); bpy=K.bpy; shot=G['shot']; K.park(); pw=K.mat('paperwhite',(.80,.78,.72),rough=.62,bump=(60,.05)); rd=K.mat('paperred',(.50,.045,.035),rough=.5,bump=(60,.05)); st=K.mat('string',(.62,.50,.33),rough=.9); wd=K.mat('cradle',(.33,.19,.09),rough=.5,bump=(14,.08))
    for sg in(-1,1):
        q=(0,math.pi/2*sg,0); P=[(0,.05),(RB-.05,.05),(RB-.04,0),(RB,0),(RB+.004,.03)]+[(RB+(RM-RB)*t,HC*t) for t in np.linspace(.03,.985,14)]+[(RM+.035,HC-.03),(RM+.045,HC),(RM+.03,HC+.025),(RM-.005,HC+.01)]+[(RB+(RM-RB)*t-.022,HC*t) for t in np.linspace(.98,.05,12)]+[(RB-.07,.075),(0,.075)]
        K.lathe(f'cup{sg}',tight(P),pw,(sg*XC,0,ZA),96,q)
        for i,(a,b) in enumerate(((.14,.24),(.30,.74),(.80,.88))): f=lambda t:RB+(RM-RB)*t+.004; K.lathe(f'band{sg}{i}',[(f(a)-.006,HC*a),(f(a),HC*a+.004),(f(b),HC*b-.004),(f(b)-.006,HC*b)],rd,(sg*XC,0,ZA),96,q)
        for j,t in enumerate((.22,.80)):      # cradle: two wooden rests with a round notch
            x=sg*(XC+HC*t); r=RB+(RM-RB)*t+.012; n=26; a=np.linspace(math.pi*1.16,math.pi*1.84,n); top=[(r*math.cos(u),ZA+r*math.sin(u)) for u in a]; pf=[(-.80,.0)]+[(-.80,top[0][1]+.02)]+top+[(.80,top[-1][1]+.02),(.80,.0)]; m=len(pf); V=[(x+dx,y,z) for dx in(-.09,.09) for y,z in pf]
            F=[(k,(k+1)%m,m+(k+1)%m,m+k) for k in range(m)]+[tuple(range(m))[::-1],tuple(range(m,2*m))]; o=K.mesh(f'rest{sg}{j}',V,F,wd,False); b=o.modifiers.new('b','BEVEL'); b.width=.018; b.segments=2; b.limit_method='ANGLE'
        K.lathe(f'knot{sg}',[(0,-.035),(.04,-.02),(.05,.01),(.03,.04),(0,.05)],st,(sg*(XC+.10),0,ZA),16,q)
    # string: tight; a travelling wave is drawn far larger than life
    n=240; x=np.linspace(-XC-.10,XC+.10,n); fr=[]; ns=10; tw=np.linspace(0,2*np.pi,ns,endpoint=False)
    for f in range(K.F0,K.F0+K.T):
        A=np.array([voice(f-(v+XC)*2.2) for v in x]); en=np.clip(np.minimum(x+XC,XC-x)/.25,0,1); y=.040*A*en*np.sin((x*4.2-f*.42)*2.0); z=ZA+y; C=np.stack([x,0*x,z],1)
        dz=np.gradient(z,x); r=.020*(1+.12*np.sin(x*95+tw[:,None]*2)); V=np.stack([x-dz*r*np.sin(tw)[:,None],r*np.cos(tw)[:,None],z+r*np.sin(tw)[:,None]],-1).transpose(1,0,2).reshape(-1,3); fr.append(V)
    o=K.mesh('string',fr[0],[(i*ns+j,i*ns+(j+1)%ns,(i+1)*ns+(j+1)%ns,(i+1)*ns+j) for i in range(n-1) for j in range(ns)],st); K.anim(o,fr)
def faces(G,shot):
    face,eyes,blink=G['face'],G['eyes'],G['blink']; w=lambda *a:list(a); jaw=[(1,.02)]
    for a,b in TALK:
        jaw.append((a-2,.03)); k=a+1
        while k<b-3: jaw+=[(k,.34 if (k//3)%2 else .26),(k+3,.08)]; k+=6
        jaw.append((b,.03))
    face('Bob',dict(browInnerUp=w((1,.2),(20,.5),(60,.3),(100,.6)),eyeWide=w((1,.1),(50,.3),(108,.2)),jawOpen=jaw,mouthFunnel=w((1,.05),(24,.25),(44,.1),(70,.3),(110,.15)),mouthSmile=w((1,.2),(96,.3),(128,.8)),eyeBlink=blink([14,62,99,138])))
    face('Luna',dict(browInnerUp=w((1,.2),(34,.7),(108,.4)),eyeWide=w((1,.1),(36,.5),(90,.3)),mouthSmile=w((1,.15),(40,.4),(80,.9),(130,1.)),eyeBlink=blink([10,64,98,133])))
