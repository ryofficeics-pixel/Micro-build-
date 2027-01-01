"""Ep 109: Bob pulls on a suction cup with all his strength: it does not let go, the whole table comes up. Luna lifts its edge with one finger: pop.
Scenes: P (Bob pulls), F (the finger). Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; UP=np.array([0,0,1.]); NS=dict(P=150,F=190); Q=.20; TZ=.78; REL=70; BH=.165      # size factor of the cup; table; edge lifted; bar over the middle of the cup
def cup(q,n=26):
    """section of a cup stuck to a ceiling at z = 0, mouth up: q 0 = pressed flat, 1 = open bell. Inner then outer side, (radius, height)"""
    R=.70-.10*q; H=.045+.36*q; u=np.linspace(0,1,n); zi=-H*(1-u**2.4); ri=R*u; th=.085*(1-u)**.8+.014; ro=ri+th*.55*u; zo=zi-th*(1-.35*u); zo[-1]=-.006; ro[-1]=R+.012; return ri,zi,ro,zo
def pull(shot,f): return sm(22,50,f)*(1-sm(116,124,f))+.10*math.sin(f*.9)*sm(40,54,f)*(1-sm(108,116,f)) if shot=='P' else 1.+.06*math.sin(f*.9)*(f<REL)
def lift_(shot,f): return .115*sm(62,86,f)*(1-sm(112,119,f))+.006*math.sin(f*.8)*sm(66,86,f)*(1-sm(106,113,f)) if shot=='P' else 0.      # the table
def tilt(shot,f): return math.radians(1.6)*math.sin((f-62)*.16)*sm(62,80,f)*(1-sm(104,112,f)) if shot=='P' else 0.
def open_(shot,f):
    if shot=='P' or f<REL: return .12+.26*pull(shot,f)
    return .38+.62*(1-math.exp(-(f-REL)/1.3)*math.cos((f-REL)*.9))
def free(shot,f): u=max(0,f-REL) if shot=='F' else 0; return .25*(1-math.exp(-u/3.6)*(1+.15*math.sin(u*.4)))-.10*sm(22,60,u)      # the cup flies up with his hands
def edge(shot,f): return .11*sm(58,REL,f)*(1-sm(REL,REL+3,f)) if shot=='F' else 0.
mid_=lambda q:-cup(q)[3][0]*Q      # height of the middle of the cup
def bar(shot,f): return np.array([0.,.45*free(shot,f),TZ+mid_(open_(shot,f))+BH+lift_(shot,f)+free(shot,f)])
def grip(f,Sm,shot): b=bar(shot,f); return {s:(b+[k*.075,.030,.020],(-k*.12,-.95,-.25),(0,-.25,-.97),1.) for s,k in(('l',1),('r',-1))}
EP=np.array([.136,-.010,TZ+.008])      # the edge she lifts
def finger(f,Sm):      # down to the edge, a small lift, then away
    u=sm(18,54,f)*(1-sm(REL+5,REL+30,f)); p=EP+[.085,.055,.085+edge('F',f)*.6+.10*sm(REL+1,REL+12,f)+.16*(1-sm(18,52,f))]; d=EP-(EP+[.085,.055,.070]); return {'r':(p,tuple(d/np.linalg.norm(d)),(-.35,-.25,-.90),u)}
f0=lambda f,x,y:(0.,UP)
yw=lambda K_,a:(lambda f:(K_(f)[0]+a,)+tuple(K_(f)[1:]))      # the clips look 35 degrees aside: turn the head back
bob=lambda **q:dict(dict(clip='shrug2',start=lambda i:12+max(0,i)*.26,floor=f0,neck=.4,x=0,y=.36,stand=(0,.36),aim=-90,curl=(58,70,40)),**q)
luna=lambda **q:dict(dict(clip='scare2',start=lambda i:150+max(0,i)*.23,floor=f0,neck=.4,curl=(12,16,10)),**q)
TAKES=dict(
 P=dict(N=NS['P'],cast=dict(Bob=bob(hold=lambda f,Sm:grip(f,Sm,'P'),lift=lambda f:-9*(1-sm(56,86,f))+2*sm(62,90,f)-6*sm(112,120,f),keys=lambda f:(2+1.5*math.sin(f*.8)*sm(50,64,f)*(1-sm(108,116,f)),-10+4*sm(60,100,f)+10*sm(60,84,f)-8*sm(112,122,f),0)),Luna=luna(x=.64,y=.26,stand=(.64,.26),aim=-130,lift=0,keys=lambda f:(60*sm(85,145,f),-6-4*sm(70,90,f)+6*sm(120,140,f),0)))),
 F=dict(N=NS['F'],cast=dict(Bob=bob(hold=lambda f,Sm:grip(f,Sm,'F'),start=lambda i:12+max(0,i)*.25,lift=lambda f:-7+17*(sm(REL,REL+6,f)-.55*sm(REL+12,REL+40,f)),keys=lambda f:(2+1.5*math.sin(f*.8)*(f<REL)+30*sm(REL+34,REL+52,f),-10+4*sm(60,100,f)+18*sm(REL,REL+6,f)-10*sm(REL+20,REL+44,f),0)),Luna=luna(x=.45,y=.27,stand=(.45,.27),aim=-128,hold=finger,lift=lambda f:-9*sm(18,50,f)*(1-sm(REL+6,REL+32,f)),keys=lambda f:(60*sm(85,145,f)-6*sm(REL+20,REL+40,f),-8-4*sm(20,50,f)+14*sm(REL+4,REL+28,f),0)))))
for T_ in TAKES.values():
    for c in T_['cast'].values(): c['keys']=yw(c['keys'],33)
bn=((-1.2,-6.4,4.2),(0,-.2,1.5),300)
SHOTS={s:dict(N=NS[s],who=['Bob','Luna'],bounce=bn) for s in TAKES}
def set_(G_):
    K=Kit(G_); shot=G_['shot']; K.park(); TT=range(K.F0,K.F0+K.T); E_=lambda n:(lambda e:(K.col.objects.link(e),e)[1])(K.bpy.data.objects.new(n,None)); tr=E_('troot'); cr=E_('croot'); cr.parent=tr
    ru=K.mat('rubber',(.62,.045,.02),rough=.32,coat=.25); st=K.mat('steel',(.75,.75,.77),rough=.2,metal=1); wg=K.wood('gripw',(.30,.16,.07),(.56,.35,.17),axis=0,rough=.4); wd=K.wood('tablew',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); tl=K.wood('tablel',(.45,.27,.13),(.70,.48,.27),axis=2,rough=.5); la=K.mat('lacquer',(.80,.82,.80),rough=.08,coat=.6)
    tb=[K.box('tab',(1.02,.50,.030),(0,0,-.015),la,.008),K.box('tab2',(1.02,.50,.022),(0,0,-.0415),wd,.004),K.box('apron',(.92,.025,.07),(0,-.20,-.088),wd,.004),K.box('apronb',(.92,.025,.07),(0,.20,-.088),wd,.004)]+[K.box(f'leg{sx}{sy}',(.05,.05,TZ-.053),(sx*.45,sy*.20,-.053-(TZ-.053)/2),tl,.006) for sx in(-1,1) for sy in(-1,1)]
    for o in tb: o.parent=tr
    na=120; an=np.linspace(0,2*np.pi,na,endpoint=False); ca,sa=np.cos(an),np.sin(an); side=np.maximum(0,np.cos(an-math.atan2(EP[1],EP[0])))**10; fr=[]
    for f in TT:
        ri,zi,ro,zo=cup(open_(shot,f)); R=np.r_[ri,ro[::-1]]; Z=-np.r_[zi,zo[::-1]]; pe=edge(shot,f); V=[]
        for r_,z in zip(R,Z): V.append(np.c_[Q*r_*ca,Q*r_*sa,Q*z+.0006+pe*side*max(0,(r_-.38)/.3)])
        fr.append(np.concatenate(V))
    k=len(R); o=K.mesh('cup',fr[0],[(i*na+j,i*na+(j+1)%na,(i+1)*na+(j+1)%na,(i+1)*na+j)[::-1] for i in range(k-1) for j in range(na)],ru); K.anim(o,fr); o.parent=cr
    h=E_('hroot'); h.parent=cr; H=[K.lathe('stem',tight([(0,-.004),(.030,-.004),(.030,.014),(.020,.024),(.020,.045),(.026,.050),(.026,.062),(0,.062)]),ru,(0,0,0),48),K.cyl('rod',.011,BH-.055,(0,0,.055+(BH-.055)/2),st,bev=.002),K.cyl('bar',.017,.27,(0,0,BH),wg,(0,math.pi/2,0),bev=.004)]+[K.cyl(f'end{s}',.021,.014,(s*.138,0,BH),st,(0,math.pi/2,0),bev=.003) for s in(-1,1)]
    for o in H: o.parent=h
    for f in TT:
        z=free(shot,f); cr.location=(0,.45*z,z); h.location=(0,0,mid_(open_(shot,f))); tr.location=(0,0,TZ+lift_(shot,f)); tr.rotation_euler=(0,tilt(shot,f),0)
        for o in(cr,h,tr): o.keyframe_insert('location',frame=f)
        tr.keyframe_insert('rotation_euler',frame=f)
def faces(G_,shot):
    face,b=G_['face'],G_['blink']; w=lambda *a:list(a); N=NS[shot]
    if shot=='P':
        face('Bob',dict(mouthSmile=w((1,.5),(24,.4),(40,.0)),mouthPress=w((26,.0),(44,.9),(110,1.),(118,.0)),eyeSquint=w((26,.0),(46,.7),(110,.8),(118,.0)),browDown=w((26,.0),(46,.8),(110,.9),(118,.0)),cheekPuff=w((44,.0),(60,.6),(110,.6),(116,.0)),jawOpen=w((114,.0),(122,.55),(N,.45)),browInnerUp=w((114,.0),(122,1.),(N,1.)),eyeBlink=b([14,38,117,138]))); face('Luna',dict(mouthSmile=w((1,.2),(60,.2),(90,.6),(N,.8)),eyeWide=w((60,.0),(78,.9),(110,.5),(N,.2)),jawOpen=w((62,.0),(80,.4),(112,.2)),browInnerUp=w((50,.1),(78,.9),(N,.4)),eyeBlink=b([20,54,96,130])))
    else:
        face('Bob',dict(mouthPress=w((1,.9),(REL-2,1.),(REL+1,.0)),eyeSquint=w((1,.7),(REL-1,.8),(REL+2,.0)),browDown=w((1,.8),(REL-1,.9),(REL+2,.0)),eyeWide=w((REL,.0),(REL+4,1.),(REL+40,.3)),jawOpen=w((REL,.0),(REL+5,.8),(REL+36,.3),(N,.15)),browInnerUp=w((REL,.0),(REL+4,1.),(N,.6)),mouthSmile=w((REL+30,.0),(REL+60,.8),(N,1.)),eyeBlink=b([22,50,REL+2,REL+34,REL+70,REL+102]))); face('Luna',dict(mouthSmile=w((1,.5),(40,.4),(REL,.4),(REL+20,1.),(N,1.)),browInnerUp=w((20,.3),(60,.6),(REL+20,.5)),eyeWide=w((REL,.0),(REL+4,.6),(REL+24,.1)),jawOpen=w((REL+2,.0),(REL+14,.35),(REL+50,.15)),eyeBlink=b([16,44,REL+1,REL+40,REL+84])))
if __name__=='__main__': print([(f,np.round(bar('P',f),2).tolist(),np.round(bar('F',f),2).tolist()) for f in(1,50,70,74,80,90,115,125,150)]); a=math.pi*(.68*Q*39.37)**2; print('cup',round(a),'square inches,',round(a*14.7),'pounds of air')
