"""Ep 125: Bob pushes a plain roller up two rising rails, and it rolls back into his hand. Then a double cone (two funnels put together): he only lets it go, and it rolls up all by itself to Luna, because the rails also spread apart and its middle sinks between them.
Scenes: B (roller), L (double cone). Units: people 1.7 tall; z 0 = floor. s runs along the rails, uphill, in metres."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,idle,smooth as sm,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; UP=np.array([0,0,1.]); NS=dict(B=185,L=250); MB=.3; TZ=.80; RZ=math.radians(200); CX,CY=.0,-.01      # table; rails point to camera-left and a little to the front; middle of the rig
S0,S1=-.290,.290; Z0,TA,TB,W0=.040,.075,.215,.021; RC,HC=.076,.168; RR,RL=.045,.0065; XS,XE=-.245,.240      # ends of the rails; height, rise and spread per metre; half gap at the low end; cone radius and half length; roller and rail radius; where things start and stop
U=np.array([math.cos(RZ),math.sin(RZ),0.]); A=np.array([-math.sin(RZ),math.cos(RZ),0.])      # uphill; along the axis
hr=lambda s:Z0+TA*(s-S0); wr=lambda s:W0+TB*(s-S0); rc=lambda s:RC*(1-wr(s)/HC)      # top of the rails, half gap, cone radius where it touches
zc=lambda s:hr(s)+rc(s)*math.sqrt(1+(RC/HC)**2)*math.cos(math.atan(RC/HC))+.0005      # height of the cone's axis
zr=lambda s:hr(s)+RR
G0=44; G1=58; V0=.57; REL=52      # roller: pushed from G0 to G1, then free; cone: let go at REL
def solve(shot):
    s,th,v=XS,0.,0.; O=[]; HIT=None; sub=200; dt=1/30/sub
    for f in range(-39,NS[shot]+6):
        O.append((s,th))
        for q in range(sub):
            if shot=='B':
                if f<G0 or HIT: continue
                if f<G1: v=V0*sm(G0,G1,f+q/sub)
                else: v+=(-2/3*9.8*TA-.02*(1 if v>0 else -1))*dt
                s+=v*dt; th+=v*dt/RR
                if s<XS and v<0: s=XS; v=0.; HIT=f
            else:
                if f<REL or HIT: continue
                r=rc(s); k=1+.3*RC**2/r**2; e=1e-4; dz=(zc(s+e)-zc(s-e))/2/e; dk=(.3*RC**2/rc(s+e)**2-.3*RC**2/rc(s-e)**2)/2/e; v+=(-9.8*dz-.5*dk*v*v-.0025*9.8*(1 if v>0 else 0))/k*dt; s+=v*dt; th+=v*dt/r
                if s>XE: s=XE; v=0.; HIT=f
    return O,HIT
SO={q:solve(q) for q in NS}; at_=lambda shot,f:SO[shot][0][int(min(max(0,f+39),len(SO[shot][0])-1))]; HIT={q:SO[q][1] for q in NS}
def mid(shot,f): s=at_(shot,f)[0]; return np.array([CX,CY,TZ+(zr(s) if shot=='B' else zc(s))])+U*s      # middle of the roller or cone
def bob_h(shot):
    def h(f,Sm):
        if shot=='B':
            s,_=at_('B',f); g=f if f<G1 else G1; c=mid('B',f) if f<G1 else mid('B',G1)+(mid('B',HIT['B'])-mid('B',G1))*sm(G1+6,HIT['B']-6,f); back=.0 if f<G1 else .05*sm(G1,G1+10,f)*(1-sm(HIT['B']-14,HIT['B']-1,f)); u=sm(8,30,f); o=c-U*(RR+.022+back+.10*(1-u))+[0,0,.014+.06*(1-u)]; return {'l':(o,tuple(-A*.96*(-1 if A[1]<0 else 1)+[0,0,.10]),tuple(U),u)}
        c=mid('L',min(f,REL)); u=1-sm(REL-4,REL+12,f); w=1-sm(REL+6,REL+34,f); return {'l':(c-U*(RC*.93+.030+.05*(1-u))+[0,.02,.030+.05*(1-u)],(-.10,-.93,-.20),tuple(U*.90-[0,0,.35]),w),'r':(c+U*(.030+.02*(1-u))+[0,.045,RC+.020+.10*(1-u)],(-.30,-.92,-.22),(.10,-.20,-.97),w)}
    return h
def luna_h(f,Sm):
    H_=HIT['L']; c=mid('L',H_); u=sm(H_-34,H_-8,f); return {'r':(c+U*(RC*.93+.026+.06*(1-sm(H_-10,H_,f)))+[0,.01,.022],(.20,-.95,.05),tuple(-U),u),'l':(c+[-U[0]*.02,.05,RC+.022+.10*(1-sm(H_-2,H_+12,f))],(.10,-.95,-.22),(0,-.20,-.97),sm(H_-20,H_+4,f))}
f0=lambda f,x,y:(0.,UP)
yw=lambda K_,a:(lambda f:(K_(f)[0]+a,)+tuple(K_(f)[1:]))      # the clips look 35 degrees aside: turn the head back
trip=lambda shot,f:(at_(shot,f)[0]-XS)/(XE-XS)      # 0 at the low end, 1 at the top: eyes follow
bob=lambda **q:dict(dict(clip='shrug2',start=lambda i:12+max(0,i)*.25,floor=f0,neck=.4,curl=(16,20,14),x=.27,y=.345,stand=(.27,.345),aim=-104),**q)
luna=lambda **q:dict(dict(clip='scare2',start=idle(.22),floor=f0,neck=.4,curl=(16,20,14),x=-.35,y=.315,stand=(-.35,.315),aim=-74),**q)
TAKES=dict(
 B=dict(N=NS['B'],cast=dict(Bob=bob(hold=bob_h('B'),lift=-7,keys=lambda f:(2-22*trip('B',f)+14*sm(HIT['B']+14,HIT['B']+28,f),-11+7*sm(60,100,f)+8*trip('B',f)+14*sm(HIT['B']+14,HIT['B']+30,f),0)),Luna=luna(lift=0,keys=lambda f:(60*sm(85,145,f)+16-14*trip('B',f),-10-4*trip('B',f)+8*sm(HIT['B']+10,HIT['B']+26,f),0)))),
 L=dict(N=NS['L'],cast=dict(Bob=bob(hold=bob_h('L'),lift=-7,keys=lambda f:(2-24*trip('L',f),-11+7*sm(60,100,f)+12*trip('L',f),0)),Luna=luna(hold=luna_h,lift=lambda f:-7*sm(HIT['L']-34,HIT['L']-8,f),keys=lambda f:(60*sm(85,145,f)+16-16*trip('L',f)-6*sm(HIT['L']+16,HIT['L']+30,f),-10-6*trip('L',f)+14*sm(HIT['L']+14,HIT['L']+30,f),0)))))
for T_ in TAKES.values():
    for c in T_['cast'].values(): c['keys']=yw(c['keys'],33)
bn=((-1.2,-6.4,4.2),(0,-.2,1.5),300)
SHOTS={s:dict(N=NS[s],who=['Bob','Luna'],bounce=bn) for s in TAKES}
def set_(G):
    from mathutils import Matrix as M
    K=Kit(G); shot=G['shot']; K.park(); TT=range(K.F0,K.F0+K.T); co=[K.mat('conea',(.80,.10,.04),rough=.25,coat=.5),K.mat('coneb',(.94,.82,.55),rough=.3,coat=.4)]; ws=K.wood('stick',(.62,.42,.22),(.82,.62,.38),axis=0,rough=.42); wr_=K.wood('rollw',(.45,.27,.13),(.66,.43,.24),axis=1,rough=.45); bl=[K.mat('blka',(.05,.24,.60),rough=.4,coat=.3),K.mat('blkb',(.92,.62,.06),rough=.4,coat=.3)]; br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1)
    rig=K.bpy.data.objects.new('rig',None); K.col.objects.link(rig); rig.location=(CX,CY,TZ); rig.rotation_euler=(0,0,RZ); had=set(K.bpy.data.objects)
    for d in(-1,1):
        P=[(s,d*wr(s),hr(s)-RL) for s in np.linspace(S0-.012,S1+.012,24)]; K.tube(f'rail{d}',P,RL,ws,16)
        for i,s in enumerate((S0+.012,S1-.012)): z=hr(s)-2*RL-.0004; K.box(f'blk{d}{i}',(.034,.034,z),(s,d*(wr(s)+.006*(1-i)),z/2),bl[i],.003)
    B=[]
    if shot=='B': o=K.cyl('roller',RR,2*HC,(0,0,0),wr_,bev=.004); o.data.transform(M.Rotation(math.pi/2,4,'X')); B.append(o); [B.append(o) for o in [K.box(f'mk{d}',(.012,.004,RR*1.3),(0,d*(HC+.001),RR*.25),co[0],.001) for d in(-1,1)]]; [o.data.transform(M.Translation(o.location)) for o in B[1:]]
    else:
        for q in range(8):
            aa=np.linspace(q*math.pi/4,(q+1)*math.pi/4,13); R_=tight([(0,-HC),(.004,-HC+.0015),(RC-.004,-.006),(RC,-.0015),(RC,.0015),(RC-.004,.006),(.004,HC-.0015),(0,HC)],mn=.0008); m=len(R_); V=[(r*math.cos(t),y,r*math.sin(t)) for r,y in R_ for t in aa]; B.append(K.mesh(f'cone{q}',V,[(13*i+j,13*(i+1)+j,13*(i+1)+j+1,13*i+j+1) for i in range(m-1) for j in range(12)],co[q%2],True))
        for d in(-1,1): o=K.cyl(f'tip{d}',.007,.022,(0,0,0),br,bev=.0015); o.data.transform(M.Translation((0,d*(HC-.003),0))@M.Rotation(math.pi/2,4,'X')); B.append(o)
    for f in TT:
        s,th=at_(shot,f); z=zr(s) if shot=='B' else zc(s)
        for o in B: o.location=(s,0,z); o.rotation_euler=(0,th,0); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
    for o in set(K.bpy.data.objects)-had: o.parent=rig
    tp=K.wood('tablew',(.40,.22,.10),(.62,.40,.21),axis=0,rough=.5); tl=K.wood('tablel',(.40,.22,.10),(.62,.40,.21),axis=2,rough=.5)
    K.box('tab',(1.00,.54,.04),(0,-.05,TZ-.0203),tp,.006); K.box('apron',(.90,.02,.07),(0,-.28,TZ-.075),tp,.003); [K.box(f'leg{sx}{sy}',(.05,.05,TZ-.04),(sx*.45,-.05+sy*.22,(TZ-.04)/2),tl,.006) for sx in(-1,1) for sy in(-1,1)]
def faces(G,shot):
    face,b=G['face'],G['blink']; w=lambda *a:list(a); N=NS[shot]; H_=HIT[shot]
    if shot=='B':
        face('Bob',dict(mouthSmile=w((1,.5),(G1,.6),(G1+24,.4),(H_-10,.0)),mouthPress=w((G0-14,.0),(G0,.7),(G1+4,.0)),browInnerUp=w((G1,.1),(G1+40,.6),(H_+14,1.),(N,.9)),mouthFrown=w((H_-10,.0),(H_+14,.8),(N,.8)),eyeWide=w((G1+20,.0),(H_-6,.6),(H_+20,.1)),eyeBlink=b([18,G1+10,H_+3,H_+38]))); face('Luna',dict(mouthSmile=w((1,.4),(H_,.5),(H_+20,.9),(N,.9)),browInnerUp=w((1,.2),(H_,.5),(N,.4)),eyeBlink=b([26,G1+22,H_+10,H_+46])))
    else:
        face('Bob',dict(browInnerUp=w((1,.5),(REL+14,.6),(REL+36,1.),(N,1.)),eyeWide=w((REL+6,.0),(REL+24,1.),(H_+20,.8),(N,.4)),jawOpen=w((REL+12,.0),(REL+32,.55),(H_+10,.6),(H_+40,.25)),mouthSmile=w((H_,.0),(H_+34,.8),(N,1.)),eyeBlink=b([20,REL+4,REL+52,H_+16,H_+50]))); face('Luna',dict(mouthSmile=w((1,.5),(REL,.6),(H_,.8),(H_+14,1.),(N,1.)),browInnerUp=w((REL,.2),(H_,.7),(N,.5)),jawOpen=w((H_-4,.0),(H_+8,.4),(H_+36,.15)),eyeWide=w((H_-10,.1),(H_+6,.5),(N,.1)),eyeBlink=b([28,REL+30,H_+22,H_+56])))
if __name__=='__main__':
    print('rails rise %.0f mm, cone middle sinks %.1f mm'%(1000*(hr(XE)-hr(XS)),1000*(zc(XS)-zc(XE))),HIT,'roller highest',round(max(o[0] for o in SO['B'][0]),3),'cone belly clears the table by',round(min(zc(s)-RC for s in(XS,0,XE)),4)); print([(f,np.round(at_('L',f),2).tolist()) for f in range(50,160,12)],mid('L',0).round(2),mid('L',200).round(2))
