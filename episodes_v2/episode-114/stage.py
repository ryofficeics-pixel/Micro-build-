"""Ep 114: corn starch and water. Bob punches it: hard as a rock. He leaves his fist on it, and slowly it sinks in. Pulled fast, it is stuck; pulled slowly, it comes out.
Scenes: P (punch, then sink), Q (stuck, then slowly out). Units: people 1.7 tall; z 0 = floor; the tub is made ten times as large and shrunk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,tank
BOOKS=[]; DESK_Z=0.; TOP=0.; UP=np.array([0,0,1.]); NS=dict(P=190,Q=175); Q_=.1; TZ=.76; HX,HY,HT=1.95,1.35,1.62; ZS=1.34; SF=TZ+ZS*Q_; HITS=(38,60,82); RS=90; KN=.050; FX_,FY=-.045,-.005      # size factor; table; tub; surface; punches; fist starts to sink; palm over the knuckles; where he hits
TUG=((26,.018),(50,.026)); SL=(92,158)      # two hard tugs; the slow pull
def depth(shot,f):      # knuckles under the surface (m)
    if shot=='P': return .108*(1-math.exp(-max(0,f-RS)/36.))
    d=.108
    for a,h in TUG: d-=h*sm(a,a+4,f)*(1-sm(a+9,a+22,f))
    return d-.092*sm(*SL,f)
def fistz(f):      # height of the knuckles over the surface while he punches
    if f>=HITS[-1]: k=f-HITS[-1]; return .010*math.exp(-k/2.)*abs(math.sin(k*1.2))-depth('P',f)
    z=.0; n=[h for h in HITS if h>=f][0]; i=HITS.index(n); a=1 if i==0 else HITS[i-1]; top=.29
    if f>n-7: return top*(1-((f-(n-7))/7.)**2)
    return top*sm(a+3 if i else -5,a+13 if i else 1,f)+(.010*abs(math.sin((f-a)*1.2))*math.exp(-(f-a)/2.) if i else 0)
def dent(shot,f):      # how far the surface is pressed in (+) or drawn up (-) round the fist
    if shot=='P': return sum(.0065*math.exp(-(f-h)/7.) for h in HITS if f>=h)+.010*sm(RS,RS+14,f)*(1-sm(RS+20,RS+70,f))
    return -sum(.95*h*sm(a,a+4,f)*(1-sm(a+9,a+22,f)) for a,h in TUG)-.014*sm(SL[0],SL[0]+22,f)*(1-.4*sm(SL[1]-20,SL[1]+8,f))
DIR=np.array([.10,-.42,-.90]); DIR/=np.linalg.norm(DIR)
def palm(shot,f): z=SF+(fistz(f) if shot=='P' else -depth('Q',f)); return np.array([FX_,FY,z])-DIR*KN*.9+[0,0,.004]
def bobh(shot):
    def h(f,Sm): return {'r':(palm(shot,f),tuple(DIR),(.62,.74,-.28),1.),'l':((HX*Q_+.014,.035,TZ+.125),(-.20,-.95,-.20),(-.97,.15,-.10),1.)}
    return h
def slow(f,Sm):      # Luna shows him: slowly
    u=sm(56,74,f)*(1-sm(120,140,f)); z=1.05+.10*sm(72,104,f); return {'r':((.30,.02,z),(-.55,-.82,.05),(.05,0,-1.),u)}
pu=lambda f,T_,a=3,b=8:sum(sm(t-a,t,f)*(1-sm(t+2,t+b,f)) for t in T_)
f0=lambda f,x,y:(0.,UP)
yw=lambda K_,a:(lambda f:(K_(f)[0]+a,)+tuple(K_(f)[1:]))      # the clips look 35 degrees aside: turn the head back
bob=lambda **q:dict(dict(clip='shrug2',start=lambda i:12+max(0,i)*.25,floor=f0,neck=.4,curl=dict(l=(14,18,14),r=(78,92,62)),x=.06,y=.33,stand=(.06,.33),aim=-94),**q)
luna=lambda **q:dict(dict(clip='scare2',start=lambda i:150+max(0,i)*.23,floor=f0,neck=.4,curl=(12,16,10),x=.62,y=.27,stand=(.62,.27),aim=-130),**q)
TAKES=dict(
 P=dict(N=NS['P'],cast=dict(Bob=bob(hold=bobh('P'),lift=lambda f:-6-4*pu(f,HITS)-5*sm(RS,RS+70,f),keys=lambda f:(1,-12+4*sm(60,100,f)+9*sm(66,86,f)-4*sm(125,150,f),0)),Luna=luna(lift=0,keys=lambda f:(60*sm(85,145,f),-6+2*sm(40,60,f),0)))),
 Q=dict(N=NS['Q'],cast=dict(Bob=bob(hold=bobh('Q'),lift=lambda f:-11+6*pu(f,[t+3 for t,_ in TUG],4,14)+3*sm(*SL,f),keys=lambda f:(1+34*sm(66,80,f)*(1-sm(98,112,f)),-14+4*sm(60,100,f)+12*sm(66,80,f)*(1-sm(98,112,f))+8*sm(98,112,f)*(1-sm(135,150,f))+4*sm(140,165,f),0)),Luna=luna(hold=slow,lift=lambda f:-2*sm(56,74,f)*(1-sm(120,140,f)),keys=lambda f:(60*sm(85,145,f)+4*sm(66,80,f),-6+6*sm(60,76,f)*(1-sm(104,120,f)),0)))))
for T_ in TAKES.values():
    for c in T_['cast'].values(): c['keys']=yw(c['keys'],33)
bn=((-1.2,-6.4,4.2),(0,-.2,1.5),300)
SHOTS={s:dict(N=NS[s],who=['Bob','Luna'],bounce=bn) for s in TAKES}
def set_(G_):
    K=Kit(G_); shot=G_['shot']; K.park(); TT=range(K.F0,K.F0+K.T); root=K.bpy.data.objects.new('troot',None); K.col.objects.link(root); root.location=(0,0,TZ+.0005); root.scale=(Q_,Q_,Q_)
    goo=K.mat('oobleck',(.50,.83,.66),rough=.22,sss=.5,sssr=(.12,.16,.14),coat=.3); tp=K.wood('tablew',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); tl=K.wood('tablel',(.45,.27,.13),(.70,.48,.27),axis=2,rough=.5)
    tk=tank(K,'tub',HX,HY,HT,wall=.06,floor=.08); tk.parent=root
    nx,ny=190,132; X,Y=np.meshgrid(np.linspace(-HX+.012,HX-.012,nx),np.linspace(-HY+.012,HY-.012,ny),indexing='ij'); g=np.random.default_rng(5); cx,cy=FX_/Q_-.02,FY/Q_-.18; r=np.hypot((X-cx)/1.05,(Y-cy)); an=np.arctan2(Y-cy,X-cx); ph=g.uniform(0,6.28,6); W=sum(.006*np.sin(k[0]*X+k[1]*Y+q) for k,q in zip(g.normal(0,2.2,(6,2)),ph)); crack=np.abs(np.sin(3.5*an+ph[0]+.6*np.sin(5*an+ph[1])+.35*np.sin(9*r)))**18*np.exp(-((r-.75)/.42)**2); fr=[]
    for f in TT:
        d=dent(shot,f)/Q_; H=ZS+W
        if shot=='P':
            fresh=sum(math.exp(-(f-h)/6.) for h in HITS if f>=h); H=H-d*np.exp(-(r/.62)**4)+.18*d*np.exp(-((r-.82)/.16)**2)-.035*fresh*crack
            for h in HITS:      # a small ring runs out and dies at once
                if f>=h: t=f-h; H=H+.018*math.exp(-t/4.)*np.sin(9*r-t*1.5)*np.exp(-((r-.5-.16*t)/.35)**2)
        else:
            H=H-d*np.exp(-(r/.56)**2)*(1+.10*np.cos(3*an+ph[2])); H=H-.030*min(1,abs(d)/.2)*crack
        fr.append(np.stack([X,Y,H],-1).reshape(-1,3))
    ed=[(i,0) for i in range(nx)]+[(nx-1,j) for j in range(1,ny)]+[(i,ny-1) for i in range(nx-2,-1,-1)]+[(0,j) for j in range(ny-2,0,-1)]; ei=[i*ny+j for i,j in ed]; e0=len(fr[0]); m_=len(ei); fr=[np.concatenate([v,np.c_[v[ei][:,:2],np.full(m_,.088)]]) for v in fr]
    o=K.mesh('goo',fr[0],[(i*ny+j,(i+1)*ny+j,(i+1)*ny+j+1,i*ny+j+1) for i in range(nx-1) for j in range(ny-1)]+[(ei[(i+1)%m_],ei[i],e0+i,e0+(i+1)%m_) for i in range(m_)]+[tuple(e0+i for i in range(m_))[::-1]],goo); K.anim(o,fr); o.parent=root
    for p_ in list(o.data.polygons)[(nx-1)*(ny-1):]: p_.use_smooth=False
    K.box('tab',(1.05,.48,.045),(.10,0,TZ-.0225),tp,.006); K.box('apron',(.95,.025,.07),(.10,-.20,TZ-.08),tp,.004); [K.box(f'leg{sx}{sy}',(.05,.05,TZ-.045),(.10+sx*.47,sy*.19,(TZ-.045)/2),tl,.006) for sx in(-1,1) for sy in(-1,1)]
def faces(G_,shot):
    face,b=G_['face'],G_['blink']; w=lambda *a:list(a); N=NS[shot]
    if shot=='P':
        face('Bob',dict(mouthPress=w((20,.0),(HITS[0],.8),(HITS[2],.9),(RS+4,.0)),browDown=w((20,.0),(HITS[0],.8),(HITS[2],.8),(RS+4,.0)),eyeSquint=w((20,.0),(HITS[0],.5),(HITS[2],.5),(RS+4,.1)),mouthSmile=w((RS,.0),(RS+10,.8),(RS+26,.6),(RS+44,.0)),eyeWide=w((RS+24,.0),(RS+46,1.),(N,.8)),jawOpen=w((RS+28,.0),(RS+50,.6),(N,.4)),browInnerUp=w((RS+20,.0),(RS+46,1.),(N,1.)),eyeBlink=b([16,48,71,RS+16,RS+40,RS+76]))); face('Luna',dict(mouthSmile=w((1,.5),(HITS[0],.2),(HITS[2]+8,.7),(RS+40,.9),(N,.9)),eyeWide=w((HITS[0]-1,.0),(HITS[0]+3,.8),(HITS[2]+14,.2),(RS+40,.5)),jawOpen=w((HITS[0]-1,.0),(HITS[0]+4,.4),(HITS[2],.2),(RS+44,.35)),browInnerUp=w((30,.1),(HITS[0]+4,.8),(N,.5)),eyeBlink=b([HITS[0],HITS[1],HITS[2],RS+30,RS+62])))
    else:
        a,c=TUG[0][0],TUG[1][0]; face('Bob',dict(mouthStretch=w((a-3,.0),(a+4,.8),(a+14,.2),(c,.3),(c+4,.9),(c+16,.0)),eyeSquint=w((a-3,.0),(a+4,.8),(a+14,.2),(c+4,.9),(c+16,.0)),browDown=w((a-3,.0),(a+4,.7),(a+14,.2),(c+4,.8),(c+16,.0)),browInnerUp=w((c+12,.0),(c+26,1.),(SL[1],.6)),eyeWide=w((c+12,.0),(c+26,.6),(SL[0]+10,.1),(SL[1]-4,.5)),mouthSmile=w((SL[0]+20,.0),(SL[1],.9),(N,1.)),jawOpen=w((SL[1]-10,.0),(SL[1]+6,.4),(N,.3)),eyeBlink=b([12,a+5,c+6,c+34,110,140,165]))); face('Luna',dict(mouthSmile=w((1,.8),(56,.5),(SL[1],.9),(N,1.)),browInnerUp=w((50,.1),(70,.8),(120,.5)),jawOpen=w((58,.0),(68,.35),(76,.1),(84,.35),(96,.1)),eyeBlink=b([20,a+8,60,98,132,160])))
if __name__=='__main__': print('surface',round(SF,3),[(f,round(fistz(f),3)) for f in(1,20,31,36,38,40,50,60,70,82,90,100,130,160,190)]); print([(f,round(depth('Q',f),3)) for f in(1,30,50,54,90,120,158)])
