"""Ep 111: a tall glass of water with two spouts, one four times as deep under the surface as the other. Bob catches the top squirt, Luna the bottom one. The low one goes farther and fills her jug; the top one gets shorter and gives up.
Scene S. Units: 1 = 1 m for the water (time slowed by SLOW), people 1.7 tall; z 0 = floor."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,glassware,liquid
BOOKS=[]; DESK_Z=0.; TOP=0.; UP=np.array([0,0,1.]); N=300; NS=dict(S=N); G=9.8; SLOW=1.25; REL=84; Q=.1; TZ=.73; RT,HT=.085,.50; RJ,HJ=.094,.17; FL=.014      # plugs out; size factor of the glassware; table; tank; jugs; thickness of their floors
LV0=.45; HO=(.09,.36); YS=(.024,-.024); RH=.0085; RIM=TZ+HJ; Z0=RIM+.42-FL-HO[0]; XN=RT+.022      # water; spouts over the floor: bottom, top; half width of a spout; foot of the tank; mouth of the spouts
def solve():
    h=LV0; O=[]; A=math.pi*(RT-.004)**2; V=[0.,0.]; W=[]; AJ=math.pi*(RJ-.006)**2; v_=[0.,0.]
    for f in range(-39,N+6):
        O.append((h,V[0]/AJ,V[1]/AJ))
        if f>=REL:
            for _ in range(10):
                dt=1/300/SLOW
                for i in(0,1): v=.97*math.sqrt(2*G*max(0,h-HO[i]-.004)); q=(.62*math.pi*RH**2*v if v>.35 else 0.)*dt; h-=q/A; V[i]+=q
    return O
SO=solve(); st_=lambda f:SO[int(min(max(0,f+39),len(SO)-1))]; lev=lambda f:st_(f)[0]
def speed(i,f): v=.97*math.sqrt(2*G*max(0,lev(f)-HO[i]-.004)); return v if f>=REL and v>.35 else 0.
def reach(i,f,z): v=speed(i,max(f,REL)); return XN+v*math.sqrt(2*(Z0+FL+HO[i]-z)/G)
def jug_(i,f): return .5*(reach(i,f,RIM)+reach(i,f,TZ+FL+st_(f)[1+i]))
JB=[0]*(N+50); last=[.0,.0]; JX=[[],[]]
for f_ in range(-39,N+6):      # where the jugs stand: pushed along under the squirts
    for i_ in(0,1):
        x_=jug_(i_,f_) if speed(i_,max(f_,REL))>0 else last[i_]; x_=max(x_,.265); last[i_]=x_; JX[i_].append(x_)
def jx(i,f): k=int(min(max(0,f+39),len(JX[i])-1)); a,b=max(0,k-6),min(len(JX[i]),k+7); return float(np.mean(JX[i][a:b]))+(.10 if i==0 else .03)*(1-sm(20,58,f))
def strip(f):      # the bar with the two plugs, in Bob's right hand
    u=sm(REL-1,REL+3,f); w=sm(REL+2,REL+20,f); return np.array([XN+.016+.045*u+.06*w,.19*w,Z0+FL+.5*(HO[0]+HO[1])+.05-.20*w-.01*u])
def bob_h(f,Sm):
    u=sm(40,66,f); p=strip(f); return {'r':(p+[.026+.10*(1-u),.012+.10*(1-u),-.10*(1-u)],(-.42,-.90,.05),(-.90,.42,0),u),'l':((jx(1,f)+(RJ+.008)*.76,(RJ+.008)*.65,TZ+.128),(-.62,-.78,-.05),(-.76,-.65,0),sm(1,14,f)*(1-sm(226,246,f)))}
def luna_h(f,Sm): return {s:(np.array([jx(0,f)+k*(RJ+.006),.032,TZ+.128]),(-k*.30,-.95,-.05),(-k*.97,.24,0),sm(1,14,f)) for s,k in(('l',1),('r',-1))}
f0=lambda f,x,y:(0.,UP)
yw=lambda K_,a:(lambda f:(K_(f)[0]+a,)+tuple(K_(f)[1:]))      # the clips look 35 degrees aside: turn the head back
BX,LX=.43,.90
TAKES=dict(S=dict(N=N,cast=dict(
 Bob=dict(clip='shrug2',start=lambda i:12+max(0,i)*.25,floor=f0,neck=.4,curl=(16,22,16),x=BX,y=.32,stand=(BX,.32),aim=-96,hold=bob_h,lift=lambda f:-9,keys=lambda f:(2-14*sm(36,60,f)*(1-sm(REL+6,REL+24,f))+26*sm(232,252,f),-10+4*sm(60,100,f)+8*sm(40,62,f)+6*sm(REL,REL+16,f)*(1-sm(140,165,f))-5*sm(150,180,f)-5*sm(170,200,f)*(1-sm(232,252,f))+10*sm(232,252,f),0)),
 Luna=dict(clip='scare2',start=lambda i:150+max(0,i)*.23,floor=f0,neck=.4,curl=(16,22,16),x=LX,y=.32,stand=(LX,.32),aim=-94,hold=luna_h,lift=lambda f:-7,keys=lambda f:(60*sm(85,145,f)-22*sm(40,60,f)*(1-sm(REL+14,REL+34,f))-26*sm(236,256,f),-8+4*sm(40,60,f)+3*sm(236,256,f),0)))))
for T_ in TAKES.values():
    for c in T_['cast'].values(): c['keys']=yw(c['keys'],33)
bn=((-1.2,-6.4,4.2),(0,-.2,1.5),300)
SHOTS=dict(S=dict(N=N,who=['Bob','Luna'],bounce=bn))
def set_(G_):
    K=Kit(G_); K.park(); TT=range(K.F0,K.F0+K.T); E_=lambda n:(lambda e:(K.col.objects.link(e),e)[1])(K.bpy.data.objects.new(n,None))
    def small(at,make):      # glass is made ten times as large and then shrunk
        r=E_('root'); r.location=at; r.scale=(Q,Q,Q); had=set(K.bpy.data.objects); make()
        for o in set(K.bpy.data.objects)-had:
            if o.parent is None: o.parent=r
        return r
    gl=K.mat('glass',(.97,.99,.985),rough=0,trans=1,ior=1.47); wa=K.mat('water',(.40,.74,.96),rough=0,trans=1,ior=1.333); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); rd=K.mat('plugr',(.72,.03,.02),rough=.35); tp=K.wood('tablew',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); tl=K.wood('tablel',(.45,.27,.13),(.70,.48,.27),axis=2,rough=.5); wz=K.wood('postz',(.18,.09,.04),(.38,.21,.10),axis=2,rough=.45); wx=K.wood('postw',(.18,.09,.04),(.38,.21,.10),axis=0,rough=.45)
    small((0,0,Z0),lambda:(glassware(K,'tower',(0,0,0),RT/Q,HT/Q,gl,floor=FL/Q),liquid(K,'towerw',(0,0,0),RT/Q,HT/Q,lambda f:lev(f)/Q,wa,floor=FL/Q)))
    for i,nm in enumerate(('jugL','jugB')):
        r=small((0,0,TZ+.0005),lambda:(glassware(K,nm,(0,0,0),RJ/Q,HJ/Q,gl,floor=FL/Q),liquid(K,nm+'w',(0,0,0),RJ/Q,HJ/Q,lambda f:st_(f)[1+i]/Q,wa,floor=FL/Q,wave=lambda f,a,b:(.035*math.sin(a*7-f*1.3)*math.exp(-a*1.2) if speed(i,f)>0 and f>REL+14 else 0.))))
        for f in TT: r.location=(jx(i,f),0,TZ+.0005); r.keyframe_insert('location',frame=f)
    for i,h in enumerate(HO): x0=RT-.006; n=K.lathe(f'spout{i}',[(RH,0),(RH+.006,0),(RH+.006,.006),(RH+.003,.008),(RH+.003,XN-x0),(RH,XN-x0),(RH,0)],br,(x0,YS[i],Z0+FL+h),32); n.rotation_euler=(0,math.pi/2,0)
    # the stand of the tank, and the table
    K.box('deck',(.22,.22,.022),(0,0,Z0-.011),wx,.004); hs=Z0-.022-TZ
    for sx in(-1,1):
        for sy in(-1,1): K.box(f'sl{sx}{sy}',(.024,.024,hs),(sx*.092,sy*.092,TZ+hs/2),wz,.003)
        K.box(f'sr{sx}',(.016,.16,.022),(sx*.092,0,TZ+hs*.55),wx,.003); K.box(f'sq{sx}',(.16,.016,.022),(0,sx*.092,TZ+hs*.35),wx,.003)
    K.box('tab',(1.46,.40,.045),(.50,0,TZ-.0225),tp,.006); K.box('apron',(1.36,.025,.07),(.50,-.16,TZ-.08),tp,.004); [K.box(f'leg{sx}{sy}',(.05,.05,TZ-.045),(.50+sx*.67,sy*.15,(TZ-.045)/2),tl,.006) for sx in(-1,1) for sy in(-1,1)]
    g=np.random.default_rng(6); m=70; k=14; a=np.linspace(0,2*np.pi,k,endpoint=False)
    for i in(0,1):
        ph=g.uniform(0,6.28,4); fr=[]; top=Z0+FL+HO[i]
        for f in TT:
            v=speed(i,f); zw=TZ+FL+max(.004,st_(f)[1+i])-.004; Tm=math.sqrt(2*(top-zw)/G); te=min(Tm,max(.002,(f-REL+1)/30/SLOW)) if v else 0.; t=np.linspace(0,1,m)*te; w=.0022*(t/Tm)*np.sin(50*t/Tm-f*2.1+ph[0])
            if not te: fr.append(np.tile([0.,0.,Z0-.012],(m*k,1))+1e-5*np.random.default_rng(1).normal(size=(m*k,3))); continue
            c=np.c_[XN-.004+v*t,YS[i]+w,top-.5*G*t*t+.8*w]; d=np.gradient(c,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]+1e-9; u=np.tile([0,1.,0],(m,1)); n=np.cross(d,u); n/=np.linalg.norm(n,axis=1)[:,None]+1e-9
            rr=(RH*.97*np.sqrt(v/np.sqrt(v*v+(G*t)**2))*(1+.11*np.linspace(0,1,m)*np.sin(np.arange(m)*1.05-f*2.3+ph[1])))[:,None,None]; fr.append((c[:,None]+rr*(np.cos(a)[None,:,None]*u[:,None]+np.sin(a)[None,:,None]*n[:,None])).reshape(-1,3))
        o=K.mesh(f'jet{i}',fr[0],[(j*k+q,j*k+(q+1)%k,(j+1)*k+(q+1)%k,(j+1)*k+q) for j in range(m-1) for q in range(k)]+[tuple(range(k))[::-1],tuple((m-1)*k+q for q in range(k))],wa); K.anim(o,fr); o.visible_shadow=False
        # drops thrown up in the jug
        th=np.linspace(0,np.pi,6); be=np.linspace(0,2*np.pi,8,endpoint=False); U=np.array([(math.sin(p_)*math.cos(q_),math.sin(p_)*math.sin(q_),math.cos(p_)) for p_ in th for q_ in be]); D=18; fr=[]; pa=g.uniform(0,1,(D,2))
        for f in TT:
            zw=TZ+FL+st_(f)[1+i]; lx=reach(i,f,zw) if speed(i,f) else 0; V=[]
            for j in range(D):
                T_=6+5*pa[j,0]; u=(f+pa[j,1]*T_)%T_; cy=int((f+pa[j,1]*T_)//T_); h=np.random.default_rng(100000+1000*i+97*j+cy); an=h.uniform(0,6.28); tt=u/30/SLOW; vz=G*T_/30/SLOW/2; s=h.uniform(.0016,.0040); d=h.uniform(.05,.22)*tt+.006; x=min(jx(i,f)+.07,max(jx(i,f)-.07,lx+d*math.cos(an))); V.append(U*s+[x,YS[i]+d*math.sin(an),zw+vz*tt-.5*G*tt*tt] if speed(i,f) and f>REL+16 else U*1e-5+[0,0,Z0-.012])
            fr.append(np.concatenate(V))
        o=K.mesh(f'drops{i}',fr[0],[(j*48+p_*8+q_,j*48+(p_+1)*8+q_,j*48+(p_+1)*8+(q_+1)%8,j*48+p_*8+(q_+1)%8) for j in range(D) for p_ in range(5) for q_ in range(8)],wa); K.anim(o,fr); o.visible_shadow=False
    dz=.5*(HO[1]-HO[0]); P=[(K.box('strip',(.014,.080,.34),(0,0,0),rd,.004),(0,0,-.05))]+[(K.cyl(f'plug{i}',.0115,.030,(0,0,0),rd,(0,math.pi/2,0),.002),(-.014,YS[i],(-dz if i==0 else dz)-.05)) for i in(0,1)]
    for f in TT:
        p=strip(f)
        for o,d in P: o.location=tuple(p+d); o.keyframe_insert('location',frame=f)
def faces(G_,shot):
    face,b=G_['face'],G_['blink']; w=lambda *a:list(a)
    face('Bob',dict(mouthSmile=w((1,.7),(REL-10,.5),(REL+20,.8),(150,.3),(190,.0),(236,.0),(266,.5),(N,.6)),eyeWide=w((REL,.0),(REL+8,.9),(REL+40,.3),(180,.2),(210,.7),(240,.2)),jawOpen=w((REL,.0),(REL+10,.5),(REL+34,.1),(190,.0),(214,.4),(240,.1)),browInnerUp=w((REL,.2),(REL+8,.8),(150,.2),(200,1.),(N,.8)),mouthFrown=w((190,.0),(222,.7),(244,.2),(262,.0)),eyeBlink=b([22,50,REL+2,REL+40,160,206,240,272])))
    face('Luna',dict(mouthSmile=w((1,.5),(REL,.4),(REL+30,.9),(200,.8),(N,1.)),eyeWide=w((REL,.0),(REL+6,.7),(REL+30,.1)),jawOpen=w((REL,.0),(REL+12,.4),(REL+40,.1),(244,.0),(262,.35),(N,.15)),browInnerUp=w((40,.1),(REL+10,.7),(N,.4)),eyeBlink=b([16,46,80,120,150,190,232,268])))
if __name__=='__main__': print('tank foot',round(Z0,2)); print([(f,round(lev(f),3),[round(reach(i,f,RIM),2) for i in(0,1)],[round(jx(i,f),2) for i in(0,1)],[round(x,3) for x in st_(f)[1:]],[round(speed(i,f),2) for i in(0,1)]) for f in(1,60,84,90,120,150,180,200,210,220,240,270,300)])
