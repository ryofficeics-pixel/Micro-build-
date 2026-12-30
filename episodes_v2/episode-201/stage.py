"""Ep 201: fine dust in a glass tube gathers in evenly spaced hills under a steady note; a higher note gives more hills. Units: 1 = 4 cm; z 0 = desk."""
import sys,os,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch
BOOKS=[]; DESK_Z=0.; TOP=0.; N=600; ON=142; UP=374; XA,XB=-1.45,2.05; ZC=2.20; RI,WA=.62,.022; n1,n2=4,7; H0=.15       # note on, higher note; tube ends (inside), axis height, inner radius, wall; half waves; layer thickness
L=XB-XA; x_=np.linspace(XA+.02,XB-.02,420)
def heaps(n,x):
    d=L/n; s=d*.17; A=H0*d/(s*math.sqrt(2*math.pi)); h=np.zeros_like(x)
    for i in range(-1,n+2): h+=A*np.exp(-((x-XA-i*d)/s)**2/2)
    return .10*H0+.90*h
rg=np.random.default_rng(3); NZ=sum(rg.uniform(.2,1)*np.sin(rg.uniform(3,30)*x_+rg.uniform(0,6)) for _ in range(14)); NZ=NZ/np.abs(NZ).max()
FLAT=H0*(1+.16*NZ); H1=heaps(n1,x_)*(1+.05*NZ); H2=heaps(n2,x_)*(1+.05*NZ)
def shake(n,x): return np.abs(np.sin(math.pi*n*(x-XA)/L))        # how hard the air moves
def dust(f):
    a,b=sm(ON+6,ON+104,f),sm(UP+4,UP+74,f); h=(FLAT*(1-a)+H1*a)*(1-b)+H2*b; q=sm(ON,ON+6,f); n=n1 if f<UP else n2; r=np.random.default_rng(int(f)+500)
    return h+q*.022*shake(n,x_)*np.sin(46*x_+r.uniform(0,6))*(1-.55*max(a*(1-sm(UP,UP+6,f)),b))*np.clip(h/.05,0,1)
