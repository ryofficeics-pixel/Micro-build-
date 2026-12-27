"""Ep 131: a bead chain runs out of a glass bowl on a tall stand and leaps up above the rim before it falls (chain fountain). Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,glassware
BOOKS=[]; DESK_Z=0.; TOP=0.; N=535; REL=155; SLOW=23.; G_=245.; ZT=4.95; RG,HG=.76,.60; ZP=ZT+.14+.32; AL,BE=.12,.11; RB=.056; SP=.16; XA=.74; VF=math.sqrt(G_*ZP/(1-AL-BE)); g=np.random.default_rng(3)      # stand height, glass bowl, top of the pile, kick from the pile and pull at the desk (shares of the moving chain's force, as measured by Biggins and Warner), bead radius and spacing, where the top of the arc is
def run():
    s,v,O=1.35,0.,[]
    for f in range(1,N+8):
        O.append((s,v))
        if f>=REL:
            for _ in range(20): h=1/30/SLOW/20; hang=min(s-.55,ZP); a=G_*max(hang,0)/max(min(s,ZP+1.6),1.)-(1-AL-BE*(s>ZP+1.6))*v*v/max(min(s,ZP+1.6),1.); v+=a*h; s+=v*h
    return np.array(O)
SV=run(); n=int(SV[-1,0]/SP)+22; st=lambda f:SV[min(max(f,1),len(SV))-1]
def path(v):
    """the arc for chain speed v: an upside-down hanging chain (the same shape a still chain would hang in), points at even spacing; starts on the pile, ends on the desk"""
    q=(v/VF)**2; a=.10+.10*q; kick=AL*v*v/G_; lo=HG-.14-.32+RB+.02; A=lo+max(0,kick-a-lo)*sm(0,.06,kick-a-lo) if kick-a>lo else lo; C=ZP+A+a; x0=XA-a*math.acosh(max(1.0001,(C-ZP)/a)); x1=XA+a*math.acosh((C-RB)/a); x=XA+a*np.arcsinh(np.linspace(math.sinh((x0-XA)/a),math.sinh((x1-XA)/a),700)); z=C-a*np.cosh((x-XA)/a); return np.c_[x,0*x,z],A
def coil(n,R0,rings,top):
    """chain laid in flat rings, layer on layer; number 0 = the top one when top, else the bottom one"""
    P=[]; k=0
    while len(P)<n:
        rs=R0*np.linspace(1,.18,rings); rs=rs if k%2 else rs[::-1]; q=0.
        for r in rs:
            m=max(3,int(2*math.pi*r/SP)); q0=g.uniform(0,6.28)*0+q
            P+=[(r*(1+g.normal(0,.03))*math.cos(q0+2*math.pi*i/m),r*(1+g.normal(0,.03))*math.sin(q0+2*math.pi*i/m),k*.098+g.uniform(0,.02)) for i in range(m)]
        k+=1
    P=np.array(P[:n]); 
    if top: P[:,2]=P[:,2].max()-P[:,2]
    return P
def beads():
    """T x n x 3 (frames 1..N) centres of the beads; bead 0 leads"""
    pile=coil(n,.60,5,True); pile+=[0,0,ZP-RB-pile[:,2].max()]; low=ZT+.14+RB; pile[:,2]=np.maximum(pile[:,2],low); rest=coil(n,.52,4,False); rest[:,1]*=1.15; O=[]
    for f in range(1,N+1):
        s,v=st(f); P,_=path(v); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; u=s-np.arange(n)*SP; c=np.stack([np.interp(np.clip(u,0,d[-1]),d,P[:,i]) for i in range(3)],1); w=sm(-1.1,.12,u)[:,None]; B=pile*(1-w)+c*w; E=rest+[P[-1,0]+.25,0,RB]; w=sm(d[-1]-.25,d[-1]+1.2,u)[:,None]; q=B*(1-w)+E*w; q[:,2]=np.maximum(q[:,2],RB); O.append(q)
    return np.array(O)
who=dict(Bob=('ep005:K',(-2.35,-1.2,0,-45),0),Luna=('ep009:U',(3.10,-1.0,0,-145),0)); bn=((-1.2,-6.4,4.8),(0,-.2,3.4),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G):
    K=Kit(G); K.park(); wd=K.wood('stand',(.45,.27,.13),(.72,.50,.29),axis=2,rough=.45); wt=K.wood('standtop',(.45,.27,.13),(.72,.50,.29),axis=0,rough=.45); sl=K.mat('steel',(.80,.81,.83),rough=.14,metal=1); re=K.mat('redb',(.80,.05,.03),rough=.25,coat=.6)
    K.lathe('column',[(0,.16),(.42,.16),(.40,.24),(.24,.40),(.17,.75),(.15,2.2),(.17,ZT-.75),(.24,ZT-.36),(.46,ZT-.18),(.46,ZT-.14),(0,ZT-.14)],wd,n=72); K.cyl('standfoot',.95,.18,(0,0,.09),wt,None,.03,96); K.cyl('standtop',.88,.16,(0,0,ZT-.08),wt,None,.03,96); glassware(K,'bowl',(0,0,ZT),RG,HG)
    B=beads(); full=np.concatenate([np.repeat(B[:1],1-K.F0,0),B])[:K.T]; nu,nv=12,8; S_=np.array([(RB*math.sin(p)*math.cos(q),RB*math.sin(p)*math.sin(q),RB*math.cos(p)) for p in np.linspace(.001,math.pi-.001,nv) for q in np.linspace(0,2*math.pi,nu,endpoint=False)]); F1=[(i*nu+j,(i+1)*nu+j,(i+1)*nu+(j+1)%nu,i*nu+(j+1)%nu) for i in range(nv-1) for j in range(nu)]
    for nm,ix,m in(('beads',[i for i in range(n) if i%8],sl),('beadsred',list(range(0,n,8)),re)): V=(full[:,ix,None,:]+S_).reshape(len(full),-1,3); o=K.mesh(nm,V[0],[tuple(a+i*len(S_) for a in q) for i in range(len(ix)) for q in F1],m); K.anim(o,V)
    K.tube('link',full,.018,sl,6)
def faces(G,shot): watch(G,250,True)
if __name__=='__main__':
    B=beads(); print('beads',n,'chain m',round(n*SP*.04,2),'final speed m/s',round(VF*.04,2),'chain speed at end',round(st(N)[1]*.04,2),'per frame',round(st(N)[1]/30/SLOW,3))
    for f in(1,100,150,200,250,300,350,400,450): s,v=st(f); P,A=path(v); print(f,'out',round(s,1),'v/vf',round(v/VF,2),'arc above rim mm',round(40*(ZP+A-ZT-HG),1),'touches desk',s>ZP+1)
    d=np.linalg.norm(np.diff(B,axis=1),axis=2); print('bead spacing min/median/max',d.min().round(3),np.median(d).round(3),d.max().round(3)); print('biggest step of a bead per frame',np.linalg.norm(np.diff(B,axis=0),axis=2).max().round(3)); print('pile z',B[0,30:,2].min().round(2),B[0,30:,2].max().round(2),'glass',ZT+.14,ZT+HG,'left in the bowl at the end',int((B[-1,:,2]>ZT).sum()))
