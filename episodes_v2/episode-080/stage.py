"""Ep 80: Bob tries to light a little lamp with lemons. A strip of copper and a strip of zinc in each, wired one to the next. Luna holds the lamp, Bob touches the wire to one lemon: nothing. Two: a tiny glow. Three, four: now it shines.
Scenes: O (one, two), R (three, four). Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; UP=np.array([0,0,1.]); NS=dict(O=200,R=225); HB=.82; XS=[-.42,-.14,.14,.42]; RL,HL_=.118,.172; ZC=HB+.018+RL; ZT=1.15; WX=.042      # bench, lemons (radius, half length), their middle; top of the strips
VC,RI=.92,900.; C=dict(O=[(34,58,1),(72,98,1),(124,240,2)],R=[(28,78,3),(104,260,4)]); YB=.44; XL=1.30
def led(n):      # current of n lemons in a row through a red LED (A)
    if n==0: return 0.
    a,b=0.,.01
    for _ in range(60): i=(a+b)/2; a,b=(i,b) if n*VC-i*n*RI>1.55+.052*math.log(1+i/2e-6) else (a,i)
    return a
def on(shot,f):
    for a,b,n in C[shot]:
        if a<=f<b: return led(n)
    return 0.
def probe(shot,f):      # lower end of the probe
    L=C[shot]; P=lambda n: np.array([XS[n-1]+WX,0,ZT]); k=0; lift=np.array([0,.03,.15]); q=P(L[0][2])+lift
    for i,(a,b,n) in enumerate(L):
        q=q+(P(n)-q)*sm(a-12,a,f) if f<b else q
        if f<b: return q
        up=P(n)+np.array([0,.03,.13]); nx=L[i+1][2] if i+1<len(L) else n; q=P(n)+(up-P(n))*sm(b,b+8,f); q=q+(P(nx)+np.array([0,.03,.13])-up)*sm(b+6,L[i+1][0]-9 if i+1<len(L) else b+20,f)
    return q
SD=dict(O=-1,R=1)      # hand that holds the probe: right (at x < 0), then left
axis=lambda shot: np.array([SD[shot]*.16,.42,.89])/np.linalg.norm([.16,.42,.89])
def touch(shot):
    def h(f,Sm): d=SD[shot]; c=probe(shot,f)+axis(shot)*.23; return {'l' if d>0 else 'r':(c+np.array([d*.030,.006,0]),(-d*.25,-.86,-.42),(-d,0,-.1),1.)}
    return h
def lamp(shot,f): up=sm(128,152,f) if shot=='R' else 0.; return np.array([.90,-.02,1.08+.10*up+.004*math.sin(f*.13)])
def hold_lamp(shot): return lambda f,Sm: {s:(lamp(shot,f)+np.array([.0,k*.092,.0]),(-.95,0,.15),(0,-k,0),1.) for s,k in(('l',-1),('r',1))}
f0=lambda f,x,y:(0.,UP)
yw=lambda K_,a:(lambda f:(K_(f)[0]+a,)+tuple(K_(f)[1:]))      # the clips look 35 degrees aside: turn the head back
bob=lambda s,**q:dict(dict(clip='shrug2',start=lambda i:12+max(0,i)*.28,x=0,y=YB,stand=(0,YB),aim=-90,floor=f0,neck=.4,curl=(50,62,46),hold=touch(s),lift=-5),**q)
luna=lambda s,**q:dict(dict(clip='scare2',start=lambda i:150+max(0,i)*.25,x=XL,y=.03,stand=(XL,.03),aim=180,floor=f0,neck=.4,curl=(14,20,12),hold=hold_lamp(s),lift=-3),**q)
TAKES=dict(
 O=dict(N=NS['O'],cast=dict(Bob=bob('O',keys=lambda f:(-14+26*sm(128,140,f)+14*sm(104,122,f)*(1-sm(126,138,f)),-8+6*sm(60,110,f)+4*sm(128,140,f),0)),Luna=luna('O',keys=lambda f:(56*sm(85,145,f)+34*sm(162,178,f),-10+2*sm(162,178,f),0)))),
 R=dict(N=NS['R'],cast=dict(Bob=bob('R',keys=lambda f:(10+14*sm(30,42,f)*(1-sm(80,94,f))+16*sm(106,120,f)-18*sm(176,192,f),-8+6*sm(60,110,f)+4*sm(106,120,f)+2*sm(176,192,f),0)),Luna=luna('R',keys=lambda f:(60*sm(85,145,f)+40*sm(150,168,f),-10+8*sm(150,168,f),0)))))
for T_ in TAKES.values():
    for c in T_['cast'].values(): c['keys']=yw(c['keys'],33)
bn=((-1.2,-6.4,4.2),(.2,-.2,1.4),300)
SHOTS={s:dict(N=NS[s],who=['Bob','Luna'],bounce=bn) for s in TAKES}
def set_(G):
    K=Kit(G); shot=G['shot']; K.park(); bpy=K.bpy; TT=range(K.F0,K.F0+K.T); wx=K.wood('dstand',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); wd=K.wood('post',(.45,.27,.13),(.70,.48,.27),axis=2,rough=.5); ye=K.mat('lemon',(.90,.62,.03),rough=.38,coat=.25,sss=.15,sssr=(.05,.03,.01),bump=(70.,.35)); cu=K.mat('copper',(.86,.38,.20),rough=.2,metal=1); zn=K.mat('zinc',(.62,.65,.68),rough=.38,metal=1); st=K.mat('steel',(.7,.7,.72),rough=.22,metal=1); rw=K.mat('wred',(.75,.04,.03),rough=.4); bw=K.mat('wblk',(.02,.02,.022),rough=.4); gr=K.mat('wgrn',(.03,.36,.12),rough=.4); br=K.mat('brass',(.80,.56,.20),rough=.24,metal=1)
    K.box('bench',(1.34,.42,.07),(0,0,HB-.035),wx,.014); [K.box(f'leg{x}{y}',(.08,.08,HB-.07),(x,y,(HB-.07)/2),wd,.01) for x in(-.58,.58) for y in(-.15,.15)]; K.box('stretch',(1.10,.05,.07),(0,0,.24),wd,.008); [K.box(f'cross{x}',(.05,.28,.07),(x,0,.24),wd,.008) for x in(-.58,.58)]
    s_=RL/.47; pr=[(0,-HL_-.10*s_),(.05*s_,-HL_-.095*s_),(.085*s_,-HL_-.05*s_)]+[(RL*max(0,1-abs(u)**2.35)**.5,u*HL_) for u in np.linspace(-.985,.985,44)]+[(.07*s_,HL_+.03*s_),(.05*s_,HL_+.05*s_),(0,HL_+.055*s_)]
    for i,x in enumerate(XS):
        K.lathe(f'lemon{i}',pr,ye,(x,0,ZC),72,(math.pi/2,0,.10*(-1)**i)); K.box(f'chock{i}',(.155,.22,.022),(x,0,HB+.011),wd,.007)
        for s,m,nm in((-1,cu,'cu'),(1,zn,'zn')): K.box(f'{nm}{i}',(.012,.078,ZT-ZC+.05),(x+s*WX,0,(ZT+ZC-.05)/2),m,.002)
    bez=lambda A,B,C_,D,n=26: np.array([(1-t)**3*np.array(A)+3*(1-t)**2*t*np.array(B)+3*(1-t)*t*t*np.array(C_)+t**3*np.array(D) for t in np.linspace(0,1,n)])
    clip=lambda nm,x,y,z,m: (K.box(nm+'a',(.026,.034,.052),(x,y,z),m,.005),K.box(nm+'b',(.020,.016,.026),(x,y,z-.026),st,.002))
    for i in range(3): a,b=XS[i]+WX,XS[i+1]-WX; clip(f'cz{i}',a,-.026,ZT+.0,gr); clip(f'cc{i}',b,-.026,ZT+.0,gr); K.tube(f'link{i}',bez((a,-.026,ZT+.026),(a+.01,-.026,ZT+.10),(b-.01,-.026,ZT+.10),(b,-.026,ZT+.026)),.0065,gr,8)
    clip('c0',XS[0]-WX,-.026,ZT,rw)
    # lamp in Luna's hands
    lens=K.mat('lens',(.95,.10,.06),rough=.05,trans=.75,ior=1.5,emit=((1.,.05,.02),1.)); q_=.52; L=[(K.box('lhead',(.13,.16,.05),(0,0,0),wd,.008),(0,0,0)),(K.box('ledin',(.13*q_,.03*q_,.10*q_),(0,0,0),st,.002),(0,0,.025+.12+.05))]+[(K.cyl(f'pin{s}',.016*q_,.13,(0,0,0),st,bev=.002),(s*.034,0,.025+.06)) for s in(-1,1)]+[(K.lathe('led',[(r*q_,z*q_) for r,z in[(0,.0),(.185,.0),(.19,.02),(.19,.05),(.155,.06),(.155,.30),(.145,.36),(.115,.415),(.06,.445),(0,.452)]],lens,(0,0,0),48),(0,0,.025+.09))]; L[-1][0].visible_shadow=False
    es=next(n for n in lens.node_tree.nodes if n.type=='BSDF_PRINCIPLED').inputs['Emission Strength']; l=bpy.data.lights.new('ledlight','POINT'); l.color=(1.,.07,.03); l.shadow_soft_size=.05; lo=bpy.data.objects.new('ledlight',l); K.col.objects.link(lo); L.append((lo,(0,0,.025+.24)))
    for f in TT:
        q=on(shot,f)/led(4); es.default_value=9.*q; es.keyframe_insert('default_value',frame=f); l.energy=7.*q; l.keyframe_insert('energy',frame=f); c=lamp(shot,f)
        for o,p in L: o.location=tuple(c+np.array(p)); o.keyframe_insert('location',frame=f)
    # probe and wires
    ax=axis(shot); Q=K.V(tuple(ax)).to_track_quat('Z','Y'); mv=[(K.lathe('ptip',[(0,0),(.006,.003),(.011,.05),(.011,.10),(0,.10)],br,(0,0,0),24),0.),(K.cyl('pbody',.021,.24,(0,0,0),bw,bev=.006),.21),(K.cyl('pcap',.0215,.03,(0,0,0),rw,bev=.004),.32)]
    for f in TT:
        p=probe(shot,f)
        for o,d in mv: o.rotation_mode='QUATERNION'; o.rotation_quaternion=Q; o.location=tuple(p+ax*d); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_quaternion',frame=f)
    K.tube('plus',np.array([bez((XS[0]-WX,-.030,ZT+.026),(XS[0]-.16,-.10,ZT+.16),(-.30,-.26,.80),(.10,-.25,HB+.015),20).tolist()+bez((.10,-.25,HB+.015),(.52,-.24,HB+.03),(lamp(shot,f)[0]-.14,-.12,.86),tuple(lamp(shot,f)+np.array([-.034,0,-.02])),20).tolist()[1:] for f in TT]),.0065,rw,8)
    K.tube('minus',np.array([bez(tuple(probe(shot,f)+ax*.33),tuple(probe(shot,f)+ax*.33+np.array([.10,.10,.12])),(.70,.18,1.12),tuple(lamp(shot,f)+np.array([-.06,.03,.0]))) for f in TT]),.0065,bw,8)
def faces(G,shot):
    face,b=G['face'],G['blink']; w=lambda *a:list(a); N=NS[shot]
    if shot=='O':
        face('Bob',dict(mouthSmile=w((1,.5),(30,.6),(48,.1),(128,.1),(146,.8),(N,1.)),browDown=w((44,.0),(60,.5),(96,.7),(116,.2),(126,.0)),browInnerUp=w((40,.2),(54,.4),(66,.1),(124,.1),(134,1.),(N,.9)),mouthPress=w((50,.0),(66,.5),(100,.6),(122,.0)),eyeWide=w((124,.0),(132,.9),(N,.5)),jawOpen=w((124,.0),(134,.45),(160,.3),(N,.35)),eyeBlink=b([22,62,106,148,180]))); face('Luna',dict(mouthSmile=w((1,.5),(40,.3),(124,.3),(140,1.),(N,1.)),browInnerUp=w((36,.1),(60,.6),(124,.3),(138,1.)),eyeWide=w((124,.0),(136,.6),(N,.3)),jawOpen=w((126,.0),(138,.3),(N,.25)),eyeBlink=b([28,78,112,156,188])))
    else:
        face('Bob',dict(mouthSmile=w((1,.6),(30,.9),(N,1.)),browInnerUp=w((20,.3),(34,.9),(90,.5),(108,1.),(N,.8)),eyeWide=w((26,.1),(34,.6),(90,.2),(104,.2),(110,1.),(160,.5),(N,.4)),jawOpen=w((26,.1),(36,.3),(96,.1),(110,.55),(150,.35),(N,.35)),eyeBlink=b([18,56,92,140,176,206]))); face('Luna',dict(mouthSmile=w((1,.7),(108,1.),(N,1.)),browInnerUp=w((26,.3),(108,.9),(N,.7)),jawOpen=w((104,.0),(114,.45),(150,.25),(N,.3)),eyeWide=w((104,.1),(112,.7),(N,.3)),eyeBlink=b([30,70,98,146,190])))
if __name__=='__main__': print('mA',[round(led(n)*1000,3) for n in range(1,5)],'share',[round(led(n)/led(4),3) for n in range(1,5)])
