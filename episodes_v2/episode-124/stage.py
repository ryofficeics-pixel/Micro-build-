"""Ep 124: a ruler lies on two wooden posts that slide towards each other. The post that carries less rubs less, so it slides first; they take turns and always meet under the middle. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; N=350; GO,STOP=112,262; A0,A1=2.30,.17; C0=.62; HL=3.05; ZT=1.62; MS,MK=.36,.26      # posts start and stop this far from the middle of the rail; ruler starts off centre; half its length; height; sticking and sliding friction of wood on wood
half=lambda f:A0+(A1-A0)*(lambda u:u*u*(3-2*u)*.35+.65*u)(min(1,max(0,(f-GO)/(STOP-GO))))      # both posts are pushed in evenly
def solve():
    c=C0; O=[]; stick=None; SW=[]
    for f in range(-39,N+6):
        O.append((half(f),c,stick)); sub=60
        for q in range(sub):
            a0,a1=half(f+q/sub),half(f+(q+1)/sub); d=a0-a1
            if d<=0: continue
            n1,n2=(a0-c)/(2*a0),(c+a0)/(2*a0)      # share of the weight on the left (-a) and right (+a) post
            if stick is None: stick=1 if n2>n1 else -1; SW.append(f)
            slide,hold=(n1,n2) if stick==1 else (n2,n1)
            if MK*slide>MS*hold: stick=-stick; SW.append(f)
            c+=-d*stick      # the ruler rides along with the post that sticks: right post moves left
    return O,SW
SO,SW=solve(); s=lambda f:SO[min(max(0,f+39),len(SO)-1)]
who=dict(Bob=('ep005:K',(-2.35,-1.85,0,-50),0),Luna=('ep009:U',(2.45,-1.85,0,-145),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); wd=K.wood('rail',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); wz=K.wood('postw',(.30,.16,.07),(.55,.34,.17),axis=2,rough=.5); ru=K.wood('ruler',(.80,.60,.32),(.92,.75,.47),axis=0,rough=.42); bk=K.mat('ink',(.03,.03,.035),rough=.6); rd=K.mat('redm',(.75,.04,.03),rough=.35,coat=.3); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); st=K.mat('steel',(.74,.74,.76),rough=.2,metal=1)
    K.box('base',(6.3,.95,.14),(0,0,.07),wd,.03); [K.box(f'lip{d}',(6.3,.10,.10),(0,d*.42,.19),wd,.02) for d in(-1,1)]
    P=[]
    for d in(-1,1):
        L=[(K.box(f'foot{d}',(.30,.70,.16),(0,0,0),br,.02),(0,0,.225)),(K.box(f'post{d}',(.24,.44,ZT-.40),(0,0,0),wz,.03),(0,0,.30+(ZT-.40)/2)),(K.cyl(f'roll{d}',.10,.62,(0,0,0),wz,(math.pi/2,0,0),.02),(0,0,ZT-.10))]; P.append((d,L))
    R=[(K.box('rulerb',(2*HL,.56,.085),(0,0,0),ru,.012),(0,0,ZT+.0425))]
    for i in range(61):      # marks on the front edge and top
        x=-HL+.05+(2*HL-.10)*i/60; h=.30 if i%10==0 else .21 if i%5==0 else .13; R.append((K.box(f'tk{i}',(.014,h,.004),(0,0,0),bk,0),(x,-.27+h/2,ZT+.0865))); R.append((K.box(f'tf{i}',(.014,.004,.055 if i%5==0 else .03),(0,0,0),bk,0),(x,-.2815,ZT+.0425+(0 if i%5==0 else .012))))
    R+=[(K.box('midf',(.07,.006,.085),(0,0,0),rd,.0),(0,-.2835,ZT+.0425)),(K.box('midt',(.07,.56,.006),(0,0,0),rd,.0),(0,0,ZT+.088))]
    for f in TT:
        a,c,_=s(f)
        for d,L in P:
            for o,q in L: o.location=(d*a,q[1],q[2]); o.keyframe_insert('location',frame=f)
        for o,q in R: o.location=(c+q[0],q[1],q[2]); o.keyframe_insert('location',frame=f)
def faces(G,shot): watch(G,GO+40,True)
if __name__=='__main__':
    print('switches',SW,'end offset of the middle from the balance point',round(SO[-1][1],3))
    for f in range(100,275,15): a,c,k=s(f); print(f,'posts',round(a,2),'ruler',round(c,2),'left carries %.0f %%'%(100*(a-c)/2/a),'sticks',k)
