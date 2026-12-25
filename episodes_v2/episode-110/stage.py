"""Ep 110: a little man of three marshmallows stands under a glass bell. A pump takes the air out in strokes and he swells up; then a tap lets the air back in, and he shrinks to a wrinkled dwarf. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; N=300; ZB=.52; R0,H0=.40,.66; RJ,HJ=1.36,3.75      # base plate top; one marshmallow; bell jar
STROKES=[24,48,72,96,120]; AIR=196      # pump strokes; tap opened
def press(f):      # pressure under the bell, 1 = outside
    p=1.
    for s in STROKES: p*=1-.36*sm(s,s+17,f)
    return p if f<AIR else 1-(1-p)*math.exp(-(f-AIR)/11.)
def solve():      # volume of the foam: its gas against pressure and sticky sugar; some gas leaks out while it is stretched
    v=1.; m=1.; O=[]
    for f in range(-39,N+6):
        O.append(v); p=press(f); goal=.12+.88*m/(p+.075*max(0,v-1)); goal=min(goal,3.6); v+=(goal-v)*(1/7. if goal>v else 1/5.); m-=.0015*max(0,v-1.2)
    return O
VO=solve(); vol=lambda f:VO[min(max(0,f+39),len(VO)-1)]
who=dict(Bob=('ep005:K',(-2.15,-1.75,0,-45),0),Luna=('ep009:U',(2.15,-1.8,0,-145),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.2),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G_):
    K=Kit(G_); K.park(); from mathutils import Matrix as M; TT=range(K.F0,K.F0+K.T); wd=K.wood('postw',(.18,.09,.04),(.38,.21,.10),axis=0,rough=.45); st=K.mat('steel',(.75,.75,.77),rough=.14,metal=1); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); gl=K.mat('bellglass',(.985,.99,.99),rough=0,trans=1,ior=1.46); ru=K.mat('rubber',(.02,.02,.022),rough=.55); wh=K.mat('dial',(.90,.90,.87),rough=.5); bk=K.mat('ink',(.02,.02,.022),rough=.4); rd=K.mat('redm',(.72,.03,.02),rough=.3,coat=.4); ch=K.mat('choc',(.055,.020,.010),rough=.30,coat=.4); pr=K.mat('pretzel',(.42,.18,.06),rough=.45,coat=.3)
    mm=K.mat('mallow',(.95,.93,.90),rough=.75,sss=.6,sssr=(.16,.13,.11),bump=(48.,.12))
    K.box('base',(3.7,3.1,.20),(0,.05,.10),wd,.04); K.cyl('plate',RJ+.17,ZB-.20,(0,0,.20+(ZB-.20)/2),st,bev=.03,n=128); K.lathe('seal',[(RJ+.03+.05*math.cos(a),ZB+.012+.022*math.sin(a)) for a in np.linspace(0,2*math.pi,17)],ru,(0,0,0),128)
    q=np.linspace(0,math.pi/2,26); zs=HJ-1.05; o=[(RJ+.06,ZB+.03),(RJ+.06,ZB+.09),(RJ,ZB+.13),(RJ,ZB+zs)]+[(RJ*math.cos(a)**.92 if a<1.5 else 0.12,ZB+zs+1.05*math.sin(a)) for a in q[1:-1]]; top=ZB+HJ; i=[(max(r-.05,.0),z-(.0 if z<ZB+zs else .05*math.sin(min(1,(z-ZB-zs)/1.05)*math.pi/2))) for r,z in o[2:]]; ks=[(.12,top+.02),(.13,top+.08),(.21,top+.18),(.21,top+.27),(.12,top+.35),(0,top+.36)]
    b=K.lathe('bell',tight(o+ks+[(0,top-.05)]+i[::-1]+[(RJ-.05,ZB+.03),(RJ+.06,ZB+.03)]),gl,(0,0,0),128); b.visible_shadow=False
    # marshmallow man: outline per piece, stacked; wrinkles come when it falls back
    na=96; an=np.linspace(0,2*np.pi,na,endpoint=False); n1=44; t_=np.linspace(-np.pi/2,np.pi/2,n1); g=np.random.default_rng(7); sc=(1.06,.94,.86)
    def piece(f,k):      # outline points; returns ring array (n1, na, 3) about the middle of the foot
        v=vol(f); s=v**(1/3); R=R0*sc[k]*s*1.0; H=H0*sc[k]*s*.97; e=.42+.16*sm(1.2,3.2,v); wr=max(0,(1.15-v)/.45)*sm(AIR,AIR+22,f)*(f>AIR); c=np.sign(np.cos(t_))*np.abs(np.cos(t_))**e; z=(np.sign(np.sin(t_))*np.abs(np.sin(t_))**e+1)/2; rr=R*c; bul=1+.07*sm(1.2,3.,v)*np.sin(np.pi*z); A,Zz=np.meshgrid(an,z); w=np.zeros_like(A); h=np.random.default_rng(20+k)
        for _ in range(7): m=h.integers(3,15); w+=h.uniform(.4,1)*np.sin(m*A+h.uniform(0,6.28)+h.uniform(-5,5)*Zz)*np.sin(h.uniform(3,9)*Zz+h.uniform(0,6))
        rad=(rr*bul)[:,None]*(1+.055*wr*w); ze=(H*z)[:,None]*(1-.05*wr*(1+np.sin(2*A+k))*Zz); return np.stack([rad*np.cos(A),rad*np.sin(A),ze],-1),R*(1+.07*sm(1.2,3.,v)),H*(1-.05*wr)
    P=[[piece(f,k) for k in range(3)] for f in TT]; Fq=[(i*na+j,i*na+(j+1)%na,(i+1)*na+(j+1)%na,(i+1)*na+j) for i in range(n1-1) for j in range(na)]; lift=[]
    for k in range(3):
        fr=[]
        for p_ in P: z0=ZB+.003+sum(p_[j][2]-.030 for j in range(k)); fr.append(p_[k][0].reshape(-1,3)+[0,0,z0]); 
        o=K.mesh(f'mallow{k}',fr[0],Fq,mm); K.anim(o,fr)
    def dot(nm,r,m,k,az,u):      # sits on the skin of piece k at height u (0..1), pushed out with it
        o=K.lathe(nm,[(r*math.cos(a),r*.6*math.sin(a)) for a in np.linspace(-1.57,1.57,14)],m,(0,0,0),24); o.data.transform(M.Rotation(math.pi/2,4,'X'))
        for f,p_ in zip(TT,P):
            G3,R,H=p_[k]; i=int(np.argmin(np.abs(G3[:,0,2]/H-u))); j=int(round(((-math.pi/2+az)%(2*math.pi))/(2*math.pi)*na))%na; z0=ZB+.003+sum(p_[j2][2]-.030 for j2 in range(k)); v=G3[i,j]; o.location=(v[0]*1.005,v[1]*1.005,z0+v[2]); o.rotation_euler=(0,0,az); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
        return o
    for s in(-1,1): dot(f'eye{s}',.042,ch,2,s*.42,.62)
    for i in range(5): a=-.5+.25*i; dot(f'mouth{i}',.022,ch,2,a,.27+.10*abs(a)**1.3*2)
    dot('nose',.050,rd,2,0,.45); [dot(f'but{i}',.045,ch,1,0,.30+.38*i) for i in range(2)]
    for s in(-1,1):      # pretzel arms: stuck in the middle piece, carried outward
        o=K.tube(f'arm{s}',[(-.10*s,0,0),(.20*s,-.02,.06),(.36*s,-.05,.20)],.030,pr,10); o2=K.tube(f'hand{s}',[(.27*s,-.035,.12),(.40*s,-.08,.10)],.022,pr,8)
        for f,p_ in zip(TT,P):
            z0=ZB+.003+p_[0][2]-.030; 
            for q_ in(o,o2): q_.location=(s*p_[1][1]*.97,-.02,z0+.62*p_[1][2]); q_.keyframe_insert('location',frame=f)
    # dial on the foot, hose, pump with its handle, tap
    y0=-RJ-.17; K.cyl('dialb',.21,.10,(0,y0-.05,.37),br,(math.pi/2,0,0),.02,n=64); K.cyl('dialf',.175,.012,(0,y0-.105,.37),wh,(math.pi/2,0,0),.003,n=64); ne=K.box('needle',(.016,.008,.15),(0,0,0),rd,.002); [setattr(v,'co',v.co+K.V((0,0,.055))) for v in ne.data.vertices]; ne.location=(0,y0-.118,.37)
    for i in range(9): t=-2.2+4.4*i/8; K.box(f'dt{i}',(.010,.006,.03),(.148*math.sin(t),y0-.113,.37+.148*math.cos(t)),bk,.001,rot=(0,t,0))
    xp,yp=2.25,.75; K.cyl('pfoot',.34,.10,(xp,yp,.05),wd,bev=.02,n=64); K.cyl('pump',.20,1.35,(xp,yp,.10+.675),br,bev=.02,n=64); K.cyl('pcap',.225,.09,(xp,yp,1.47),st,bev=.015,n=64); rod=K.cyl('prod',.045,1.30,(xp,yp,0),st,bev=.006); hd=K.cyl('phand',.06,.62,(xp,yp,0),wd,(0,math.pi/2,0),.02)
    K.tube('hose',[(xp-.18,yp,.28),(xp-.45,yp-.05,.20),(xp-.62,yp-.25,.25),(RJ+.10,.25,.36)],.055,ru,14); tp=K.cyl('tapb',.055,.26,(-RJ-.27,0,.36),br,(0,math.pi/2,0),.01); tk=K.box('tapk',(.05,.26,.06),(-RJ-.33,0,.44),rd,.015)
    for f in TT:
        u=0.
        for s in STROKES: u+=sm(s,s+17,f)-sm(s+17,s+24,f)
        rod.location=(xp,yp,.98+.95*u); hd.location=(xp,yp,1.63+.95*u); ne.rotation_euler=(0,-2.2+4.4*press(f),0); tk.rotation_euler=(0,0,math.pi/2*sm(AIR-7,AIR,f))
        rod.keyframe_insert('location',frame=f); hd.keyframe_insert('location',frame=f); ne.keyframe_insert('rotation_euler',frame=f); tk.keyframe_insert('rotation_euler',frame=f)
def faces(G_,shot): watch(G_,60,True)
if __name__=='__main__': print([(f,round(press(f),2),round(vol(f),2),round(vol(f)**(1/3),2)) for f in(0,40,60,85,110,140,180,196,204,212,225,250,290)],'tallest',round(3*H0*max(VO)**(1/3)*.97,2))
