"""Ep 195: a hundred two-coloured coins tossed again and again; the ones that land black side up sink away: about half are left each time. Units: 1 = 4 cm; z 0 = desk."""
import sys,os,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch
BOOKS=[]; DESK_Z=0.; TOP=0.; N=590; T_=[152,268,376,524]; FL=17; ZB=.62; P=.40; RC,HC=.158,.042; n=10       # tosses; frames in the air; board; spacing; coin
g=np.random.default_rng(20); alive=np.full((n,n),99); D=[]; cnt=[n*n]; live=np.ones((n,n),bool)
for k in range(4):
    gold=g.random((n,n))<.5; D.append(gold); alive[live&~gold]=k; live&=gold; cnt.append(int(live.sum()))
who=dict(Bob=('ep005:K',(-2.85,-1.70,0,-35),0),Luna=('ep009:U',(2.85,-1.70,0,-150),0)); bn=((-1.2,-6.4,5.2),(0,-.2,1.2),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
r2=np.random.default_rng(5); H=r2.uniform(1.0,1.5,(4,n,n)); AX=r2.uniform(0,2*math.pi,(4,n,n)); SP=r2.integers(1,3,(4,n,n)); DL=r2.uniform(0,3.,(4,n,n)); BO=r2.uniform(.05,.11,(4,n,n))
def coin(i,j,f):
    """height over its place, tilt (axis, angle)"""
    up=True; z=0.; an=0.; ax=0.
    for k,t0 in enumerate(T_):
        if alive[i,j]<k: break
        s=f-t0-DL[k,i,j]
        if s<0: break
        ax=AX[k,i,j]; half=(0 if D[k][i,j] else 1); tot=math.pi*(2*SP[k,i,j]+half)      # always starts gold side up
        if s<FL: u=s/FL; z=4*H[k,i,j]*u*(1-u); an=tot*sm(.02,.98,u)*.25+tot*u*.75
        elif s<FL+6: u=(s-FL)/6; z=4*BO[k,i,j]*u*(1-u); an=tot+.35*math.sin(math.pi*u)*(1-u)
        else: z=0.; an=tot
        if s>=FL+6 and alive[i,j]==k: z=-.55*sm(12,24,s-FL)
        up=D[k][i,j]
    return z,ax,an
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); wd=K.wood('base',axis=0); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); go=K.mat('gold',(.95,.62,.14),rough=.25,metal=1); bk=K.mat('blackm',(.012,.012,.014),rough=.5,coat=.2); dk=K.mat('hole',(.02,.015,.012),rough=1.)
    W=n*P/2+.22
    # board with round holes: each cell a square with a round opening, then the walls of the holes
    m=32; V=[];F=[]; sq=[]
    for q in range(m): a=2*math.pi*q/m+math.pi/4; c,s=math.cos(a),math.sin(a); r=(P/2)/max(abs(c),abs(s)); sq.append((r*c,r*s))
    rh=RC+.016
    for i in range(n):
        for j in range(n):
            x,y=(i-(n-1)/2)*P,(j-(n-1)/2)*P; o=len(V); V+=[(x+a,y+b,ZB) for a,b in sq]; V+=[(x+(rh+.012)*math.cos(2*math.pi*q/m+math.pi/4),y+(rh+.012)*math.sin(2*math.pi*q/m+math.pi/4),ZB) for q in range(m)]; V+=[(x+rh*math.cos(2*math.pi*q/m+math.pi/4),y+rh*math.sin(2*math.pi*q/m+math.pi/4),ZB-.012) for q in range(m)]; V+=[(x+rh*math.cos(2*math.pi*q/m+math.pi/4),y+rh*math.sin(2*math.pi*q/m+math.pi/4),.08) for q in range(m)]
            for l in range(3): F+=[(o+l*m+q,o+l*m+(q+1)%m,o+(l+1)*m+(q+1)%m,o+(l+1)*m+q) for q in range(m)]
    K.mesh('top',V,F,wd,False)
    L=n*P/2
    for nm,d,at in(('ra',(2*W+.0,W-L,.60),(0,L+(W-L)/2,.33)),('rb',(2*W,W-L,.60),(0,-L-(W-L)/2,.33)),('rc',(W-L,2*L,.60),(L+(W-L)/2,0,.33)),('rd',(W-L,2*L,.60),(-L-(W-L)/2,0,.33))): K.box(nm,d,at,wd,.012)
    K.box('bottom',(2*W,2*W,.05),(0,0,.05),dk,.01)
    # coins: gold side, black side; pistons under them
    h=HC/2; gs=K.lathe('cg',[(0,h),(RC*.80,h),(RC*.82,h+.004),(RC*.95,h+.004),(RC,h-.004),(RC,0)],go,(0,0,-3),40); bs=K.lathe('cb',[(0,-h),(RC*.80,-h),(RC*.82,-h-.004),(RC*.95,-h-.004),(RC,-h+.004),(RC,0)],bk,(0,0,-3),40); vg=np.array([v.co[:] for v in gs.data.vertices]); vb=np.array([v.co[:] for v in bs.data.vertices]); fg=[tuple(p.vertices) for p in gs.data.polygons]; fb=[tuple(p.vertices) for p in bs.data.polygons]
    for o in(gs,bs): o.hide_render=True
    XY=[(i,j,(i-(n-1)/2)*P,(j-(n-1)/2)*P) for i in range(n) for j in range(n)]
    def cloud(nm,V0,F0,mt):
        fr=[]
        for f in TT:
            A=[]
            for i,j,x,y in XY:
                z,ax,an=coin(i,j,f); k=np.array([math.cos(ax),math.sin(ax),0]); c,s=math.cos(an),math.sin(an); v=V0*c+np.cross(k,V0)*s+np.outer(V0@k,k)*(1-c); A.append(v+[x,y,ZB+h+.006+z+(abs(s)*0)])
            fr.append(np.concatenate(A))
        o=K.mesh(nm,fr[0],[tuple(q+len(V0)*c for q in p) for c in range(n*n) for p in F0],mt,False); K.anim(o,fr)
    cloud('coinsg',vg,fg,go); cloud('coinsb',vb,fb,bk)
    c=[]; mm=20; a=np.linspace(0,2*np.pi,mm,endpoint=False); ring=np.stack([np.cos(a),np.sin(a)],1)*(RC-.005)
    for f in TT:
        A=[]
        for i,j,x,y in XY:
            z,ax,an=coin(i,j,f); kick=0.
            for k_,t0 in enumerate(T_):
                if alive[i,j]>=k_: s=f-t0-DL[k_,i,j]; kick+=.10*math.exp(-((s-1)/1.6)**2)
            zp=ZB+min(z,0.)-.004+kick*(z>=0); A.append(np.c_[ring+[x,y],np.full(mm,zp)]); A.append(np.c_[ring+[x,y],np.full(mm,zp-.5)])
        c.append(np.concatenate(A))
    o=K.mesh('pist',c[0],[tuple(q+2*mm*e for q in range(mm)) for e in range(n*n)]+[(2*mm*e+q,2*mm*e+mm+q,2*mm*e+mm+(q+1)%mm,2*mm*e+(q+1)%mm) for e in range(n*n) for q in range(mm)],K.mat('pistm',(.10,.07,.05),rough=.8),False); K.anim(o,c)
def faces(G,shot): watch(G,T_[0]+6,True)
if __name__=='__main__': print('left after each toss',cnt)
