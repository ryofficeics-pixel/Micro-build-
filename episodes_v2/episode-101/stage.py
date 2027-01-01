"""Ep 101: Bob lets a small rubber ball fall: it comes back only half way. Luna has an idea: she holds a big ball, Bob sets the small one on top, and they let go together. The small ball shoots up high over their heads, and comes down on Bob's hard hat.
Scenes: A (alone), S (stacked). Bounces are solved; shown 1.6 times slower. Units: 1 = 4 cm; z 0 = desk."""
import sys,os,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; UP=np.array([0,0,1.]); NS=dict(A=150,S=215); SLOW=1.6; G=9.8; R,r=.14,.055; E=.72; MR=(R/r)**3
BC=np.array([-.05,-.10,.86]); SC=BC+[0,0,R+r]; AC=np.array([-.34,-.10,SC[2]]); RELA,RELS=46,70      # big and small ball at the start; the lone one starts as high; frames of letting go
IDLE=np.array([.18,-.42,R])
def hat(f):      # top of Bob's hard hat
    p=os.path.join(os.environ.get('MB_V2_WORK','/tmp'),'v4/ep101/perf_S.npz')
    if not os.path.exists(p): return np.array([.50,.08,1.80])
    q=np.load(p,allow_pickle=True); M=q['Bob_pose'][int(q['PRE'])+int(f)-1][list(q['Bob_names']).index('head')]; return M[:3,3]+np.array([0,0,.255])
def solve(shot):
    O=[]; sub=100; dt=1/30/SLOW/sub; n=NS[shot]+46; log={}
    if shot=='A':
        p=AC.copy(); v=np.zeros(3)
        for f in range(-39,n-39):
            O.append((p.copy(),IDLE.copy()))
            if f<RELA: continue
            for _ in range(sub):
                v[2]-=G*dt; p=p+v*dt
                if p[2]<r and v[2]<0:
                    p[2]=r; v[2]*=-(E if v[2]<-.35 else 0)
                    if 'land' not in log: log['land']=f; v[0],v[1]=-.10,-.06
                    if abs(v[2])<1e-9: v[:2]*=1-1.2*dt
        return O,log
    b,s=BC.copy(),SC.copy(); vb=np.zeros(3); vs=np.zeros(3); hit=False
    for f in range(-39,n-39):
        O.append((s.copy(),b.copy()))
        if f<RELS: continue
        for j in range(sub):
            vb[2]-=G*dt; vs[2]-=G*dt; b=b+vb*dt; s=s+vs*dt
            for p,v,q in((b,vb,R),(s,vs,r)):
                if p[2]<q and v[2]<0:
                    p[2]=q; v[2]*=-(E if v[2]<-.35 else 0)
                    if v[2]==0: v[:2]*=1-.5*dt
            if 'crash' not in log and s[2]-b[2]<R+r:
                s[2]=b[2]+R+r
                if vb[2]>vs[2]+.3:
                    P=MR*vb[2]+vs[2]; d=vs[2]-vb[2]; vb[2]=(P+E*d)/(MR+1); vs[2]=vb[2]-E*d; log['crash']=f; log['up']=vs[2]; T=hat(141)+[.01,-.01,r]; t=(vs[2]+math.sqrt(vs[2]**2-2*G*(T[2]-s[2])))/G; vs[:2]=(T[:2]-s[:2])/t; vb[:2]=-vs[:2]/MR*3; log['hit']=f+t*30*SLOW      # a little off the middle: it drifts towards Bob
                else: vs[2]=max(vs[2],vb[2])
            if 'crash' in log and not hit and f+j/sub>=log['hit']: hit=True; vs[:]=(.55,.30,.35*abs(vs[2]))      # off the hat
    return O,log
MEMO={}
def sol(shot): MEMO.setdefault(shot,solve(shot)); return MEMO[shot]
def let(rel,f): return 1. if f<=rel else 1-sm(rel+4,rel+24,f)
def drop(f,Sm): o=.10*sm(RELA-1,RELA+4,f); return {s:(AC+np.array([k*(r+.012+o),.02,-.012-.0*o]),(-k*.25,-.95,.0),(-k,0,.15),let(RELA,f)) for s,k in(('l',1),('r',-1))}
def big(f,Sm): o=.11*sm(RELS-1,RELS+4,f); return {s:(BC+np.array([k*(R+.012+o),.015,-.02]),(-k*.15,-.92,-.25),(-k,0,.1),let(RELS,f)) for s,k in(('l',1),('r',-1))}
def top(f,Sm): u=sm(8,34,f); o=.13*sm(RELS-1,RELS+4,f); return {'l':(SC+np.array([r+.010+o+.16*(1-u),0,.008+.10*(1-u)+.03*o]),(-.55,-.80,.1),(-1,0,-.1),let(RELS,f))}
f0=lambda f,x,y:(0.,UP)
yw=lambda K_,a:(lambda f:(K_(f)[0]+a,)+tuple(K_(f)[1:]))      # the clips look 35 degrees aside: turn the head back
bob=lambda **q:dict(dict(clip='shrug2',start=lambda i:12+max(0,i)*.28,floor=f0,neck=.4,curl=(14,20,14)),**q)
luna=lambda **q:dict(dict(clip='scare2',start=lambda i:150+max(0,i)*.25,floor=f0,neck=.4,curl=(14,20,14)),**q)
def idea(f,Sm): w=sm(104,122,f); return {'r':(Sm+np.array([-.24,-.24,.20]),(0,-.1,1.),(-.3,-.9,0),w)}
HIT=141
TAKES=dict(
 A=dict(N=NS['A'],cast=dict(Bob=bob(x=AC[0],y=.25,stand=(AC[0],.25),aim=-86,hold=drop,lift=-3,keys=lambda f:(4+34*sm(108,126,f),-12-10*sm(48,64,f)+8*sm(68,84,f)+4*sm(60,100,f)+12*sm(106,124,f),0)),Luna=luna(x=.56,y=.20,stand=(.56,.20),aim=-112,hold=idea,curl=(60,20,60),keys=lambda f:(56*sm(85,145,f)-28,-4-10*sm(48,64,f)+12*sm(98,116,f),0)))),
 S=dict(N=NS['S'],cast=dict(Luna=luna(x=-.14,y=.22,stand=(-.14,.22),aim=-90,hold=big,lift=-8,start=lambda i:150+max(0,i)*.22,keys=lambda f:(60*sm(85,145,f)+4+30*sm(128,142,f),-10-6*sm(70,84,f)+44*sm(88,104,f)-34*sm(124,144,f),0)),Bob=bob(x=.47,y=.07,stand=(.47,.07),aim=-155,hold=top,lift=lambda f:-9+9*sm(74,92,f),start=lambda i:12+max(0,i)*.25,keys=lambda f:(4-6*sm(146,168,f),-8-8*sm(70,84,f)+50*sm(88,104,f)-38*sm(HIT-4,HIT+5,f)+6*sm(150,170,f),0)))))
