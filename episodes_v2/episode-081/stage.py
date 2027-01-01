"""Ep 81: Bob balances a bent copper wire on a battery: it just sits there, and a poke does not help. Luna puts a magnet under the battery. He lets go again, and the wire spins all by itself: a motor.
Scenes: P (no magnet), M (with the magnet). Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,curve,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; UP=np.array([0,0,1.]); NS=dict(P=170,M=255); SLOW=2.; XB,XL=-.55,.98; REL=dict(P=36,M=60); POKE=96
sc=.275; RB,HB,RM,HM,ZB=.39*sc,1.42*sc,.42*sc,.24*sc,.62; RW=.0105; WX=.262      # battery, magnet, height of the block; wire and its half width
z0=lambda shot: ZB+(HM if shot=='M' else 0.); ZN=lambda shot: z0(shot)+HB+.07*sc
VB,RO=1.45,.42; PHI=.33*math.pi*(.42*.04)**2; LEN=.20; MW=math.pi*(.02*.04)**2*LEN*8900; IW=MW*(.82*.04)**2*.72; FR=5.0e-5; CR=2.6e-6      # volts, ohms; flux of the magnet; wire's mass and inertia; rubbing and air drag
def solve():
    a=w=0.; O=[]
    for f in range(-39,NS['M']+6):
        O.append((-a,-w))
        if f<REL['M']: continue
        for _ in range(60): dt=1/30/SLOW/60; i=(VB-PHI/(2*math.pi)*w)/RO; T=i*PHI/(2*math.pi); w+=(T-FR*(1 if w>0 else 0)-CR*w-.4e-6*w*w*.3)/IW*dt if T>FR or w>0 else 0; w=max(0,w); a+=w*dt
    return O
SO=solve()
def turn(shot,f):      # wire's angle and turning speed
    if shot=='M': return SO[int(min(max(0,round(f)+39),len(SO)-1))]
    t=max(0,f-POKE)/22.; u=min(1,t); return .95*(1-(1-u)**2),0.
low=lambda shot,f: .05*(1-sm(REL[shot]-16,REL[shot]-3,f))      # he lowers it onto the battery
def grip(shot):      # both hands on the two arms of the wire
    def h(f,Sm):
        o=sm(REL[shot]-2,REL[shot]+7,f); w=1-sm(REL[shot]+16,REL[shot]+42,f); z=ZN(shot)-.02+low(shot,f); R={s:(np.array([-.030-.13*o,k*(WX+.020+.10*o),z]),(.90,-k*.12,.10),(.15,-k,0),w) for s,k in(('l',1),('r',-1))}
        if shot=='P' and f>REL['P']+30:      # pokes the near arm with a finger
            v=sm(POKE-22,POKE-5,f)*(1-sm(POKE+16,POKE+38,f)); p=sm(POKE-5,POKE+3,f); R['r']=(np.array([-.13+.10*p,-WX-.035,z-.02]),(.97,.16,-.05),(0,.35,-.94),v)
        return R
    return h
def steady(f,Sm): w=1-sm(26,50,f); o=sm(14,26,f); return {s:(np.array([.03+.10*o,k*(RB+.018+.05*o),ZB+HM+.12]),(-.96,0,.0),(0,-k,0),w) for s,k in(('l',-1),('r',1))}
f0=lambda f,x,y:(0.,UP)
yw=lambda K_,a:(lambda f:(K_(f)[0]+a,)+tuple(K_(f)[1:]))      # the clips look 35 degrees aside: turn the head back
bob=lambda s,**q:dict(dict(clip='shrug2',start=lambda i:12+max(0,i)*.28,x=XB,y=0,stand=(XB,0),aim=0,floor=f0,neck=.4,curl=(26,40,26),hold=grip(s)),**q)
luna=lambda **q:dict(dict(clip='scare2',start=lambda i:150+max(0,i)*.25,x=XL,y=.03,stand=(XL,.03),aim=180,floor=f0,neck=.4),**q)
TAKES=dict(
 P=dict(N=NS['P'],cast=dict(Bob=bob('P',lift=lambda f:-9+5*sm(140,158,f),keys=lambda f:(-50*sm(134,152,f),-3+5*sm(130,146,f),0)),Luna=luna(keys=lambda f:(56*sm(85,145,f),-9+4*sm(130,150,f),0)))),
 M=dict(N=NS['M'],cast=dict(Bob=bob('M',lift=lambda f:-9+15*sm(REL['M']+14,REL['M']+34,f)-4*sm(150,180,f),keys=lambda f:(-48*sm(196,214,f),-3+5*sm(80,110,f),0)),Luna=luna(x=.56,stand=(.56,.03),hold=steady,lift=lambda f:-17*(1-sm(26,50,f))+5*sm(REL['M']+10,REL['M']+34,f),keys=lambda f:(60*sm(85,145,f),-12+6*sm(26,50,f),0)))))
for T_ in TAKES.values():
    for c in T_['cast'].values(): c['keys']=yw(c['keys'],33)
bn=((-1.2,-6.4,4.2),(0,-.2,1.4),300)
SHOTS={s:dict(N=NS[s],who=['Bob','Luna'],bounce=bn) for s in TAKES}
def set_(G):
    K=Kit(G); shot=G['shot']; K.park(); TT=range(K.F0,K.F0+K.T); wx=K.wood('dstand',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); cu=K.mat('copper',(.88,.40,.21),rough=.13,metal=1); nk=K.mat('nickel',(.78,.77,.75),rough=.10,metal=1); st=K.mat('steel',(.75,.75,.77),rough=.2,metal=1); bk=K.mat('cellblack',(.025,.025,.03),rough=.35,coat=.4); go=K.mat('cellgold',(.80,.52,.16),rough=.25,metal=1); rd=K.mat('mred',(.78,.04,.03),rough=.3,coat=.4); bu=K.mat('mblue',(.03,.14,.60),rough=.3,coat=.4)
    K.box('blockm',(.52,.52,ZB-.05),(0,0,(ZB-.05)/2),wx,.03); K.box('blockt',(.44,.44,.05),(0,0,ZB-.025),K.wood('stand',(.45,.27,.13),(.70,.48,.27),axis=2,rough=.5),.012); zz,zn=z0(shot),ZN(shot)
    if shot=='M':
        for nm,m,a,b in(('lo',bu,0,HM/2),('hi',rd,HM/2,HM)): K.lathe(f'mag{nm}',tight([(0,a),(RM-.004,a),(RM,a+.004),(RM,b-.004),(RM-.004,b),(0,b)],mn=.03),nk,(0,0,ZB),72); K.lathe(f'band{nm}',[(RM+.0005,a+.006),(RM+.0012,a+.007),(RM+.0012,b-.007),(RM+.0005,b-.006)],m,(0,0,ZB),72)
    K.lathe('cell',tight([(0,0),(RB-.014,0),(RB,.008),(RB,HB*.66)],mn=.03),bk,(0,0,zz),72); K.lathe('cellt',tight([(RB,HB*.66),(RB,HB-.011),(RB-.011,HB),(.047,HB),(.041,HB)],mn=.03),go,(0,0,zz),72); K.lathe('nub',[(.044,HB-.001),(.036,HB+.014),(.028,HB+.019),(.008,HB+.018),(0,HB+.017)],st,(0,0,zz),40)
    q_=zn-zz; zb=zz-HM*.5; h=curve([(0,0,zn+RW),(.020,0,zn+RW+.006),(.055,0,zn+.072),(.124,0,zn+.121),(.205,0,zn+.088),(WX-.006,0,zn-.03),(WX,0,zn-.18),(WX-.02,0,zn-.32),(.195,0,zb+.02),(RM+RW+.014,0,zb)],70,9); h[0]=(0,0,zn+RW); q=np.linspace(0,.75,12)[1:]; arc=np.stack([(RM+RW+.001)*np.cos(q),(RM+RW+.001)*np.sin(q),np.full(11,zb)],1); H=np.concatenate([h,arc]); P=np.concatenate([(H*[-1,-1,1])[::-1],H[1:]]); o=K.tube('wire',P,RW,cu,10)
    for f in TT: a,w=turn(shot,f); k=min(1,abs(w)/20)*.012; o.location=(0,0,low(shot,f)); o.rotation_euler=(k*math.cos(a*.73),k*math.sin(a*.73),a+math.pi/2); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
def faces(G,shot):
    face,b=G['face'],G['blink']; w=lambda *a:list(a); N=NS[shot]; r=REL[shot]
    if shot=='P':
        face('Bob',dict(mouthPress=w((1,.5),(r,.6),(r+10,.1)),mouthSmile=w((r,.1),(r+10,.6),(60,.3),(84,.1),(104,.4),(124,.0)),browInnerUp=w((r,.2),(r+10,.7),(70,.1),(136,.2),(150,1.),(N,1.)),browDown=w((62,.0),(80,.6),(96,.4),(126,.5),(138,.0)),jawOpen=w((134,.0),(148,.4),(N,.25)),eyeBlink=b([20,56,88,120,146]))); face('Luna',dict(mouthSmile=w((1,.3),(90,.5),(130,.9),(N,.9)),browInnerUp=w((60,.1),(120,.6)),eyeBlink=b([30,74,116,156])))
    else:
        face('Bob',dict(mouthPress=w((1,.5),(r,.6),(r+8,.0)),browInnerUp=w((r,.2),(r+14,1.),(140,.6),(N,.8)),eyeWide=w((r,.1),(r+14,1.),(130,.6),(196,.5),(N,.4)),jawOpen=w((r+2,.0),(r+18,.6),(120,.35),(170,.25),(210,.45),(N,.35)),mouthSmile=w((r+14,.1),(110,.8),(160,1.),(N,1.)),eyeBlink=b([24,58,104,148,190,226]))); face('Luna',dict(mouthSmile=w((1,.5),(r,.5),(r+20,1.),(N,1.)),browInnerUp=w((r,.1),(r+14,.9),(N,.5)),eyeWide=w((r,.0),(r+14,.6),(130,.2)),jawOpen=w((r+4,.0),(r+20,.35),(N,.2)),eyeBlink=b([18,50,96,140,184,232])))
if __name__=='__main__': print('amps %.1f'%(VB/RO),[(f,'%.1f deg/frame'%(math.degrees(-turn('M',f)[1])/30/SLOW)) for f in(62,70,80,100,150,250)],'nub',ZN('M'))
