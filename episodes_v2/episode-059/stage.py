"""Ep 59: honey, dish soap, water and oil lie on each other in one glass. Five small balls are let go one after the other, and each one stops on a different floor. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,glassware,layer,clips,gantry,liquid
BOOKS=[]; DESK_Z=0.; TOP=0.; SLOW=2.; RG,HG=1.50,4.75; FLR=.14; N=250; R=.21; ZB=4.95
LIQ=[('honey',1.42,80.,.95,(.80,.33,.03),1.49),('soap',1.06,4.,.95,(.10,.62,.22),1.38),('water',1.00,.01,.95,(.16,.50,.93),1.333),('oil',.92,.7,.95,(.98,.78,.16),1.47)]      # name, density, thickness (poise), depth in units, color, ior
BALL=[('steel',7.8,-1.0,(.74,.74,.75)),('acrylic',1.18,-.5,(.78,.03,.05)),('styrene',1.03,0.,(.93,.93,.90)),('wood',.96,.5,(.45,.24,.10)),('cork',.24,1.0,(.72,.50,.30))]; REL=[14,50,86,122,150]
Z_=np.r_[0,np.cumsum([l[3] for l in LIQ])]+FLR; ZT=Z_[-1]
who=dict(Bob=('ep005:K',(-2.30,-1.40,0,-50),0),Luna=('ep009:U',(2.45,-1.40,0,-145),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
cap=lambda h:np.clip(h,0,2)**2*(3-np.clip(h,0,2))/4      # share of a ball below a level, h = depth / radius
def solve(n=N+45,sub=200):
    dt=1/30/SLOW/sub; r=R*4; vol=4.19*r**3; out=[]
    for (_,rho,_x,_c),f0 in zip(BALL,REL):
        z,v=ZB*4,0.; O=[]
        for f in range(-39,n-39):
            O.append(z/4)
            if f<f0: continue
            for _ in range(sub):
                sh=cap((Z_*4-(z-r))/r); fr=np.diff(sh); fr=np.maximum(fr,0); rl=sum(a*l[1] for a,l in zip(fr,LIQ)); mu=sum(a*l[2] for a,l in zip(fr,LIQ)); sw=fr.sum()
                F=vol*(rl-rho)*981-6*math.pi*mu*r*v-.5*rl*.45*math.pi*r*r*v*abs(v)-12*v*sw; v+=F/(vol*(rho+.5*rl))*dt; z+=v*dt
                if z<FLR*4+r+.02: z=FLR*4+r+.02; v=max(0,-.2*v)
        out.append(O)
    return np.array(out)
SO=solve(); ENTER=[int(np.argmax(o<ZT+R))-39 for o in SO]
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); glassware(K,'glass',(0,0,0),RG,HG)
    def wave(f,r,q): return sum(.030*math.exp(-max(0,f-e)/20)*math.sin(7*math.hypot(r*math.cos(q)-b[2],r*math.sin(q))-.6*(f-e))*math.exp(-.8*math.hypot(r*math.cos(q)-b[2],r*math.sin(q))) for e,b in zip(ENTER,BALL) if f>=e)
    for i,(n,_,_,d,c,ior) in enumerate(LIQ):
        m=K.mat(n,c,rough=0 if i>1 else .03,trans=1 if i else .85,ior=ior)
        if i==0: liquid(K,n,(0,0,0),RG,HG,lambda f:LIQ[0][3],m)
        else: layer(K,n,(0,0,0),RG,HG,lambda f,i=i:Z_[i]-FLR,lambda f,i=i:Z_[i+1]-FLR,m,wave=wave if i==3 else None)
    pr=[(R*math.cos(q),R*math.sin(q)) for q in np.linspace(-math.pi/2,math.pi/2,33)[1:-1]]
    for i,(n,_,x,c) in enumerate(BALL):
        m=K.wood('ballwood',(.40,.20,.08),(.60,.35,.16),axis=2,rough=.5,scale=3.) if n=='wood' else K.mat('ball'+n,c,rough=.14 if n=='steel' else .3 if n!='cork' else .85,metal=1 if n=='steel' else 0,noise=(30.,(.45,.27,.14),5.) if n=='cork' else None,coat=.4 if n in('acrylic','styrene') else 0); o=K.lathe('ball'+n,[(0,-R)]+pr+[(0,R)],m,(x,0,ZB),64)
        for f in TT: o.location=(x,0,SO[i,min(f+39,SO.shape[1]-1)]); o.rotation_euler=(.4+i,.3*i,0); o.keyframe_insert('location',frame=f)
        clips(K,f'c{i}',(x,0,ZB+.05),6.30,REL[i],R+.02)
    gantry(K,-1.5,3.2,6.42,3.05)
def faces(G,shot): watch(G,ENTER[1]+14,True)
if __name__=='__main__':
    print('floors',Z_.round(2),'enter',ENTER)
    for i,b in enumerate(BALL): print(b[0],b[1],'ends at',round(float(SO[i,240]),2),[round(float(SO[i,39+REL[i]+k]),2) for k in range(0,80,8)])