who=dict(Bob=('ep005:K',(-1.35,-1.75,0,-20),0),Luna=('ep009:U',(2.45,-1.70,0,-155),0)); bn=((-1.2,-6.4,5.2),(0,-.2,1.6),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); wd=K.wood('base',axis=0); wz=K.wood('postw',axis=2); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); ry=(0,math.pi/2,0); RO=RI+WA
    gl=K.mat('glass',(.97,.99,.985),rough=0,trans=1,ior=1.25); g=K.lathe('tube',[(RI,0),(RI+.006,-.008),(RO-.006,-.008),(RO,0),(RO,.02),(RO,L+.08),(RO,L+.10),(RO-.006,L+.108),(RI+.006,L+.108),(RI,L+.10),(RI,L+.08),(RI,.02),(RI,0)],gl,(XA,0,ZC),128,ry); g.visible_shadow=False
    K.lathe('cork',[(0,0),(RI-.004,0),(RI-.004,.115),(RO+.03,.125),(RO+.05,.15),(RO+.05,.34),(RO+.02,.37),(0,.37)],K.mat('corkm',(.50,.32,.17),rough=.85,noise=(14,(.30,.17,.08)),bump=(16,.3)),(XB,0,ZC),72,ry)
    for i,x in enumerate((XA+.75,XB-.65)):     # cradles
        m=40; a=np.linspace(math.radians(228),math.radians(312),m); P=[((RO+.012)*math.cos(t),ZC+(RO+.012)*math.sin(t)) for t in a]; zt=P[0][1]; prof=[(-.56,zt)]+P+[(.56,zt),(.56,.10),(-.56,.10)]; k=len(prof); V=[(x+s*.09,y,z) for s in(-1,1) for y,z in prof]; F=[tuple(range(k))[::-1],tuple(range(k,2*k))]+[(j,(j+1)%k,(j+1)%k+k,j+k) for j in range(k)]; o=K.mesh(f'crad{i}',V,F,wz,False); o.modifiers.new('t','TRIANGULATE'); K.box(f'cf{i}',(.46,1.6,.12),(x,0,.06),wd,.02)
    # speaker box, cone facing the open end
    xs=XA-.16; K.box('spk',(.72,1.62,1.62),(xs-.37,0,ZC),wd,.04); K.box('spst',(.44,.80,ZC-.90),(xs-.37,0,(ZC-.90)/2+.10),wz,.02); K.box('spft',(.78,1.5,.12),(xs-.37,0,.06),wd,.02); K.lathe('ringk',[(.60,0),(.72,0),(.72,.05),(.68,.07),(.60,.05),(.60,0)],K.mat('blk',(.02,.02,.022),rough=.4,coat=.2),(xs-.012,0,ZC),72,ry); cn=K.lathe('cone',[(0,-.12),(.15,-.12),(.20,-.16),(.52,-.01),(.56,.035),(.61,.02)],K.mat('conem',(.045,.045,.05),rough=.7),(xs,0,ZC),72,ry)
    amp=lambda f: .010*sm(ON,ON+5,f); K.key(cn,lambda f:((xs+amp(f)*(1 if f%2 else -1),0,ZC),ry))
    # knob with a pointer on the front of the box, and its scale
    xk=xs-.37; K.cyl('plate',.27,.02,(xk,-.822,ZC),br,(math.pi/2,0,0),.006,56); kb=K.cyl('knob',.17,.11,(0,0,0),K.mat('knobm',(.03,.03,.034),rough=.35,coat=.4),None,.02,48); pt=K.box('ptr',(.034,.13,.012),(0,.085,.058),K.mat('white',(.85,.84,.80),rough=.5),.004)
    an=lambda f: math.radians(120-75*sm(ON-14,ON+4,f)-85*sm(UP-14,UP+4,f)); R=lambda f:(math.pi/2,0,0)
    from props import ride,rot
    def M(f): m=rot((0,0,0),(1,0,0),math.pi/2)@rot((0,0,0),(0,0,1),an(f)); m[:3,3]=(xk,-.885,ZC); return m
    ride(K,[kb,pt],M)
    # the dust: a filled strip that lies in the bottom of the tube
    dm=K.mat('dustm',(.80,.42,.10),rough=.95,bump=(60,.5)); nu,nl=9,11; fr=[]; ph=np.linspace(-1,1,nu); r2=np.random.default_rng(8); gz=r2.uniform(-1,1,(len(x_),nu)); gz=(gz+np.roll(gz,1,0)+np.roll(gz,-1,0))/3; Q=RI-.004
    for f in TT:
        h=np.clip(dust(f),.006,.5); he=h*(1-.6*np.clip(h/.25,0,1)); c=np.sqrt(Q*Q-(Q-he)**2); top=np.stack([np.repeat(x_[:,None],nu,1),c[:,None]*ph,(ZC-Q+he)[:,None]+((h-he)*1.25)[:,None]*(1-ph**2)+np.minimum(.014,.16*h)[:,None]*gz*(1-ph**4)],-1); t=np.arcsin(np.clip(c/Q,0,1)); al=t[:,None]*np.linspace(1,-1,nl+2)[1:-1]; low=np.stack([np.repeat(x_[:,None],nl,1),Q*np.sin(al),ZC-Q*np.cos(al)],-1); fr.append(np.concatenate([top,low],1).reshape(-1,3))
    k=nu+nl; o=K.mesh('powder',fr[0],[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(len(x_)-1) for j in range(k)]+[tuple(range(k))[::-1],tuple((len(x_)-1)*k+j for j in range(k))],dm); K.anim(o,fr)
    # grains that hop where the air shakes
    ng=900; g_=np.random.default_rng(11); xg=np.sort(g_.uniform(XA+.05,XB-.05,ng)); yg=g_.uniform(-.8,.8,ng); per=g_.uniform(7,13,ng); of=g_.uniform(0,13,ng); hh=g_.uniform(.3,1,ng); oc=np.array([(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)])*.016; of_=[(0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5)]; G_=[]
    def drift(f):
        def to(x,n,u): d=L/n; c=XA+np.round((x-XA)/d)*d; return x+(c+(x-c)*.42-x)*u
        return to(to(xg,n1,sm(ON+6,ON+104,f)),n2,sm(UP+4,UP+74,f))
    for f in TT:
        x=drift(f); n=n1 if f<UP else n2; q=sm(ON,ON+6,f); u=((f+of)/per)%1; h=np.interp(x,x_,np.clip(dust(f),.006,.5)); c=np.sqrt(Q*Q-(Q-h)**2); z=ZC-Q+h+.004+q*.50*hh*(.12+.88*shake(n,x)**1.5)*4*u*(1-u); C=np.stack([x,yg*c*.45,np.minimum(z,ZC+.3)],1); G_.append((C[:,None]+oc).reshape(-1,3))
    o=K.mesh('grain',G_[0],[tuple(i*6+j for j in t) for i in range(ng) for t in of_],dm,False); K.anim(o,G_)
def faces(G,shot): watch(G,ON+14,True)
if __name__=='__main__': print('hill tops',heaps(n1,x_).max().round(3),heaps(n2,x_).max().round(3),'valley',heaps(n1,x_).min().round(3),'volume',FLAT.mean().round(4),H1.mean().round(4),H2.mean().round(4))
