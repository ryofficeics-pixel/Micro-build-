"""Ep 96: a steel ball starts at twice the loop's radius: it falls off near the top. A second one starts at three times the radius and makes it all the way round. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; N=330; SLOW=5.; G=245.; RB=.15; RHO=1.05; ZL=1.25; RA,AN=1.5,math.radians(64); XEND=2.45; YO=.27      # ball; loop radius for the ball's middle; height of the lowest point of its path; ramp: arc and slope; end; half of the sideways shift through the loop
H1,H2=2.0*RHO,3.05*RHO; REL1,REL2=36,176; LOSS=.035; HTOP=3.35*RHO      # start heights above the lowest point; releases; energy lost per unit of way, as a share of g
ZEX=lambda x: -.26*(np.asarray(x)/XEND)**1.5      # the way out falls gently
def build():
    a=np.linspace(AN,0,120); arc=np.stack([-RA*np.sin(a),RA*(1-np.cos(a))],1); L=(HTOP-arc[0,1])/math.sin(AN); k=np.linspace(L,0,120)[:-1,None]; ramp=arc[0]+k*np.array([-math.cos(AN),math.sin(AN)]); f=np.linspace(0,2*math.pi,361)[1:]; loop=np.stack([RHO*np.sin(f),RHO*(1-np.cos(f))],1); xe=np.linspace(0,XEND,120)[1:]; ex=np.stack([xe,ZEX(xe)],1)
    P=np.concatenate([ramp,arc,loop,ex]); y=np.concatenate([np.full(len(ramp)+len(arc),YO),YO*np.cos(f/2),np.full(119,-YO)]); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; S0=s[len(ramp)+len(arc)-1]; return P,y,s,S0
PA,YA,SA_,S0=build(); S1=S0+2*math.pi*RHO; SEND=SA_[-1]
pos=lambda s:np.array([np.interp(s,SA_,PA[:,0]),np.interp(s,SA_,PA[:,1])]); yat=lambda s:float(np.interp(s,SA_,YA))
shigh=lambda h: float(np.interp(-h,-PA[:239,1],SA_[:239]))      # place on the ramp with height h
def solve(h,rel,rest):
    s,v=shigh(h),0.; air=0; p=pos(s); u=np.zeros(2); roll=0.; O=[]; ev=[]; sub=80; dt=1/30/SLOW/sub; y=YO
    for f in range(-39,N+6):
        O.append((p[0],y,ZL+p[1],roll,float(air)))
        if f<rel: continue
        for _ in range(sub):
            if not air:
                d=pos(min(SEND,s+.002))-pos(max(0,s-.002)); t=d/np.linalg.norm(d); v+=(-G*t[1]-np.sign(v)*LOSS*G*(1 if abs(v)>.05 else 0))*dt/1.4; s+=v*dt; roll+=v*dt/RB
                p=pos(s); y=yat(s)
                if s>=SEND: air=2; u=v*t; ev.append((f,'drops into the cup'))
                elif S0<s<S1:
                    ph=(s-S0)/RHO
                    if v*v/RHO+G*math.cos(ph)<0: air=1; u=v*t; ev.append((f,'leaves at %d deg'%math.degrees(ph))); yv=(yat(S0+4.6*RHO)-y)
            elif air==2:
                u[1]-=G*dt; p=p+u*dt; roll+=v*dt/RB*.5
                if p[0]>XEND+.42: p[0]=XEND+.42; u[0]=-.15*u[0]
                if p[1]<rest: p[1]=rest; u=np.zeros(2); v=0.
            else:      # in the air; the strand of the track that leads out lies below
                u[1]-=G*dt; p=p+u*dt; roll+=v*dt/RB; c=np.array([0,RHO]); q=p-c; r=np.linalg.norm(q); ph=math.atan2(q[0],-q[1])%(2*math.pi); y+=(-YO-y)*min(1,dt*16); n=None
                if p[0]>=0 and p[1]<=ZEX(p[0]): n=np.array([0,1.]); p[1]=float(ZEX(p[0])); tt=np.array([1.,0]); s_=S1+p[0]
                elif p[0]<0 and r>=RHO: n=-q/r; p=c-n*RHO; tt=np.array([math.cos(ph),math.sin(ph)]); s_=S0+ph*RHO
                if n is not None:
                    un=-(u@n); ut=u@tt; ev.append((f,'lands at x %.2f'%p[0]))
                    if un*.28>1.5: u=ut*.9*tt+un*.28*n
                    else: air=0; s=s_; v=ut*.9
    return O,ev
B1,E1=solve(H1,REL1,-1.02); B2,E2=solve(H2,REL2,-.74); at=lambda O,f:O[min(max(0,f+39),len(O)-1)]
who=dict(Bob=('ep005:K',(-1.85,-2.9,0,-40),0),Luna=('ep009:U',(1.65,-2.95,0,-150),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.2),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def track():      # a channel swept along the path; the ball's middle is RB above its floor
    d=np.gradient(PA,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]; o=np.stack([d[:,1],-d[:,0]],1); C=[(-.215,-.085),(-.185,-.085),(-.185,-.002),(-.16,.004),(.16,.004),(.185,-.002),(.185,-.085),(.215,-.085),(.215,.045),(-.215,.045)]; k=len(C); V=[]
    for i in range(len(PA)):
        for a,b in C: q=PA[i]+o[i]*(RB+b); V.append((q[0],YA[i]+a,ZL+q[1]))
    n=len(PA); return np.array(V),[(i*k+j,(i+1)*k+j,(i+1)*k+(j+1)%k,i*k+(j+1)%k) for i in range(n-1) for j in range(k)]+[tuple(range(k)),tuple((n-1)*k+j for j in range(k))[::-1]]
def set_(G_):
    K=Kit(G_); K.park(); TT=range(K.F0,K.F0+K.T); wx=K.wood('dstand',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); wd=K.wood('postw',(.18,.09,.04),(.38,.21,.10),axis=2,rough=.45); st=K.mat('steel',(.70,.70,.72),rough=.08,metal=1); br=K.mat('brass',(.85,.58,.18),rough=.10,metal=1); re=K.mat('trackm',(.72,.045,.02),rough=.28,coat=.5); fe=K.mat('felt',(.045,.10,.075),rough=.95)
    K.box('board',(6.4,1.9,.08),(.10,.15,.04),wx,.02); K.mesh('track',*track(),re)
    def post(nm,x,y,z,w=.12): K.box(nm,(w,w,z-.06),(x,y,(z-.06)/2+.07),wd,.015)
    for i,s in enumerate((shigh(H2)+RB+.022-.114,shigh(H1)+RB+.022-.114,3.1)): q=pos(s); z=ZL+q[1]-.36; post(f'pr{i}',q[0]+.05,YO+.36,ZL+pos(s+.114)[1]+.05 if i<2 else z+.42,.11); K.box(f'ar{i}',(.09,.36,.07),(q[0]+.05,YO+.17,z+.02),wd,.01)
    post('pl',0,.80,ZL+2*RHO+.42,.15); K.box('al',(.09,.82,.08),(0,.40,ZL+2*RHO+RB+.10),wd,.01); K.box('alb',(.10,.95,.07),(0,.34,ZL-RB-.10),wd,.01); post('pe',1.75,-YO,ZL-.17-RB-.03+.0,.11)
    K.lathe('cup',tight([(0,.08),(.34,.08),(.365,.10),(.385,.70),(.375,.72),(.355,.70),(.335,.12),(0,.12)]),st,(XEND+.36,-YO,0),64); K.box('back',(.05,.62,.78),(XEND+.62,-YO,ZL-.30),fe,.01); K.box('backp',(.07,.10,ZL-.6),(XEND+.79,-YO,(ZL-.6)/2+.07),wd,.01); K.box('backa',(.14,.10,.07),(XEND+.70,-YO,ZL-.62),wd,.01)
    for nm,B,m,rel,h in(('one',B1,st,REL1,H1),('two',B2,br,REL2,H2)):
        o=K.lathe('ball'+nm,[(0,-RB)]+[(RB*math.cos(t),RB*math.sin(t)) for t in np.linspace(-1.5,1.5,40)]+[(0,RB)],m,(0,0,0),64); q=pos(shigh(h)+RB+.022); g=K.cyl('pin'+nm,.02,.80,(0,0,0),st,(math.pi/2,0,0),.004); kn=K.cyl('kn'+nm,.055,.10,(0,0,0),m,(math.pi/2,0,0),.015)
        for f in TT:
            x,y,z,r,_=at(B,f); o.location=(x,y,z); o.rotation_euler=(0,r,0); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f); d=.55*sm(rel-2,rel+1,f); g.location=(q[0],YO+.14+d,ZL+q[1]); kn.location=(q[0],YO+.56+d,ZL+q[1]); g.keyframe_insert('location',frame=f); kn.keyframe_insert('location',frame=f)
def faces(G_,shot): watch(G_,90,True)
if __name__=='__main__':
    print('smallest height for a solid ball',round(2.7,2),'x radius'); print(E1[:8],E2[:8]); print('one',[(f,round(at(B1,f)[0],2),round(at(B1,f)[2]-ZL,2)) for f in range(36,240,10)]); print('two',[(f,round(at(B2,f)[0],2),round(at(B2,f)[2]-ZL,2)) for f in range(176,330,10)],'x top',PA[0])
