"""Ep 132: tug of war. On a plain rope Bob pulls Luna off her spot with one heave. Then the rope goes three times round a post: Bob pulls with all his strength, and Luna holds the end with two fingers. Every bit of the way round takes a part of the pull (capstan, exp(mu*angle)).
Scenes: P (plain rope), W (post). Units: people 1.7 tall; z 0 = floor; the rope runs along x."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,idle,smooth as sm,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; UP=np.array([0,0,1.]); NS=dict(P=150,W=250); MB=.6; MU,TURNS=.30,3; RP,RR,YR=.065,.0095,-.04; XBOB,XLU=.55,dict(P=-.95,W=-.78); ZB_,ZL_=1.10,1.03; PITCH=.0215      # friction of rope on wood, turns; post and rope radius; the rope's plane; where they stand; height of their hands; rise per turn
HOLD=math.exp(MU*2*math.pi*TURNS); H0=54; SL=.34      # pull divided by this; the heave; how far Luna slides
slide=lambda f:SL*(lambda u:1-(1-u)**2.2)(min(1,max(0,(f-H0-3)/24)))
heave=lambda f:.15*(lambda u:u*u*(3-2*u))(min(1,max(0,(f-H0)/15)))
tug=lambda f:sum(math.exp(-((f-a)/5.)**2) for a in(40,62,84,118,140,162)) if f<190 else 0.      # Bob's jerks on the post
def bob_x(s,f):      # his front hand
    return .21+heave(f)+.012*math.sin(f*.5)*(1-sm(H0-8,H0,f))*sm(10,30,f) if s=='P' else .24+.014*tug(f)-.03*sm(192,214,f)
def bob_h(s):
    def h(f,Sm):
        x=bob_x(s,f); return {'l':((x,YR-.016,ZB_),(-.88,.02,-.42),(0,1.,0),1.),'r':((x+.15,YR+.016,ZB_-.01),(-.88,-.02,-.42),(0,-1.,0),1.)}
    return h
LX=-.50      # her front hand on the plain rope
def luna_p(f,Sm): return {'r':((LX,YR-.016,ZL_),(.88,.02,-.42),(0,1.,0),1.),'l':((LX-.15,YR+.016,ZL_-.01),(.88,-.02,-.42),(0,-1.,0),1.)}      # the whole take is moved along with the slide
GW=np.array([-.50,YR-.02,.99])      # her two fingers
def luna_w(f,Sm):
    w=sm(120,138,f)*(1-sm(176,194,f)); a=math.sin(f*.42); return {'r':(GW+[-.070,.004,.030],(.90,.10,-.42),(.25,.20,-.94),1.),'l':((-.70+.06*a,.10,1.40),(.25+.45*a,-.20,.90),(.55,-.80,.10),w)}
def carry(f): M=np.eye(4); M[0,3]=slide(f); return M
f0=lambda f,x,y:(0.,UP)
yw=lambda K_,a:(lambda f:(K_(f)[0]+a,)+tuple(K_(f)[1:]))      # the clips look 35 degrees aside: turn the head back
GRIP=(60,74,46)
TAKES=dict(
 P=dict(N=NS['P'],cast=dict(Bob=dict(clip='shrug2',start=lambda i:12+max(0,i)*.28,floor=f0,neck=.4,curl=GRIP,x=XBOB+.08,y=.16,stand=(XBOB+.08,.16),aim=-146,hold=bob_h('P'),lift=lambda f:4*sm(8,30,f)+5*sm(H0-2,H0+12,f)*(1-sm(H0+30,H0+50,f)),keys=lambda f:(8+20*sm(H0+44,H0+60,f),-4+4*sm(60,100,f),0)),
  Luna=dict(clip='scare2',start=idle(.25),floor=f0,neck=.4,curl=GRIP,x=XLU['P'],y=.16,stand=(XLU['P'],.16),aim=-22,hold=luna_p,carry=carry,lift=lambda f:3*sm(8,30,f)*(1-sm(H0,H0+6,f))-5*sm(H0,H0+9,f)*(1-sm(H0+24,H0+44,f)),keys=lambda f:(60*sm(85,145,f)+6-26*sm(H0+50,H0+66,f),-3,0)))),
 W=dict(N=NS['W'],cast=dict(Bob=dict(clip='shrug2',start=lambda i:12+max(0,i)*.25,floor=f0,neck=.4,curl=GRIP,x=XBOB,y=.10,stand=(XBOB,.10),aim=-146,hold=bob_h('W'),lift=lambda f:(5+3.5*tug(f))*sm(1,24,f)*(1-sm(188,210,f)),keys=lambda f:(8+16*sm(204,222,f),-4+4*sm(60,100,f)+4*sm(200,220,f),0)),
  Luna=dict(clip='scare2',start=idle(.24),floor=f0,neck=.4,curl=dict(l=(6,8,6),r=(38,40,20)),x=XLU['W'],y=.16,stand=(XLU['W'],.16),aim=-48,hold=luna_w,lift=0,keys=lambda f:(60*sm(85,145,f)+22*sm(100,116,f)*(1-sm(196,214,f)),0,0)))))
for T_ in TAKES.values():
    for c in T_['cast'].values(): c['keys']=yw(c['keys'],33)
bn=((-1.2,-6.4,4.2),(0,-.2,1.5),300)
SHOTS={s:dict(N=NS[s],who=['Bob','Luna'],bounce=bn) for s in TAKES}
def tail(p,d,z1,n=26):      # loose rope behind a hand: hangs down and ends in a few curls on the floor; same number of points always
    u=np.linspace(0,1,n)[1:]; k=np.minimum(1,u/.72); q=np.c_[p[0]+d*(.16*k**.6),p[1]+0*k,p[2]+(z1-p[2])*k**1.35]; v=np.clip((u-.72)/.28,0,1)*2*math.pi*1.2; q[:,0]+=d*.075*np.sin(v); q[:,1]+=-.075*(1-np.cos(v)); return q
def rope_(s,f):
    b=np.array([bob_x(s,f),YR,ZB_])
    if s=='P':
        l=np.array([LX+slide(f),YR,ZL_]); t=np.linspace(0,1,40)[:,None]; M=l+(b-l)*t; sl=max(0.,(bob_x('P',1)-LX)-np.linalg.norm(b-l)); M[:,2]-=(.006+math.sqrt(max(0,sl*.3))*.8)*4*(t*(1-t))[:,0]; L=l-np.array([.15,0,.01]); A=tail(L-[.05,0,.01],-1,RR+.001)[::-1]
    else:
        n=40*TURNS; a=-math.pi/2-np.linspace(0,2*math.pi*TURNS,n+1); r=RP+RR; z1=ZB_; H=np.c_[r*np.cos(a),YR+RP+RR+r*np.sin(a),z1-PITCH*np.linspace(0,TURNS,n+1)]; t=np.linspace(0,1,12)[1:-1,None]; B_=b+(H[0]-b)*t[::1]; g=GW; e=H[-1]; M1=e+(g-e)*np.linspace(0,1,24)[1:,None]; u=np.linspace(0,1,24)[1:]; M1[:,2]-=.030*4*u*(1-u); M=np.r_[M1[::-1],H[::-1],B_[::-1],b[None]]; A=tail(g-[.02,0,.0],-1,RR+.001)[::-1]; L=None
    B0=b+[.15,0,-.01]; B=tail(B0+[.05,0,-.01],1,RR+.001); return np.r_[A,M,B0[None],B]
def set_(G):
    K=Kit(G); s=G['shot']; K.park(); TT=range(K.F0,K.F0+K.T); rp=K.mat('rope',(.78,.66,.44),rough=.9,bump=(160.,.4)); K.tube('rope',np.array([rope_(s,f) for f in TT]),RR,rp,10)
    if s=='W':
        wz=K.wood('postw',(.40,.22,.10),(.62,.40,.21),axis=2,rough=.5); ir=K.mat('iron',(.10,.11,.12),rough=.45,metal=.8); y=YR+RP+RR
        K.lathe('post',tight([(0,.02),(RP,.02),(RP,1.16),(RP+.012,1.17),(RP+.016,1.20),(RP+.008,1.235),(0,1.245)],mn=.004),wz,(0,y,0),96); K.cyl('plate',.24,.022,(0,y,.011),ir,None,.004,96); K.cyl('collar',RP+.022,.07,(0,y,.055),ir,None,.006,64); [K.cyl(f'bolt{i}',.018,.016,(.19*math.cos(i*math.pi/3+.3),y+.19*math.sin(i*math.pi/3+.3),.030),ir,None,.003,6) for i in range(6)]
def faces(G,shot):
    face,b=G['face'],G['blink']; w=lambda *a:list(a); N=NS[shot]
    if shot=='P':
        face('Bob',dict(mouthPress=w((20,.3),(H0,1.),(H0+18,.0)),mouthSmile=w((1,.4),(H0,.1),(H0+26,.9),(N,1.)),browInnerUp=w((H0+20,.0),(H0+50,.5)),eyeBlink=b([16,H0+4,H0+46,H0+80]))); face('Luna',dict(mouthPress=w((16,.2),(H0-4,.6),(H0+2,.0)),eyeWide=w((H0,.0),(H0+6,1.),(H0+50,.2)),jawOpen=w((H0,.0),(H0+7,.6),(H0+36,.1)),browInnerUp=w((H0,.1),(H0+8,1.),(N,.5)),mouthSmile=w((H0+30,.0),(H0+56,.5),(N,.6)),eyeBlink=b([22,H0+30,H0+68])))
    else:
        face('Bob',dict(mouthPress=w((1,.5),(30,1.),(186,1.),(200,.0)),browInnerUp=w((1,.2),(120,.6),(200,1.),(N,1.)),eyeWide=w((196,.0),(214,.6),(N,.3)),jawOpen=w((188,.0),(202,.55),(N,.3)),mouthSmile=w((214,.0),(240,.3)),eyeBlink=w(*[q for a in(40,62,84,118,140,162) for q in((a-7,.05),(a-2,.75),(a+3,.75),(a+8,.05))]+[(200,.0),(208,1.),(212,.0),(N,.0)]))); face('Luna',dict(mouthSmile=w((1,.5),(90,.7),(130,1.),(N,1.)),browInnerUp=w((1,.3),(130,.6),(N,.4)),eyeBlink=b([24,70,112,156,206]),jawOpen=w((126,.0),(140,.25),(176,.05))))
if __name__=='__main__': print('one turn',round(math.exp(MU*2*math.pi),2),'three turns',round(HOLD),'Bob 500 N, Luna',round(500/HOLD,2),'N')
