"""Ep 141: Heron's fountain. An open bowl on top, a closed jar full of water in the middle, a closed jar full of air at the bottom, joined by glass tubes. A clip opens, water falls into the bottom jar, the squeezed air pushes the water of the middle jar up through a spout. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,glassware,liquid,curve
BOOKS=[]; DESK_Z=0.; TOP=0.; N=541; SLOW=3.; DT=1/(30*SLOW); G_=245.; OPEN=128; ZC,ZB,ZA=.12,1.72,3.36; RJ,HJ=.72,1.10; RA,HA=1.12,.56; WA=.27; ZW=ZA+.14+WA; ZN=ZW+.13; B0,C0=.80,.05; RN=.052; LOSS=.60; CLIPZ=2.35      # 3 times slower; feet of the three vessels; jars, bowl; depth and level of the bowl's water; spout; first depths in the two jars; spout radius; share of the push left after friction
def run():
    b,c=B0,C0; O=[]; AJ=math.pi*(RJ-.05)**2
    for f in range(-60,N+61):
        t=(f-OPEN-26)*DT; head=(ZW-(ZC+.14+c))-(ZN-(ZB+.14+b)); v=math.sqrt(max(0.,2*G_*head*LOSS))*(1-math.exp(-max(0,t)/.10)) if t>0 else 0.; O.append((b,c,v)); d=v*math.pi*RN**2*DT/AJ*1.; b-=d
        c+=d if f>OPEN+14 else 0.
    return np.array(O)
O_=run(); st=lambda f:O_[int(min(max(round(f)+60,0),len(O_)-1))]; hj=lambda f:st(f)[2]**2/(2*G_)
who=dict(Bob=('ep005:K',(-1.95,-1.55,0,-30),0),Luna=('ep009:U',(1.95,-1.5,0,-150),0)); bn=((-1.2,-6.4,5.2),(0,-.2,2.6),320)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); wa=K.mat('water',(.06,.42,.95),rough=.02,trans=.55,ior=1.33,coat=.3); dr=K.mat('drops',(.30,.62,.98),rough=.03,trans=.5,ior=1.33,coat=.4); gl=K.mat('glass',(.97,.99,.985),rough=0,trans=1,ior=1.45); tg=K.mat('tubeglass',(.97,.99,.985),rough=0,trans=1,ior=1.2); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); re=K.mat('clipred',(.80,.06,.04),rough=.35,coat=.4); wd=K.wood('base',(.36,.20,.09),(.58,.37,.19),axis=0,rough=.5); wz=K.wood('postw',(.36,.20,.09),(.58,.37,.19),axis=2,rough=.5)
    # stand
    K.box('foot',(2.5,2.1,.12),(0,.15,.06),wd,.03); K.box('shelfB',(2.02,1.9,.10),(0,.22,ZB-.05),wd,.025); K.box('shelfA',(2.35,2.2,.10),(0,.10,ZA-.05),wd,.025); [K.box(f'post{s}',(.20,.20,ZA-.10),(s*.80,1.02,(ZA-.10)/2),wz,.025) for s in(-1,1)]
    glassware(K,'jarC',(0,0,ZC),RJ,HJ,gl); glassware(K,'jarB',(0,0,ZB),RJ,HJ,gl); glassware(K,'bowl',(0,0,ZA),RA,HA,gl)
    for nm,z in(('C',ZC),('B',ZB)): K.lathe('lid'+nm,[(0,HJ-.10),(RJ-.06,HJ-.10),(RJ-.05,HJ-.01),(RJ+.075,HJ-.01),(RJ+.085,HJ+.0),(RJ+.085,HJ+.055),(RJ+.07,HJ+.07),(0,HJ+.07)],br,(0,0,z),96)
    liquid(K,'waterC',(0,0,ZC),RJ,HJ,lambda f:st(f)[1],wa,wave=lambda f,r,a:.012*math.sin(12*r-.7*f)*math.exp(-1.2*r)*sm(OPEN+16,OPEN+30,f)); liquid(K,'waterB',(0,0,ZB),RJ,HJ,lambda f:st(f)[0],wa); liquid(K,'waterA',(0,0,ZA),RA,HA,lambda f:WA,wa,wave=lambda f,r,a:(.017*math.sin(13*r-.75*f+2*math.sin(a*3))+.009*math.sin(21*r+.5*f+3*a))*sm(OPEN+34,OPEN+60,f)*(.4+.6*min(1,hj(f)*1.5)))
    # tubes: water down on the left, air up on the right, spout in the middle
    rt=.058; ww=.024; zc=ZC+HJ; zb=ZB+HJ
    L=curve([(-.88,0,ZA+.16),(-.88,0,ZB+.0),(-.88,0,zc+.32),(-.80,0,zc+.20),(-.52,0,zc+.20),(-.44,0,zc+.12),(-.44,0,ZC+.20)],160,9); R_=curve([(.44,0,zc-.12),(.44,0,zc+.14),(.52,0,zc+.22),(.80,0,zc+.22),(.88,0,zc+.34),(.88,0,zb+.12),(.80,0,zb+.20),(.52,0,zb+.20),(.44,0,zb+.12),(.44,0,zb-.13)],180,9); C_=np.array([(0,0,z) for z in np.linspace(ZB+.20,ZN,60)])
    for nm,P in(('tubeL',L),('tubeR',R_),('tubeM',C_)): o=K.tube(nm,P,rt+ww,tg,24); o.visible_shadow=False
    K.lathe('nozzle',[(rt+ww,-.20),(rt+ww+.035,-.18),(rt+ww+.035,-.10),(RN+.03,.0),(RN+.004,.0),(RN+.004,-.02)],br,(0,0,ZN),40)
    for x,z in((-.44,zc+.07),(.44,zc+.07),(.44,zb+.07),(0,zb+.07)): K.lathe(f'seal{x}{z:.1f}',[(rt+ww-.004,0),(rt+ww+.06,0),(rt+ww+.05,.05),(rt+ww-.004,.06)],re,(x,0,z),32)
    dl=np.r_[0,np.cumsum(np.linalg.norm(np.diff(L,axis=0),axis=1))]; ic=float(np.interp(-CLIPZ,-L[:,2],dl)); cut=lambda P,d,a,b,n:np.stack([np.interp(np.linspace(a,b,n),d,P[:,i]) for i in range(3)],1)
    def front(f): t=max(0.,(f-OPEN)*DT); return min(dl[-1],ic+4*t+.5*G_*.5*t*t)
    K.tube('waterL',[cut(L,dl,.0,front(f),110) for f in TT],rt+.003,wa,20)
    def top(f): return min(ZN,ZB+.14+st(f)[0]+(ZN-(ZB+.14+B0))*sm(OPEN+12,OPEN+27,f)) if f<OPEN+27 else ZN
    K.tube('waterM',[[(0,0,z) for z in np.linspace(ZB+.21,top(f),30)] for f in TT],rt+.003,wa,20)
    # the clip on the left tube
    K.box('clipbar',(.40,.07,.07),(-.88,.17,CLIPZ),br,.012); K.box('cliparm',(.055,.82,.055),(-.84,.58,CLIPZ),br,.012)
    for d in(-1,1):
        o=K.box(f'clip{d}',(.20,.42,.10),(0,0,0),re,.03)
        for v in o.data.vertices: v.co.x+=d*.10; v.co.y-=.08
        K.key(o,lambda f,d=d:((-.88+d*(.052+.075*sm(OPEN-3,OPEN+2,f)),0,CLIPZ),(0,0,-d*.16*sm(OPEN-3,OPEN+2,f))))
    # the jet and the drops it throws
    k=20; q=np.linspace(0,2*math.pi,k,endpoint=False); n=40; fr=[]
    for f in TT:
        h=hj(f)*.86; v0=max(st(f)[2],1e-3); V=[]
        for u in np.linspace(0,1,n):
            z=u*h; v=math.sqrt(max(v0*v0*.16,v0*v0-2*G_*z)); r=RN*math.sqrt(v0/v)*(1+.10*u*math.sin(9*z-1.9*f)+.06*u*math.sin(23*z-2.6*f)); r*=min(1,(1-u)*9+.12)**.5 if h>.02 else .02; wx=.03*u*u*math.sin(.31*f+5*z); V.append(np.c_[wx+r*np.cos(q),.02*u*u*math.cos(.27*f)+r*np.sin(q),np.full(k,ZN-.02+z)])
        fr.append(np.concatenate(V))
    o=K.mesh('jet',fr[-1],[(a*k+j,a*k+(j+1)%k,(a+1)*k+(j+1)%k,(a+1)*k+j) for a in range(n-1) for j in range(k)]+[tuple((n-1)*k+j for j in range(k))],wa); o.visible_shadow=False; K.anim(o,fr)
    th=np.linspace(0,np.pi,6); be=np.linspace(0,2*np.pi,8,endpoint=False); U=np.array([(math.sin(a)*math.cos(b),math.sin(a)*math.sin(b),math.cos(a)) for a in th for b in be]); D=150; fr=[]; P_=30.
    for f in TT:
        V=[]
        for j in range(D):
            c=(f+j*P_/D)//P_; e=c*P_-j*P_/D; g=np.random.default_rng(int(7919*(c+10)+j)); v=st(e)[2]*g.uniform(.86,1.03); a=g.uniform(0,6.283); s=g.uniform(.016,.040); t=(f-e)*DT; T=(v+math.sqrt(v*v+2*G_*(ZN-ZW)))/G_ if v>4 else 0.; w=min(g.uniform(.4,2.6),.80/max(T,.05)); z=ZN+v*t-.5*G_*t*t; tv=v/G_
            ok=v>4 and .72*tv<t<T; V.append(U*s*min(1,(t-.72*tv)*30+.2)+[w*t*math.cos(a),w*t*math.sin(a),z] if ok else U*.0005+[0,0,ZA+.2])
        fr.append(np.concatenate(V))
    o=K.mesh('drops',fr[-1],[(j*48+a*8+b,j*48+(a+1)*8+b,j*48+(a+1)*8+(b+1)%8,j*48+a*8+(b+1)%8) for j in range(D) for a in range(5) for b in range(8)],dr); o.visible_shadow=False; K.anim(o,fr)
def faces(G,shot): watch(G,OPEN+45,True)
if __name__=='__main__':
    for f in(60,90,120,200,300,400,470): print(f,'middle jar',round(st(f)[0],2),'bottom jar',round(st(f)[1],2),'jet height cm',round(hj(f)*4,1))
    print('spout',ZN,'jet top',round(ZN+max(hj(f) for f in range(N)),2),'drop flight frames',round(2*max(O_[:,2])/G_/DT))
