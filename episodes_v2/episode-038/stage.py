"""Ep 38: a pencil looks broken where it enters the water. Nothing about the bend is drawn: the picture is traced ray by ray through the real shapes of glass and water. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,glassware,liquid,watch
BOOKS=[]; DESK_Z=0.; TOP=0.; RJ,HJ=1.0,3.0; LV=2.05; ZL=9.5; SLOW=2.; G_=9.81/.04/(30*SLOW)**2; V0=.12; RS=.075; F1,F2=0,82      # lip height, fall per frame^2, stream
who=dict(Bob=('ep005:K',(-1.95,-1.05,0,-45),0),Luna=('ep009:U',(2.0,-1.05,0,-150),0)); bn=((-1.2,-6.4,4.2),(0,-.2,1.6),300)
SHOTS={s:dict(N=n,who=['Bob','Luna'],cast=who,bounce=bn) for s,n in(('H',130),('T',130),('L',130))}
fall=lambda t:V0*t+.5*G_*t*t if t>0 else 0.
T0=(-V0+math.sqrt(V0*V0+2*G_*(ZL-.2)))/G_; TA,TB=F1+T0,F2+T0      # the water arrives, the last of it arrives
def lev(shot,f): return LV if shot!='T' else LV*min(1,max(0,(f-TA)/(TB-TA)))
def lift(shot,f): return 0. if shot!='L' else 3.6*sm(16,84,f)
def set_(G):
    K=Kit(G); shot=G['shot']; K.park(); wt=K.mat('water',(.86,.95,.98),rough=0,trans=1,ior=1.333); glassware(K,'jar',(0,0,0),RJ,HJ)
    liquid(K,'waterJ',(0,0,0),RJ,HJ,lambda f:lev(shot,f),wt,wave=lambda f,r,q:(.016*math.exp(-1.6*r)*math.sin(10*r-1.1*f)*sm(TA,TA+6,f)*(1-sm(TB,TB+34,f)) if shot=='T' else 0)+(.010*math.sin(6*r-.8*f)*sm(18,26,f)*(1-sm(70,110,f)) if shot=='L' else 0))
    if shot=='T':
        n,k=60,20; fr=[]
        for f in range(K.F0,K.F0+K.T):
            a=min(fall(f-F1),ZL-(.14+lev(shot,f))+.02); b=fall(f-F2); V=[]
            for i in range(n):
                s=b+(a-b)*i/(n-1); r=RS*math.sqrt(V0*2/math.sqrt(V0*V0*4+2*G_*s))*(1+.05*math.sin(s*5-f*1.3)) if a>b+.01 else 0; r*=min(1,i*.5+.02,(n-1-i)*.5+(.6 if a>=ZL-(.14+lev(shot,f)) else .02)); V+=[(r*math.cos(q),r*math.sin(q),ZL-s if a>b+.01 else -5) for q in np.linspace(0,2*np.pi,k,endpoint=False)]
            fr.append(np.array(V))
        o=K.mesh('stream',fr[0],[(i*k+j,(i+1)*k+j,(i+1)*k+(j+1)%k,i*k+(j+1)%k) for i in range(n-1) for j in range(k)],wt); K.anim(o,fr); o.visible_shadow=False
    L=4.7; ps=[K.lathe('pencilT',[(0,0),(.014,.02),(.036,.10)],K.mat('lead',(.03,.03,.035),rough=.4),(0,0,0),24),K.lathe('pencilW',[(.036,.10),(.12,.42)],K.mat('sharp',(.72,.50,.28),rough=.7),(0,0,0),24),K.lathe('pencilB',[(.12,.42),(.12,L)],K.mat('pencilbody',(.90,.50,.02),rough=.35,coat=.5),(0,0,0),6),K.lathe('pencilF',[(.122,L),(.128,L+.01),(.128,L+.08),(.12,L+.10),(.128,L+.12),(.128,L+.21),(.122,L+.22)],K.mat('ferrule',(.70,.66,.50),rough=.25,metal=1),(0,0,0),40),K.lathe('pencilE',[(.118,L+.22),(.118,L+.42),(.10,L+.46),(0,L+.47)],K.mat('rubber',(.72,.22,.24),rough=.8),(0,0,0),40)]
    # leaning: tip on the floor of the glass on the left, side resting on the rim at the right
    P0=np.array([-.12,-.22,.16]); P1=np.array([RJ-.135,.10,HJ]); d=(P1-P0)/np.linalg.norm(P1-P0); q=K.V(d).to_track_quat('Z','Y')
    for f in range(K.F0,K.F0+K.T):
        at=P0+d*lift(shot,f)
        for o in ps: o.rotation_mode='QUATERNION'; o.rotation_quaternion=q; o.location=at; o.keyframe_insert('location',frame=f)
def faces(G,shot): watch(G,dict(H=60,T=58,L=70)[shot],shot!='H')
if __name__=='__main__': print('water arrives',round(TA,1),'ends',round(TB,1),'pour lasts',round((TB-TA)/30/SLOW,2),'s real; volume ml',round(math.pi*(.95*.04)**2*LV*.04*1e6))
