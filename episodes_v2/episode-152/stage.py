"""Ep 152: nine cereal rings land in a bowl of still water; the water curves up round each one, so they drift together into a raft (Cheerios effect). Units: 1 = 4 cm; z 0 = desk."""
import sys,os,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch
BOOKS=[]; DESK_Z=0.; TOP=0.; N=500; SLOW=1.8; GF=245/(30*SLOW)**2; RB=2.0; LV=.44; RA,RC=.185,.082; D=2*(RA+RC)+.004; ZF=6.5; TF=math.sqrt(2*(ZF-LV)/GF)   # bowl radius, water, ring sizes, touching distance, fall
P0=np.array([(-1.10,.52),(-.18,1.02),(.80,.72),(1.12,-.18),(.42,-.95),(-.52,-.92),(-1.22,-.28),(.06,.10),(1.0,-1.22)]); LAND=[14+9*i for i in (3,0,5,2,7,1,4,6,8)]; LAND=np.array(LAND); START=104
def run():
    """slow creep: the pull between two rings falls off with the gap; the bowl's wall pulls the same way; touching rings stay in touch"""
    p=P0.copy(); o=[]; hits=[]; near=set()
    for f in range(N+40):
        o.append(p.copy())
        if f<START: continue
        a=sm(START,START+24,f)
        for _ in range(4):
            v=np.zeros_like(p)
            for i in range(9):
                for j in range(9):
                    if i!=j: d=p[j]-p[i]; r=np.hypot(*d); v[i]+=d/r*.0034*math.exp(-max(0,r-D)/.42)*(r>D+.002)
                r=np.hypot(*p[i]); gap=RB-.05-RA-RC-r; v[i]+=p[i]/r*.004*math.exp(-max(0,gap)/.16)*(gap>.002)
            p=p+v*a/4
            for _ in range(12):
                for i in range(9):
                    for j in range(i):
                        d=p[i]-p[j]; r=np.hypot(*d)
                        if r<D: q=d/r*(D-r)/2; p[i]+=q; p[j]-=q
                    r=np.hypot(*p[i]); m=RB-.05-RA-RC
                    if r>m: p[i]*=m/r
        for i in range(9):
            for j in range(i):
                if np.hypot(*(p[i]-p[j]))<D+.006 and (i,j) not in near: near.add((i,j)); hits.append((f,j,i))
    return np.array(o),hits
PP,HITS=run()
def zz(i,f):
    d=f-LAND[i]
    return LV+.5*GF*min(0,d)**2 if d<0 else LV-.11*math.exp(-d/9)*math.sin(.42*d)
who=dict(Bob=('ep005:K',(-2.35,-1.85,0,-20),0),Luna=('ep009:U',(2.30,-1.85,0,-160),0)); bn=((-1.2,-6.4,5.2),(0,-.2,1.2),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); en=K.mat('enamel',(.88,.87,.83),rough=.18,coat=.7); rimm=K.mat('rimblue',(.03,.09,.30),rough=.2,coat=.7); wa=K.mat('water',(.06,.42,.95),rough=.02,trans=.5,ior=1.33,coat=.3)
    K.lathe('bowl',[(0,.03),(1.05,.03),(1.10,.0),(1.22,.0),(1.26,.05),(1.60,.14),(1.92,.36),(2.07,.62),(2.10,.70),(2.07,.735),(2.03,.70),(1.99,.60),(1.84,.38),(1.55,.20),(1.1,.13),(0,.12)],en,(0,0,0),128); K.lathe('rim',[(2.10,.705),(2.085,.745),(2.05,.748),(2.03,.712),(2.065,.700),(2.10,.705)],rimm,(0,0,0),128)
    # water: flat, curved up a little round every ring and at the wall, with ripples when a ring lands
    nr,na=46,150; R=np.linspace(0,1,nr+1)[1:]**.9; a=np.linspace(0,2*math.pi,na,endpoint=False); RW=1.895; X=np.r_[0,(R[:,None]*RW*np.cos(a)).ravel()]; Y=np.r_[0,(R[:,None]*RW*np.sin(a)).ravel()]; RR=np.hypot(X,Y)
    F=[(0,1+j,1+(j+1)%na) for j in range(na)]+[(1+i*na+j,1+(i+1)*na+j,1+(i+1)*na+(j+1)%na,1+i*na+(j+1)%na) for i in range(nr-1) for j in range(na)]
    def surf(f):
        z=LV+.050*np.exp(-(RW-RR)/.09)+.0035*np.sin(4*X-.10*f)*np.cos(3.4*Y+.08*f); p=PP[min(f,N+39)]
        for i in range(9):
            d=f-LAND[i]; r=np.hypot(X-p[i,0],Y-p[i,1])
            if d>=0: z+=.040*np.exp(-np.abs(r-RA)/.10)*sm(0,10,d)+.034*np.exp(-d/16)*np.exp(-1.0*r)*np.sin(9*r-.6*d)*(r<.12*d+.25)
        return np.stack([X,Y,z],1)
    fr=[surf(f) for f in TT]; w=K.mesh('water',fr[0],F,wa); K.anim(w,fr)
    # cereal rings: a slightly lumpy ring, baked-looking skin
    C=[(.80,.07,.05),(.95,.55,.04),(.12,.50,.10),(.92,.26,.03),(.42,.10,.55),(.95,.55,.04),(.12,.50,.10),(.80,.07,.05),(.92,.26,.03)]; rng=np.random.default_rng(4)
    for i in range(9):
        m=K.mat(f'cer{i}',C[i],rough=.75,bump=(16,.55)); U,V_=48,20; ph=rng.uniform(0,6.28,6); vs=[]
        for u in range(U):
            t=2*math.pi*u/U
            for v in range(V_):
                q=2*math.pi*v/V_; b=RC*(1+.05*math.sin(5*t+2*q+ph[0])+.045*math.sin(9*t-3*q+ph[1])+.03*math.sin(14*t+4*q+ph[2])+.025*math.sin(21*t+5*q+ph[3])); vs.append(((RA+b*math.cos(q))*math.cos(t),(RA+b*math.cos(q))*math.sin(t),.92*b*math.sin(q)))
        o=K.mesh(f'ring{i}',vs,[(u*V_+v,((u+1)%U)*V_+v,((u+1)%U)*V_+(v+1)%V_,u*V_+(v+1)%V_) for u in range(U) for v in range(V_)],m)
        def fn(f,i=i,s=rng.uniform(-1,1,4)):
            d=f-LAND[i]; p=PP[min(max(f,0),N+39)][i]; k=1. if d<0 else math.exp(-d/9)*math.cos(.4*d); return ((p[0],p[1],zz(i,f)+.022+.004*math.sin(.10*f+i)),(.35*s[0]*k+.02*math.sin(.08*f+i),.35*s[1]*k+.02*math.cos(.07*f+2*i),3*s[2]+.35*s[3]*sm(START,N,f)))
        K.key(o,fn)
def faces(G,shot): watch(G,START,True)
if __name__=='__main__': print('fall frames',round(TF,1),'touches',HITS); [print(f,PP[f].round(2).tolist()) for f in (110,200,300,400)]
