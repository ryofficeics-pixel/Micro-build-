"""Ep 33: Newton's cradle. Five steel balls on V threads; every collision solved pair by pair (restitution .97), shown SLOW times slower. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); import props; from props import Kit,smooth as sm
BOOKS=[]; DESK_Z=0.; TOP=0.; HR=2.45; RB=.24; LL=1.62; SLOW=4.; START=12; WY=.80; HX=2.05; N=5; BZ=.14
who=dict(Bob=('ep005:K',(-2.75,-1.25,0,-55),0),Luna=('ep009:U',(2.75,-1.20,0,-140),0)); bn=((-1.2,-6.6,4.2),(0,-.2,1.2),300)
SHOTS={s:dict(N=n,who=['Bob','Luna'],cast=who,bounce=bn) for s,n in(('H',150),('T',150))}
def solve(lift,A0=.72,f0=START,n=200,e=.97):
    """lift: how many balls are pulled back. Returns angles (frames x 5) and the frames where the far side leaves"""
    l=LL*.04; d=2*RB*.04*1.0008; q=np.zeros(N); q[:lift]=-A0; w=np.zeros(N); dt=1/30/SLOW/160; out=[]; hits=[]
    for f in range(-39,n-39):
        out.append(q.copy())
        if f<f0: continue
        for _ in range(160):
            w+=(-9.81/l*np.sin(q)-.02*w)*dt; q+=w*dt
            for _ in range(12):      # pass blows along the row until no pair is closing
                hit=False
                for i in range(N-1):
                    if l*(math.sin(q[i+1])-math.sin(q[i]))+d<=2*RB*.04 and w[i]>w[i+1]+1e-6:
                        a,b=w[i],w[i+1]; s,D=(a+b)/2,(a-b)*(e if a-b>.3 else 0)/2; w[i],w[i+1]=s-D,s+D; hit=True
                        if a-b>3 and (not hits or f>hits[-1]+8): hits.append(f)
                if not hit: break
            for i in range(N-1):      # keep touching balls from sinking into each other
                g=l*(q[i+1]-q[i])+d-2*RB*.04
                if g<0: q[i]+=g/2/l; q[i+1]-=g/2/l
    return np.array(out),hits
def set_(G):
    K=Kit(G); bpy=K.bpy; shot=G['shot']; K.park(); wd=K.wood('walnut',(.16,.085,.045),(.34,.19,.10),axis=0,rough=.42,scale=1.); st=K.mat('steelball',(.74,.75,.77),rough=.07,metal=1); rd=K.mat('rod',(.62,.63,.65),rough=.18,metal=1); th=K.mat('thread',(.78,.78,.76),rough=.7)
    K.box('base',(2*HX+.5,2*WY+.5,BZ),(0,0,BZ/2),wd,.04)
    for y in(-WY,WY):
        R=.22; P=[(-HX,y,BZ-.01)]+[(-HX+R-R*math.cos(a),y,HR-R+R*math.sin(a)) for a in np.linspace(0,math.pi/2,9)]+[(HX-R+R*math.sin(a),y,HR-R+R*math.cos(a)) for a in np.linspace(0,math.pi/2,9)]+[(HX,y,BZ-.01)]; P=[P[0]]+[(P[0][0],y,z) for z in np.linspace(.3,HR-R-.1,8)]+P[1:-1]+[(P[-1][0],y,z) for z in np.linspace(HR-R-.1,.3,8)]+[P[-1]]; K.tube(f'frame{y:.0f}',P,.055,rd,16)
    Q,h=solve(1 if shot=='H' else 2); print('HITS',shot,h,'max deg',np.degrees(np.abs(Q).max(0)).round()); ball=[(0,-RB)]+[(RB*math.cos(u),RB*math.sin(u)) for u in np.linspace(-1.5,1.5,40)]+[(0,RB)]; zp=HR
    for i in range(N):
        x=(i-2)*2*RB*1.0008; o=[K.lathe(f'ball{i}',[(a,z-LL) for a,z in ball],st,(x,0,zp),64),K.lathe(f'eye{i}',[(0,-LL+RB-.02),(.045,-LL+RB-.02),(.045,-LL+RB+.05),(0,-LL+RB+.05)],rd,(x,0,zp),20)]
        o+=[K.tube(f'line{i}{j}',[(0,j*WY,0),(0,0,-LL+RB+.03)],.009,th,8) for j in(-1,1)]
        for p in o:
            p.location=(x,0,zp); p.rotation_mode='XYZ'
            for g in range(K.T): p.rotation_euler=(0,-Q[min(g,len(Q)-1),i],0); p.keyframe_insert('rotation_euler',frame=K.F0+g)
def faces(G,shot):
    face,eyes,blink=G['face'],G['eyes'],G['blink']; w=lambda *a:list(a)
    face('Bob',dict(browInnerUp=w((1,.4),(40,.8),(108,.5)),eyeWide=w((1,.1),(40,.7),(108,.3)),jawOpen=w((1,.02),(46,.28),(100,.05)),mouthSmile=w((1,.3),(54,.1),(120,.6)),eyeBlink=blink([10,74,108,138])))
    face('Luna',dict(browInnerUp=w((1,.2),(46,.4),(108,.3)),mouthSmile=w((1,.3),(50,.6),(100,1.)),eyeBlink=blink([12,62,98,133])))
if __name__=='__main__':
    for k in(1,2):
        Q,h=solve(k); print('lift',k,'hits',h); 
        for f in(12,30,45,60,80,100): print(f,np.degrees(Q[f+39]).round(1))
