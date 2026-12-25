"""Ep 63: a peeled egg sits on the mouth of a bottle full of hot, damp air. The bottle stands in ice water: the air inside cools, presses less, and the air outside pushes the egg through the neck. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,watch,glassware,liquid,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; N=260; SLOW=2.; EA,EB=.70,.565; RN,ZN0,ZL=.485,3.55,4.75; RB,FL=1.30,.26; WL=.62; DF=.14      # egg half length and width; neck; bottle; water in the dish
who=dict(Bob=('ep005:K',(-2.80,-1.35,0,-50),0),Luna=('ep009:U',(2.90,-1.35,0,-145),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def rin(z):
    """inside radius of the bottle at height z above the desk; the lip is rounded"""
    z=np.asarray(z,float); lip=RN+.16*np.clip((z-(ZL-.16))/.16,0,1)**2; sh=RN+(RB-RN)*(.5+.5*np.cos(np.pi*np.clip((z-2.35)/(ZN0-2.35),0,1))); return np.where(z>ZL,9.,np.where(z>ZN0,lip,np.where(z>2.35,sh,RB)))
s_=np.linspace(-1,1,121); PR=EB*np.sqrt(np.clip(1-s_**2,0,1))*(1+.13*s_)      # egg outline, thin end down
def squeeze(z):
    """egg with its middle at z: outline inside the bottle, keeping its volume by growing longer"""
    ax=1.
    for _ in range(6): Z=z+s_*EA*ax; r=np.minimum(PR,rin(Z)-.004); ax=.5*ax+.5*min(1.6,ax*(PR**2).sum()/(r**2).sum()/ax)
    return Z,r,ax
KE,MU,CV=5.2e6,.30,900.; AN=math.pi*(RN*4)**2; MG=60*981.      # stiffness of the white (g, cm, s), rubbing, damping
def forces(z): Z=z+s_*EA; d=np.maximum(0,PR-(rin(Z)))*4; ds=(s_[1]-s_[0])*EA*4; return .5*KE*(d**2).sum()*ds,KE*d.sum()*ds
def solve(tau=4.2,n=N+45,sub=60):
    zs=np.linspace(3.,6.,1201); U,Nn=np.array([forces(z) for z in zs]).T; dU=np.gradient(U,zs*4); z=ZL+.60; v=0.; dt=1/30/SLOW/sub; O=[]; T0,TC=358.,276.; st=0; V0=math.pi*(RB*4)**2*9.; b=0; th=0.; om=0.; pg=[]
    for f in range(-39,n-39):
        O.append((z,th)); t=max(0,(f-6)/30/SLOW); T=TC+(T0-TC)*math.exp(-t/tau); es=lambda T:611.2*math.exp(17.67*(T-273.15)/(T-29.65)); q=.45; Pi=(101325-q*es(T0))*T/T0+min(q*es(T0)*T/T0,es(T)); dP=max(0,101325-Pi)*10; pg.append(dP/1e4)      # dry air shrinks, vapour turns to water
        for _ in range(sub):
            if st==0:
                g=np.interp(z,zs,dU); nn=np.interp(z,zs,Nn); F=-dP*AN-MG-g; fr=MU*nn+CV*12*abs(v); drive=F
                if abs(v)<.02 and abs(drive)<MU*nn+(2.0e4 if f<6 else 0): v=0
                else: s=np.sign(v) if abs(v)>.02 else np.sign(drive); v+=(F-s*MU*nn-CV*min(40,1+nn/2e4)*v)/60*dt
                z+=v*dt/4
                if z<ZN0-EA*.8: st=1
            else:
                lo=FL+EA+(EB-EA)*math.sin(min(th,math.pi/2))**2; v-=981*dt; z+=v*dt/4
                if z<lo:
                    z=lo; v=-.32*v if v<-30 else 0; b+=1
                    if b==1: om=1.2
                    om+=(6.*math.sin(min(th,math.pi/2)+.12)*math.cos(min(th,math.pi/2))*10-2.2*om)*dt if v==0 else 0
                th=min(th+om*dt,math.pi/2+.0); om*=(0 if th>=math.pi/2 else 1)
    return np.array(O),np.array(pg)
SO,PG=solve(); POP=int(np.argmax(SO[:,0]<ZN0))-39
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); at=lambda f:SO[min(max(0,f+39),len(SO)-1)]
    glassware(K,'dish',(0,0,0),2.05,.95); rip=lambda f,r,q:.022*math.exp(-max(0,f-POP-10)/20)*math.sin(6*r-.5*(f-POP))*(f>POP+10); liquid(K,'water',(0,0,0),2.05,.95,lambda f:WL-DF,K.mat('water',(.74,.91,.98),rough=0,trans=1,ior=1.333),wave=rip)
    # bottle: outside up, over the lip, inside down
    from scipy.interpolate import CubicSpline; L_=np.array([(.075,-.34),(.095,-.27),(.16,-.225),(.235,-.185),(.272,-.13),(.282,-.075),(.270,-.032),(.238,-.004),(.195,.005),(.140,-.010)]); u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(L_,axis=0),axis=1))]; LIP=[(RN+a,ZL+b) for a,b in CubicSpline(u,L_)(np.linspace(0,u[-1],46)[:-1])]      # a rounded bead, no sharp edge
    zz=np.concatenate([np.linspace(ZN0-1.2,ZN0,26),np.linspace(ZN0+.1,ZL-.16,6),np.linspace(ZL-.13,ZL-.01,6)]); w=.075; inn=[(float(rin(z)),z) for z in zz[::-1]]+[(RB,2.0),(RB,FL+.30),(RB-.06,FL+.12),(RB-.22,FL+.02),(.001,FL)]; out=[(.001,DF+.02),(RB-.25,DF+.02),(RB,DF+.08),(RB+w,DF+.28),(RB+w,2.0)]+[(float(rin(z))+w,z) for z in zz[:32] if z<ZL-.36]+LIP
    bo=K.lathe('bottle',tight(out+inn),K.mat('bottleglass',(.93,.985,.965),rough=0,trans=1,ior=1.47),(0,0,0)); bo.visible_shadow=False
    # ice in the dish
    ic=K.mat('ice',(.93,.97,1.),rough=.06,trans=1,ior=1.31); rn=np.random.default_rng(5); n=9
    for i in range(n):
        a=i*2*math.pi/n+.35*rn.uniform(-1,1); s=rn.uniform(.24,.33); o=K.box(f'ice{i}',(s,s*rn.uniform(.8,1.1),s*.9),(1.70*math.cos(a),1.70*math.sin(a),WL-.02),ic,.05); b=rn.uniform(-.3,.3,2); c=rn.uniform(0,3)
        for f in TT: j=rip(f,1.7,a); o.location.z=WL-.03+j+.006*math.sin(f*.09+i); o.rotation_euler=(b[0]+.03*math.sin(f*.07+i),b[1]+j*2,c); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
    eg=K.mat('eggwhite',(.93,.91,.86),rough=.24,sss=.35,sssr=(.35,.28,.2),coat=.35); na=64; an=np.linspace(0,2*np.pi,na,endpoint=False); ca,sa=np.cos(an),np.sin(an); fr=[]
    for f in TT:
        z,th=at(f); Z,r,_=squeeze(z) if z>ZN0-1.2 else (z+s_*EA,PR,1.); r=np.maximum(r,.002); L=np.stack([r[:,None]*ca,r[:,None]*sa,np.repeat((Z-z)[:,None],na,1)],2).reshape(-1,3)
        if f>POP: w=.05*math.exp(-(f-POP)/9)*math.cos((f-POP)*1.1); L=L*[1-w,1-w,1+2*w]
        c,s=math.cos(th),math.sin(th); fr.append(np.c_[L[:,0]*c+L[:,2]*s,L[:,1],-L[:,0]*s+L[:,2]*c]+[.35*math.sin(th),0,z])
    k=len(s_); o=K.mesh('egg',fr[0],[(i*na+j,i*na+(j+1)%na,(i+1)*na+(j+1)%na,(i+1)*na+j) for i in range(k-1) for j in range(na)],eg); K.anim(o,fr)
def faces(G,shot): watch(G,POP+4,True)
if __name__=='__main__':
    print('through at',POP); U=[forces(z) for z in np.linspace(3.6,5.6,9)]; print('push needed kPa',[round((MU*b)/AN/1e4,1) for a,b in U])
    for f in list(range(0,POP-10,16))+list(range(POP-10,POP+44,4))+[250]: print(f,'egg',round(float(SO[f+39,0]),2),'tilt',round(math.degrees(SO[f+39,1])),'pressure gap kPa',round(float(PG[f+39]),1))