for T_ in TAKES.values():
    for c in T_['cast'].values(): c['keys']=yw(c['keys'],33)
bn=((-1.2,-6.4,4.2),(0,-.2,1.5),300)
SHOTS={s:dict(N=NS[s],who=['Bob','Luna'],bounce=bn) for s in TAKES}
def set_(G_):
    K=Kit(G_); shot=G_['shot']; K.park(); import mathutils as mu; TT=range(K.F0,K.F0+K.T); ye=K.mat('yellowr',(.90,.50,.03),rough=.45,coat=.15); bl=K.mat('bluer',(.03,.14,.42),rough=.48,coat=.15); wh=K.mat('whiter',(.88,.87,.83),rough=.5); O,_=sol(shot)
    def ball(nm,q,m,w):
        a=K.lathe(nm,[(0,-q)]+[(q*math.cos(t),q*math.sin(t)) for t in np.linspace(-1.5,1.5,60)]+[(0,q)],m,(0,0,0),96); b=K.lathe(nm+'b',[((q+.0008)*math.cos(t),(q+.0008)*math.sin(t)) for t in np.linspace(-w,w,12)],wh,(0,0,0),96); return a,b
    for i,(o,q) in enumerate(((ball('small',r,ye,.10),r),(ball('big',R,bl,.09),R))):
        P=np.array([O[min(max(0,f+39),len(O)-1)][i] for f in TT]); a=mu.Quaternion((1,0,0),.5).to_matrix(); last=P[0]
        for f,p in zip(TT,P):
            d=p-last; last=p
            if abs(d[:2]).sum()>1e-6: a=mu.Matrix.Rotation(float(np.linalg.norm(d[:2]))/q*(1. if p[2]<q+.01 else .6),3,mu.Vector((-d[1],d[0],0)).normalized())@a
            for w in o: w.rotation_mode='QUATERNION'; w.location=tuple(p); w.rotation_quaternion=a.to_quaternion(); w.keyframe_insert('location',frame=f); w.keyframe_insert('rotation_quaternion',frame=f)
def faces(G_,shot):
    face,b=G_['face'],G_['blink']; w=lambda *a:list(a); N=NS[shot]
    if shot=='A':
        face('Bob',dict(mouthSmile=w((1,.5),(60,.5),(86,.0)),mouthFrown=w((74,.0),(94,.7),(N,.4)),browInnerUp=w((70,.1),(92,.8),(N,.9)),eyeBlink=b([20,60,98,130]))); face('Luna',dict(mouthSmile=w((1,.2),(80,.1),(108,.9),(N,1.)),browInnerUp=w((94,.1),(110,1.),(N,.7)),eyeWide=w((94,.0),(110,.7),(N,.3)),jawOpen=w((100,.0),(114,.3),(N,.15)),eyeBlink=b([28,70,102,138])))
    else:
        face('Luna',dict(mouthPress=w((20,.1),(50,.4),(72,.1)),eyeWide=w((84,.0),(94,1.),(128,.7),(150,.1)),jawOpen=w((84,.0),(96,.7),(132,.5),(146,.35),(N,.3)),mouthSmile=w((90,.2),(130,.3),(HIT+6,1.),(N,1.)),browInnerUp=w((84,.1),(96,1.),(N,.6)),eyeBlink=b([24,60,112,158,196]))); face('Bob',dict(mouthSmile=w((1,.3),(80,.3),(110,.5),(HIT,.0),(176,.0),(N,.7)),eyeWide=w((84,.0),(94,1.),(132,1.),(HIT,.0),(HIT+10,.8),(N,.2)),browInnerUp=w((84,.1),(96,1.),(HIT+12,1.),(N,.6)),jawOpen=w((84,.0),(96,.8),(HIT-3,.6),(HIT+2,.1),(HIT+12,.5),(N,.2)),eyeSquint=w((HIT-3,.0),(HIT,.9),(HIT+6,.2)),eyeBlink=b([30,64,HIT,172,202])))
if __name__=='__main__':
    for s in 'AS': O,l=sol(s); print(s,l,'small z',[(f,round(float(O[f+39][0][2]),2)) for f in range(40,NS[s],8)]); print('  big z',[round(float(O[f+39][1][2]),2) for f in range(40,NS[s],16)],'small end',O[-1][0].round(2),'big end',O[-1][1].round(2))
    print('mass ratio',round(MR,1),'hat',hat(141).round(3))
