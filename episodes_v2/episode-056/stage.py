"""Ep 56: a steel ball sinks. The same weight of the same steel, made into a boat, floats, and even carries another ball. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,clips,tank,pool,loft,lay,rrect
BOOKS=[]; DESK_Z=0.; TOP=0.; SLOW=4.; HX,HY,HT=2.35,1.25,2.35; LV=1.62; XB,XA=-.85,1.55; RB=.30; A0,A1,HB=(1.12,.66),(1.30,.80),.85; N=240; FB,FA,FC=6,84,152; ZA,ZC=LV+1.75,LV+.62      # tank, water height, boat, ball, half sizes of hull at floor and rim, its height; let-go frames: boat, ball, second ball
who=dict(Bob=('ep005:K',(-2.55,-2.05,0,-45),0),Luna=('ep009:U',(2.75,-2.0,0,-145),0)); bn=((-1.2,-6.4,4.2),(0,-.2,1.6),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
MASS=7.85*4/3*math.pi*(RB*4)**3; WALL=MASS/7.85/((2*A0[0]*2*A0[1]+(A0[0]+A1[0]+A0[1]+A1[1])*2*HB)*16)      # g; sheet thickness in cm if the boat weighs as much as the ball
half=lambda d:(A0[0]+(A1[0]-A0[0])*d/HB,A0[1]+(A1[1]-A0[1])*d/HB)
def vol(d):
    if d<=0: return 0.
    u=np.linspace(0,min(d,HB),40); a=np.array([4*np.prod(half(q)) for q in u])*.985; return float(((a[1:]+a[:-1])/2*np.diff(u)).sum())*64
AT=4*HX*HY*64      # water surface, cm3 per unit of height
def solve(n=N+45,sub=60):
    G_=981.; dt=1/30/SLOW/sub; z=(LV+.22)*4; v=0.; za=zc=None; a=[ZA*4,0.]; c=[ZC*4,0.]; load=MASS; inb=False; lift=0.; O=[]; hit={}
    for f in range(-39,n-39):
        O.append((z/4,a[0]/4,c[0]/4,lift))
        for _ in range(sub):
            sub_a=min(1,max(0,((LV+(O[-1][3]))*4-(a[0]-RB*4))/(2*RB*4))); Va=sub_a*4/3*math.pi*(RB*4)**3
            d=LV; w=0
            for _k in range(3): w=(vol(d+w-z/4)+Va)/AT
            lift=w; dr=LV+w-z/4
            if f>=FB: F=-load*G_+vol(dr)*G_-(1500*v+20*abs(v)*v)*min(1,max(0,dr)/.15); v+=F/(load+(45 if dr>0 else 0))*dt; z+=v*dt
            if f>=FA:
                F=-MASS*G_+Va*G_-.5*.47*math.pi*(RB*4)**2*a[1]*abs(a[1])*sub_a; a[1]+=F/(MASS+.5*Va)*dt; a[0]+=a[1]*dt
                if sub_a>0: hit.setdefault('water',f)
                if a[0]<(.10+RB)*4: a[0]=(.10+RB)*4; a[1]=-.25*a[1] if a[1]<-8 else 0.; hit.setdefault('floor',f)
            if f>=FC:
                if inb: c[0]=z+(RB+.02)*4
                else:
                    c[1]-=G_*dt; c[0]+=c[1]*dt
                    if c[0]-RB*4<z+.02*4: inb=True; v=(load*v+MASS*c[1])/(load+MASS+45); load+=MASS; hit['boat']=f
    return np.array(O),hit
SO,HIT=solve()
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); s=lambda f:SO[min(max(0,f+39),len(SO)-1)]; wt=K.mat('water',(.72,.92,.97),rough=0,trans=1,ior=1.333); st=K.mat('steel',(.74,.74,.75),rough=.14,metal=1); sh=K.mat('sheet',(.72,.73,.75),rough=.24,metal=1)
    tank(K,'tank',HX,HY,HT); fw=HIT['water']; dent=lambda f:.018*math.exp(-max(0,f-fw)/26)*(f>=fw)
    def wave(f,x,y):
        r=math.hypot(x-XA,y); q=0.
        if f>=fw: t=f-fw; q+=.055*math.exp(-t/22)*math.exp(-.55*r)*math.sin(7*r-.55*t)*sm(-.5,.4,t*.09-r)
        for g,k in((HIT.get('touch',FB+18),.022),(HIT['boat'],.030)):
            if f>=g: t=f-g; e=max(0,max(abs(x-XB)-1.2,abs(y)-.7)); q+=k*math.exp(-t/24)*math.exp(-1.0*e)*math.sin(8*e-.55*t)*sm(-.4,.3,t*.09-e)
        return q
    def hole(f):
        z,_,_,l=s(f); h=LV+l; d=h-z; e=-.006
        if d<=.002: return XB,0,[(*half(0),h)]+[(half(0)[0]-.004*i,half(0)[1]-.004*i,h-.001*i) for i in(1,2,3)]
        return XB,0,[(half(d)[0]+e,half(d)[1]+e,h)]+[(half(d*u)[0]+e,half(d*u)[1]+e,z+d*u) for u in(.66,.33,.0)]
    pool(K,'water',HX,HY,lambda f:LV+s(f)[3],wt,hole=hole,wave=wave)
    t=.022; L=[lay(rrect(A0[0]-.06,A0[1]-.06,.14),0),lay(rrect(*half(.02),.18),.02),lay(rrect(*half(HB*.5),.18),HB*.5),lay(rrect(*half(HB-.03),.18),HB-.03),lay(rrect(A1[0]+.035,A1[1]+.035,.21),HB-.03),lay(rrect(A1[0]+.045,A1[1]+.045,.22),HB-.01),lay(rrect(A1[0]+.03,A1[1]+.03,.21),HB),lay(rrect(A1[0]-t,A1[1]-t,.16),HB),lay(rrect(half(HB*.5)[0]-t,half(HB*.5)[1]-t,.16),HB*.5),lay(rrect(A0[0]-t,A0[1]-t,.16),.05),lay(rrect(A0[0]-.09,A0[1]-.09,.12),t)]
    b=loft(K,'boat',L,sh); b.data.materials.append(K.mat('hullred',(.70,.045,.03),rough=.35,coat=.4)); _n=len(L[0]); b.data.polygons.foreach_set('material_index',[1 if i<3*_n or i==(len(L)-1)*_n else 0 for i in range(len(b.data.polygons))]); pr=[(RB*math.cos(q),RB*math.sin(q)) for q in np.linspace(-math.pi/2,math.pi/2,41)[1:-1]]; A,C=[K.lathe(n,[(0,-RB)]+pr+[(0,RB)],st,(0,0,0),72) for n in('ballA','ballC')]
    for f in TT:
        z,a,c,_=s(f)
        for o,p in((b,(XB,0,z)),(A,(XA,0,a)),(C,(XB,0,c))): o.location=p; o.keyframe_insert('location',frame=f)
    for j,(x,z,r) in enumerate(((XA,ZA,FA),(XB,ZC,FC))): clips(K,f'c{j}',(x,0,z+.08),4.62,r,RB+.02)
    wd=K.wood('post',(.45,.27,.13),(.70,.48,.27),axis=2,rough=.5); wx=K.wood('beam',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); K.box('beam',(6.4,.30,.26),(.45,0,4.75),wx,.02); K.box('beamb',(.28,2.0,.24),(3.5,.95,4.75),wd,.02); K.box('post',(.32,.32,4.85),(3.5,1.85,2.43),wd,.02); K.box('foot',(1.8,1.8,.16),(3.5,1.85,.08),wx,.03)
    # drops thrown up by the ball
    g=np.random.default_rng(6); n=16; vz=g.uniform(.10,.20,n); an=g.uniform(0,6.28,n); vr=g.uniform(.010,.034,n); G2=9.81/.04/(30*SLOW)**2; q=K.lathe('b',[(0,-1),(.7,-.7),(1,0),(.7,.7),(0,1)],wt,(0,0,-9),14); U=np.array([v.co[:] for v in q.data.vertices]); F0=[tuple(p.vertices) for p in q.data.polygons]; K.bpy.data.objects.remove(q); R=g.uniform(.022,.045,n); fr=[]
    for f in TT:
        t_=f-fw; V=[]
        for i in range(n): z=LV+s(f)[3]+vz[i]*t_-.5*G2*t_*t_; r=RB*.8+vr[i]*t_; on=t_>0 and z>LV-.02; V.append(U*R[i]*(1 if on else .001)+([XA+r*math.cos(an[i])*.75,r*math.sin(an[i]),z] if on else [XA,0,.02]))
        fr.append(np.concatenate(V))
    o=K.mesh('drops',fr[0],[tuple(v+len(U)*j for v in p) for j in range(n) for p in F0],wt); K.anim(o,fr); o.visible_shadow=False
def faces(G,shot): watch(G,HIT['floor']+2,True)
if __name__=='__main__':
    print('ball g',round(MASS),'sheet mm',round(WALL*10,2),HIT)
    for f in range(0,240,12): z,a,c,l=SO[f+39]; print(f,'boat',round(z,2),'draft',round(LV+l-z,2),'of',HB,'ballA',round(a,2),'C',round(c,2),'level',round(l,3))
