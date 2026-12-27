"""Ep 121: a yo-yo on a fixed string. It has to spin to fall, so nearly all the energy goes into the spin; at the end of the string the spin winds it up again. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; N=340; REL=104; SLOW=4.; RD,RA=.66,.12; ZH,L,S0=3.45,2.45,.16; G_=245.; RZ=math.radians(38); LOSS=.92      # disc and axle radius; hook height, string, part already out; string's jerk keeps this share of the spin
KK=.46*RD**2; Q=KK/RA**2; SHARE=Q/(1+Q)      # turning radius squared (body slightly thinner at the rim); share of the energy that is spin
def solve():
    """(centre offset across the string in axle radii, drop, angle) per frame"""
    s,v,th,ph,mode=S0,0.,0.,0.,0; O=[]; TURN=[]; TOPS=[]; sub=200; dt=1/30/SLOW/sub; a=G_/(1+Q)
    for f in range(-39,N+6):
        O.append((math.cos(ph) if mode==1 else (1. if mode==0 else -1.),s+(RA*math.sin(ph) if mode==1 else 0),th,f))
        if f<REL: continue
        for _ in range(sub):
            if mode==0:
                v+=(a-.006*v*v)*dt; s+=v*dt; th+=v/RA*dt
                if s>=L: s=L; mode=1; ph=0.; v*=LOSS**.5; TURN.append(f)
            elif mode==1:
                ph+=v/RA*dt; th+=v/RA*dt
                if ph>=math.pi: mode=2; v*=LOSS**.5
            else:
                v-=(a+.006*v*v)*dt; s-=v*dt; th+=v/RA*dt
                if v<=0: mode=0; v=0.; TOPS.append((f,s)); flip=1
    return O,TURN,TOPS
SO,TURN,TOPS=solve()
def side(f):
    """which side of the string: +1 falling the first time. After each trip up it unrolls on the side where it was wound"""
    return SO[min(max(0,f+39),len(SO)-1)]
who=dict(Bob=('ep005:K',(-2.35,-1.75,0,-50),0),Luna=('ep009:U',(2.35,-1.75,0,-145),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def path():
    """centre offset (signed, continuous), drop and angle: a trip down after a trip up turns the other way"""
    P=[]; sg=1.; th=0.; last=0.; dirn=1.; k=0
    for i,(c,s,a,f) in enumerate(SO):
        while k<len(TOPS) and f>TOPS[k][0]: k+=1; sg=-sg; dirn=-dirn
        th+=dirn*(a-last); last=a; P.append((c*sg,s,th))
    return P
def set_(G):
    from mathutils import Matrix as M
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); P=path(); p=lambda f:P[min(max(0,f+39),len(P)-1)]; wd=K.wood('stand',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); wz=K.wood('post',(.45,.27,.13),(.70,.48,.27),axis=2,rough=.5); rd=K.mat('yored',(.74,.04,.03),rough=.22,coat=.6); cr=K.mat('cream',(.90,.84,.68),rough=.35,coat=.3); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); st=K.mat('steel',(.74,.74,.76),rough=.2,metal=1); sg=K.mat('string',(.92,.90,.84),rough=.85,bump=(60.,.3))
    K.box('base',(2.5,1.9,.16),(0,.45,.08),wd,.03); K.box('postb',(.24,.24,ZH+.35),(0,1.12,.16+(ZH+.35)/2),wz,.03); K.box('armb',(.22,1.45,.20),(0,.52,ZH+.36),wd,.03); K.cyl('hook',.035,.26,(0,0,ZH+.15),br,bev=.008); K.cyl('hookb',.085,.06,(0,0,ZH+.02),br)
    e=np.array([math.cos(RZ),math.sin(RZ),0.]); B=[]
    def add(o,m): o.data.transform(m); B.append(o); return o
    for d in(-1,1):      # two halves
        prof=tight([(0,.07),(RD-.05,.085),(RD,.13),(RD,.26),(RD-.06,.33),(RD-.16,.355),(RD-.22,.33),(.20,.33),(.17,.36),(0,.37)]); o=K.lathe(f'half{d}',prof,rd,(0,0,0),128); add(o,M.Rotation(-d*math.pi/2,4,'X'))
        o=K.cyl(f'capy{d}',.13,.03,(0,0,0),br); add(o,M.Translation((0,d*.378,0))@M.Rotation(math.pi/2,4,'X'))
        for i in range(5):      # cream petals: the spin can be seen
            a=2*math.pi*i/5; o=K.cyl(f'pet{d}{i}',.085,.02,(0,0,0),cr,bev=.006); add(o,M.Rotation(a,4,'Y')@M.Translation((.31,d*.336,0))@M.Rotation(math.pi/2,4,'X'))
        o=K.box(f'bar{d}',(.10,.02,.05),(0,0,0),cr,.005); add(o,M.Translation((RD-.105,d*.352,0)))
    o=K.cyl('axle',RA,.17,(0,0,0),sg,bev=.004); add(o,M.Rotation(math.pi/2,4,'X'))
    ctr=lambda f:e*RA*p(f)[0]+np.array([0,0,ZH-p(f)[1]])
    for f in TT:
        c=ctr(f); th=p(f)[2]
        for o in B: o.location=c; o.rotation_euler=(0,th,RZ); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
    K.tube('string',np.array([[(0,0,ZH+.02+(ctr(f)[2]-ZH-.02)*t) for t in np.linspace(0,1,8)] for f in TT]),.020,sg,8)
    # rest that slides back
    zr=ZH-S0-RD; R_=[(K.box('rest',(.95,.80,.07),(0,0,0),wd,.015),(0,.10,zr-.035)),(K.cyl('restrod',.035,.9,(0,0,0),st,(math.pi/2,0,0),bev=.006),(0,.80,zr-.035))]
    for o,q in R_:
        for f in TT: o.location=(q[0],q[1]+.98*sm(REL-9,REL,f),q[2]); o.keyframe_insert('location',frame=f)
def faces(G,shot): watch(G,REL+20,True)
if __name__=='__main__': print('spin share %.3f'%SHARE,'fall',round(G_/(1+Q)*4,1),'cm/s2; turns at',TURN,'tops',TOPS,'lowest',round(ZH-L-RA-RD,2)); print([(f,round(SO[f+39][1],2)) for f in range(100,340,15)])
