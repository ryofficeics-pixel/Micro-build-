"""Ep 75: two sewing needles, each on a slice of cork in a dish of water. One was stroked with a magnet. Let go, it swings round and points north, like the compass between them; the other stays where it is. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,clips,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; N=394; REL=144; NORTH=math.radians(62); DX=1.62; RD,HD=1.22,.50; LV=.33; RC,TC=.40,.10; LN=1.20      # dish, water height, cork, needle length
M_=.018; BH=25e-6; MN=.5e-3; MC=math.pi*(RC*.04)**2*TC*.04*200; I_=MN*(LN*.04)**2/12+MC*(RC*.04)**2/2+.45*MC*5*(RC*.04)**2*.2; W2=M_*BH/I_; CD=.30*2*math.sqrt(W2)
def solve(a0,m,sub=40):
    a,w=a0,0.; O=[]
    for f in range(-39,N+6):
        O.append(a)
        if f<REL: continue
        for _ in range(sub): dt=1/30/sub; w+=(-W2*m*math.sin(a-NORTH)-CD*w)*dt; a+=w*dt
    return O
SM=solve(NORTH-math.radians(158),1.); SP=solve(NORTH-math.radians(98),0.)
who=dict(Bob=('ep005:K',(-2.55,-2.0,0,-50),0),Luna=('ep009:U',(2.55,-2.0,0,-145),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); en=K.mat('enamel',(.88,.88,.85),rough=.18,coat=.6); rim=K.mat('rimblue',(.04,.10,.34),rough=.25,coat=.5); wt=K.mat('water',(.85,.95,.98),rough=0,trans=1,ior=1.333); ck=K.mat('cork',(.58,.38,.21),rough=.9,bump=(30.,.25)); st=K.mat('needle',(.75,.75,.77),rough=.16,metal=1); rd=K.mat('tipred',(.75,.04,.03),rough=.35,coat=.3); br=K.mat('brass',(.80,.56,.20),rough=.24,metal=1); pap=K.mat('dialp',(.90,.88,.81),rough=.6); ik=K.mat('inkp',(.03,.03,.04),rough=.6)
    for nm,x,SO in(('plain',-DX,SP),('magnet',DX,SM)):
        s=lambda f:SO[min(max(0,f+39),len(SO)-1)]; K.lathe(nm+'dish',[(0,.03),(.72,.03),(.75,0),(.80,.0),(1.02,.10),(RD,HD-.03)],en,(x,0,0),96); K.lathe(nm+'dishin',[(RD+.03,HD),(RD-.03,HD-.02),(.99,.16),(.76,.075),(0,.07)],en,(x,0,0),96); K.lathe(nm+'rim',[(RD-.02,HD-.03),(RD+.045,HD-.035),(RD+.06,HD),(RD+.03,HD+.025),(RD-.025,HD+.0)],rim,(x,0,0),96)
        rw=.99+(RD-.03-.99)*(LV-.16)/(HD-.18)+.02; n,k=72,26; a=np.linspace(0,2*math.pi,n,endpoint=False); rr=np.r_[1e-3,np.linspace(.06,rw,k)]; fr=[]
        for f in TT: h=.010*math.exp(-max(0,f-REL)/22)*np.sin(9*rr-.75*(f-REL))*min(1,max(0,f-REL)/3); fr.append(np.stack([np.outer(rr,np.cos(a)),np.outer(rr,np.sin(a)),np.repeat((LV+h)[:,None],n,1)],-1).reshape(-1,3)+[x,0,0])
        m=len(rr); base=[(rw,LV-.01),(.98,.155),(.75,.068),(1e-3,.066)]; ex=np.concatenate([np.stack([r*np.cos(a)+x,r*np.sin(a),np.full(n,z)],1) for r,z in base]); fr=[np.concatenate([q,ex]) for q in fr]; o=K.mesh(nm+'water',fr[0],[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j)[::-1] for i in range(m+3) for j in range(n)],wt); K.anim(o,fr)
        c=K.cyl(nm+'cork',RC,TC,(0,0,0),ck,bev=.012); nd=K.lathe(nm+'needle',[(0,-LN/2),(.012,-LN/2+.02),(.019,-LN/2+.14),(.019,LN/2-.32),(.012,LN/2-.12),(0,LN/2)],st,(0,0,0),16); eye=K.cyl(nm+'eye',.008,.05,(0,0,0),ik); tp=K.lathe(nm+'tip',[(0,LN/2+.004),(.016,LN/2-.12),(.0225,LN/2-.32),(.0225,LN/2-.34),(0,LN/2-.34)],rd,(0,0,0),16)
        for f in TT:
            q=s(f); up=.0 if f<REL else .006*math.exp(-(f-REL)/18)*math.sin((f-REL)*.6); z=LV+TC*.28+up; c.location=(x,0,z); c.rotation_euler=(0,0,q); [o.keyframe_insert(p,frame=f) for o in(c,) for p in('location','rotation_euler')]
            for o in(nd,tp): o.rotation_mode='QUATERNION'; o.rotation_quaternion=K.V((math.cos(q),math.sin(q),0)).to_track_quat('Z','Y'); o.location=(x,0,z+TC/2+.017); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_quaternion',frame=f)
            eye.location=(x-math.cos(q)*(LN/2-.07),-math.sin(q)*(LN/2-.07),z+TC/2+.017); eye.keyframe_insert('location',frame=f)
        clips(K,nm+'tw',(x,0,LV+TC*.78+.017),6.8,REL,.035,ax=int(nm=='plain'),lift=5.)
    # compass in the middle
    cy=-.62; K.lathe('case',[(0,0),(.60,0),(.66,.04),(.68,.10),(.68,.26),(.64,.30),(.60,.28),(.60,.12),(0,.12)],br,(0,cy,0),96); K.lathe('dial',[(0,.135),(.595,.135),(.595,.125)],pap,(0,cy,0),96); K.lathe('cglass',[(0,.262),(.60,.262),(.60,.272),(0,.272)],K.mat('cg',(.98,.99,.99),rough=0,trans=1,ior=1.45),(0,cy,0),64).visible_shadow=False; K.cyl('pivot',.03,.10,(0,cy,.18),br)
    for i in range(24): t=NORTH+i*math.pi/12; L=.13 if i%6==0 else .07; r=.55-L/2; K.box(f'ct{i}',(L,.022 if i%6==0 else .010,.004),(r*math.cos(t),cy+r*math.sin(t),.137),ik,.001,(0,0,t))
    for w,L,m in((0,.43,rd),(math.pi,.43,K.mat('white',(.86,.86,.84),rough=.4))):
        o=K.mesh(f'cn{w:.0f}',[(0,-.055,0),(L,0,0),(0,.055,0),(0,-.055,.014),(L,0,.014),(0,.055,.014)],[(0,2,1),(3,4,5),(0,1,4,3),(1,2,5,4)],m,False)
        for f in TT: q=NORTH+w+.035*math.sin(f*.09)*math.exp(-max(0,f)/200); o.location=(0,cy,.205); o.rotation_euler=(0,0,q); o.keyframe_insert('rotation_euler',frame=f)
def faces(G,shot): watch(G,REL+26,True)
if __name__=='__main__':
    print('period %.1f s, I %.1e'%(2*math.pi/math.sqrt(W2),I_)); print([(f,round(math.degrees(SM[f+39]-NORTH))) for f in range(40,290,15)])
