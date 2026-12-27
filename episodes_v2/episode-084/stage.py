"""Ep 84: a tuft of thin foil is dropped onto a charged stick. It is pulled in, touches, takes on the same charge, puffs up and shoots away; then it floats over the stick, which is moved about to keep it up. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,clips
BOOKS=[]; DESK_Z=0.; TOP=0.; N=353; SLOW=2.; REL=83; ZS=1.75; Z0=4.35; RS=.11; LQ=1.6; G=245.; VT=22.      # release frame; stick height, foil's start; stick radius, charged length; gravity; how fast the foil falls at most (units/s)
HOV=1.55; LF=.5      # floating height over the stick when at rest
want=lambda f: (-.75*sm(153,203,f)+1.55*sm(218,268,f)-.8*sm(285,333,f),0.,ZS+HOV+.35*sm(203,268,f)-.35*sm(283,328,f))
seg=np.linspace(-LQ/2,LQ/2,15)
def push(p,s):      # field direction and strength of the charged end, scaled so that it holds the foil at HOV
    d=p[None]-np.stack([s[0]+seg,0*seg+s[1],0*seg+s[2]],1); r=np.linalg.norm(d,axis=1)[:,None]; return (d/r**3).mean(0)
E0=push(np.array([0,0,HOV]),np.zeros(3))[2]
def solve():
    p=np.array([.10,0,Z0]); v=np.zeros(3); s=np.array([0.,0,ZS]); vs=np.zeros(3); q=0.; O=[]; hit=None; pf=0.; sub=60; dt=1/30/SLOW/sub
    for f in range(-39,N+6):
        O.append((*p,*s,q,pf))
        for j in range(sub):
            if f>=REL:
                d=p-np.array([min(max(p[0],s[0]-LQ/2),s[0]+LQ/2),s[1],s[2]]); r=np.linalg.norm(d); E=push(p,s)/E0; e=np.linalg.norm(E)
                a=np.array([0,0,-G])-G*v*np.linalg.norm(v)/VT**2*.6-G*v/VT*.4
                if q<=0: a-=E*G*min(3.,.10*e)      # not charged yet: pulled in
                else: a+=E*G*q
                v=v+a*dt; p=p+v*dt
                if q<=0 and r<RS+.10: hit=f; q=.02; v*=.2
                if q>0: q=min(1.,q+dt*22)
            pf+=((1. if q>.3 else 0.)-pf)*dt*9
            if hit is not None and f>hit+5:      # the stick is steered: it goes a little beyond the foil, to push it back where it is wanted
                w=np.array(want(f)); g=np.clip(.55*(p-w)+.17*v,-.6,.6); t=np.array([p[0]+g[0],p[1]+g[1],ZS+np.clip(.55*(w[2]-p[2])-.03*v[2],-.5,.6)+.0]); vs+=((t-s)*900-vs*55)*dt; s=s+vs*dt
    return O,hit
SO,HIT=solve(); at=lambda f:SO[min(max(0,f+39),len(SO)-1)]
who=dict(Bob=('ep005:K',(-1.75,-1.7,0,-50),0),Luna=('ep009:U',(1.75,-1.8,0,-145),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.2),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G_):
    K=Kit(G_); K.park(); TT=range(K.F0,K.F0+K.T); fo=K.mat('foil',(.93,.78,.42),rough=.16,metal=1); bl=K.mat('stick',(.03,.22,.62),rough=.12,coat=.6); wd=K.wood('holder',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); th=K.mat('knot',(.85,.82,.74),rough=.8)
    # foil: ten thin ribbons tied at top and bottom; charge makes them push apart
    rn=np.random.default_rng(7); nr,ns=10,22; u=np.linspace(0,1,ns); az=np.arange(nr)*2*math.pi/nr+rn.uniform(-.12,.12,nr); am=rn.uniform(.85,1.1,nr); fr=[]; tw=rn.uniform(-.5,.5,nr); F=[(i*2*ns+2*j,i*2*ns+2*j+1,i*2*ns+2*j+3,i*2*ns+2*j+2) for i in range(nr) for j in range(ns-1)]
    for f in TT:
        x,y,z,sx,sy,sz,q,pf=at(f); R=.05+.43*pf; H=.98-.36*pf; V=[]; rot=.010*f
        for i in range(nr):
            a=az[i]+rot; bul=np.sin(math.pi*u)**(.75)*R*am[i]*(1+.05*np.sin(f*.33+i*1.9)*pf); zz=(u-.5)*H+(1-pf)*0; c,s=math.cos(a),math.sin(a); wv=.026*np.sin(math.pi*u)**.4+.004; t=a+math.pi/2+tw[i]*np.sin(u*5); 
            L=np.stack([x+bul*c-wv*np.cos(t),y+bul*s-wv*np.sin(t),z+zz],1); Rr=np.stack([x+bul*c+wv*np.cos(t),y+bul*s+wv*np.sin(t),z+zz],1); V.append(np.stack([L,Rr],1).reshape(-1,3))
        fr.append(np.concatenate(V))
    o=K.mesh('foil',fr[0],F,fo); K.anim(o,fr); kn=[K.cyl(f'knot{s}',.030,.05,(0,0,0),th,bev=.01) for s in(-1,1)]
    st=K.lathe('stick',[(0,-1.15),(RS*.7,-1.14),(RS,-1.08),(RS,3.6),(0,3.6)],bl,(0,0,0),40,(0,math.pi/2,0)); hd=K.box('grip',(3.2,.34,.40),(0,0,0),wd,.05)
    for f in TT:
        x,y,z,sx,sy,sz,q,pf=at(f); H=.98-.36*pf
        for o_,s_ in zip(kn,(-1,1)): o_.location=(x,y,z+s_*H/2); o_.keyframe_insert('location',frame=f)
        st.location=(sx,sy,sz); st.keyframe_insert('location',frame=f); hd.location=(sx+4.6,sy,sz); hd.keyframe_insert('location',frame=f)
    clips(K,'tw',(.10,0,Z0+.49),6.9,REL,.035)
def faces(G_,shot): watch(G_,HIT+6,True)
if __name__=='__main__':
    print('touch',HIT)
    for f in list(range(83,113,5))+list(range(113,353,15)): a=at(f); print(f,'foil %.2f %.2f'%(a[0],a[2]),'stick %.2f %.2f'%(a[3],a[5]),'gap %.2f'%math.hypot(a[0]-a[3],a[2]-a[5]),'charge %.2f puff %.2f'%(a[6],a[7]))
