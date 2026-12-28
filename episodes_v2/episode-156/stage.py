"""Ep 156: a slow steel ball rolls to a magnet with two balls behind it; the last ball shoots off. Above it three such magnets in a row: every one adds speed. A hanging plate shows how fast each ball arrives. One-dimensional motion solved. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch
BOOKS=[]; DESK_Z=0.; TOP=0.; N=400; SLOW=10.; U=.04; RB=.15; HM=.15; XT=1.95; LP=.92; XSTOP=2.75      # ten times slower than real; ball radius, half the magnet; plate and its length; end of the rail
MB=.0071; F1,A1=12.,.004; F2,A2=1.,.005; EFF=.80; MP=.040; EB=.3; V0=.20      # ball kg; pull on a ball at the magnet and its reach (N, m); the same one ball further out; share of the energy that gets through the row; plate kg; bounce; start speed m/s
YS,ZS=(-.62,.62),(.55,1.75)      # the two rails: place and height
RUN=dict(a=dict(mag=[-1.05],x0=-2.45,f0=66),b=dict(mag=[-1.75,-.45,.85],x0=-2.62,f0=236))
def solve(r):
    """places of all balls per frame, plate angle per frame, events"""
    M=r['mag']; X=[[r['x0']]]+[[m+HM+RB,m+HM+3*RB] for m in M]; pos=[p for q in X for p in q]; v=np.zeros(len(pos)); mv=0; stage=0; v[0]=0; O=[]; ev=[]; th=w=0.; sub=200; dt=1/30/SLOW/sub; hit=False; I=MP*(LP*U)**2/3
    for f in range(N+4):
        O.append((list(pos),th))
        if f<r['f0']: continue
        if f==r['f0']: v[0]=V0
        for _ in range(sub):
            a=0.
            if stage<len(M): d=max(0,(M[stage]-HM-RB-pos[mv])*U); a+=F1/(1+d/A1)**4/MB
            if stage>0: d=max(0,(pos[mv]-(M[stage-1]+HM+3*RB))*U); a-=F2/(1+d/A2)**4/MB if v[mv]>0 and not hit else 0
            if hit: a-=.9
            v[mv]=max(0,v[mv]+a*dt) if hit else v[mv]+a*dt; pos[mv]+=v[mv]*dt/U
            if hit and pos[mv]>XSTOP-RB: pos[mv]=XSTOP-RB; v[mv]=0
            if stage<len(M) and pos[mv]>=M[stage]-HM-RB:
                ev.append(('magnet',f,round(v[mv],2))); pos[mv]=M[stage]-HM-RB; e=v[mv]; v[mv]=0; mv=2*stage+2; v[mv]=e*math.sqrt(EFF); stage+=1
            if not hit and pos[mv]>=XT-RB-.03: hit=True; vb=v[mv]; ev.append(('plate',f,round(vb,2))); L=LP*U; w=MB*vb*(1+EB)*L/(I+MB*L*L); v[mv]=w*L-EB*vb
            w+=(-MP*9.81*LP*U/2*math.sin(th)/I-1.6*w)*dt; th+=w*dt
    return O,ev
SOL={k:solve(r) for k,r in RUN.items()}
who=dict(Bob=('ep005:K',(-3.0,-2.0,0,-55),0),Luna=('ep009:U',(3.05,-2.0,0,-140),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.2),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G):
    K=Kit(G); K.park(); wd=K.wood('rail',(.40,.22,.10),(.62,.40,.21),axis=0,rough=.5); w2=K.wood('lightw',(.55,.36,.18),(.78,.57,.34),axis=0,rough=.5); st=K.mat('steel',(.78,.78,.80),rough=.10,metal=1); mg=K.mat('nickel',(.62,.60,.58),rough=.22,metal=1); re=K.mat('red',(.78,.05,.03),rough=.3,coat=.5); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); tp=K.mat('tape',(.93,.93,.90),rough=.6)
    for i,(k,r) in enumerate(RUN.items()):
        y,z=YS[i],ZS[i]; K.box(f'step{k}',(5.9,.96,z-.06),(0,y,(z-.06)/2),wd,.03)
        for d in(-1,1): K.box(f'lip{k}{d}',(5.6,.10,.14),(0,y+d*.135,z),w2,.02)
        K.box(f'stop{k}',(.10,.36,.34),(XSTOP+.06,y,z+.13),wd,.02); zb=z+.07-.0+math.sqrt(RB*RB-.085**2)-.07+.07
        for j,m in enumerate(r['mag']):
            K.box(f'mag{k}{j}',(2*HM,2*HM,2*HM),(m,y,zb),mg,.02); K.box(f'band{k}{j}',(.10,2*HM+.012,2*HM+.012),(m,y,zb),re,.012)
        O=SOL[k][0]
        for j in range(len(O[0][0])):
            b=K.lathe(f'ball{k}{j}',[(RB*math.sin(t),-RB*math.cos(t)) for t in np.linspace(0,math.pi,40)],st,(0,0,0),64); K.key(b,lambda f,O=O,j=j,y=y,zb=zb:((O[min(max(f,0),N+3)][0][j],y,zb),(0,(O[min(max(f,0),N+3)][0][j])/RB,0)))
        # hanging plate that shows the speed
        zp=zb+LP-.06; pl=K.box(f'plate{k}',(.05,.26,LP),(0,0,0),br,.012); 
        for d in(-1,1): K.box(f'fork{k}{d}',(.12,.07,LP+.35),(XT,y+d*.27,z+(LP+.35)/2-.06),w2,.015)
        K.cyl(f'axle{k}',.028,.62,(XT,y,zp),st,(math.pi/2,0,0),.004,20)
        K.key(pl,lambda f,O=O,y=y,zp=zp:((XT+math.sin(O[min(max(f,0),N+3)][1])*LP/2,y,zp-math.cos(O[min(max(f,0),N+3)][1])*LP/2),(0,-O[min(max(f,0),N+3)][1],0)))
HIT=SOL['a'][1][0][1]
def faces(G,shot): watch(G,HIT+4,True)
if __name__=='__main__':
    for k,(O,ev) in SOL.items(): print(k,ev,'plate up to',round(max(math.degrees(o[1]) for o in O)),'deg at',int(np.argmax([o[1] for o in O])),'lowest',round(min(math.degrees(o[1]) for o in O)),[(f,[round(x,2) for x in O[f][0]]) for f in(100,300)])
