"""Ep 60: a home-made lava lamp. A fizzing tablet lies in red water under oil. Gas bubbles lift blobs of water through the oil, burst at the top, and the blobs sink home. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,glassware,liquid,layer
BOOKS=[]; DESK_Z=0.; TOP=0.; SLOW=2.; RG,HG=1.42,4.9; FLR=.14; LW,LO=1.05,2.95; N=260; ZI,ZT=FLR+LW,FLR+LW+LO; FALL=20
who=dict(Bob=('ep005:K',(-2.20,-1.35,0,-50),0),Luna=('ep009:U',(2.35,-1.35,0,-145),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
RW,RO,MU=1.00,.92,.7
def solve(n=N+45,seed=11,sub=20):
    g=np.random.default_rng(seed); T=[]; t=-420.      # frames at which a blob leaves the water: the lamp has been running for a while
    while t<N+10: T.append(t); t+=g.exponential(4.6)
    m=len(T); T=np.array(T); r=np.clip(g.lognormal(math.log(.17),.34,m),.08,.30)*4; gas=g.uniform(.13,.24,m); hold=g.uniform(8,40,m); st=np.zeros(m,int); X=np.zeros((m,3)); V=np.zeros((m,3)); tt=np.zeros(m); dt=1/30/SLOW/sub; O=[]; rl=(RG-.08)*4
    for i in range(m): q=g.uniform(0,6.283); a=math.sqrt(g.uniform())*.75; X[i]=[a*4*math.cos(q),a*4*math.sin(q),ZI*4-r[i]]
    for f in range(-460,n-39):
        st[(st==0)&(f>=T)]=1; tt[(st==1)&(tt==0)]=f; gv=np.where(st==1,gas,np.where(st==2,gas*np.clip(1-(f-tt)/hold,0,1)**.7,0.))
        if f>=-39: O.append((X/4,st.copy(),gv.copy(),np.where(st==1,np.clip((f-tt)/10,0,1),np.where(st==4,np.clip(1-(f-tt-10)/8,0,1),np.where(st==0,0,np.where(st==5,0,1.))))))
        for _ in range(sub):
            on=(st>0)&(st<4); M=4.19*r**3; mt=M*(RW+.5*RO); U=np.linalg.norm(V,axis=1); ro=np.where((X[:,2]+r>ZT*4),RO*np.clip((ZT*4-X[:,2]+r)/(2*r),0,1),RO); F=-(4*math.pi*MU*r)[:,None]*V-(.5*RO*.55*math.pi*r*r*U)[:,None]*V; F[:,2]+=(ro*(1+gv)-RW)*M*981+(4e3*np.clip(ZI*4-(X[:,2]-r)-1.1*r,0,1)*M*(st==1)*.0)
            V[on]+=(F/mt[:,None])[on]*dt; X[on]+=V[on]*dt
        a=np.where((st>0)&(st<4))[0]
        for i in a:
            e=X[a]-X[i]; d=np.linalg.norm(e,axis=1); w=(d<(r[a]+r[i]))&(d>1e-6)
            for j,ee,dd in zip(a[w],e[w],d[w]): k=ee/dd*(r[i]+r[j]-dd)*.3; X[i]-=k; X[j]+=k
        q=np.hypot(X[:,0],X[:,1]); o=(q+r>rl)&(st>0); X[o,:2]*=((rl-r[o])/q[o])[:,None]
        u=(st==1)&(X[:,2]+r*1.25>=ZT*4); st[u]=2; tt[u]=f; dn=(st==2)&(f-tt>hold); st[dn]=3; h=(st==3)&(X[:,2]-r<=ZI*4+.05); st[h]=4; tt[h]=f; V[h]=0; e_=(st==4)&(f-tt>18); st[e_]=5
    return O,r/4,gas
SO,RD,GAS=solve()
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); s=lambda f:SO[min(max(0,f+39),len(SO)-1)]; wt=K.mat('water',(.88,.06,.03),rough=0,trans=.92,ior=1.333); ol=K.mat('oil',(.985,.90,.55),rough=0,trans=1,ior=1.47); bb=K.mat('blob',(.80,.03,.015),rough=.04,trans=.35,ior=1.10,coat=.5,sss=.2,sssr=(.4,.05,.03)); ga=K.mat('gas',(.99,.99,.99),rough=0,trans=1,ior=.75); tb=K.mat('tablet',(.92,.91,.88),rough=.85)
    glassware(K,'glass',(0,0,0),RG,HG); liquid(K,'water',(0,0,0),RG,HG,lambda f:LW,wt); layer(K,'oil',(0,0,0),RG,HG,lambda f:LW,lambda f:LW+LO,ol); K.cyl('tablet',.30,.12,(.1,-.35,FLR+.07),tb)
    def ball(n,k,j): q=K.lathe(n,[(0,-1)]+[(math.cos(t),math.sin(t)) for t in np.linspace(-1.4,1.4,k)]+[(0,1)],None,(0,0,-9),j); U=np.array([v.co[:] for v in q.data.vertices]); F=[tuple(p.vertices) for p in q.data.polygons]; K.bpy.data.objects.remove(q); return U,F
    U,F0=ball('b',15,28); W,F1=ball('c',9,16); m=len(RD); used=[i for i in range(m) if any(o[3][i]>0 for o in SO)]; fr=[]; fg=[]
    for f in TT:
        X,st,gv,k=s(f); A=[]; B=[]
        for i in used:
            R=RD[i]
            if k[i]<=0: A.append(U*.0008+[0,0,.05]); B.append(W*.0008+[0,0,.05]); continue
            c=X[i].copy(); q=.10*math.sin(f*.33+i*1.7); sx,sz=1-.5*q,1+q
            if st[i]==1: z0=ZI-R*.9; c[2]=c[2]*1.; n=max(0,1-(c[2]-ZI)/(R*2.2)); sz+=.35*n; sx-=.12*n
            if st[i]==4: sz*=.55+.45*k[i]; sx*=1.15; c[2]=ZI+R*(k[i]-.55)
            A.append(U*[R*sx,R*sx,R*sz]*(k[i]**.33)+c); rb=R*(gv[i]*1.05)**(1/3); B.append(W*max(rb,.0008)+(c+[0,0,R*sz*.98+rb*.35] if rb>.02 else [0,0,.05]))
        fr.append(np.concatenate(A)); fg.append(np.concatenate(B))
    o=K.mesh('blobs',fr[0],[tuple(v+len(U)*j for v in p) for j in range(len(used)) for p in F0],bb); K.anim(o,fr); o.visible_shadow=False
    o=K.mesh('gas',fg[0],[tuple(v+len(W)*j for v in p) for j in range(len(used)) for p in F1],ga); K.anim(o,fg); o.visible_shadow=False
    # fizz: small bubbles from the tablet to the border
    g=np.random.default_rng(4); n=90; ph=g.uniform(0,1,n); an=g.uniform(0,6.283,n); rr=g.uniform(0,.28,n); sp=g.uniform(.9,1.3,n); rb=g.uniform(.012,.035,n); fr=[]; h=LW-.12
    for f in TT:
        u=(ph+f*.036*sp)%1; fr.append(np.concatenate([W*rb[i]+[.1+(rr[i]+.35*u[i]**1.5*(.4+rr[i]))*math.cos(an[i])+.02*math.sin(f*.7+i),-.35+(rr[i]+.35*u[i]**1.5*(.4+rr[i]))*math.sin(an[i]),FLR+.14+(h-.10)*u[i]] for i in range(n)]))
    o=K.mesh('fizz',fr[0],[tuple(v+len(W)*j for v in p) for j in range(n) for p in F1],ga); K.anim(o,fr); o.visible_shadow=False
def faces(G,shot): watch(G,30,True)
if __name__=='__main__':
    print(len(RD),'blobs'); 
    for f in range(0,260,20): X,st,gv,k=SO[f+39]; print(f,'up',(st==1).sum(),'top',(st==2).sum(),'down',(st==3).sum(),'joining',(st==4).sum())
    for i in np.where([SO[39+60][1][j]==1 for j in range(len(RD))])[0][:3]: print(round(RD[i],2),[round(float(SO[39+f][0][i,2]),2) for f in range(60,260,14)])
