"""Ep 94: three wooden sticks, each twice as tall as the one before, lean by the same 4 degrees against one bar. The bar drops away and all three fall: the short one is down first, the tall one last, although its tip hits hardest. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; N=190; SLOW=7.; G=245.; LEN=[1.2,2.4,4.8]; YS=[-.62,0.,.62]; X0=-1.95; HB=.14; REL=42; A0=math.radians(4.); R=.075; ZBAR=.85      # lengths, places; feet; board; release; lean; stick radius; height of the bar
AMAX=math.pi/2-.0      # the stick lies on the board
def solve(L):
    a,w=A0,0.; O=[]; hit=None; v=0.; sub=60; dt=1/30/SLOW/sub
    for f in range(-39,N+6):
        O.append(a)
        if f<REL: continue
        for _ in range(sub):
            w+=1.5*G/L*math.sin(a)*dt; a+=w*dt
            if a>=AMAX:
                a=AMAX
                if hit is None: hit=f; v=w*L
                w=-w*.24 if w>.8 else 0.
    return O,hit,v
SOL=[solve(L) for L in LEN]; HITS=[s[1] for s in SOL]; at=lambda i,f:SOL[i][0][min(max(0,f+39),len(SOL[i][0])-1)]
who=dict(Bob=('ep005:K',(-1.75,-2.35,0,-50),0),Luna=('ep009:U',(1.95,-2.35,0,-145),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.4),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G_):
    K=Kit(G_); K.park(); TT=range(K.F0,K.F0+K.T); wx=K.wood('dstand',(.18,.09,.04),(.38,.21,.10),axis=0,rough=.45); fe=K.mat('felt',(.045,.10,.075),rough=.95,bump=(160.,.35)); st=K.mat('steel',(.66,.67,.70),rough=.18,metal=1); wl=K.wood('stickw',(.70,.49,.28),(.90,.71,.47),axis=2,rough=.45); co=[(.72,.03,.02),(.85,.50,.03),(.03,.20,.50)]
    K.box('board',(5.9,2.2,HB-.03),(.72,0,(HB-.03)/2),wx,.03); K.box('feltb',(5.7,2.0,.03),(.72,0,HB-.015),fe,.008); K.box('heel',(.10,2.0,.10),(X0-.135,0,HB+.05),wx,.015)
    for i,L in enumerate(LEN):
        o=K.lathe(f'stick{i}',tight([(0,0),(R-.012,0),(R,.012),(R,L-.012),(R-.012,L),(0,L)]),wl,(X0,YS[i],HB),40); c=K.lathe(f'tip{i}',tight([(R-.01,L-.30),(R+.006,L-.295),(R+.006,L-.004),(R-.008,L+.006),(0,L+.006)]),K.mat(f'tipm{i}',co[i],rough=.3,coat=.5),(X0,YS[i],HB),40)
        for f in TT:
            a=at(i,f)
            for q in(o,c): q.location=(X0,YS[i],HB+R*math.sin(a)); q.rotation_euler=(0,a,0); q.keyframe_insert('location',frame=f); q.keyframe_insert('rotation_euler',frame=f)
    b=K.cyl('bar',.035,1.75,(0,0,0),st,(math.pi/2,0,0),.004); xb=X0+math.tan(A0)*ZBAR+(R+.035)/math.cos(A0)
    K.box('slot',(.10,1.80,.006),(xb,0,HB+.001),K.mat('slotm',(.004,.004,.004),rough=.9),.001)
    for f in TT: t=max(0,f-REL)/30/SLOW; b.location=(xb,0,HB+max(-.045,ZBAR-.5*G*t*t*1.0)); b.keyframe_insert('location',frame=f)
def faces(G_,shot): watch(G_,REL+6,True)
if __name__=='__main__': print('hits',HITS,'seconds',[round((h-REL)/30/SLOW,3) for h in HITS],'tip speeds m/s',[round(s[2]*.04,2) for s in SOL]); print([[round(math.degrees(at(i,f))) for i in range(3)] for f in range(42,150,8)])
