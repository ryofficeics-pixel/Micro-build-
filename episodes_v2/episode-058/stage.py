"""Ep 58: oil is poured into water. The stream dives in and breaks into drops; every drop turns round, rises, and joins the layer on top. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,glassware,liquid,layer,Pour
BOOKS=[]; DESK_Z=0.; TOP=0.; SLOW=2.; RG,HG=1.62,4.6; LW=2.75; FLR=.14; F1,F2,ADD=8,92,.80; N=250; ZL=9.6      # glass, water depth, floor, pour
who=dict(Bob=('ep005:K',(-2.35,-1.35,0,-50),0),Luna=('ep009:U',(2.45,-1.35,0,-145),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
PO=Pour(ZL,SLOW,F1,F2,ADD,rs=.10); AG=math.pi*(RG-.04)**2; RO,RW=.92,1.00
def solve(n=N+45,seed=8,sub=10):
    """each drop: buoyancy, water drag, extra water carried along (cm, g, s). Oil arrives at the rate it is poured; a share of it is torn into drops"""
    g=np.random.default_rng(seed); vol=ADD*AG; share=.62; D=[]; t0,t1=PO.ta+2,PO.tb
    while sum(4.19*d[1]**3 for d in D)<vol*share: D.append([g.uniform(t0,t1),float(np.clip(g.lognormal(math.log(.092),.42),.045,.21))])
    D=np.array(sorted(D)); m=len(D); r=D[:,1]*4; X=np.zeros((m,3)); V=np.zeros((m,3)); st=np.zeros(m); jf=np.full(m,1e9); O=[]; dt=1/30/SLOW/sub; vj=(PO.v0*2+math.sqrt(2*PO.g*(ZL-FLR-LW)))*30*SLOW*4
    for i in range(m): q=g.uniform(0,6.283); X[i]=[.10*math.cos(q),.10*math.sin(q),(FLR+LW)*4-.2-r[i]]; k=g.uniform(.10,.34); V[i]=[vj*k*g.normal(0,.22),vj*k*g.normal(0,.22),-vj*k]
    for f in range(-39,n-39):
        live=(f>=D[:,0])&(st==0); joined=(4.19*(r[st==2]/4)**3).sum()+PO.level(f)*AG*(1-share); inw=(4.19*(r[live|(st==1)]/4)**3).sum(); zi=LW+inw/AG; O.append((X/4,np.where((f>=D[:,0]),np.where(st==2,np.clip(1-(f-jf)/7,0,1),1),0),zi,zi+joined/AG))
        for _ in range(sub):
            U=np.linalg.norm(V,axis=1); F=-.5*RW*.75*math.pi*r[:,None]**2*U[:,None]*V-6*.35*r[:,None]*V; M=4.19*r**3; F[:,2]+=(RW-RO)*M*981; F[:,0]+=.10*M*981*.08*np.sin(f*.21+X[:,2]*1.3+r*40); A=F/(M*(RO+.5*RW))[:,None]; V[live]+=A[live]*dt; X[live]+=V[live]*dt
            q=np.hypot(X[:,0],X[:,1]); lim=(RG-.06)*4-r; o=live&(q>lim); X[o,:2]*=(lim[o]/q[o])[:,None]; V[o,:2]*=.2; lo=live&(X[:,2]<FLR*4+r+.1); X[lo,2]=FLR*4+r[lo]+.1; V[lo,2]=0
        i_=np.where(live)[0]      # drops keep out of each other
        for a in i_:
            e=X[i_]-X[a]; d=np.linalg.norm(e,axis=1); w=(d<(r[i_]+r[a])*.97)&(d>1e-6)
            for b,ee,dd in zip(i_[w],e[w],d[w]): k=ee/dd*((r[a]+r[b])*.97-dd)*.25; X[a]-=k; X[b]+=k
        up=live&(X[:,2]+r>(FLR+zi)*4-.05)&(f>D[:,0]+8); st[up]=1; jf[up]=f+6+r[up]*22; w=st==1; X[w,2]=(FLR+zi)*4-r[w]*.92; V[w]=0; dn=w&(f>=jf); st[dn]=2; jf[dn]=f; X[st==2,2]+=.05
    return O,r/4
SO,RD=solve()
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); s=lambda f:SO[min(max(0,f+39),len(SO)-1)]; wt=K.mat('water',(.80,.94,.98),rough=0,trans=1,ior=1.333); ol=K.mat('oil',(.98,.70,.10),rough=0,trans=1,ior=1.47); od=K.mat('oildrop',(.95,.60,.05),rough=.05,trans=.55,ior=1.12,coat=.5)
    glassware(K,'glass',(0,0,0),RG,HG); liquid(K,'water',(0,0,0),RG,HG,lambda f:s(f)[2],wt); wv=lambda f,r,q:PO.wave(f,r,q)*1.6; layer(K,'oil',(0,0,0),RG,HG,lambda f:s(f)[2],lambda f:s(f)[3],ol,wave=wv); PO2=PO; o=PO.stream(K,'stream',ol,z0=FLR+LW-.05)
    q=K.lathe('b',[(0,-1)]+[(math.cos(t),math.sin(t)) for t in np.linspace(-1.35,1.35,9)]+[(0,1)],od,(0,0,-9),18); U=np.array([v.co[:] for v in q.data.vertices]); F0=[tuple(p.vertices) for p in q.data.polygons]; K.bpy.data.objects.remove(q); fr=[]; m=len(RD)
    for f in TT:
        X,k,zi,_=s(f); V=[]
        for i in range(m):
            if k[i]<=0: V.append(U*.0008+[0,0,.05]); continue
            w=.10*math.sin(f*.8+i*2.1)*min(1,RD[i]/.12); V.append(U*[RD[i]*(1+w*.5),RD[i]*(1+w*.5),RD[i]*(1-w)]*k[i]**.33+X[i])
        fr.append(np.concatenate(V))
    o=K.mesh('oildrops',fr[0],[tuple(v+len(U)*j for v in p) for j in range(m) for p in F0],od); K.anim(o,fr); o.visible_shadow=False
def faces(G,shot): watch(G,F1+22,True)
if __name__=='__main__':
    print(len(RD),'drops; pour lands',round(PO.ta),round(PO.tb))
    for f in range(0,250,18): X,k,a,b=SO[f+39]; on=(k==1); print(f,'drops',on.sum(),'lowest',round(float(X[on,2].min()),2) if on.any() else '-','water top',round(a,2),'oil top',round(b,2))
