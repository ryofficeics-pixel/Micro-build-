"""Ep 130: a heavy steel ball on a rope is let go right at the nose, swings away and comes back. Bob can't stand still and leans away; Luna only lets go, and doesn't move: it stops just short of her nose, because nothing gave it more height than it had.
Scenes: B (Bob), L (Luna). Units: people 1.7 tall; z 0 = floor; the ball swings along x."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,idle,smooth as sm,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; UP=np.array([0,0,1.]); NS=dict(B=215,L=250); MB=.6; R=.075; PZ,L=2.30,1.12; G_=9.8; SLOW=1.5; LOSS=.028; REL=dict(B=50,L=54)      # ball radius (steel: 14 kg, 30 pounds); hook height, rope; time slowed; share of the swing lost per swing (chosen); let go
ZN=dict(B=1.515,L=1.405); FWD=dict(B=.150,L=.150)      # height of the nose; nose tip in front of the standing point
TH0={s:math.acos((PZ-ZN[s])/L) for s in NS}; XP={s:-L*math.sin(TH0[s])-R-.006-FWD[s] for s in NS}      # start angle; where the person stands
def solve(s):
    c=2*LOSS/(2*math.pi*math.sqrt(L/G_)); y=np.array([-TH0[s],0.]); n=40; h=1/30/SLOW/n; O=[y.copy()]; q=lambda y:np.array([y[1],-G_/L*math.sin(y[0])-c*y[1]])
    for _ in range(NS[s]+6-REL[s]):
        for _ in range(n): a=q(y); b=q(y+h/2*a); d=q(y+h/2*b); e=q(y+h*d); y=y+h/6*(a+2*b+2*d+e)
        O.append(y.copy())
    return np.array(O)
SO={s:solve(s) for s in NS}; th=lambda s,f:SO[s][int(min(max(0,f-REL[s]),len(SO[s])-1)),0]; ball=lambda s,f:np.array([L*math.sin(th(s,f)),0.,PZ-L*math.cos(th(s,f))])
BACK={s:next(f for f in range(REL[s]+20,NS[s]) if th(s,f)<th(s,f+1) and th(s,f)<=th(s,f-1)) for s in NS}      # back at the nose
def hands(s):
    def h(f,Sm):
        c=ball(s,1); g=sm(REL[s]-2,REL[s]+6,f); w=1-sm(REL[s]+6,REL[s]+30,f); o={}
        for k,d in(('l',1),('r',-1)): o[k]=(c+[.0-.06*g,d*(R+.022+.06*g),-.012-.05*g],(.90,-.10*d,.40),(0,-d,.10),w)
        if s=='B':
            v=sm(BACK[s]-34,BACK[s]-14,f)*(1-sm(BACK[s]+30,BACK[s]+50,f))
            if f>REL[s]+30: n=c+[-R-.065,0,-.01]; o={k:(n+[0,d*.085,-.03],(.10,-.25*d,.96),(1.,-.10*d,.05),v) for k,d in(('l',1),('r',-1))}
        return o
    return h
f0=lambda f,x,y:(0.,UP)
yw=lambda K_,a:(lambda f:(K_(f)[0]+a,)+tuple(K_(f)[1:]))      # the clips look 35 degrees aside: turn the head back
sway=lambda s,f:th(s,f)/TH0[s]      # -1 at the nose, +1 at the far end
TAKES=dict(
 B=dict(N=NS['B'],cast=dict(Bob=dict(clip='shrug2',start=lambda i:12+max(0,i)*.20,floor=f0,neck=.4,curl=(22,28,22),x=XP['B'],y=0.,stand=(XP['B'],0.),aim=-6,hold=hands('B'),lift=lambda f:9*sm(BACK['B']-34,BACK['B']-14,f)*(1-sm(BACK['B']+34,BACK['B']+56,f)),keys=lambda f:(-4-40*sm(BACK['B']+40,BACK['B']+56,f),6*sm(60,100,f)+4*sm(BACK['B']-34,BACK['B']-14,f),0)),
  Luna=dict(clip='scare2',start=idle(.24),floor=f0,neck=.4,curl=(16,20,14),x=.42,y=.50,stand=(.42,.50),aim=-104,lift=0,keys=lambda f:(60*sm(85,145,f)-14-16*max(0,-sway('B',f)),0,0)))),
 L=dict(N=NS['L'],cast=dict(Luna=dict(clip='scare2',start=lambda i:150+max(0,i)*.05,floor=f0,neck=.4,curl=(22,28,22),x=XP['L'],y=0.,stand=(XP['L'],0.),aim=-6,hold=hands('L'),lift=0,keys=lambda f:(2-42*sm(BACK['L']+46,BACK['L']+62,f),0,0)),
  Bob=dict(clip='shrug2',start=lambda i:12+max(0,i)*.22,floor=f0,neck=.4,curl=(16,20,14),x=.44,y=.50,stand=(.44,.50),aim=-106,lift=0,keys=lambda f:(-14-16*max(0,-sway('L',f)),-2+4*sm(60,100,f),0)))))
for T_ in TAKES.values():
    for c in T_['cast'].values(): c['keys']=yw(c['keys'],33)
bn=((-1.2,-6.4,4.2),(0,-.2,1.5),300)
SHOTS={s:dict(N=NS[s],who=['Bob','Luna'],bounce=bn) for s in TAKES}
def set_(G):
    from mathutils import Matrix as M
    K=Kit(G); s=G['shot']; K.park(); st=K.mat('steel',(.62,.63,.65),rough=.13,metal=1); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); co=K.mat('cordm',(.78,.70,.52),rough=.8,bump=(300.,.3)); wz=K.wood('postw',(.40,.22,.10),(.62,.40,.21),axis=2,rough=.5); wy=K.wood('armw',(.40,.22,.10),(.62,.40,.21),axis=1,rough=.5); wx=K.wood('footw',(.40,.22,.10),(.62,.40,.21),axis=0,rough=.5); re=K.mat('red',(.78,.06,.03),rough=.3,coat=.5)
    K.box('post',(.10,.10,PZ+.10),(0,.95,(PZ+.10)/2+.03),wz,.01); K.box('arm',(.09,1.12,.10),(0,.45,PZ+.10),wy,.01); K.box('brace',(.06,.06,.62),(0,.72,PZ-.12),wz,.008,(math.radians(45),0,0)); K.box('foot',(1.00,.12,.06),(0,.95,.03),wx,.008); K.box('foot2',(.12,.90,.06),(0,.75,.03),wy,.008)
    K.cyl('hookrod',.008,.06,(0,0,PZ+.03),br,None,.002,24); K.lathe('hookeye',[(.016*math.sin(v),-.016*math.cos(v)) for v in np.linspace(0,math.pi,24)],br,(0,0,PZ),32)
    b=K.lathe('ball',[(R*math.sin(v),-R*math.cos(v)) for v in np.linspace(0,math.pi,72)],st,n=96); band=K.lathe('ballband',[(R*1.004*math.sin(v),-R*1.004*math.cos(v)) for v in np.linspace(1.46,1.68,10)],re,n=96); cap=K.cyl('ballcap',.016,.026,(0,0,0),br,None,.004,32); cap.data.transform(M.Translation((0,0,R+.006)))
    r=K.cyl('rope',.0055,L-R-.012,(0,0,0),co,None,.001,16); r.data.transform(M.Translation((0,0,-(L-R-.012)/2)))
    for o in(b,band,cap): K.key(o,lambda f:(tuple(ball(s,f)),(0,-th(s,f),0)))
    K.key(r,lambda f:((0,0,PZ),(0,-th(s,f),0)))
    w='Bob' if s=='B' else 'Luna'
    if 'PF' in G and w+'_pose' in G['PF']: h=K.joint(w,'head'); print('HEAD',w,'x',h[:,0].min().round(3),h[:,0].max().round(3),'z',h[:,2].min().round(3),h[:,2].max().round(3),'ball edge at the start',round(ball(s,1)[0]-R,3),'height',round(ball(s,1)[2],3))
def faces(G,shot):
    face,b=G['face'],G['blink']; w=lambda *a:list(a); N=NS[shot]; R_,B_=REL[shot],BACK[shot]
    if shot=='B':
        face('Bob',dict(mouthSmile=w((1,.6),(R_,.5),(R_+30,.3),(B_-46,.0)),browInnerUp=w((R_,.1),(B_-50,.3),(B_-22,1.),(N,.9)),eyeWide=w((B_-54,.0),(B_-30,1.),(B_+10,.6),(N,.1)),jawOpen=w((B_-44,.0),(B_-26,.6),(B_+20,.3),(N,.1)),mouthFrown=w((B_+20,.0),(B_+44,.6),(N,.6)),eyeBlink=w((1,.0),(20,.0),(22,1.),(25,.0),(B_-16,.0),(B_-10,.9),(B_+10,.9),(B_+18,.0),(N,.0)))); face('Luna',dict(mouthSmile=w((1,.4),(B_,.6),(B_+20,1.),(N,1.)),browInnerUp=w((R_,.2),(B_,.6),(N,.4)),eyeBlink=b([28,R_+40,B_-20,B_+34])))
    else:
        face('Luna',dict(mouthSmile=w((1,.3),(R_,.3),(B_,.4),(B_+30,.9),(N,1.)),mouthPress=w((R_-10,.2),(B_-20,.5),(B_+20,.0)),eyeWide=w((B_-40,.0),(B_-8,.3),(B_+30,.1)),browInnerUp=w((B_-30,.1),(B_,.4),(N,.4)),eyeBlink=b([24,R_+26,B_-56,B_+40,B_+78]))); face('Bob',dict(browInnerUp=w((1,.6),(R_+20,.6),(B_-20,1.),(N,.9)),eyeWide=w((R_,.1),(B_-30,1.),(B_+20,.8),(N,.3)),jawOpen=w((B_-40,.0),(B_-14,.6),(B_+24,.4),(N,.25)),mouthSmile=w((B_+14,.0),(B_+44,.9),(N,1.)),eyeBlink=b([30,R_+34,B_+26,B_+64])))
if __name__=='__main__':
    for s in NS: print(s,'angle',round(math.degrees(TH0[s])),'stands at',round(XP[s],3),'back at',BACK[s],'short by mm',round(1000*(ball(s,BACK[s])[0]-ball(s,1)[0]),1),'lowest',round(PZ-L-R,2))
    print('ball kg',round(4/3*math.pi*R**3*7850,1))
