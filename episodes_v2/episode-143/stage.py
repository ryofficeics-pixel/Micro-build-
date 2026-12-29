"""Ep 143: a water wheel with glass sides. Blue water falls from a spout into its buckets, one side gets heavy, the wheel turns and winds up a string that lifts a steel nut. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,tank,pool
BOOKS=[]; DESK_Z=0.; TOP=0.; N=470; SLOW=2.; DT=1/(30*SLOW); G_=245.; CX,CZ=-.95,1.80; R,RI,WD=1.15,.70,.62; NB=12; ST=2*math.pi/NB; LEAN=.34; TH=.035      # everything runs 2 times slower; axle; outer and inner radius and width of the buckets; number of buckets; how far the tips lean back; blade thickness
SX,SZ,V0=CX+.30,CZ+R+.42,3.2; RS=.15; OPEN=52; Q0=.36; YS=-.62; PX,PZ,PR=1.32,3.35,.20; NUT0=.02; NW=48/64.      # spout; speed of the water there; radius of the string's spool; frame the tap opens; water per second (area, times the width); plane of the string; pulley; nut's weight in units of water
BL=[(RI-.01,0.),(RI+.20,-.03),(RI+.34,-LEAN*.55),(R,-LEAN)]      # blade: radius, angle from its root
def cell(i,a):      # bucket i between blade i and blade i+1, wheel turned by a; (x,z) from the axle; angle from straight up, clockwise
    A=[(r,t+i*ST+a+TH/2/r) for r,t in BL]; B=[(r,t+(i+1)*ST+a-TH/2/r) for r,t in BL]; m=[(R,A[-1][1]+(B[-1][1]-A[-1][1])*u) for u in(.25,.5,.75)]; d=[(RI,B[0][1]+(A[0][1]-B[0][1])*u) for u in(.33,.67)]; P=A+m+B[::-1]+d; return np.array([(r*math.sin(t),r*math.cos(t)) for r,t in P])
def cut(P,h):
    O=[]
    for (x0,z0),(x1,z1) in zip(P,np.roll(P,-1,0)):
        if z0<=h: O.append((x0,z0))
        if (z0<h)!=(z1<h) and z0!=z1: t=(h-z0)/(z1-z0); O.append((x0+(x1-x0)*t,h))
    return np.array(O)
def area(P):
    if len(P)<3: return 0.,0.
    x,z=P[:,0],P[:,1]; X,Z=np.roll(x,-1),np.roll(z,-1); c=x*Z-X*z; s=c.sum()/2; return abs(s),((x+X)*c).sum()/(6*s) if abs(s)>1e-9 else 0.
def level(P,A):
    lo,hi=P[:,1].min(),P[:,1].max()
    for _ in range(15):
        h=(lo+hi)/2
        if area(cut(P,h))[0]<A: lo=h
        else: hi=h
    return hi
FT=lambda z:(-V0+math.sqrt(V0*V0+2*G_*max(0.,SZ-z)))/G_
def run():
    a,w=.10,0.; W=np.zeros(NB); out=[]; ang=[]; spill=[]; hist=[]; arr=OPEN+FT(CZ+R-.15)/DT
    for f in range(-10,N+12):
        C=[cell(i,a) for i in range(NB)]; lost=np.zeros(NB)
        th0=math.asin(min(1,(SX-CX)/R)); k=int(math.floor((th0+LEAN*.9-a)/ST))%NB
        if f>=arr: W[k]+=Q0*DT
        tq=0.; H=np.full(NB,-9.)
        for i in range(NB):
            hs=min(C[i][3:8,1]); cap=area(cut(C[i],hs))[0]
            if W[i]>cap: lost[i]=min(W[i]-cap,max(.25*(W[i]-cap),.004)); W[i]-=lost[i]
            if W[i]<2e-4: lost[i]+=W[i]; W[i]=0.
            if W[i]>0: h=level(C[i],W[i]); H[i]=h; tq+=W[i]*WD*G_*area(cut(C[i],h))[1]
        ld=NW*G_*RS; net=tq-ld-w*9.; hold=w<=0 and net<0; I=1.0+W.sum()*WD
        w=0. if hold else max(0.,w+net/I*DT); a+=w*DT; out.append((W.copy(),H)); ang.append(a); spill.append(lost); hist.append((tq,w))
    return np.array(ang),out,np.array(spill),hist
ANG,WAT,SP,HIST=run(); ix=lambda f:min(max(f+10,0),len(ANG)-1); an=lambda f:float(ANG[ix(f)]); rise=lambda f:RS*(an(f)-ANG[0]); TURN=next(f for f in range(1,N) if rise(f)>.03)
TX,TY,TT_=1.55,.72,.55; LV=.36
who=dict(Bob=('ep005:K',(-2.65,-1.7,0,-35),0),Luna=('ep009:U',(2.55,-1.6,0,-150),0)); bn=((-1.2,-6.4,4.2),(0,-.2,1.4),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); wa=K.mat('water',(.06,.42,.95),rough=.02,trans=.5,ior=1.33,coat=.3); re=K.mat('blade',(.80,.09,.04),rough=.35,coat=.4); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); st=K.mat('steel',(.60,.61,.63),rough=.25,metal=1); wd=K.wood('base',(.36,.20,.09),(.58,.37,.19),axis=0,rough=.5); wz=K.wood('postw',(.36,.20,.09),(.58,.37,.19),axis=2,rough=.5); wl=K.wood('light',(.62,.42,.22),(.82,.62,.38),axis=0,rough=.5); gl=K.mat('glass',(.97,.99,.985),rough=0,trans=1,ior=1.2); cu=K.mat('tub',(.86,.84,.78),rough=.35,coat=.5); cd=K.mat('cord',(.78,.70,.55),rough=.8)
    spin=lambda o,y=0.:K.key(o,lambda f:((CX,y,CZ),(0,an(f),0)))
    def part(nm,V,F,m,y=0.,sm_=True): o=K.mesh(nm,V,F,m,sm_); spin(o,y); return o
    q=np.linspace(0,2*math.pi,96,endpoint=False)
    def disc(nm,r0,r1,h,y,m):      # a flat ring round the axle (y)
        c=np.stack([np.sin(q),np.cos(q)],1); V=[]
        for r,d in((r0,-1),(r1-.01,-1),(r1,-.6),(r1,.6),(r1-.01,1),(r0,1)): V.append(np.c_[r*c[:,0],np.full(96,d*h/2),r*c[:,1]])
        k=6; V=np.concatenate(V); F=[(i*96+j,((i+1)%k)*96+j,((i+1)%k)*96+(j+1)%96,i*96+(j+1)%96) for i in range(k) for j in range(96)]; o=part(nm,V,F,m,y); b=o.modifiers.new('e','EDGE_SPLIT'); b.split_angle=.6; return o
    disc('drum',.05,RI,WD-.02,0,wl)
    for s,nm in((-1,'f'),(1,'b')): g=disc('side'+nm,.16,R+.04,.03,s*(WD/2+.015),gl); g.visible_shadow=False
    P=np.array([(r*math.sin(t),r*math.cos(t)) for r,t in [(np.interp(u,range(4),[b[0] for b in BL]),np.interp(u,range(4),[b[1] for b in BL])) for u in np.linspace(0,3,19)]]); d=np.gradient(P,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]; nr=np.c_[-d[:,1],d[:,0]]; L=np.concatenate([P+nr*TH/2,(P-nr*TH/2)[::-1]]); n=len(L); y=WD/2-.004
    for i in range(NB):
        c,s=math.cos(i*ST),math.sin(i*ST); M=np.array([(x*c+z*s,-x*s+z*c) for x,z in L]); o=part(f'blade{i}',[(x,-y,z) for x,z in M]+[(x,y,z) for x,z in M],[(j,(j+1)%n,n+(j+1)%n,n+j) for j in range(n)]+[tuple(range(n))[::-1],tuple(range(n,2*n))],re); b=o.modifiers.new('e','EDGE_SPLIT'); b.split_angle=.7
    # axle, spool with a white mark, bearing post behind
    K.cyl('axle',.05,2.0,(CX,.24,CZ),st,(math.pi/2,0,0),.01,32); disc('spool',.03,RS-.012,.22,YS,br); [disc(f'flange{d}',.03,RS+.10,.03,YS+d*.125,br) for d in(-1,1)]; o=K.box('mark',(.04,.012,.15),(0,0,0),K.mat('markw',(.92,.9,.85),rough=.5),.004)
    for v in o.data.vertices: v.co.z+=.14; v.co.y+=YS-.146
    spin(o); K.box('axpost',(.34,.30,CZ+.24),(CX,TY+.40,(CZ+.24)/2),wz,.025); K.box('axfoot',(1.3,.80,.13),(CX,TY+.48,.065),wd,.025)
    # water in the buckets
    m=40; fr=[]; w2=WD/2+.002
    for f in TT:
        W,H=WAT[ix(f)]; a=an(f); V=[]
        for i in range(NB):
            p=np.tile([0.,.3],(m,1))
            if W[i]>.0012:
                c=cell(i,a); mid=c.mean(0); c=mid+(c-mid)*1.012; q_=cut(c,H[i])
                if len(q_)>=3:
                    j=int(np.lexsort((q_[:,0],-np.round(q_[:,1],4)))[0]); q_=np.roll(q_,-j,0); e=np.r_[0,np.cumsum(np.linalg.norm(np.diff(np.r_[q_,q_[:1]],axis=0),axis=1))]; u=np.linspace(0,e[-1],m,endpoint=False); qq=np.r_[q_,q_[:1]]; p=np.c_[np.interp(u,e,qq[:,0]),np.interp(u,e,qq[:,1])]
            V+=[np.c_[p[:,0]+CX,np.full(m,-w2),p[:,1]+CZ],np.c_[p[:,0]+CX,np.full(m,w2),p[:,1]+CZ]]
        fr.append(np.concatenate(V))
    F=[]
    for i in range(NB): o_=2*m*i; F+=[(o_+j,o_+m+j,o_+m+(j+1)%m,o_+(j+1)%m) for j in range(m)]+[tuple(o_+j for j in range(m)),tuple(o_+m+j for j in range(m))[::-1]]
    fs=next((x for x in fr[::-1] if True)); o=K.mesh('water',fs,F,wa,False); o.visible_shadow=False; K.anim(o,fr)
    # the falling stream: down to whatever is under it (water, blade or drum)
    def under(f):
        W,H=WAT[ix(f)]; a=an(f); x=SX-CX; zz=CZ+math.sqrt(RI*RI-x*x)
        for z in np.arange(R+.02,.55,-.02):
            r=math.hypot(x,z); t=math.atan2(x,z)
            if r>R: continue
            if r<=RI: return CZ+z
            g=np.interp(r,[b[0] for b in BL],[b[1] for b in BL]); u=((t-a-g)/ST); i=int(math.floor(u))%NB; fz=(u%1)*ST*r
            if fz<TH or fz>ST*r-TH or z<H[i]: return CZ+z
        return zz
    k=20; q=np.linspace(0,2*math.pi,k,endpoint=False)
    def tubes(nm,n,fn):      # fn(f) -> n x 5 (x,y,z, half size across x, half size across y)
        fr=[]
        for f in TT: A=fn(f); fr.append((A[:,None,:3]+np.stack([A[:,None,3]*np.cos(q),A[:,None,4]*np.sin(q),np.zeros((len(A),k))],-1)).reshape(-1,3))
        o=K.mesh(nm,fr[-1],[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(n-1) for j in range(k)]+[tuple(range(k))[::-1],tuple((n-1)*k+j for j in range(k))],wa); o.visible_shadow=False; K.anim(o,fr)
    def jet(f):
        A=np.zeros((46,5)); t=max(0.,(f-OPEN)*DT); s=min(V0*t+.5*G_*t*t,SZ-under(f)+.03)
        for i,d in enumerate(np.linspace(0,s,46)): v=math.sqrt(V0*V0+2*G_*d); r=math.sqrt(Q0*WD/(math.pi*v))*(1+.05*math.sin(5*d-1.4*f))*min(1.,s*8); A[i]=(SX,0,SZ-d,r*(.4 if i in(0,45) else 1),r*(.4 if i in(0,45) else 1))
        return A
    tubes('jet',46,jet)
    # water leaving the buckets at the bottom
    FLOOR=LV-.03
    def tip(i,f): c=cell(i,an(f)); return min(c[3:8],key=lambda p:p[1])
    SM=np.stack([np.convolve(SP[:,i],np.hanning(7)/np.hanning(7).sum(),'same') for i in range(NB)],1)
    for i in range(NB):
        def fall(f,i=i):
            x,z=tip(i,f); h=max(.05,CZ+z-FLOOR); tf=math.sqrt(2*h/G_)/DT; A=np.zeros((22,5)); on=False
            for j,u in enumerate(np.linspace(0,1,22)):
                e=f-tf*u; x,z=tip(i,e if e==int(e) else round(e)); t=tf*u*DT; s=float(np.interp(e+10,np.arange(len(SM)),SM[:,i]))*WD/DT; v=2.0+G_*t; th=min(.07,s/(v*WD*.8)); th=0. if th<.004 else max(th,.012); A[j]=(CX+x,0,CZ+z-.5*G_*t*t,th,WD*.42*min(1,th/.02)*(1-.25*u)); on|=th>0
            if not on: A[:]=(CX,0,CZ,0,0)
            return A
        tubes(f'spill{i}',22,fall)
    tank(K,'tub',TX,TY,TT_,(CX,0,0),.07,.10,cu).visible_shadow=True; pool(K,'pool',TX,TY,lambda f:LV+.10*sm(TURN,N,f),wa,(CX,0,0),.10,None,lambda f,x,y:(.012*math.sin(6*x-.55*f)*math.cos(5*y+.37*f)+.008*math.sin(9*x+.8*f))*sm(TURN+30,TURN+60,f))
    # spout: a brass pipe from a post behind
    b=K.bpy; K.tube('pipe',[(SX,1.55-.02*i,SZ+.42) for i in range(66)]+[(SX,.25-.25*math.sin(t),SZ+.42-.25*(1-math.cos(t))) for t in np.linspace(.08,math.pi/2,14)]+[(SX,0,SZ+.17-.017*i) for i in range(1,11)],.17,br,28); K.lathe('mouth',[(.145,-.02),(.205,-.02),(.205,.10),(.17,.12)],br,(SX,0,SZ),48); K.box('pipepost',(.42,.36,SZ+.72),(SX,1.62,(SZ+.72)/2),wz,.025); K.box('pipefoot',(1.1,.8,.13),(SX+.05,1.75,.066),wd,.025)
    # string, pulley and the nut
    nz=lambda f:NUT0+rise(f); X1=PX+PR; hgt=.62
    c=np.array([PX-CX,PZ-CZ]); D=np.linalg.norm(c); ph=math.atan2(c[1],c[0]); be=math.asin((PR+RS)/D); t0=ph+be; n1=np.array([math.sin(t0),-math.cos(t0)]); A_=np.array([CX,CZ])+n1*RS; B_=np.array([PX,PZ])-n1*PR; a0=math.atan2(B_[1]-PZ,B_[0]-PX); arc=[(PX+PR*math.cos(t),YS,PZ+PR*math.sin(t)) for t in np.linspace(a0,0,16)]
    top=[(A_[0]+(B_[0]-A_[0])*u,YS,A_[1]+(B_[1]-A_[1])*u) for u in np.linspace(0,1,10)][:-1]+arc; K.tube('cord',[top+[(X1,YS,PZ-(PZ-nz(f)-hgt)*u) for u in np.linspace(.04,1,12)] for f in TT],.016,cd,8); K.lathe('wound',[(RS-.02,-.05),(RS+.012,-.05),(RS+.018,0),(RS+.012,.05),(RS-.02,.05)],cd,(CX,YS,CZ),48,(math.pi/2,0,0))
    pw=K.lathe('pulley',[(0,-.06),(PR+.05,-.06),(PR+.05,-.045),(PR-.02,0),(PR+.05,.045),(PR+.05,.06),(0,.06)],br,(0,0,0),64); K.key(pw,lambda f:((PX,YS,PZ),(math.pi/2,rise(f)/PR,0))); K.cyl('pulleypin',.035,1.9,(PX,YS+.85,PZ),st,(math.pi/2,0,0),.008,24); K.box('ppost',(.26,.26,PZ+.2),(PX,1.05,(PZ+.2)/2),wz,.025); K.box('pfoot',(1.1,1.0,.13),(PX,1.05,.066),wd,.025)
    nh=.26; rn=.33; ri=.17; nq=48; V=[]; 
    for z,e in((-nh/2,-.025),(-nh/2+.025,0),(nh/2-.025,0),(nh/2,-.025)):
        for t in np.linspace(0,2*math.pi,nq,endpoint=False): r=(rn+e)*math.cos(math.pi/6)/math.cos((t%(math.pi/3))-math.pi/6); V.append((r*math.cos(t),z,r*math.sin(t)))
    for z in(nh/2,-nh/2):
        for t in np.linspace(0,2*math.pi,nq,endpoint=False): V.append((ri*math.cos(t),z,ri*math.sin(t)))
    F=[(i*nq+j,((i+1)%6)*nq+j,((i+1)%6)*nq+(j+1)%nq,i*nq+(j+1)%nq) for i in range(6) for j in range(nq)]; o=K.mesh('nut',V,F,st); b=o.modifiers.new('e','EDGE_SPLIT'); b.split_angle=.5; hx=rn*math.cos(math.pi/6)
    sw=lambda f:.05*math.sin((f-TURN)*.115)*sm(TURN,TURN+20,f)*math.exp(-max(0,f-TURN)/220); K.key(o,lambda f:((X1+sw(f)*.05,YS,nz(f)+hx),(0,0,.35+sw(f)*3)))
    lp=[(X1+.02*0+ .155*math.sin(t)*.35,YS,0) for t in(0,)]; L=[]
    for f in TT: z=nz(f)+hx; L.append([(X1,YS-.165*math.sin(t)*1.0,z+ri+.09+.105*0-(.11)*math.cos(t)*1.0+.0) for t in np.linspace(0,2*math.pi,17)])
    K.tube('loop',[[(X1+.16*math.sin(t)*math.sin(-.35),YS+.17*math.sin(t)*math.cos(.35),nz(f)+hx+.225-.075*math.cos(t)*(1.0 if math.cos(t)>0 else 1.5)) for t in np.linspace(0,2*math.pi,25)] for f in TT],.016,cd,8)
def faces(G,shot): watch(G,TURN+40,True)
if __name__=='__main__':
    print('turning from',TURN,'turns at end',round((an(N)-ANG[0])/6.283,2),'nut up',round(rise(N),2),'at 300',round(rise(300),2),'turns/s',round(HIST[-30][1]/6.283,2),'fullest bucket ml',round(max(w[0].max() for w in WAT)*WD*64,1),'torque/load',round(HIST[-30][0]/(NW*G_*RS),2)); print('at frame 300 water:',(WAT[310][0]*WD*64).round(1)); print('top of nut loop at end',round(rise(N)+.62,2),'pulley',PZ,'wheel bottom',CZ-R)
