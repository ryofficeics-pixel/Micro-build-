"""Ep 104: Bob throws a red ball sideways, Luna lets a blue one fall at the same moment, from the same height. Both land together. Bob throws twice as hard: farther, but still together.
Scenes: G (gently), H (hard). Falls and bounces are solved; shown 2 times slower. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,idle,smooth as sm,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; UP=np.array([0,0,1.]); NS=dict(G=150,H=190); VX=dict(G=1.45,H=2.9); REL=dict(G=56,H=64); SLOW=2.; GR=9.8; R=.055; E=.55; ZH=1.24; XB,XL=-.38,-1.02; XR=.10; YR,YB=-.30,-.26; BX=XL+.02      # throw speeds; frames of letting go; ball; height of both; Bob, Luna; where the red ball leaves the hand
FALL=math.sqrt(2*(ZH-R)/GR)*30*SLOW
def solve(shot):
    v0,rel=VX[shot],REL[shot]; P=np.array([[XR,YR,ZH],[BX,YB,ZH]]); V=np.array([[v0,0,0.],[0,0,0.]]); O={}; sub=60; dt=1/30/SLOW/sub
    for f in range(rel,NS[shot]+8):
        O[f]=P.copy()
        for _ in range(sub):
            V[:,2]-=GR*dt; P+=V*dt
            for i in(0,1):
                if P[i,2]<R and V[i,2]<0:
                    P[i,2]=R; V[i,2]*=-(E if V[i,2]<-.4 else 0)
                    if V[i,2]>0: V[i,0]*=.8; V[i,1]-=.06 if i else 0.
                    else: V[i,:2]*=1-.5*dt
    return O
SO={s:solve(s) for s in NS}; back=.30
def hand(shot,f):      # middle of the red ball while Bob has it
    v=VX[shot]/30/SLOW; rel=REL[shot]; d=.46; T=2*d/v      # evenly faster over d: leaves the hand at the speed v
    t=min(max(f-(rel-T),0),T); x=XR-d+.5*v*t*t/T; w=sm(8,rel-T-2,f); return np.array([XR-.16+(x-(XR-.16))*w,YR-.04*math.sin(math.pi*t/T)*w,ZH-.10*(1-w)+.04*w*(1-sm(rel-.45*T,rel,f))])
def red(shot,f): return SO[shot][f][0] if f>=REL[shot] else hand(shot,f)
def blue(shot,f): return SO[shot][f][1] if f>=REL[shot] else np.array([BX,YB,ZH-.10*(1-sm(8,30,f))])
def throw(shot):
    def h(f,Sm):
        rel=REL[shot]; v=VX[shot]/30/SLOW; p=hand(shot,f) if f<rel else hand(shot,rel)+np.array([v*3.*(1-math.exp(-(f-rel)/3.)),.03*sm(rel,rel+8,f),-.03*sm(rel,rel+8,f)]); return {'r':(p+np.array([-R-.014,.0,-.012]),(.50,-.10,.85),(.97,0,-.1),1-sm(rel+10,rel+32,f))}
    return h
def drop(shot):
    def h(f,Sm): rel=REL[shot]; o=.09*sm(rel-1,rel+3,f); p=blue(shot,min(f,rel)); return {'r':(p+np.array([-R-.012-o,.01,-.01]),(.15,-.95,.1),(1,0,.1),1-sm(rel+5,rel+26,f)),'l':(p+np.array([R+.012+o,.01,-.01]),(-.15,-.95,.1),(-1,0,.1),1-sm(rel+5,rel+26,f))}
    return h
f0=lambda f,x,y:(0.,UP)
yw=lambda K_,a:(lambda f:(K_(f)[0]+a,)+tuple(K_(f)[1:]))      # the clips look 35 degrees aside: turn the head back
def cast(s):
    r=REL[s]; L=r+FALL
    return dict(Bob=dict(clip='shrug2',start=lambda i:12+max(0,i)*.26,floor=f0,neck=.4,curl=(26,34,26),x=XB,y=-.02,stand=(XB,-.02),aim=-12,hold=throw(s),lift=lambda f:-4-4*sm(r-16,r,f)+6*sm(r+14,r+40,f),keys=lambda f:(-6-22*sm(L+10,L+28,f),-3-14*sm(r,L,f)+4*sm(60,100,f)+16*sm(L+8,L+26,f),0)),
        Luna=dict(clip='scare2',start=idle(.23),floor=f0,neck=.4,curl=(14,20,14),x=XL,y=.10,stand=(XL,.10),aim=-82,hold=drop(s),lift=-3,keys=lambda f:(60*sm(85,145,f)+6+26*sm(L+6,L+24,f),-6-14*sm(r,L-4,f)+18*sm(L+8,L+26,f),0)))
TAKES={s:dict(N=NS[s],cast=cast(s)) for s in NS}
for t_ in 'GH':
    if t_ in TAKES: TAKES[t_]['cast']['Bob']['square']=-35      # his chest turns to the hand that throws
for T_ in TAKES.values():
    for c in T_['cast'].values(): c['keys']=yw(c['keys'],33)
bn=((-1.2,-6.4,4.2),(.2,-.2,1.5),300)
SHOTS={s:dict(N=NS[s],who=['Bob','Luna'],bounce=bn) for s in TAKES}
def set_(G_):
    K=Kit(G_); shot=G_['shot']; K.park(); import mathutils as mu; TT=range(K.F0,K.F0+K.T); wd=K.wood('postw',(.18,.09,.04),(.38,.21,.10),axis=0,rough=.45); wz=K.wood('postz',(.18,.09,.04),(.38,.21,.10),axis=2,rough=.45); wh=K.mat('board',(.84,.84,.81),rough=.65); ln=K.mat('line',(.10,.20,.36),rough=.7); rd=K.mat('redr',(.74,.03,.02),rough=.4,coat=.2); bl=K.mat('bluer',(.03,.14,.55),rough=.4,coat=.2); wt=K.mat('whiter',(.88,.87,.83),rough=.5)
    X0,X1,Y=-1.52,1.98,.56; K.box('board',(X1-X0,.03,1.60),((X0+X1)/2,Y,.84),wh,.006); K.box('btop',(X1-X0+.06,.05,.05),((X0+X1)/2,Y,1.66),wd,.008)
    for i,x in enumerate((X0,X1)): K.box(f'bs{i}',(.05,.05,1.66),(x,Y,.83),wz,.008); K.box(f'bf{i}',(.07,.44,.04),(x,Y,.02),wd,.008)
    for i in range(1,8): K.box(f'ln{i}',(X1-X0-.06,.003,.010),((X0+X1)/2,Y-.016,.10+.19*i),ln,.0005)
    for nm,m,fn in(('red',rd,red),('blue',bl,blue)):
        o=[K.lathe(nm,[(0,-R)]+[(R*math.cos(t),R*math.sin(t)) for t in np.linspace(-1.5,1.5,50)]+[(0,R)],m,(0,0,0),80),K.lathe(nm+'b',[((R+.0006)*math.cos(t),(R+.0006)*math.sin(t)) for t in np.linspace(-.13,.13,10)],wt,(0,0,0),80)]; a=mu.Quaternion((1,0,0),.6).to_matrix(); last=fn(shot,K.F0)
        for f in TT:
            p=fn(shot,f); d=p-last; last=p
            if f>REL[shot] and abs(d[:2]).sum()>1e-6: a=mu.Matrix.Rotation(float(np.linalg.norm(d[:2]))/R*(1. if p[2]<R+.01 else .35),3,mu.Vector((-d[1],d[0],0)).normalized())@a
            for w in o: w.rotation_mode='QUATERNION'; w.location=tuple(p); w.rotation_quaternion=a.to_quaternion(); w.keyframe_insert('location',frame=f); w.keyframe_insert('rotation_quaternion',frame=f)
def faces(G_,shot):
    face,b=G_['face'],G_['blink']; w=lambda *a:list(a); N=NS[shot]; r=REL[shot]; L=int(r+FALL)
    face('Bob',dict(mouthSmile=w((1,.4),(r-20,.4),(r,.1),(L,.1),(L+14,.0 if shot=='G' else .5),(N,.2 if shot=='G' else .9)),mouthPress=w((10,.1),(r-4,.8 if shot=='H' else .4),(r+10,.0)),browDown=w((10,.1),(r-4,.8 if shot=='H' else .3),(r+8,.0)),browInnerUp=w((L-4,.1),(L+12,1.),(N,.7)),eyeWide=w((r,.1),(L+4,.9),(L+40,.2)),jawOpen=w((r,.0),(L+6,.55),(L+36,.2),(N,.1)),eyeBlink=b([20,r+14,L+22,L+50])))
    face('Luna',dict(mouthSmile=w((1,.3),(r,.3),(L+2,.5),(L+16,1.),(N,1.)),browInnerUp=w((r,.1),(L+4,.8),(N,.5)),eyeWide=w((r,.0),(L,.6),(L+30,.1)),jawOpen=w((L-4,.0),(L+12,.35),(N,.2)),eyeBlink=b([28,r+20,L+18,L+56])))
if __name__=='__main__':
    print('fall lasts',round(FALL,1),'frames')
    for s in NS: print(s,'lands at x',round(XR+VX[s]*FALL/30/SLOW,2),[(f,red(s,f).round(2).tolist(),round(float(blue(s,f)[2]),2)) for f in range(REL[s]-24,REL[s]+60,8)])
