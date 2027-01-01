"""Ep 33: Bob lets the first ball of a big Newton's cradle go; the last ball jumps at Luna, the three between do not move. She tries two balls: two come out.
Scenes: H (Bob and one ball), T (Luna and two balls). Every collision is solved pair by pair (restitution .985), shown SLOW times slower. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm
BOOKS=[]; DESK_Z=0.; TOP=0.; N=5; RB=.30; LL=2.30; HR=3.46; SLOW=3.6; WY=.62; HX=2.0; pi=math.pi; fl=lambda f,x,y:(0.,np.array([0,0,1.]))
X0=[(i-2)*2*RB for i in range(N)]; A0=.47; F0_=dict(H=42,T=46); NS=dict(H=190,T=200)
def solve(lift,f0,n,A=A0,e=.985):
    """lift: balls held back at angle A until frame f0 -> angles (frames 1..n x 5), frames of the blows"""
    l=LL*.04; d=2*RB*.04*1.0008; q=np.zeros(N); q[:lift]=-A; w=np.zeros(N); dt=1/30/SLOW/160; out=[]; hits=[]
    for f in range(1,n+1):
        out.append(q.copy())
        if f<f0: continue
        for _ in range(160):
            w+=(-9.81/l*np.sin(q)-.02*w)*dt; q+=w*dt
            for _ in range(12):
                hit=False
                for i in range(N-1):
                    if l*(math.sin(q[i+1])-math.sin(q[i]))+d<=2*RB*.04 and w[i]>w[i+1]+1e-6:
                        a,b=w[i],w[i+1]; s,D=(a+b)/2,(a-b)*(e if a-b>.3 else 0)/2; w[i],w[i+1]=s-D,s+D; hit=True
                        if a-b>2 and (not hits or f>hits[-1]+6): hits.append(f)
                if not hit: break
            for i in range(N-1):
                g=l*(q[i+1]-q[i])+d-2*RB*.04
                if g<0: q[i]+=g/2/l; q[i+1]-=g/2/l
    return np.array(out),hits
SOL={s:solve(dict(H=1,T=2)[s],F0_[s],NS[s]) for s in NS}
ball=lambda s,i,f:(lambda q:(X0[i]+LL*math.sin(q),HR-LL*math.cos(q)))(SOL[s][0][min(max(int(f),1),NS[s])-1][i])
bx,bz=ball('H',0,1); BX=bx-.38                                                           # Bob stands at the left end, facing the row
def bobhold(f,Sm):      # palms on both sides of the ball; they open, and he lets go
    a=F0_['H']; o=.11*sm(a,a+6,f); w=1-sm(a+5,a+30,f); return {h:((bx-.06,s*(RB+o),bz+.02),(1.,-s*.15,.10),(0,-s,0),w) for h,s in(('l',1),('r',-1))}
tx,tz=ball('T',1,1)                                                                       # Luna holds the second ball back from behind; the first one goes with it
def lunahold(f,Sm):
    a=F0_['T']; w=1-sm(a+3,a+26,f); up=.16*sm(a,a+7,f); ou=.05*sm(a,a+3,f); return {'l':((tx+RB*.96+ou,.06,tz+.07+up),(-.10,-1.,.18),(-1,0,-.1),w)}
LX=tx+.02
head=lambda s,x,y,i:(lambda f:0)
def look(s,x,aim,i,pit=8,y=0.,lag=3,mx=52):      # the head follows ball i
    def g(f):
        b=ball(s,i(f) if callable(i) else i,max(1,f-lag)); a=math.degrees(math.atan2(0-y,b[0]-x))-aim; a=(a+180)%360-180; return (float(np.clip(a*.8,-mx,mx)),-pit,0)
    return g
HIT=SOL['H'][1][0]
def shield(f,Sm):       # hands up in front of her, palms to the ball that comes at her; down again when she trusts it
    w=sm(HIT-3,HIT+9,f)*(1-sm(HIT+66,HIT+92,f)); return {h:(Sm+np.array([-.40,s*.17,.02]),(-.25,-s*.12,1.),(-1.,0,.1),w) for h,s in(('l',-1),('r',1))}
TAKES=dict(
 H=dict(N=NS['H'],cast=dict(Bob=dict(clip='shrug2',start=lambda i:12+max(0,i)*.5,x=BX,y=0,stand=(BX,0),aim=0,floor=fl,neck=.4,lift=lambda f:-7+13*sm(F0_['H']+2,F0_['H']+26,f),keys=lambda f:(0,-10+6*sm(50,70,f),0),hold=bobhold),
                            Luna=dict(clip='back1',start=lambda i:12+.06*max(0,i)+60*sm(HIT-8,HIT+40,i),x=2.80,y=.02,heading=0,face=(-1,0,0),floor=fl,neck=.4,keys=lambda f:(0,-8+8*sm(HIT,HIT+8,f),0),hold=shield))),
 T=dict(N=NS['T'],cast=dict(Luna=dict(clip='scare2',start=lambda i:4+max(0,i)*.35,x=LX,y=.42,stand=(LX,.42),aim=-90,floor=fl,neck=.4,lift=-5,keys=look('T',LX,-90,1,y=.42),hold=lunahold),
                            Bob=dict(clip='conduct1',start=lambda i:150+max(0,i)*.9,x=2.75,y=.35,stand=(2.75,.35),aim=-140,floor=fl,neck=.3))))
bn=((-1.2,-6.6,4.4),(0,-.2,1.6),300)
SHOTS={s:dict(N=NS[s],who=['Bob','Luna'],bounce=bn) for s in TAKES}
def set_(G):
    K=Kit(G); K.park(); shot=G['shot']; wd=K.wood('walnut',(.16,.085,.045),(.34,.19,.10)); wy=K.wood('walnuty',(.16,.085,.045),(.34,.19,.10),axis=1); st=K.mat('steelball',(.74,.75,.77),rough=.07,metal=1); rd=K.mat('rod',(.62,.63,.65),rough=.18,metal=1); th=K.mat('thread',(.80,.78,.72),rough=.7); rb=K.mat('rubber',(.03,.03,.035),rough=.7)
    for x in(-HX,HX):      # two feet, the floor between them stays free to walk on
        K.box(f'foot{x:.0f}',(.30,2*WY+1.0,.14),(x,.0 if x>0 else 0,.07),wy,.04)
    for y in(-WY,WY):
        R=.24; P=[(-HX,y,z) for z in np.linspace(.1,HR-R,9)]+[(-HX+R-R*math.cos(a),y,HR-R+R*math.sin(a)) for a in np.linspace(.1,pi/2,9)]+[(HX-R+R*math.sin(a),y,HR-R+R*math.cos(a)) for a in np.linspace(0,pi/2-.1,9)]+[(HX,y,z) for z in np.linspace(HR-R,.1,9)]; K.tube(f'rail{y:.0f}',np.array(P),.050,rd,20)
    Q=SOL[shot][0]; print('HITS',shot,SOL[shot][1],'max deg',np.degrees(np.abs(Q).max(0)).round())
    sph=[(RB*math.sin(v),-RB*math.cos(v)) for v in np.linspace(0,pi,56)]
    for i in range(N):
        b=K.lathe(f'ball{i}',[(r,z-LL) for r,z in sph],st,(X0[i],0,HR),80); e=K.cyl(f'eye{i}',.035,.08,(0,0,-LL+RB+.03),rd,None,.008,20); e.parent=b
        L=math.hypot(WY,LL-RB-.05)
        for y in(-WY,WY):
            c=K.cyl(f'line{i}{y:.0f}',.010,L,(0,y/2,-(LL-RB-.05)/2),th,(math.atan2(y,LL-RB-.05),0,0),.002,8); c.parent=b
        K.key(b,lambda f,i=i:((X0[i],0,HR),(0,-float(Q[min(max(f,1),len(Q))-1][i]),0)))
def faces(G,shot):
    face,b=G['face'],G['blink']; w=lambda *a:list(a); N_=NS[shot]; h=SOL[shot][1][0]
    if shot=='H':
        face('Bob',dict(mouthPress=w((1,.5),(40,.4),(50,.0)),mouthSmile=w((1,.2),(h,.2),(h+20,.0)),browInnerUp=w((h,.1),(h+12,.9),(N_,.7)),eyeWide=w((h,.0),(h+10,.7),(h+60,.3)),jawOpen=w((h,.0),(h+12,.42),(h+50,.15),(N_,.1)),eyeBlink=b([14,38,h+30,h+74])))
        face('Luna',dict(mouthSmile=w((1,.6),(h,.5),(h+7,.0)),browInnerUp=w((h,.1),(h+8,.8),(N_,.4)),eyeWide=w((h,.0),(h+7,.9),(h+50,.3)),jawOpen=w((h,.0),(h+8,.55),(h+40,.12)),eyeBlink=b([20,50,h+34,h+80])))
    else:
        face('Luna',dict(mouthSmile=w((1,.5),(h,.6),(h+20,1.),(N_,1.)),browDownLeft=w((1,.2),(40,.0)),jawOpen=w((h,.0),(h+14,.35),(h+50,.1),(150,.3)),browOuterUpLeft=w((h,.1),(h+14,.5)),eyeBlink=b([18,44,h+26,140,180])))
        face('Bob',dict(browInnerUp=w((1,.3),(h,.4),(h+12,.8)),eyeWide=w((h,.0),(h+10,.6),(150,.2)),jawOpen=w((h,.02),(h+12,.4),(h+46,.15),(150,.35)),mouthSmile=w((h+20,.0),(h+60,.8),(N_,.95)),eyeBlink=b([26,60,h+40,150])))
if __name__=='__main__':
    for s in SOL: print(s,'hits',SOL[s][1],'angles',SOL[s][0][::14].round(2).tolist()[:12])
    print('Bob ball',round(bx,2),round(bz,2),'Luna ball',round(tx,2),round(tz,2),'post',HX,'far swing x',round(ball('H',4,SOL['H'][1][0]+20)[0]+RB,2))
