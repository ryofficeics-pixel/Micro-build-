"""Ep 115: Bob stands on wet sand. Luna lets water in from below: the sand turns runny and he sinks, but only to the waist. Water off: the sand locks, and a hard pull does nothing. Water on again: he leans back, and floats up flat.
Scene S. Units: people 1.7 tall; z 0 = floor; sand and deck at ZS."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,tank
BOOKS=[]; DESK_Z=0.; TOP=0.; UP=np.array([0,0,1.]); N=360; NS=dict(S=N); G=245.; ZS,XP,HX,HY=1.08,-.42,1.30,.62; XM=0.; RHO=2.0      # sand level; pool: middle, half sizes; Bob; sand is twice as heavy as he is
ON1,OFF,PULL,REL=20,98,(112,142),192; DK=XP+HX+.05      # water on, off; the pull; water on again; edge of the deck
quick=lambda f:max(sm(ON1,ON1+14,f)*(1-sm(OFF-4,OFF+8,f)),sm(REL-2,REL+10,f))
# the hiker as weighed points in the own frame: (sideways, up from the soles, volume)
def points():
    P=[]
    for z in np.linspace(.04,.78,12): P+=[(.0,z,.34/12)]      # legs, trunk with arms, head
    for z in np.linspace(.82,1.38,10): P+=[(q*.10,z,.58/30) for q in(-1,0,1)]
    for z in np.linspace(1.44,1.68,5): P+=[(q*.06,z,.08/15) for q in(-1,0,1)]
    P=np.array(P); P[:,2]/=P[:,2].sum(); return P
Q=points(); CM=float((Q[:,1]*Q[:,2]).sum()); NECK=1.12
def solve():
    x,z,a=XM,ZS-.03+CM,0.; v=np.zeros(3); sub=40; dt=1/30/sub; O=[]; I=float((Q[:,2]*(Q[:,0]**2+(Q[:,1]-CM)**2)).sum()); M=np.diag([1.,1.,I])
    for f in range(-39,N+3):
        O.append((x,z,a)); q=quick(f); kd=(1500. if f<REL else 1400.)*(3e3)**(1-q)      # drag of quick sand; of packed sand
        for _ in range(sub):
            c,s=math.cos(a),math.sin(a); u,w=Q[:,0],Q[:,1]-CM; rx,rz=u*c+w*s,-u*s+w*c; pz=z+rz; un=np.clip((ZS-pz)/.05+.5,0,1); W=Q[:,2]; F=np.zeros(3); fz=-G*W+G*RHO*W*un; F[1]=fz.sum(); F[2]=(-(rx)*fz).sum(); J=np.stack([np.stack([np.ones_like(rx),0*rx,rz],1),np.stack([0*rx,np.ones_like(rx),-rx],1)],1)      # a turns clockwise: dx=+rz da, dz=-rx da
            D=np.einsum('n,nki,nkj->ij',W*un*kd,J,J)+np.eye(3)*[.4,.4,.02]*(1+(1-q)*200)
            if f<REL:
                nx,nz=(NECK-CM)*s,(NECK-CM)*c; pull=2.2*sm(*PULL,f)*(1-sm(REL-16,REL-3,f)); F[1]+=pull*G; F[2]+=-nx*pull*G+(-a*60.)*G*.05; D[0,0]+=200*(1-q*.5)
            else: F[2]+=-G*.030*sm(REL,REL+14,f)*(1-sm(REL+40,REL+60,f))      # leans back
            v=np.linalg.solve(M/dt+D,M@v/dt+F); x+=v[0]*dt; z+=v[1]*dt; a+=v[2]*dt
    return np.array(O)
S_=None
def st(f):
    global S_
    if S_ is None: S_=solve()
    return S_[min(max(int(f)+39,0),len(S_)-1)]
Y0=-.02; XL=1.15
def carry(f):      # he tips over backwards, to the left; the solver has him tip to the right
    x,z,a=st(f); c,s=math.cos(a),math.sin(a); R=np.array([[c,0,s],[0,1,0],[-s,0,c]]); M=np.eye(4); M[:3,:3]=R; M[:3,3]=np.array([x,Y0,z])-R@np.array([0,Y0,CM]); return M
def still(p,f): M=carry(f); return M[:3,:3].T@(np.asarray(p,float)-M[:3,3])
GB=np.array([.45,-.15,ZS+.60]); GL=np.array([.90,-.15,ZS+.86]); H0,H1=100,116      # the rope: his hand, hers
jerk=lambda f:sum(math.exp(-((f-a)/4.)**2) for a in(126,142,158))
def bob_h(f,Sm):
    u=sm(H0,H1,f)*(1-sm(REL-8,REL+8,f)); v=sm(ON1+8,ON1+24,f)*(1-sm(H0,H1,f)); w=sm(REL+14,REL+50,f); S_r,S_l=Sm+[.02,-.20,0],Sm+[.02,.20,0]
    out=lambda k:(np.array([.14,k*.44,-.04+.05*math.sin(f*.35+k)]),np.array([.35,k*.93,.1]),np.array([0,0,-1.]))      # arms out for balance
    fl=lambda k:(np.array([-.02,k*.40,-.34+.03*math.sin(f*.12+k)]),np.array([.05,k*.45,-.88]),np.array([-1.,0,0]))      # floating: arms spread on the sand
    m=still(GB+[.014*jerk(f),-.012,0],f); tot=max(u,v,w); o={}
    a,b=out(-1),fl(-1); q=w/(w+u+v+1e-6); r=u/(w+u+v+1e-6); p=1-q-r; pos=(Sm+a[0])*p+(Sm+b[0])*q+m*r; o['r']=(pos,tuple(a[1]*p+b[1]*q+np.array([.86,.06,.50])*r),tuple(a[2]*p+b[2]*q+np.array([0,1.,0])*r),tot)
    a,b=out(1),fl(1); q2=w/(w+max(u,v)+1e-6); o['l']=((Sm+a[0])*(1-q2)+(Sm+b[0])*q2,tuple(a[1]*(1-q2)+b[1]*q2),tuple(a[2]*(1-q2)+b[2]*q2),tot); return o
PV=np.array([.965,.36,ZS+1.02]); LA=.15
def lever(f): return math.radians(-62+110*(sm(ON1-8,ON1+2,f)-sm(OFF-6,OFF+3,f)+sm(REL-6,REL+4,f)))
def tip(f): a=lever(f); return PV+[0,-LA*math.cos(a),LA*math.sin(a)]
def hand_l(f): u=sm(H0-10,H1,f)*(1-sm(REL-4,REL+12,f)); return GL+[.022*jerk(f),-.012,0]+np.array([.07,0,.02])*(1-u)
def rope(f,n=40):      # from her hand to his; before and after it hangs from her hand
    a=hand_l(f)+[0,.012,0]; u=sm(H0-8,H1-1,f)*(1-sm(REL-2,REL+9,f)); k=max(0,f-REL-9); hang=a+[-.05+.10*math.exp(-k/16.)*math.sin(k*.3)*(k>0),0,-.50]; g=GB+[.014*jerk(f),0,0]; e=hang*(1-u)+g*u+[0,0,.10*math.sin(math.pi*u)]; t=np.linspace(0,1,n)[:,None]; sag=max(0,.53-np.linalg.norm(e-a))*.55*(1-sm(PULL[0],PULL[0]+10,f)*(1-sm(REL-4,REL,f))); P=a+(e-a)*t; P[:,2]-=sag*4*(t*(1-t))[:,0]; d=(a-e)/np.linalg.norm(a-e); L=np.linspace(.10,.02,5)[:,None]; tail=a+np.array([.03,0,-.12])*np.linspace(1,0,8)[:-1,None]**[1,1,1.3]; return np.concatenate([tail,P,e-d*np.linspace(.01,.06,5)[:,None]*u+[0,0,0]-np.array([0,0,1.])*np.linspace(.01,.06,5)[:,None]*(1-u)])
def luna_h(f,Sm):
    t=tip(f)-[0,0,ZS]; return {'l':(hand_l(f)-[0,.0,ZS],(-.85,.02,-.45),(0,1.,0),1.),'r':(t+[.030,0,.004],(-.95,.05,-.1),(-.25,-.1,-.96),1.)}
def deck(f): M=np.eye(4); M[2,3]=ZS; return M
f0=lambda f,x,y:(0.,UP)
yw=lambda K_,a:(lambda f:(K_(f)[0]+a,)+tuple(K_(f)[1:]))      # the clips look 35 degrees aside: turn the head back
TAKES=dict(S=dict(N=N,cast=dict(
 Bob=dict(clip='shrug2',start=lambda i:12+max(0,i)*.20,floor=f0,neck=.4,curl=dict(l=(16,20,16),r=(48,62,38)),x=0,y=Y0,stand=(0,Y0),aim=-22,hold=bob_h,carry=carry,lift=lambda f:-3*sm(H0,H1,f)*(1-sm(REL-4,REL+10,f))+4*sm(REL+4,REL+40,f),keys=lambda f:(4-30*sm(ON1+14,ON1+30,f)*(1-sm(OFF-10,OFF+4,f))-34*sm(REL+70,REL+96,f),-4-12*sm(ON1+6,ON1+20,f)*(1-sm(ON1+40,ON1+58,f))+4*sm(60,100,f)+8*sm(H0,H1,f)*(1-sm(REL-4,REL+10,f))+10*sm(REL+70,REL+96,f)*0,0)),
 Luna=dict(clip='scare2',start=lambda i:150+max(0,i)*.19,floor=f0,neck=.4,curl=dict(l=(62,76,50),r=(30,40,24)),x=XL,y=.05,stand=(XL,.05),aim=196,hold=luna_h,carry=deck,lift=lambda f:5*sm(H0,H1,f)*(1-sm(REL-20,REL-4,f))+2.5*jerk(f),keys=lambda f:(56*sm(85,145,f)-14*sm(1,ON1,f)*(1-sm(ON1+4,ON1+20,f))+16*sm(REL+80,REL+100,f),-8-4*sm(ON1+20,ON1+44,f)-6*sm(REL+30,REL+70,f),0)))))
for T_ in TAKES.values():
    for c in T_['cast'].values(): c['keys']=yw(c['keys'],33)
bn=((-1.2,-6.4,4.2),(0,-.2,2.2),300)
SHOTS=dict(S=dict(N=N,who=['Bob','Luna'],bounce=bn))
def set_(G_):
    K=Kit(G_); K.park(); TT=range(K.F0,K.F0+K.T); wx=K.wood('deckx',(.45,.27,.13),(.70,.48,.27),axis=1,rough=.55); wz=K.wood('deckz',(.40,.24,.11),(.64,.43,.24),axis=2,rough=.55); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); rd=K.mat('redm',(.72,.03,.02),rough=.3,coat=.4); st_m=K.mat('steel',(.72,.72,.74),rough=.25,metal=1)
    tk=tank(K,'pool',HX,HY,ZS+.07,at=(XP,0,0),wall=.045,floor=.06)
    sd=K.mat('sand',(.74,.55,.31),rough=.78,noise=(40.,(.38,.25,.12),30.),bump=(150.,.5)); pr=next(n for n in sd.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
    for f in range(K.F0,K.F0+K.T,4): q=quick(f); w=max(q,.35*(f>OFF)); pr.inputs['Roughness'].default_value=.78-.56*w; pr.inputs['Roughness'].keyframe_insert('default_value',frame=f); pr.inputs['Coat Weight'].default_value=.6*w; pr.inputs['Coat Weight'].keyframe_insert('default_value',frame=f)
    nx,ny=270,130; X,Y=np.meshgrid(np.linspace(-HX+.008,HX-.008,nx),np.linspace(-HY+.008,HY-.008,ny),indexing='ij'); X=X+XP; g=np.random.default_rng(11); base=g.normal(0,.0016,X.shape)+.006*np.sin(3.1*X+1)*np.cos(3.7*Y)+.004*np.sin(9*X+4*Y); B=[(XP+g.uniform(-HX+.1,HX-.1),g.uniform(-HY+.08,HY-.08),g.uniform(0,6.28),g.uniform(.025,.05)) for _ in range(34)]; fr=[]
    for f in TT:
        q=quick(f); x,z,a=st(f); H=ZS+base*(1-.7*q)
        for bx,by,p_,r in B: k=q*max(0,math.sin(f*.16+p_)); H=H+.016*k*np.exp(-(((X-bx)**2+(Y-by)**2)/r**2))      # water wells up
        up=math.cos(a); sub=max(0,ZS+.03-(z-CM*max(up,0))); d=np.hypot((X-x-.02)/1.05,(Y-Y0)); H=H-.030*min(1,sub/.1)*up*np.exp(-(d/.20)**4)*(.5+.5*q)+.012*min(1,sub/.15)*up*np.exp(-((d-.30)/.06)**2)
        H=H+.0035*q*np.sin(26*d-f*.5)*np.exp(-d*2.2)
        fr.append(np.stack([X,Y,H],-1).reshape(-1,3))
    ed=[(i,0) for i in range(nx)]+[(nx-1,j) for j in range(1,ny)]+[(i,ny-1) for i in range(nx-2,-1,-1)]+[(0,j) for j in range(ny-2,0,-1)]; ei=[i*ny+j for i,j in ed]; e0=len(fr[0]); m_=len(ei); fr=[np.concatenate([v,np.c_[v[ei][:,:2],np.full(m_,.064)]]) for v in fr]
    o=K.mesh('sandm',fr[0],[(i*ny+j,(i+1)*ny+j,(i+1)*ny+j+1,i*ny+j+1) for i in range(nx-1) for j in range(ny-1)]+[(ei[(i+1)%m_],ei[i],e0+i,e0+(i+1)%m_) for i in range(m_)]+[tuple(e0+i for i in range(m_))[::-1]],sd); K.anim(o,fr)
    for p_ in list(o.data.polygons)[(nx-1)*(ny-1):]: p_.use_smooth=False
    # the deck Luna stands on
    for i in range(6): K.box(f'pl{i}',(.145,1.30,.035),(DK+.0775+.150*i,0,ZS-.0175),wx,.005)
    for sx in(0,1):
        for sy in(-1,1): K.box(f'dl{sx}{sy}',(.08,.08,ZS-.035),(DK+.06+sx*.78,sy*.58,(ZS-.035)/2),wz,.008)
    K.box('fas',(.93,.03,.13),(DK+.45,-.63,ZS-.10),K.wood('deckf',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.55),.005)
    # the tap: pipe, lever
    K.cyl('pipe',.026,1.02,(PV[0]+.05,PV[1],ZS+.51),st_m,bev=.004); K.cyl('tapb',.040,.11,(PV[0]+.035,PV[1],PV[2]),br,(0,math.pi/2,0),bev=.006); lv=K.cyl('lev',.013,LA+.05,(0,0,0),rd,bev=.004)
    for f in TT: t=tip(f); d=(t-PV)/LA; c=PV+d*(LA*.5+.012); lv.location=(PV[0]-.035,c[1],c[2]); lv.rotation_euler=(-math.atan2(d[1],d[2]),0,0); lv.keyframe_insert('location',frame=f); lv.keyframe_insert('rotation_euler',frame=f)
    rp=K.mat('rope',(.78,.66,.44),rough=.9,bump=(160.,.4)); K.tube('rope',np.array([rope(f) for f in TT]),.011,rp,10); kn=K.lathe('knot',[(.021*math.cos(a),.024*math.sin(a)) for a in np.linspace(-1.57,1.57,14)],rp,(0,0,0),24)
    for f in TT: kn.location=tuple(rope(f)[-1]); kn.keyframe_insert('location',frame=f)
def faces(G_,shot):
    face,b=G_['face'],G_['blink']; w=lambda *a:list(a)
    face('Bob',dict(mouthSmile=w((1,.5),(ON1+4,.4),(ON1+14,.0),(REL+50,.0),(REL+84,.9),(N,1.)),eyeWide=w((ON1+4,.0),(ON1+16,1.),(ON1+54,.5),(H0,.2),(REL,.1),(REL+18,.9),(REL+60,.3)),jawOpen=w((ON1+6,.0),(ON1+18,.7),(ON1+50,.25),(H0,.0),(REL+8,.0),(REL+22,.6),(REL+56,.1),(REL+90,.25),(N,.2)),browInnerUp=w((ON1+4,.1),(ON1+16,1.),(H0,.7),(REL+20,1.),(N,.5)),eyeSquint=w((H0+8,.0),(PULL[1]-20,.8),(REL-20,.8),(REL-6,.0)),mouthStretch=w((H0+8,.0),(PULL[1]-20,.7),(REL-20,.7),(REL-6,.0)),eyeBlink=b([14,ON1+34,70,H0+4,REL-4,REL+40,REL+80,REL+120,REL+150])))
    face('Luna',dict(mouthSmile=w((1,.6),(40,.6),(H0,.2),(REL,.3),(REL+60,.9),(N,1.)),mouthPress=w((H0+10,.0),(PULL[1]-18,.8),(REL-24,.8),(REL-10,.0)),browDown=w((H0+10,.0),(PULL[1]-18,.6),(REL-24,.6),(REL-10,.0)),browInnerUp=w((30,.1),(60,.6),(H0,.2),(REL+30,.7),(N,.5)),eyeWide=w((36,.0),(54,.5),(90,.1),(REL+20,.0),(REL+40,.6),(REL+80,.2)),jawOpen=w((REL+20,.0),(REL+46,.35),(REL+90,.15)),eyeBlink=b([20,56,96,130,REL-10,REL+28,REL+66,REL+110,REL+146])))
if __name__=='__main__': print('deck from',round(DK,2),[(f,[round(float(q),2) for q in st(f)],'soles under',round(float(ZS-st(f)[1]+CM*math.cos(st(f)[2])),2)) for f in(1,30,45,60,80,98,140,190,210,230,250,270,300,360)])
