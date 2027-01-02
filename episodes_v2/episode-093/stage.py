"""Ep 93: Bob stands a wooden doll on a steel wire and lets go: it falls at once. Luna gives hers a long pole with brass balls. They let go together, both dolls lean by 2 degrees: his is down long before hers has really begun to tip, and she has time to set it straight again.
Scenes: A (Bob alone), B (both). Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,idle,smooth as sm,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; UP=np.array([0,0,1.]); NS=dict(A=150,B=270); SLOW=10.; G=245.; H=.36; ZT=.66; ZW=.93; RW=.010; A0=math.radians(2.); q_=H/1.25; ZP=.70*q_; LP=.52; XA,XB_=-.44,.34; YD=-.06; YS=.43      # slowed down so that one can see it; doll; table; wire (height, half thickness); lean at the start; pole height and half length; places
REL=dict(A=34,B=58); FIX=(122,148); MD,MP,MBL=7.,2.,8.      # release; Luna sets hers straight; grams: doll, pole, each ball
def body(pole):      # moment of inertia about the feet, weight moment, mass, height of the middle of mass
    I=MD*H*H/3; T=MD*H*.48; M=MD
    if pole: I+=MP*(LP*LP/3+ZP**2)+2*MBL*(LP**2+ZP**2); T+=(MP+2*MBL)*ZP; M+=MP+2*MBL
    return I,T,M,T/M
def solve(pole,rel,N):
    z0=ZW+RW; I,T,M,h=body(pole); Ic=I-M*h*h; a,w=A0,0.; x=z=vx=vz=0.; free=False; O=[]; sub=80; dt=1/30/SLOW/sub
    pts=[(px*q_,pz*q_) for px,pz in[(.0,0.),(.13,.0),(-.13,0),(.20,.35),(-.20,.35),(.15,.8),(-.15,.8),(.17,1.08),(-.17,1.08),(0,1.25)]]
    for f in range(-39,N+6):
        O.append((h*math.sin(a) if not free else x,z0+h*math.cos(a) if not free else z,a))
        if f<rel: continue
        for _ in range(sub):
            if not free:
                w+=G*T*math.sin(a)/I*dt; a+=w*dt
                if h*w*w>G*math.cos(a) or a>math.radians(72): free=True; x,z=h*math.sin(a),z0+h*math.cos(a); vx,vz=h*w*math.cos(a),-h*w*math.sin(a)
            else:
                fx,fz,t=0.,-G*M,0.; k,c=3e5*M,260.*M
                for px,pz in pts:
                    q=pz-h; rx,rz=px*math.cos(a)+q*math.sin(a),-px*math.sin(a)+q*math.cos(a); d=ZT-(z+rz)
                    if d>0: ux,uz=vx+w*rz,vz-w*rx; n=max(0.,k*d-c*uz); s=-max(-.4*n,min(.4*n,c*ux)); fx+=s; fz+=n; t+=rz*s-rx*n
                vx+=fx/M*dt; vz+=fz/M*dt; w+=t/Ic*dt; x+=vx*dt; z+=vz*dt; a+=w*dt
    return O,h
SO={'A':solve(False,REL['A'],NS['A']),'B':solve(False,REL['B'],NS['B']),'P':solve(True,REL['B'],NS['B'])}
def pose(k,f):      # place of the feet, lean; his doll tips to the left, hers to the right
    O,h=SO[k]; x,z,a=O[int(min(max(0,f+39),len(O)-1))]; s,x0=(1,XB_) if k=='P' else (-1,XA)
    if k=='P' and f>FIX[0]: a=SO[k][0][FIX[0]+39][2]*(1-sm(*FIX,f))+math.radians(.4)*math.sin(f*.11)*sm(FIX[1],FIX[1]+20,f); return x0,ZW+RW,a
    return x0+s*(x-h*math.sin(a)),z-h*math.cos(a),s*a
def head(k,f): x,z,a=pose(k,f); return np.array([x+H*math.sin(a),YD,z+H*math.cos(a)])
def hands(shot,k):
    r=REL[shot]
    def h(f,Sm):      # two fingers on the head from above, then away
        p=head(k,min(f,r)); q=sm(r-1,r+12,f); w=1-sm(r+14,r+36,f); g=p+np.array([0,.060+.05*q,.030+.10*q])
        if k=='P':
            b=sm(FIX[0]-28,FIX[0],f); w=max(w,b*(1-sm(FIX[1]+22,FIX[1]+46,f))); e=sm(FIX[1]+2,FIX[1]+16,f)
            if f>r+36: p=head(k,f); g=p+np.array([.045+.05*(1-b)+.05*e,.055+.04*e,-.010+.04*(1-b)+.06*e]); return {'l':(g,(-.45,-.88,-.10),(-.9,.1,-.3),w)}
        return {'l' if k=='P' else 'r':(g,(0,-.84,-.45),(0,.40,-.90),w)}
    return h
f0=lambda f,x,y:(0.,UP)
yw=lambda K_,a:(lambda f:(K_(f)[0]+a,)+tuple(K_(f)[1:]))      # the clips look 35 degrees aside: turn the head back
bob=lambda **q:dict(dict(clip='shrug2',start=lambda i:12+max(0,i)*.25,x=XA-.10,y=YS,stand=(XA-.10,YS),aim=-84,floor=f0,neck=.4,curl=(22,40,34),lift=-4),**q)
luna=lambda **q:dict(dict(clip='scare2',start=idle(.22),x=XB_+.10,y=YS,stand=(XB_+.10,YS),aim=-94,floor=f0,neck=.4,curl=(22,40,34),lift=-3),**q)
RA,RB=REL['A'],REL['B']
TAKES=dict(
 A=dict(N=NS['A'],cast=dict(Bob=bob(hold=hands('A','A'),start=lambda i:12+max(0,i)*.28,keys=lambda f:(10-16*sm(RA+16,RA+32,f)+48*sm(104,122,f),-8-9*sm(RA+20,RA+36,f)+4*sm(60,100,f)+14*sm(100,118,f),0)),Luna=luna(x=.40,stand=(.40,YS),keys=lambda f:(56*sm(85,145,f)-40,-9+6*sm(100,120,f),0)))),
 B=dict(N=NS['B'],cast=dict(Bob=bob(hold=hands('B','B'),keys=lambda f:(8-14*sm(RB+16,RB+32,f)+44*sm(112,128,f),-8-9*sm(RB+20,RB+36,f)+4*sm(60,100,f)+15*sm(108,126,f),0)),Luna=luna(square=-108,hold=hands('B','P'),keys=lambda f:(60*sm(85,145,f)-10-36*sm(206,224,f),-10+4*sm(206,224,f),0)))))
for T_ in TAKES.values():
    for c in T_['cast'].values(): c['keys']=yw(c['keys'],33)
bn=((-1.2,-6.4,4.2),(-.1,-.2,1.5),300)
SHOTS={s:dict(N=NS[s],who=['Bob','Luna'],bounce=bn) for s in TAKES}
def set_(G_):
    K=Kit(G_); shot=G_['shot']; K.park(); import mathutils as mu; TT=range(K.F0,K.F0+K.T); wl=K.wood('dollw',(.66,.45,.25),(.88,.68,.44),axis=2,rough=.42); wd=K.wood('postw',(.18,.09,.04),(.38,.21,.10),axis=2,rough=.45); tp=K.wood('tabletop',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.45); st=K.mat('steel',(.66,.67,.70),rough=.18,metal=1); br=K.mat('brass',(.80,.56,.20),rough=.16,metal=1); re=K.mat('redp',(.70,.04,.03),rough=.35,coat=.4); bl=K.mat('bluep',(.04,.16,.42),rough=.35,coat=.4); fe=K.mat('felt',(.06,.20,.12),rough=.95,bump=(300.,.3))
    K.box('table',(1.70,.42,.045),(-.13,0,ZT-.0285),tp,.008); K.box('cloth',(1.62,.36,.006),(-.13,0,ZT-.003),fe,.002); [K.box(f'leg{i}{j}',(.05,.05,ZT-.05),(-.13+i*.78,j*.15,(ZT-.05)/2),wd,.006) for i in(-1,1) for j in(-1,1)]
    def wire(nm,x): K.box('post'+nm,(.045,.045,ZW-ZT+.05),(x,.155,(ZW+ZT+.05)/2),wd,.006); K.cyl('wire'+nm,RW,.30,(x,.02,ZW),st,(math.pi/2,0,0),.002); K.cyl('knobw'+nm,.014,.012,(x,-.13,ZW),br,(math.pi/2,0,0),.003)
    wire('A',XA); wire('B',XB_)
    P=np.array([(.10,0),(.13,.02),(.20,.30),(.205,.45),(.19,.62),(.13,.84),(.085,.90),(.10,.93),(.155,1.0),(.175,1.08),(.155,1.17),(.10,1.23),(0,1.25)])*q_
    from scipy.interpolate import CubicSpline
    u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; Q=CubicSpline(u,P)(np.linspace(0,u[-1],70)); Q[-1]=(.0004,H)
    for nm,key,m in(('A',shot,bl),('B','P',re)):
        o=[K.lathe('doll'+nm,[(0,0)]+[tuple(q) for q in Q],wl,(0,0,0),64),K.lathe('belt'+nm,[(float(np.interp(z,Q[:55,1],Q[:55,0]))+.0016,z) for z in np.linspace(.14*q_,.60*q_,26)],m,(0,0,0),64)]
        for s in(-1,1): e=K.cyl(f'eye{nm}{s}',.0065,.004,(0,0,0),st if 0 else K.mat('eyeb',(.02,.02,.02),rough=.3),(0,0,0),.001); e.data.transform(mu.Matrix.Translation((s*.018,-.0485,1.09*q_))@mu.Matrix.Rotation(math.pi/2,4,'X')); o.append(e)
        if nm=='B':
            p=K.cyl('pole',.0085,2*LP,(0,0,0),st,(0,0,0),.002); p.data.transform(mu.Matrix.Translation((0,-.067,ZP))@mu.Matrix.Rotation(math.pi/2,4,'Y')); o.append(p)
            for s in(-1,1):
                b=K.lathe(f'pb{s}',[(0,-.045)]+[(.045*math.cos(t),.045*math.sin(t)) for t in np.linspace(-1.45,1.45,28)]+[(0,.045)],br,(0,0,0),48); b.data.transform(mu.Matrix.Translation((s*LP,-.067,ZP))); o.append(b)
                h=K.cyl(f'hand{s}',.015,.034,(0,0,0),wl,(0,0,0),.005); h.data.transform(mu.Matrix.Translation((s*.034,-.066,ZP))@mu.Matrix.Rotation(math.pi/2,4,'Y')); o.append(h)
        for f in TT:
            x,z,a=pose(key,f) if nm=='A' or shot=='B' else (XB_,ZW+RW,0.)
            for q in o: q.location=(x,YD,z); q.rotation_euler=(0,a,0); q.keyframe_insert('location',frame=f); q.keyframe_insert('rotation_euler',frame=f)
        if nm=='B' and shot=='A':      # not yet on the wire: lies on the table, no pole
            for q in o: q.hide_render=True
def faces(G_,shot):
    face,b=G_['face'],G_['blink']; w=lambda *a:list(a); N=NS[shot]; r=REL[shot]
    if shot=='A':
        face('Bob',dict(mouthPress=w((8,.3),(r,.6),(r+14,.0)),eyeWide=w((r+10,.0),(r+22,1.),(96,.2)),browInnerUp=w((r+6,.1),(r+22,1.),(N,1.)),jawOpen=w((r+10,.0),(r+24,.5),(92,.2),(118,.4),(N,.2)),mouthFrown=w((70,.0),(100,.5)),eyeBlink=b([16,58,92,126]))); face('Luna',dict(mouthSmile=w((1,.3),(70,.3),(106,.9),(N,1.)),browInnerUp=w((r+8,.1),(r+26,.9)),eyeBlink=b([24,70,118])))
    else:
        face('Bob',dict(mouthPress=w((20,.2),(r,.5),(r+12,.0)),browInnerUp=w((r+8,.1),(r+26,1.),(N,.9)),eyeWide=w((r+10,.0),(r+24,.9),(112,.2),(132,1.),(190,.3)),jawOpen=w((r+10,.0),(r+26,.4),(108,.1),(134,.6),(190,.25),(N,.35)),mouthSmile=w((130,.0),(180,.7),(N,1.)),eyeBlink=b([26,66,110,150,196,240]))); face('Luna',dict(mouthPress=w((20,.2),(r,.5),(r+16,.1),(FIX[0]-10,.5),(FIX[1],.5),(FIX[1]+14,.0)),mouthSmile=w((r+20,.2),(104,.6),(FIX[0],.3),(FIX[1]+10,.8),(210,1.),(N,1.)),browInnerUp=w((r+20,.1),(104,.7),(FIX[1],.3),(214,.8)),eyeBlink=b([34,80,122,172,214,254])))
if __name__=='__main__':
    print('rates 1/s',[round(math.sqrt(G*body(p)[1]/body(p)[0]),1) for p in(0,1)]); print([(f,*(round(v,2) for v in pose('B',f)[:2]),round(math.degrees(pose('B',f)[2])),'P',round(math.degrees(pose('P',f)[2]))) for f in range(50,200,8)])
