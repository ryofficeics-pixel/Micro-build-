"""Ep 111: a glass water tower with three spouts, one above the other. A strip with three plugs is pulled off: the lowest spout squirts furthest. As the water sinks all squirts get shorter, and the top one stops. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,tight,glassware,liquid,tank,pool
BOOKS=[]; DESK_Z=0.; TOP=0.; N=310; G=245.; REL=30; XT=-1.95; RT,HT=.80,1.95; Z0=2.95; FL=.14; HOLES=(.20,.70,1.20); YS=(-.24,0.,.24); LV0=1.62; RH=.030; XN=RT+.13; WT=.30; X0,X1=-1.0,3.25      # tower: middle, radius, height, foot height; spouts over the floor, sideways; water depth; spout radius; spout end; tray water level; tray ends
def solve():
    h=LV0; O=[]; A=math.pi*(RT-.05)**2
    for f in range(-39,N+6):
        O.append(h)
        if f>=REL: h-=sum(.62*math.pi*(RH*1.15)**2*math.sqrt(2*G*max(0,h-z)) for z in HOLES)/A/30
    return O
LO=solve(); lev=lambda f:LO[min(max(0,f+39),len(LO)-1)]
def jet(i,f):      # speed and reach of spout i
    d=max(0,lev(f)-HOLES[i]-.012); v=.97*math.sqrt(2*G*d) if f>=REL else 0.; y=Z0+FL+HOLES[i]-WT; return v,v*math.sqrt(2*y/G)
who=dict(Bob=('ep005:K',(-2.75,-1.5,0,-45),0),Luna=('ep009:U',(-.05,-2.1,0,-175),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.4),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G_):
    K=Kit(G_); K.park(); from mathutils import Matrix as M; TT=range(K.F0,K.F0+K.T); wz=K.wood('postz',(.18,.09,.04),(.38,.21,.10),axis=2,rough=.45); wx=K.wood('postw',(.18,.09,.04),(.38,.21,.10),axis=0,rough=.45); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); wa=K.mat('water',(.40,.74,.96),rough=0,trans=1,ior=1.333); rd=K.mat('plug',(.75,.03,.02),rough=.45,coat=.2); fo=K.mat('foam',(.93,.97,1.),rough=.25,trans=.5,ior=1.333)
    for sx in(-1,1):
        for sy in(-1,1): K.box(f'leg{sx}{sy}',(.15,.15,Z0-.10),(XT+sx*.60,sy*.60,(Z0-.10)/2),wz,.02)
        K.box(f'rail{sx}',(.09,1.12,.12),(XT+sx*.60,0,1.45),wx,.015)
    for sy in(-1,1): K.box(f'raily{sy}',(1.12,.09,.12),(XT,sy*.60,1.0),wx,.015)
    K.box('deck',(1.62,1.62,.10),(XT,0,Z0-.05),wx,.02); glassware(K,'tower',(XT,0,Z0),RT,HT,floor=FL); liquid(K,'towerw',(XT,0,Z0),RT,HT,lev,wa,floor=FL)
    for i,(h,y) in enumerate(zip(HOLES,YS)):
        x0=XT+math.sqrt((RT-.03)**2-y*y); n=K.lathe(f'spout{i}',tight([(RH+.004,0),(RH+.045,0),(RH+.045,.05),(RH+.02,.06),(RH+.02,XN+XT-x0),(RH+.004,XN+XT-x0),(RH+.004,0)]),br,(x0,y,Z0+FL+h),32); n.rotation_euler=(0,math.pi/2,0)
    hx,hy=(X1-X0)/2,.95; xm=(X0+X1)/2; tank(K,'tray',hx,hy,.62,at=(xm,0,0),wall=.05,floor=.08); land=lambda i,f:(XT+XN+jet(i,f)[1],YS[i],jet(i,f)[0])
    def wave(f,x,y):
        x+=0; s=0.
        for i in range(3):
            lx,ly,v=land(i,f)
            if f>REL+4 and v>3: d=math.hypot(x-(lx-xm if abs(x)<=hx+.1 else lx),y-ly); s+=.016*math.sin(11*d-f*1.1+i*2)*math.exp(-d*1.5)
        return s
    pool(K,'trayw',hx,hy,lambda f:WT+(LV0-lev(f))*2.0/(4*hx*hy)*1.,wa,at=(xm,0,0),floor=.08,wave=wave,rings=30)
    g=np.random.default_rng(6); m=60
    for i in range(3):
        ph=g.uniform(0,6.28,4); C=[]
        for f in TT:
            v,_=jet(i,f); z0=Z0+FL+HOLES[i]; Tm=math.sqrt(2*(z0-WT+.03)/G); te=min(Tm,max(0,(f-REL)/30)) if v>3 else 0.; q=np.linspace(0,1,m)*te; w=.010*(q/Tm)*np.sin(60*q/Tm-f*2.1+ph[0]) if te else 0*q
            C.append(np.c_[XT+XN-.03+v*q,YS[i]+w,z0-.5*G*q*q+.8*w] if te else np.c_[np.full(m,XT+XN-.06),np.full(m,YS[i]),np.linspace(z0,z0-.002,m)])
        r=RH*(1-.22*np.linspace(0,1,m)); k=14; a=np.linspace(0,2*np.pi,k,endpoint=False); fr=[]
        for f,c in zip(TT,C):
            d=np.gradient(c,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]+1e-9; u=np.tile([0,1.,0],(m,1)); w=np.cross(d,u); w/=np.linalg.norm(w,axis=1)[:,None]+1e-9; bump=1+.13*np.linspace(0,1,m)*np.sin(np.arange(m)*1.15-f*2.3+ph[1]); rr=(r*bump*(1 if jet(i,f)[0]>3 and f>=REL else .02))[:,None,None]; fr.append((c[:,None]+rr*(np.cos(a)[None,:,None]*u[:,None]+np.sin(a)[None,:,None]*w[:,None])).reshape(-1,3))
        o=K.mesh(f'jet{i}',fr[0],[(j*k+q,j*k+(q+1)%k,(j+1)*k+(q+1)%k,(j+1)*k+q) for j in range(m-1) for q in range(k)]+[tuple(range(k))[::-1],tuple((m-1)*k+q for q in range(k))],wa); K.anim(o,fr); o.visible_shadow=False
        # drops thrown up where it lands
        th=np.linspace(0,np.pi,6); be=np.linspace(0,2*np.pi,8,endpoint=False); U=np.array([(math.sin(p_)*math.cos(q_),math.sin(p_)*math.sin(q_),math.cos(p_)) for p_ in th for q_ in be]); D=16; fr=[]; pa=g.uniform(0,1,(D,5))
        for f in TT:
            lx,ly,v=land(i,f); V=[]
            for j in range(D):
                T_=5+6*pa[j,0]; u=(f*1.+pa[j,1]*T_)%T_; cy=int((f+pa[j,1]*T_)//T_); h=np.random.default_rng(100000+1000*i+97*j+cy); an=h.uniform(0,6.28); vz=G*T_/30/2; s=h.uniform(.010,.026); d=h.uniform(.4,2.4)*u/30+.03; z=WT+vz*(u/30)-.5*G*(u/30)**2; V.append(U*s+[lx+d*math.cos(an)+.02,ly+d*math.sin(an),z] if v>3 and f>REL+6 else U*.001+[xm,0,.02])
            fr.append(np.concatenate(V))
        o=K.mesh(f'drops{i}',fr[0],[(j*48+p_*8+q_,j*48+(p_+1)*8+q_,j*48+(p_+1)*8+(q_+1)%8,j*48+p_*8+(q_+1)%8) for j in range(D) for p_ in range(5) for q_ in range(8)],fo); K.anim(o,fr); o.visible_shadow=False
    # the strip with its three plugs is whisked away along +x, then up
    P=[K.box('strip',(.035,.72,.13),(0,0,0),rd,.012),K.box('strip2',(.035,.13,1.35),(0,0,0),rd,.012)]+[K.cyl(f'plug{i}',.042,.10,(0,0,0),rd,(0,math.pi/2,0),.01) for i in range(3)]+[K.box(f'cross{i}',(.035,.30,.10),(0,0,0),rd,.012) for i in range(3)]
    base=[(.05,0,.70),(.05,0,.70)]+[(0,YS[i],HOLES[i]) for i in range(3)]+[(.05,YS[i]*.55,HOLES[i]) for i in range(3)]
    for f in TT:
        k=max(0,f-REL+1); dx,dy=.16*min(k,2)+.05*k,-.0-.36*max(0,k-1)
        for o,(x,y,z) in zip(P,base): o.location=(XT+XN+.045+x+dx,y+dy,Z0+FL+z+.10*max(0,k-1)); o.keyframe_insert('location',frame=f)
def faces(G_,shot): watch(G_,REL+20,True)
if __name__=='__main__': print([(f,round(lev(f),2))+tuple(round(jet(i,f)[1],2) for i in range(3)) for f in range(30,310,25)],'top spout stops',next((f for f in range(REL,N) if jet(2,f)[0]<3),None))
