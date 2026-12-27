"""Ep 130: a steel ball on a string is let go right at Luna's nose, swings away and comes back. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,gantry
BOOKS=[]; DESK_Z=0.; TOP=0.; N=450; REL=142; SLOW=3.; G_=245.; PZ,L,R=4.45,3.50,.27; ZC=1.42; TH0=math.acos((PZ-ZC)/L); LOSS=.018; XL=L*math.sin(TH0)+R+.30      # pivot height, string to ball centre, ball radius, height of the ball at the start; share of the swing lost per swing (chosen); where Luna stands
def solve():
    c=2*LOSS/(2*math.pi*math.sqrt(L/G_)); y=np.array([TH0,0.]); n=40; h=1/30/SLOW/n; O=[y.copy()]; q=lambda y:np.array([y[1],-G_/L*math.sin(y[0])-c*y[1]])
    for _ in range(N+6-REL):
        for _ in range(n): a=q(y); b=q(y+h/2*a); d=q(y+h/2*b); e=q(y+h*d); y=y+h/6*(a+2*b+2*d+e)
        O.append(y.copy())
    return np.array(O)
SO=solve(); th=lambda f:SO[min(max(0,f-REL),len(SO)-1),0]; ball=lambda f:(L*math.sin(th(f)),0.,PZ-L*math.cos(th(f)))
who=dict(Bob=('ep005:K',(-3.05,-.75,0,-60),0),Luna=('ep009:U',(XL,.0,0,-127),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G):
    from mathutils import Matrix as M
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); st=K.mat('steel',(.62,.63,.65),rough=.13,metal=1); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); co=K.mat('cordm',(.78,.70,.52),rough=.8); wd=K.wood('hold',(.45,.27,.13),(.70,.48,.27),axis=2,rough=.5); re=K.mat('red',(.78,.06,.03),rough=.3,coat=.5)
    gantry(K,-.75,.75,PZ+.16,0,back=1.7); K.cyl('hook',.05,.10,(0,0,PZ+.0),br,None,.012,24)
    b=K.lathe('ball',[(R*math.sin(v),-R*math.cos(v)) for v in np.linspace(0,math.pi,72)],st,n=96); band=K.lathe('ballband',[(R*1.004*math.sin(v),-R*1.004*math.cos(v)) for v in np.linspace(1.44,1.70,10)],re,n=96); cap=K.cyl('ballcap',.065,.09,(0,0,0),br,None,.015,32); cap.data.transform(M.Translation((0,0,R+.02)))
    s=K.cyl('string',.018,L-R-.05,(0,0,0),co,None,.004,12); s.data.transform(M.Translation((0,0,-(L-R-.05)/2)))
    for o in(b,band,cap): K.key(o,lambda f:(ball(f),(0,-th(f),0)))
    K.key(s,lambda f:((0,0,PZ),(0,-th(f),0)))
    # the paddle that holds the ball until it is drawn back into its post
    c=ball(1); t=(math.cos(TH0),math.sin(TH0)); px,pz=c[0]-t[0]*(R+.022),c[2]-t[1]*(R+.022); pd=K.box('paddle',(.04,.30,.32),(0,0,0),wd,.012); rd=K.cyl('paddlerod',.028,1.5,(0,0,0),br,(math.pi/2,0,0),.008,20); K.box('paddlepost',(.24,.24,pz+.16),(px-.03,1.25,(pz+.16)/2),wd,.02); K.box('paddlefoot',(.8,.8,.10),(px-.03,1.25,.05),wd,.02)
    y=lambda f:.62*sm(REL-4,REL+1,f); K.key(pd,lambda f:((px,y(f),pz),(0,-TH0,0))); K.key(rd,lambda f:((px-.03,y(f)+.88,pz),None))
    if 'PF' in G and 'Luna_pose' in G['PF']: h=K.joint('Luna','head'); print('LUNA head x',h[:,0].min().round(3),h[:,0].max().round(3),'y',h[:,1].mean().round(3),'z',h[:,2].mean().round(3),'ball edge at the start',round(c[0]+R,3))
def faces(G,shot): watch(G,REL+64,False)
if __name__=='__main__':
    x=np.array([ball(f)[0] for f in range(1,N)]); pk=[(f+1,round(40*(x[0]-x[f]),1)) for f in range(REL+5,N-2) if x[f]>x[f-1] and x[f]>=x[f+1]]; print('start angle',round(math.degrees(TH0),1),'x',round(x[0],2),'Luna at',round(XL,2)); print('comes back at frame, mm short of the start:',pk); print('lowest point above desk',round(PZ-L-R,2),'top speed m/s',round(math.sqrt(2*9.81*(L*(1-math.cos(TH0))*.04)),2),'ball g',round(4/3*math.pi*(R*4)**3*7.85))
