"""Ep 86: a ring of solid iron sits on a screw. Bob pulls up with all he has: it does not move. Luna just turns the handle on top, and the iron climbs the thread. Bob pushes down on it: it stays up.
Scenes: B (Bob pulls), L (Luna turns). Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,idle,smooth as sm,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; UP=np.array([0,0,1.]); NS=dict(B=165,L=285); ZP=.79; LEAD,RS,TD=.084,.062,.021; ZS1=1.245; TU=(18,172); TURNS=2.5; AC=.13; RI,HI,HN=.265,.13,.055; XB,XL=-.49,.50      # pedestal; screw: rise per turn, core radius, thread depth, top; cranking; crank arm; iron ring, nut
turn=lambda shot,f: 0. if shot=='B' else TURNS*2*math.pi*(.85*min(1,max(0,(f-TU[0])/(TU[1]-TU[0])))+.15*sm(TU[0],TU[1],f))
nut=lambda shot,f: ZP+.004+LEAD*turn(shot,f)/(2*math.pi)
knob=lambda shot,f: np.array([AC*math.cos(-turn(shot,f)+.5),AC*math.sin(-turn(shot,f)+.5),ZS1+.095])
STR=[(22,62),(78,118)]; strain=lambda f:max(sm(a,a+12,f)*(1-sm(b-6,b,f)) for a,b in STR)
def pull(f,Sm):
    w=sm(3,16,f)*(1-sm(120,136,f)); z=ZP+HN+.012; return {s:(np.array([-.09,k*(RI+.010),z+.03]),(.93,-k*.25,.10),(.0,-k*.75,.66),w) for s,k in(('l',1),('r',-1))}
def lean(f,Sm):
    w=sm(192,210,f)*(1-sm(252,268,f)); z=nut('L',f)+HN+HI+.016; return {s:(np.array([-.17,k*.13,z]),(.94,-k*.10,-.05),(0,0,-1.),w) for s,k in(('l',1),('r',-1))}
def crank(f,Sm): w=1-sm(TU[1]+6,TU[1]+26,f); return {'l':(knob('L',f)+np.array([.030,-.006,.0]),(-.55,.35,.35),(-.95,.05,-.1),w)}
f0=lambda f,x,y:(0.,UP)
yw=lambda K_,a:(lambda f:(K_(f)[0]+a,)+tuple(K_(f)[1:]))      # the clips look 35 degrees aside: turn the head back
bob=lambda **q:dict(dict(clip='shrug2',start=lambda i:12+max(0,i)*.28,x=XB,y=0,stand=(XB,0),aim=0,floor=f0,neck=.4),**q)
luna=lambda **q:dict(dict(clip='scare2',start=idle(.22),x=XL,y=.03,stand=(XL,.03),aim=180,floor=f0,neck=.4),**q)
TAKES=dict(
 B=dict(N=NS['B'],cast=dict(Bob=bob(curl=(30,42,28),hold=pull,lift=lambda f:-20*sm(3,16,f)*(1-sm(120,136,f))+5*strain(f),keys=lambda f:(-50*sm(132,148,f)+6*strain(f)*math.sin(f*.5),0-6*strain(f)+5*sm(120,136,f),0)),Luna=luna(x=1.02,stand=(1.02,.05),keys=lambda f:(56*sm(85,145,f),-8+4*sm(120,140,f),0)))),
 L=dict(N=NS['L'],cast=dict(Luna=luna(square=172,curl=(44,58,42),hold=crank,lift=-6,keys=lambda f:(60*sm(85,145,f)+36*sm(246,264,f),-8+4*sm(140,170,f),0)),Bob=bob(start=lambda i:12+max(0,i)*.25,x=-.62,stand=(-.62,0),curl=(8,10,6),hold=lean,lift=lambda f:-9*sm(192,210,f)*(1-sm(252,268,f)),keys=lambda f:(-42*sm(258,274,f),-4+6*sm(60,100,f)-8*sm(196,212,f)+10*sm(252,268,f),0)))))
for T_ in TAKES.values():
    for c in T_['cast'].values(): c['keys']=yw(c['keys'],33)
bn=((-1.2,-6.4,4.2),(0,-.2,1.5),300)
SHOTS={s:dict(N=NS[s],who=['Bob','Luna'],bounce=bn) for s in TAKES}
def set_(G):
    K=Kit(G); shot=G['shot']; K.park(); TT=range(K.F0,K.F0+K.T); wx=K.wood('dstand',(.45,.27,.13),(.70,.48,.27),axis=2,rough=.5); wd=K.wood('rod',(.55,.36,.19),(.80,.60,.38),axis=2,rough=.5); st=K.mat('steel',(.74,.74,.76),rough=.17,metal=1); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); ir=K.mat('iron',(.045,.05,.06),rough=.42,coat=.25); rd=K.mat('markred',(.78,.04,.03),rough=.35,coat=.4)
    K.box('ped',(.40,.40,ZP-.05),(0,0,(ZP-.05)/2),wx,.025); K.box('pedt',(.46,.46,.05),(0,0,ZP-.025),wd,.012); K.box('pedf',(.56,.56,.05),(0,0,.025),wd,.012)
    na=48; zz=np.linspace(ZP-.02,ZS1,int((ZS1-ZP+.02)/LEAD*26)); a=np.linspace(0,2*math.pi,na,endpoint=False); Z,A=np.meshgrid(zz,a,indexing='ij'); u=((Z/LEAD-A/(2*math.pi))%1); t=np.abs(u-.5)*2; pr=np.clip((t-.30)/.30,0,1); pr=pr*pr*(3-2*pr); R=RS+TD*pr; V=np.stack([R*np.cos(A),R*np.sin(A),Z],-1).reshape(-1,3); m=len(zz)
    sc=K.mesh('screw',V,[(i*na+j,i*na+(j+1)%na,(i+1)*na+(j+1)%na,(i+1)*na+j) for i in range(m-1) for j in range(na)]+[tuple((m-1)*na+j for j in range(na))],st); kn=[sc,K.box('crank',(AC+.07,.040,.026),(0,0,ZS1+.012),br,.008),K.cyl('cknob',.022,.11,(0,0,ZS1+.08),rd,bev=.008),K.cyl('ccap',.045,.045,(0,0,ZS1+.014),br,bev=.006)]; [setattr(v,'co',v.co+K.V((AC/2,0,0))) for v in kn[1].data.vertices]; [setattr(v,'co',v.co+K.V((AC,0,0))) for v in kn[2].data.vertices]
    for f in TT:
        for i,o in enumerate(kn): o.rotation_euler=(0,0,-turn(shot,f)+(.5 if i in(1,2) else 0)); o.keyframe_insert('rotation_euler',frame=f)
    ri=RS+TD+.003; nt=[K.lathe('nut',tight([(RS+.003,0),(.145,0),(.150,.006),(.150,HN-.006),(.145,HN),(RS+.003,HN)],mn=.03),br,(0,0,0),6),K.lathe('iron',tight([(ri+.01,HN+.001),(RI-.012,HN+.001),(RI,HN+.013),(RI,HN+HI-.012),(RI-.012,HN+HI),(.185,HN+HI),(.177,HN+HI-.010),(.135,HN+HI-.010),(.127,HN+HI),(ri+.01,HN+HI),(ri+.01,HN+.001)],mn=.03),ir,(0,0,0),96)]
    for f in TT:
        for o in nt: o.location=(0,0,nut(shot,f)); o.keyframe_insert('location',frame=f)
def faces(G,shot):
    face,b=G['face'],G['blink']; w=lambda *a:list(a); N=NS[shot]
    if shot=='B':
        face('Bob',dict(mouthPress=w((14,.1),(30,1.),(58,1.),(66,.2),(86,1.),(116,1.),(122,.0)),browDown=w((14,.1),(32,.9),(58,.9),(68,.3),(88,1.),(116,1.),(124,.0)),eyeSquint=w((16,.0),(34,.7),(60,.5),(70,.1),(90,.9),(116,.9),(124,.0)),cheekPuff=w((80,.0),(96,.7),(114,.8),(120,.0)),jawOpen=w((118,.0),(126,.6),(136,.2),(148,.45),(N,.3)),browInnerUp=w((120,.0),(138,1.),(N,1.)),eyeBlink=b([12,68,122,142,158]))); face('Luna',dict(mouthSmile=w((1,.3),(80,.6),(N,.9)),browInnerUp=w((60,.1),(110,.7)),eyeBlink=b([28,76,120,154])))
    else:
        face('Luna',dict(mouthSmile=w((1,.5),(80,.8),(TU[1],1.),(N,1.)),browInnerUp=w((120,.1),(TU[1],.6)),jawOpen=w((246,.0),(262,.3),(N,.25)),eyeBlink=b([20,70,120,166,214,262]))); face('Bob',dict(browInnerUp=w((20,.3),(60,1.),(180,.7),(214,.1),(252,1.),(N,1.)),eyeWide=w((20,.1),(60,.9),(170,.6),(200,.1),(252,.7),(N,.4)),jawOpen=w((30,.0),(66,.5),(170,.3),(196,.0),(254,.45),(N,.35)),mouthPress=w((200,.0),(216,.8),(248,.8),(254,.0)),browDown=w((200,.0),(216,.6),(248,.6),(254,.0)),mouthSmile=w((258,.2),(276,.9)),eyeBlink=b([34,92,140,190,238,270])))
if __name__=='__main__': print('hand path / rise %.1f'%(2*math.pi*AC/LEAD),'ring bottom',nut('L',0),nut('L',200),'screw angle',round(math.degrees(math.atan2(LEAD,2*math.pi*(RS+TD/2))),1))
