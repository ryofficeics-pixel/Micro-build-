"""Ep 127: twelve balls on threads of different length, let go together. Each keeps its own time, so the row turns into a snake, into two rows, and back into one line. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; N=430; REL=116; SLOW=1.35; TC=7.2; M_=12; N0=12; A=.42; RB=.125; ZB=.52; XW=1.72; G_=245.      # after TC seconds all are together again: the longest has swung N0 times, each next one once more; swing to each side
def length(n):
    """thread that makes n swings in TC, with the small slowing of wide swings"""
    L=G_*(TC/n/2/math.pi)**2
    for _ in range(30): t=math.asin(A/L); L=G_*(TC/n/(1+t*t/16+11*t**4/3072)/2/math.pi)**2
    return L
LN=[length(N0+i) for i in range(M_)]; XS=np.linspace(-XW,XW,M_); END=REL+TC*30*SLOW
def ang(i,f): t=max(0.,(f-REL)/30/SLOW); return -math.asin(A/LN[i])*math.exp(-t/90)*math.cos(2*math.pi*(N0+i)*t/TC)
who=dict(Bob=('ep005:K',(-2.55,-1.95,0,-50),0),Luna=('ep009:U',(2.60,-1.95,0,-145),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G):
    import colorsys
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); wd=K.wood('stand',(.40,.22,.10),(.62,.40,.21),axis=0,rough=.5); wz=K.wood('postw',(.40,.22,.10),(.62,.40,.21),axis=2,rough=.5); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); th=K.mat('thread',(.90,.88,.82),rough=.7)
    zt=[ZB+L for L in LN]; K.box('base',(4.5,1.9,.12),(0,0,.06),wd,.03); X=np.linspace(-XW-.28,XW+.28,60); Z=np.interp(X,XS,zt); Z[X<XS[0]]=zt[0]+(XS[0]-X[X<XS[0]])*(zt[0]-zt[1])/(XS[1]-XS[0]); Z[X>XS[-1]]=zt[-1]-(X[X>XS[-1]]-XS[-1])*(zt[-2]-zt[-1])/(XS[1]-XS[0])
    V=[(x,y,z+h) for x,z in zip(X,Z) for y,h in((-.09,.02),(.09,.02),(.09,.20),(-.09,.20))]; K.mesh('bow',V,[(4*i+j,4*i+(j+1)%4,4*i+4+(j+1)%4,4*i+4+j) for i in range(59) for j in range(4)]+[(3,2,1,0),(236,237,238,239)],wd,False)
    for i,x in((0,X[0]),(1,X[-1])): z=float(Z[0 if i==0 else -1]); [K.box(f'post{i}',(.15,.20,z+.24-.10),(x+(-.05 if i==0 else .05),0,.10+(z+.14)/2),wz,.02)]
    sp=lambda r:[(r*math.sin(q),-r*math.cos(q)) for q in np.linspace(0,math.pi,40)]
    for i in range(M_):
        c=colorsys.hsv_to_rgb((.0+.80*i/(M_-1))%1,.92,.82); b=K.lathe(f'pb{i}',sp(RB),K.mat(f'pc{i}',c,rough=.16,coat=.7),(0,0,0),48); L=LN[i]; q=lambda f:(XS[i],L*math.sin(ang(i,f)),zt[i]-L*math.cos(ang(i,f)))
        K.cyl(f'peg{i}',.03,.07,(XS[i],0,zt[i]-.005),br,bev=.006,n=20)
        for f in TT: b.location=q(f); b.rotation_euler=(ang(i,f),0,0); b.keyframe_insert('location',frame=f); b.keyframe_insert('rotation_euler',frame=f)
        K.tube(f'thr{i}',np.array([[(XS[i],0,zt[i]),tuple(np.array(q(f))*.5+np.array((XS[i],0,zt[i]))*.5),q(f)] for f in TT]),.010,th,6)
    # bar that holds them back, then drops
    B=[(K.box('hold',(2*XW+.34,.035,.10),(0,0,0),br,.008),(0,-A+RB+.022,ZB+.06))]+[(K.box(f'hp{d}',(.05,.05,.62),(0,0,0),br,.008),(d*(XW+.15),-A+RB+.022,ZB-.26)) for d in(-1,1)]
    for o,p in B:
        for f in TT: o.location=(p[0],p[1],p[2]-.45*sm(REL-4,REL+1,f)); o.keyframe_insert('location',frame=f)
def faces(G,shot): watch(G,REL+60,True)
if __name__=='__main__': print('threads mm',[round(L*40) for L in LN],'together again at frame',round(END),'half way',round(REL+TC*15*SLOW),'top',round(ZB+LN[0],2)); print('spread at the end',max(abs(ang(i,END)+math.asin(A/LN[i])*math.exp(-TC/90)) for i in range(M_)))
