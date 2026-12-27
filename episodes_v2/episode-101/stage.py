"""Ep 101: two rods. On the left one a small rubber ball, on the right one the same small ball sitting on a big heavy one. The small balls start at the same height; pins are pulled, both fall. Alone it comes back lower than it started; from the big ball's back it shoots up to the top. Second half: the crash once more, slower. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; N=408; G=245.; ZB=.20; R,r=.50,.20; H=.90; E=.85; MR=(R/r)**3; XL,XR_=-1.05,.95; ROD=6.35      # base top; balls; drop of the big ball; bounce; mass ratio; rods and their height
RUN=[(-40,236,86,7.),(236,450,278,16.)]      # first and last frame, release, times slowed
ZS=ZB+H+2*R+r      # start of both small balls' middles
def solve():
    O={}
    for a,b,rel,slow in RUN:
        z=np.array([ZS,ZB+H+R,ZS]); v=np.zeros(3); sub=200; dt=1/30/slow/sub      # alone, big, small on top
        for f in range(a,b):
            O[f]=tuple(z)
            if f<rel: continue
            for _ in range(sub):
                v-=G*dt; z=z+v*dt
                for i,q in((0,r),(1,R)):
                    if z[i]<ZB+q and v[i]<0: z[i]=ZB+q; v[i]*=-(E if v[i]<-2 else 0)
                if z[2]-z[1]<R+r and v[2]<v[1]:
                    z[2]=z[1]+R+r; e=E if v[1]-v[2]>2 else 0.; p=MR*v[1]+v[2]; d=v[2]-v[1]; v[1]=(p+e*d)/(MR+1); v[2]=v[1]-e*d
                if f>=rel+4: v*=1-.12*dt      # rubbing on the rod
    return O
SO=solve(); at=lambda f:SO[min(max(-39,f),449)]
who=dict(Bob=('ep005:K',(-2.35,-1.5,0,-50),0),Luna=('ep009:U',(2.30,-1.55,0,-145),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.4),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G_):
    K=Kit(G_); K.park(); TT=range(K.F0,K.F0+K.T); wd=K.wood('postw',(.18,.09,.04),(.38,.21,.10),axis=0,rough=.45); wz=K.wood('postz',(.18,.09,.04),(.38,.21,.10),axis=2,rough=.45); st=K.mat('steel',(.72,.72,.74),rough=.12,metal=1); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); sl=K.mat('slate',(.05,.055,.06),rough=.45); ye=K.mat('yellowr',(.90,.50,.02),rough=.32,coat=.5); bl=K.mat('bluer',(.03,.14,.52),rough=.32,coat=.5); wh=K.mat('white',(.86,.88,.90),rough=.35,coat=.4); rd=K.mat('redm',(.72,.03,.02),rough=.3,coat=.4)
    K.box('base',(3.5,1.9,ZB-.05),(-.05,.20,(ZB-.05)/2),wd,.03); K.box('stone',(3.3,1.0,.06),(-.05,0,ZB-.03),sl,.012)
    def ball(nm,q,m,x,band):      # drilled through for the rod
        h=.035; a0=math.asin(h/q); o=K.lathe(nm,tight([(h,-q*math.cos(a0))]+[(q*math.cos(t),q*math.sin(t)) for t in np.linspace(-math.pi/2+a0,math.pi/2-a0,60)]+[(h,q*math.cos(a0))]),m,(x,0,0),96); b=K.lathe(nm+'b',[((q+.0015)*math.cos(t),(q+.0015)*math.sin(t)) for t in np.linspace(-.13,.13,9)],band,(x,0,0),96); return o,b
    A=ball('alone',r,ye,XL,wh); B=ball('big',R,bl,XR_,wh); C=ball('small',r,ye,XR_,wh)
    for f in TT:
        for o,z in zip((A,B,C),at(f)):
            for q in o: q.location.z=z; q.keyframe_insert('location',frame=f)
    for nm,x,zp in(('L',XL,ZS-r-.024),('R',XR_,ZB+H-.024)):
        K.cyl('rod'+nm,.026,ROD,(x,0,ZB+ROD/2),st,bev=.006); K.lathe('knob'+nm,[(0,-.09)]+[(.09*math.cos(t),.09*math.sin(t)) for t in np.linspace(-1.4,1.4,20)]+[(0,.09)],rd,(x,0,ZB+ROD+.05),40)
        K.box('back'+nm,(.17,.17,zp-ZB+.20),(x,.92,ZB-.05+(zp-ZB+.20)/2),wz,.02); K.cyl('sleeve'+nm,.055,.42,(x,.92,zp),br,(math.pi/2,0,0),.01); p=K.cyl('pin'+nm,.022,1.30,(x,.60,zp),st,(math.pi/2,0,0),.006); k=K.cyl('pull'+nm,.06,.07,(x,1.28,zp),rd,(math.pi/2,0,0),.012)
        for f in TT:
            rel=RUN[0][2] if f<236 else RUN[1][2]; d=.80*sm(rel-3,rel+1,f)
            for o,y in((p,.60),(k,1.28)): o.location=(x,y+d,zp); o.keyframe_insert('location',frame=f)
    # white ring on the back wall height: a thin marker at the start height on both rods' line
    K.cyl('mark',.012,2.0+.5,(-.05,.92,ZS),wh,(0,math.pi/2,0),.003)
def faces(G_,shot): watch(G_,60,True)
if __name__=='__main__':
    print('mass ratio',round(MR,1),'start',ZS,'rod top',ZB+ROD); print([(f,)+tuple(round(q,2) for q in at(f)) for f in list(range(84,236,8))]); print([(f,)+tuple(round(q,2) for q in at(f)) for f in range(278,400,8)]); t=max(at(f)[2] for f in range(86,236)); a=max(at(f)[0] for f in range(125,236)); print('small rises to',round(t,2),'=',round((t-ZS)/H,1),'drops above the start; alone',round(a,2))
