"""Ep 121: Bob lets a big yo-yo go: it has to spin to fall, so nearly all the energy goes into the spin, and at the end of the string the spin winds it up again, but not quite as high. Luna gives a small tug at the bottom, and it comes all the way back to her hand.
Scenes: B (Bob), L (Luna). The yo-yo is worked out at 1 = 4 cm and made larger by Q. Units: people 1.7 tall; z 0 = floor."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,idle,smooth as sm,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; UP=np.array([0,0,1.]); NS=dict(B=250,L=215); REL=dict(B=46,L=40); SLOW=4.; RD,RA=.66,.12; L_,S0=3.35,.88; G_=245.; RZ=math.radians(34); LOSS=.88; Q=.18      # let go; time slowed; disc and axle radius; string, part already out; the jerk at the end keeps this share of the spin; size factor
KK=.46*RD**2; QQ=KK/RA**2; SHARE=QQ/(1+QQ)      # turning radius squared (body slightly thinner at the rim); share of the energy that is spin
def solve(shot):
    """centre offset across the string in axle radii (signed), drop, angle; per frame"""
    s,v,th,ph,mode=S0,0.,0.,0.,0; O=[]; TURN=[]; TOPS=[]; sub=200; dt=1/30/SLOW/sub; a=G_/(1+QQ); sg=dr=1.
    for f in range(-39,NS[shot]+6):
        O.append((sg*(math.cos(ph) if mode==1 else (1. if mode==0 else -1.)),s+(RA*math.sin(ph) if mode==1 else 0),th))
        if f<REL[shot] or mode==3: continue
        for _ in range(sub):
            if mode==0:
                v+=(a-.006*v*v)*dt; s+=v*dt; th+=dr*v/RA*dt
                if s>=L_: s=L_; mode=1; ph=0.; v*=LOSS**.5; TURN.append(f)
            elif mode==1:
                ph+=v/RA*dt; th+=dr*v/RA*dt
                if ph>=math.pi: mode=2; v=v*LOSS**.5 if shot=='B' else math.sqrt(2*a*(L_-S0))*1.06
            elif mode==2:
                v-=(a+.006*v*v)*dt; s-=v*dt; th+=dr*v/RA*dt
                if shot=='L' and s<=S0: s=S0; v=0.; mode=3; TOPS.append((f,s)); break
                if v<=0: mode=0; v=0.; TOPS.append((f,s)); sg=-sg; dr=-dr
    return O,TURN,TOPS
SO={s:solve(s) for s in NS}; p_=lambda shot,f:SO[shot][0][int(min(max(0,f+39),len(SO[shot][0])-1))]; TN={s:SO[s][1][0] for s in NS}; TP={s:SO[s][2][0][0] for s in NS}      # first turn at the bottom, first top
HX,HY=dict(B=-.34,L=.30),.0; HZ=dict(B=1.34,L=1.27)
def tug(shot,f): return .060*sm(TN['L']-4,TN['L']+3,f)*(1-sm(TN['L']+8,TN['L']+26,f)) if shot=='L' else 0.
def top(shot,f): return np.array([HX[shot],HY,HZ[shot]+tug(shot,f)])      # upper end of the string, under his or her fingers
def yo(shot,f): c,s,_=p_(shot,f); return top(shot,f)+Q*np.array([math.cos(RZ)*RA*c,math.sin(RZ)*RA*c,-s])
def hands(shot):
    R=REL[shot]
    def h(f,Sm):
        t=top(shot,f); o={'r':(t+[-.012,.072,.024],(.16,-.98,-.10),(0,-.08,-1.),1.)}; c=yo(shot,f) if f<R+1 or shot=='L' and f>TP['L']-40 else yo(shot,R); u=1-sm(R-7,R+14,f); w=sm(TP['L']-26,TP['L']-3,f) if shot=='L' else 0.; k=max(u,w); base=yo(shot,R)
        o['l']=(base+[.030+.13*(1-k),.030+.02*(1-k),-RD*Q-.016-.11*(1-k)],(-.72,-.68,.05),(-.05,-.05,1.),max(1-sm(R-2,R+20,f),sm(TP['L']-34,TP['L']-14,f) if shot=='L' else 0.)); return o
    return h
f0=lambda f,x,y:(0.,UP)
yw=lambda K_,a:(lambda f:(K_(f)[0]+a,)+tuple(K_(f)[1:]))      # the clips look 35 degrees aside: turn the head back
bob=lambda **q:dict(dict(clip='shrug2',start=lambda i:12+max(0,i)*.25,floor=f0,neck=.4,curl=(16,20,14),x=-.30,y=.36,stand=(-.30,.36)),**q)
luna=lambda **q:dict(dict(clip='scare2',start=idle(.23),floor=f0,neck=.4,curl=(16,20,14),x=.34,y=.36,stand=(.34,.36)),**q)
fall=lambda shot,f:(p_(shot,f)[1]-S0)/(L_-S0)      # 0 at the top, 1 at the bottom: eyes follow the yo-yo
TAKES=dict(
 B=dict(N=NS['B'],cast=dict(Bob=bob(aim=-90,hold=hands('B'),lift=lambda f:-3,keys=lambda f:(-2+30*sm(226,242,f),-6-4*fall('B',f)+8*sm(60,100,f)+10*sm(226,242,f),0)),Luna=luna(aim=-118,lift=0,keys=lambda f:(60*sm(85,145,f)+6,-4-10*fall('B',f),0)))),
 L=dict(N=NS['L'],cast=dict(Luna=luna(aim=-92,hold=hands('L'),lift=lambda f:-3,keys=lambda f:(60*sm(85,145,f)-26*sm(TP['L']+6,TP['L']+22,f),-4-14*fall('L',f)+4*sm(TP['L']+6,TP['L']+22,f),0)),Bob=bob(aim=-62,keys=lambda f:(0,-4-2*fall('L',f)+8*sm(60,100,f)+6*sm(TP['L'],TP['L']+20,f),0)))))
for T_ in TAKES.values():
    for c in T_['cast'].values(): c['keys']=yw(c['keys'],33)
bn=((-1.2,-6.4,4.2),(0,-.2,1.5),300)
SHOTS={s:dict(N=NS[s],who=['Bob','Luna'],bounce=bn) for s in TAKES}
def set_(G):
    from mathutils import Matrix as M
    K=Kit(G); shot=G['shot']; K.park(); TT=range(K.F0,K.F0+K.T); root=K.bpy.data.objects.new('yroot',None); K.col.objects.link(root); root.scale=(Q,Q,Q); had=set(K.bpy.data.objects); rd=K.mat('yored',(.74,.04,.03),rough=.22,coat=.6); cr=K.mat('cream',(.90,.84,.68),rough=.35,coat=.3); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); st=K.mat('steel',(.74,.74,.76),rough=.2,metal=1); sg=K.mat('string',(.92,.90,.84),rough=.85,bump=(60.,.3))
    e=np.array([math.cos(RZ),math.sin(RZ),0.]); B=[]
    def add(o,m): o.data.transform(m); B.append(o); return o
    for d in(-1,1):      # two halves
        prof=tight([(0,.07),(RD-.05,.085),(RD,.13),(RD,.26),(RD-.06,.33),(RD-.16,.355),(RD-.22,.33),(.20,.33),(.17,.36),(0,.37)]); o=K.lathe(f'half{d}',prof,rd,(0,0,0),128); add(o,M.Rotation(-d*math.pi/2,4,'X'))
        o=K.cyl(f'capy{d}',.13,.03,(0,0,0),br); add(o,M.Translation((0,d*.378,0))@M.Rotation(math.pi/2,4,'X'))
        for i in range(5):      # cream petals: the spin can be seen
            a=2*math.pi*i/5; o=K.cyl(f'pet{d}{i}',.085,.02,(0,0,0),cr,bev=.006); add(o,M.Rotation(a,4,'Y')@M.Translation((.31,d*.336,0))@M.Rotation(math.pi/2,4,'X'))
        o=K.box(f'bar{d}',(.10,.02,.05),(0,0,0),cr,.005); add(o,M.Translation((RD-.105,d*.352,0)))
    o=K.cyl('axle',RA,.17,(0,0,0),sg,bev=.004); add(o,M.Rotation(math.pi/2,4,'X'))
    for f in TT:
        c,s,th=p_(shot,f); root.location=tuple(top(shot,f)); root.keyframe_insert('location',frame=f)
        for o in B: o.location=tuple(e*RA*c-np.array([0,0,s])); o.rotation_euler=(0,th,RZ); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
    K.tube('string',np.array([[(0,0,-p_(shot,f)[1]*t) for t in np.linspace(0,1,8)] for f in TT]),.020,sg,8)
    lp=[(.085*math.cos(a),.02*math.sin(a),.065+.085*math.sin(a)) for a in np.linspace(0,2*math.pi,25)]; K.tube('loop',lp,.018,sg,8)
    for o in set(K.bpy.data.objects)-had:
        if o.parent is None: o.parent=root
def faces(G,shot):
    face,b=G['face'],G['blink']; w=lambda *a:list(a); N=NS[shot]; R,t,u=REL[shot],TN[shot],TP[shot]
    if shot=='B':
        face('Bob',dict(mouthSmile=w((1,.6),(R,.6),(t,.4),(t+26,.9),(u-8,.5),(u+20,.0)),browInnerUp=w((R,.2),(t+10,.7),(u+14,1.),(N,1.)),eyeWide=w((R,.1),(t+8,.9),(u,.3)),jawOpen=w((t,.0),(t+14,.4),(u-6,.1),(u+12,.35),(N,.2)),mouthFrown=w((u,.0),(u+26,.8),(N,.8)),eyeBlink=b([20,R+24,t-6,t+34,u+8,u+44]))); face('Luna',dict(mouthSmile=w((1,.4),(t+30,.8),(u+20,.5),(N,.7)),browInnerUp=w((R,.2),(t+10,.6),(N,.4)),eyeWide=w((t,.0),(t+10,.6),(t+50,.1)),eyeBlink=b([28,R+34,t+4,t+44,u+20,u+56])))
    else:
        face('Luna',dict(mouthSmile=w((1,.5),(R,.4),(t,.3),(t+30,.8),(u,.9),(u+10,1.),(N,1.)),mouthPress=w((R+20,.0),(t-4,.6),(t+14,.0)),browInnerUp=w((R,.2),(t+20,.6),(u+6,.8),(N,.5)),eyeWide=w((t,.0),(t+14,.5),(u+6,.5),(N,.2)),jawOpen=w((u-4,.0),(u+6,.45),(u+40,.2)),eyeBlink=b([18,R+22,t+22,u+14,u+46]))); face('Bob',dict(mouthSmile=w((1,.0),(t+10,.1),(u,.6),(u+14,1.),(N,1.)),browInnerUp=w((1,.5),(t+10,1.),(u+10,1.),(N,.7)),eyeWide=w((t,.1),(t+14,1.),(u+20,.6),(N,.3)),jawOpen=w((t+2,.0),(t+18,.5),(u-10,.3),(u+8,.7),(N,.3)),eyeBlink=b([24,R+30,t+30,u+18,u+52])))
if __name__=='__main__': print('spin share %.3f'%SHARE,{s:(REL[s],SO[s][1],SO[s][2]) for s in NS},'lowest edge',[round(top(s,0)[2]-Q*(L_+RA+RD),2) for s in NS]); print([(f,round(p_('B',f)[1],2),round(p_('L',f)[1],2)) for f in range(1,250,20)])
