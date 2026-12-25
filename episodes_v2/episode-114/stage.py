"""Ep 114: a wooden toy with sixteen little boots on two wheels rolls off a ramp and trots across a pool of corn starch and water: every quick step finds hard ground. In the middle it runs out of speed, stands still, and slowly sinks. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,tight,tank
BOOKS=[]; DESK_Z=0.; TOP=0.; N=310; G=245.; ZS=.86; HX,HY=2.55,.98; RW=.74; NF=8; AL=2*math.pi/NF; STEP=2*RW*math.sin(AL/2); WY=.30      # surface; pool; wheel over the soles; boots per wheel; angle and length of a step; wheels beside the middle
X0=-3.55; NS=8; F0,F1=8,150; SD=.64; ST=62.      # first standing place, steps taken, start and stop of the walk; depth it sinks to, how slowly (frames)
def steps():      # moment of every footfall: each step a bit slower, since the pool takes some of the speed
    v=np.array([1.*(.90**i) for i in range(NS)]); d=1/v; t=np.r_[0,np.cumsum(d)]; return F0+(F1-F0)*t/t[-1]
FT=steps()
def pose(f):      # turn of the wheels (clockwise), axle x, height over the surface
    if f<=FT[0]: a=-AL/2; k=0
    elif f>=FT[-1]: r=f-FT[-1]; return NS*AL-AL/2-0*r,X0+(NS-.5)*STEP+STEP/2-STEP/2,RW*math.cos(AL/2),NS
    else:
        k=int(np.searchsorted(FT,f,side='right')-1); u=(f-FT[k])/(FT[k+1]-FT[k]); w=.13; a=-AL/2+AL*(u+w*math.sin(2*math.pi*u)/(2*math.pi)*1.)
    px=X0+k*STEP; return k*AL+a,px+RW*math.sin(a),RW*math.cos(a),k      # rolls over the boot that stands at px
sink=lambda f:SD*(1-math.exp(-max(0,f-FT[-1]-4)/ST)) if f>FT[-1]+4 else 0.
who=dict(Bob=('ep005:K',(-2.95,-1.75,0,-45),0),Luna=('ep009:U',(2.15,-1.9,0,-155),0)); bn=((-1.2,-6.4,4.2),(0,-.2,1.6),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G_):
    K=Kit(G_); K.park(); from mathutils import Matrix as M; TT=range(K.F0,K.F0+K.T); wx=K.wood('dstand',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); wl=K.wood('dollw',(.66,.45,.25),(.88,.68,.44),axis=2,rough=.42); rd=K.mat('redm',(.72,.03,.02),rough=.3,coat=.4); bl=K.mat('bluem',(.03,.15,.55),rough=.3,coat=.4); st=K.mat('steel',(.75,.75,.77),rough=.14,metal=1); goo=K.mat('oobleck',(.50,.83,.66),rough=.20,sss=.55,sssr=(.12,.16,.14),coat=.35); so=K.mat('sole',(.03,.03,.032),rough=.6)
    tank(K,'pool',HX,HY,ZS+.10,wall=.05,floor=.08); K.box('deck',(1.75,1.7,.12),(-HX-.09-.875,0,ZS-.06),wx,.02); [K.box(f'dl{i}',(.14,1.5,ZS-.11),(-HX-.09-x,0,(ZS-.11)/2),wx,.02) for i,x in enumerate((.12,1.6))]
    nx,ny=230,92; X,Y=np.meshgrid(np.linspace(-HX+.012,HX-.012,nx),np.linspace(-HY+.012,HY-.012,ny),indexing='ij'); st_=lambda q,w:1/(1+np.exp(np.clip(q/w,-40,40))); ax=pose(N)[1]; feet=[(X0+k*STEP,s*WY,FT[k]) for k in range(NS+1) for s in(-1,1) if X0+k*STEP>-HX]; fr=[]
    box=lambda cx,cy,hx,hy:np.maximum(np.abs(X-cx)-hx,np.abs(Y-cy)-hy)
    for f in TT:
        H=np.full_like(X,ZS)
        for cx,cy,t0 in feet:
            if f<t0: continue
            q=box(cx,cy,.15,.075); k=math.exp(-(f-t0)/22.); H-=.040*k*min(1,(f-t0+1)/2)*st_(q,.010)-.013*k*np.exp(-((q-.045)/.03)**2)
        s=sink(f)
        if s>0:
            H-=.055*min(1,s/.2)*np.exp(-(((X-ax)/.85)**2+(Y/.62)**2)**1.5)
            for cy in(-WY,WY): H-=.05*min(1,s/.1)*np.exp(-np.maximum(0,box(ax,cy,min(.62,.32+s*.6),.05))/.06)
        fr.append(np.stack([X,Y,H],-1).reshape(-1,3))
    ed=[(i,0) for i in range(nx)]+[(nx-1,j) for j in range(1,ny)]+[(i,ny-1) for i in range(nx-2,-1,-1)]+[(0,j) for j in range(ny-2,0,-1)]; ei=[i*ny+j for i,j in ed]; e0=len(fr[0]); m_=len(ei); fr=[np.concatenate([v,np.c_[v[ei][:,:2],np.full(m_,.088)]]) for v in fr]
    o=K.mesh('goo',fr[0],[(i*ny+j,(i+1)*ny+j,(i+1)*ny+j+1,i*ny+j+1) for i in range(nx-1) for j in range(ny-1)]+[(ei[(i+1)%m_],ei[i],e0+i,e0+(i+1)%m_) for i in range(m_)]+[tuple(e0+i for i in range(m_))[::-1]],goo); K.anim(o,fr)
    for p_ in list(o.data.polygons)[(nx-1)*(ny-1):]: p_.use_smooth=False
    P=[]; put=lambda o,m:(o.data.transform(m),P.append(o)); Ry=lambda a:M.Rotation(a,4,'Y'); T_=lambda *v:M.Translation(v)
    b=K.lathe('barrel',tight([(0,-.235),(.17,-.235),(.21,-.21),(.27,-.08),(.28,0),(.27,.08),(.21,.21),(.17,.235),(0,.235)]),wl,(0,0,0),64); put(b,M.Rotation(math.pi/2,4,'X')); a_=K.cyl('axle',.045,.92,(0,0,0),st,bev=.01); put(a_,M.Rotation(math.pi/2,4,'X'))
    for s in(-1,1):
        h=K.cyl(f'hub{s}',.17,.10,(0,0,0),wl,bev=.02,n=64); put(h,T_(0,s*WY,0)@M.Rotation(math.pi/2,4,'X'))
        for k in range(NF):
            m=Ry(-(k*AL)); c=rd if k%2 else bl      # spoke k points down when the wheels have turned k steps
            l=K.cyl(f'leg{s}{k}',.034,RW-.22,(0,0,0),wl,bev=.006); put(l,m@T_(0,s*WY,-(RW+.02)/2-.04)); q=K.box(f'boot{s}{k}',(.27,.14,.085),(0,0,0),c,.032); put(q,m@T_(.035,s*WY,-RW+.062)); q=K.cyl(f'shaft{s}{k}',.062,.15,(0,0,0),c,bev=.015); put(q,m@T_(-.015,s*WY,-RW+.14)); q=K.box(f'sole{s}{k}',(.28,.15,.025),(0,0,0),so,.008); put(q,m@T_(.035,s*WY,-RW+.0125))
    for f in TT:
        a,x,z,k=pose(f); s=sink(f)
        for o in P: o.rotation_euler=(0,a+.05*s,0); o.location=(x,0,ZS+z-s); o.keyframe_insert('rotation_euler',frame=f); o.keyframe_insert('location',frame=f)
def faces(G_,shot): watch(G_,60,True)
if __name__=='__main__':
    print('footfalls',FT.round(1).tolist(),'at x',[round(X0+k*STEP,2) for k in range(NS+1)]); print([(f,)+tuple(round(float(q),2) for q in pose(f)[:3])+(round(sink(f),2),) for f in(0,20,40,80,120,149,151,180,240,300)])
