"""Ep 134: a bridge of loose round sticks, woven over and under each other (Leonardo). The wooden form under it is lowered, then a brass block drops on it. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,clips
BOOKS=[]; DESK_Z=0.; TOP=0.; N=480; LOW=(140,214); REL=300; SLOW=4.; g_=245/(30*SLOW)**2
D=.10; r=D/2; TH=math.radians(24); RHO=2*D/(1-math.cos(TH)); BANK=.50; Z3=BANK+r; ZC=Z3-RHO*math.cos(3*TH); EXT,EXO=.18,.06; LANE=(.38,.50,.62)      # stick thickness, turn from stick to stick, circle through the cross sticks (a stick lies under one cross stick and over its two neighbors); river banks; how far sticks stick out; side by side places
at=lambda i,rad=RHO:(rad*math.sin(i*TH),ZC+rad*math.cos(i*TH))
TIP=ZC+RHO+D*math.cos(TH)+EXT*math.sin(TH)+r*math.cos(TH)      # highest points: the ends of the two sticks beside the middle one
BX,BY,BH=.62,1.30,.40; HOVER=.30; DROP=.42; ZF=.80; ZB=.16
low=lambda f:DROP*sm(*LOW,f)
def weight(f):
    if f<REL: return HOVER
    t=f-REL; h=HOVER-.5*g_*t*t
    if h>0: return h
    t0=math.sqrt(2*HOVER/g_); v=.14*g_*t0; u=t-t0; return max(0.,v*u-.5*g_*u*u)
who=dict(Bob=('ep005:K',(-2.85,-1.45,0,-55),0),Luna=('ep009:U',(2.85,-1.45,0,-145),0)); bn=((-1.2,-6.4,4.2),(0,-.2,1.6),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G):
    K=Kit(G); K.park(); wd=K.wood('bank',(.36,.20,.09),(.58,.37,.19),axis=0,rough=.5); fo=K.wood('form',(.62,.42,.22),(.84,.64,.40),axis=0,rough=.55); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); st=K.wood('stick',(.60,.40,.20),(.86,.66,.42),axis=2,rough=.5); cr=K.mat('cross',(.72,.10,.05),rough=.35,coat=.4)
    for d in(-1,1):
        K.box(f'bank{d}',(.95,2.0,BANK),(d*(1.98+.475),0,BANK/2),wd,.03)
        for e in(-1,1): K.box(f'stop{d}{e}',(.10,.11,.09),(d*(at(3)[0]+r+.052),e*.745,BANK+.045),wd,.012)
    for i in range(-3,4): x,z=at(i); K.cyl(f'cross{i+3}',r-.001,1.60,(x,0,z),cr,(math.pi/2,0,0),.012,32)
    c=RHO*math.sin(TH)
    for i in range(-2,3):
        a,b=-c-(EXO if i==-2 else EXT),c+(EXO if i==2 else EXT); x,z=at(i,RHO-D); m=(a+b)/2; x+=m*math.cos(i*TH); z-=m*math.sin(i*TH)
        for s in(-1,1): K.cyl(f'stick{i+2}{s}',r-.001,b-a,(x,s*LANE[(i+2)%3],z),st,(0,math.pi/2+i*TH,0),.012,32)
    # the form: two ribs with a flat for every stick, on two rods
    R=(RHO-D-r)/math.cos(TH/2); P=[(R*math.sin((j+.5)*TH),ZC+R*math.cos((j+.5)*TH)) for j in range(-3,3)]; P+=[(P[-1][0],ZF),(P[0][0],ZF)]; q=len(P)
    for s in(-1,1):
        o=K.mesh(f'rib{s}',[(x,y,z) for y in(-.17,.17) for x,z in P],[tuple(range(q)),tuple(range(q,2*q))[::-1]]+[(k,k+q,(k+1)%q+q,(k+1)%q) for k in range(q)],fo,False); b=o.modifiers.new('b','BEVEL'); b.width=.006; b.segments=2; b.angle_limit=.3; K.key(o,lambda f,s=s:((0,s*.50,-low(f)),None))
    o=K.box('formbar',(2.6,.70,.14),(0,0,0),fo,.015); K.key(o,lambda f:((0,0,ZF+.09-low(f)),None))
    K.box('board',(3.2,1.3,ZB),(0,0,ZB/2),wd,.03); h=ZF-ZB
    for d in(-1,1): K.cyl(f'sleeve{d}',.085,.13,(d*.85,0,ZB+.065),br,None,.012,32); o=K.cyl(f'rod{d}',.05,h+.1,(0,0,0),br,None,.01,24); K.key(o,lambda f,d=d:((d*.85,0,ZF+.05-low(f)-(h+.1)/2),None))
    w=K.box('weight',(BX,BY,BH),(0,0,0),br,.03); K.key(w,lambda f:((0,0,TIP+weight(f)+BH/2),None)); kn=K.lathe('knob',[(0,-.02),(.07,-.02),(.07,.06),(.12,.09),(.14,.14),(.12,.19),(0,.21)],br,n=64); K.key(kn,lambda f:((0,0,TIP+weight(f)+BH),None)); clips(K,'clip',(0,0,TIP+HOVER+BH+.14),11.,REL,grip=.14)
def faces(G,shot): watch(G,REL-120,True)
if __name__=='__main__':
    print('radius',round(RHO,3),'span cm',round(8*at(3)[0],1),'stick cm',round(4*(2*RHO*math.sin(TH)+2*EXT),1),'mm thick',D*40,'crown',round(ZC+RHO,2),'tips',round(TIP,2),'block g',round(BX*BY*BH*64*8.5))
    for i in range(-2,3):      # each stick must just touch its cross sticks: distance between the axes = D
        t=i*TH; x,z=at(i,RHO-D); n=(math.sin(t),math.cos(t)); print(i,[round((at(j)[0]-x)*n[0]+(at(j)[1]-z)*n[1],4) for j in(i-1,i,i+1)])
    c=RHO*math.sin(TH); a=2*TH; x,z=at(2,RHO-D); e=(x+(c+EXO)*math.cos(a),z-(c+EXO)*math.sin(a)); print('foot of the last stick x,z lowest',round(e[0],2),round(e[1]-r*math.cos(a),3),'bank',BANK); print('weight lands',round(REL+math.sqrt(2*HOVER/g_),1),'light gap under sticks',DROP,'rod clearance',round(ZF-DROP-ZB-.13+.02,2))
