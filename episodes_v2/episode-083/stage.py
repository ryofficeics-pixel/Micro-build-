"""Ep 83: a thin stream of water falls from a tap. A comb, charged by rubbing, comes close without touching, and the stream bends toward it. Comb away: straight again. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,glassware,liquid,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; N=290; SLOW=2.; ZT=4.75; V0=9.5; R0=.034; RG,HG,LV=1.30,1.05,.52; ZW=.14+LV; XJ=-.30      # nozzle height, speed (units/s) and radius of the stream there; bowl and its water; the stream's x
ZC=3.75; QC=4.8e-8; LC=3.3      # comb: height, charge in C, length
tipx=lambda f: XJ+.42+3.4*(1-sm(34,84,f))+3.4*sm(196,240,f)      # nearest end of the comb
Sx=np.linspace(.1,LC-.1,24)      # its charge, spread along it
def stream(f,n=90):
    T=(-V0+math.sqrt(V0*V0+2*245*(ZT-ZW)))/245*1.12; age=np.linspace(0,T,n); x=np.full(n,XJ); z=np.full(n,ZT); vx=np.zeros(n); vz=np.full(n,-V0); m=60; dt=age/m
    for j in range(m): ff=f-(age-j*dt)*30*SLOW; ax,az=accel_t(x,z,ff); vx+=ax*dt; vz+=(az-245)*dt; x+=vx*dt; z+=vz*dt
    return x,z
def accel_t(x,z,ff):      # pull on the stream, units/s^2: the grounded water carries the charge that keeps it at zero volts
    tx=np.array([tipx(q) for q in ff]); dx=(tx[None]+Sx[:,None]-x)*.04; dz=(ZC-z)*.04; d=np.sqrt(dx*dx+dz*dz); q=9e9*QC/len(Sx); phi=(q/d).sum(0); Ex=(q*dx/d**3).sum(0); Ez=(q*dz/d**3).sum(0); v=np.sqrt(V0**2+2*245*np.maximum(0,ZT-z)); r=R0*np.sqrt(V0/v)*.04; lam=2*math.pi*8.85e-12*phi/math.log(.10/.0012); k=lam/(1000*math.pi*r*r)/.04; return k*Ex,k*Ez
def landing(f): x,z=stream(f,60); i=np.argmax(z<ZW); return float(np.interp(-ZW,-z,x))
who=dict(Bob=('ep005:K',(-1.95,-1.35,0,-45),0),Luna=('ep009:U',(1.75,-1.75,0,-150),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.2),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); wt=K.mat('water',(.90,.97,.99),rough=0,trans=1,ior=1.333); br=K.mat('brass',(.80,.56,.20),rough=.16,metal=1); wd=K.wood('stand',(.45,.27,.13),(.70,.48,.27),axis=2,rough=.5); wx=K.wood('dstand',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); tl=K.mat('combred',(.62,.03,.05),rough=.16,coat=.6); st=K.mat('steel',(.7,.7,.72),rough=.22,metal=1); wh=K.mat('china',(.90,.89,.86),rough=.15,coat=.6)
    # tap: a pipe from a post at the left-back, bent down over the bowl
    from props import curve
    P=curve([(XJ-1.9,.55,4.2),(XJ-1.9,.55,5.35),(XJ-1.75,.50,5.62),(XJ-1.0,.29,5.70),(XJ-.25,.07,5.68),(XJ-.02,.0,5.52),(XJ,0,5.2),(XJ,0,ZT+.12)],90,9); P[-1]=(XJ,0,ZT+.12); K.tube('pipe',P,.12,br,20); K.lathe('nozzle',[(R0+.004,0),(.15,0),(.165,.02),(.165,.22),(.12,.26)],br,(XJ,0,ZT),40); K.box('tpost',(.30,.30,4.3),(XJ-1.9,.55,2.15),wd,.03); K.box('tfoot',(1.1,1.3,.13),(XJ-1.9,.65,.065),wx,.03); K.lathe('valve',[(0,0),(.05,0),(.05,.22),(.30,.24),(.32,.28),(.30,.32),(0,.34)],br,(XJ-1.0,.29,5.78),32)
    # bowl and the falling water
    glassware(K,'bowl',(0,0,0),RG,HG); lx={f:landing(f) for f in TT}
    def wave(f,r,a): x=r*math.cos(a)-lx[f]; d=math.hypot(x,r*math.sin(a)); return .022*math.exp(-1.7*d)*math.sin(11*d-1.05*f)
    liquid(K,'pond',(0,0,0),RG,HG,lambda f:LV+.0006*f,wt,wave=wave); fr=[]; k=16; c=np.linspace(0,2*math.pi,k,endpoint=False)
    for f in TT:
        x,z=stream(f); z=np.maximum(z,ZW-.05); v=np.sqrt(V0**2+2*245*np.maximum(0,ZT-z)); s=np.arange(len(x)); r=R0*np.sqrt(V0/v)*(1+.05*np.sin(s*.55-f*2.1)*np.clip((ZT-z)/2,0,1)); t=np.stack([np.gradient(x),0*x,np.minimum(np.gradient(z),-1e-5)],1); t/=np.linalg.norm(t,axis=1)[:,None]; u=np.cross([0,1.,0],t); fr.append((np.stack([x,0*x,z+.01],1)[:,None]+r[:,None,None]*(np.cos(c)[None,:,None]*u[:,None]+np.sin(c)[None,:,None]*np.array([0,1.,0]))).reshape(-1,3))
    n=len(fr[0])//k; o=K.mesh('jet',fr[0],[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(n-1) for j in range(k)],wt); o.visible_shadow=False; K.anim(o,fr)
    # comb on a sliding holder; teeth down
    pcs=[(K.box('comb',(LC,.075,.30),(0,0,0),tl,.03),(LC/2,0,.34)),(K.box('holder',(.55,.30,.46),(0,0,0),wd,.03),(LC-.05,0,.36))]
    for i in range(46): x=.05+i*(LC-.5)/45; pcs.append((K.box(f'tooth{i}',(.034 if i%45 else .07,.055,.44),(0,0,0),tl,.010),(x,0,0)))
    for f in TT:
        for o,q in pcs: o.location=(tipx(f)+q[0],q[1],ZC+q[2]-.10); o.keyframe_insert('location',frame=f)
    ar=K.box('arm',(5.0,.12,.14),(0,0,0),wx,.02)
    for f in TT: ar.location=(tipx(f)+LC+2.6,0,ZC+.26); ar.keyframe_insert('location',frame=f)
def faces(G,shot): watch(G,80,True)
if __name__=='__main__': print('straight lands',round(landing(0),2),[(f,round(landing(f),2)) for f in(30,50,65,75,90,150,205,220,250)]); x,z=stream(150); print('at comb height x %.2f, comb tip %.2f'%(np.interp(-ZC,-z,x),tipx(150)),'lowest teeth',round(ZC-.32,2),[(round(float(np.interp(-h,-z,x)),2),h) for h in(3.4,3,2.5,2,1.5,1)])
