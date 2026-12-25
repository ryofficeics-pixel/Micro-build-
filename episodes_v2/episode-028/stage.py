"""Ep 28: a glass ketchup bottle, upside down in a wooden stand. Stuck, then shaken, then everywhere. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); import props; from props import Kit,smooth as sm,tight,rot
BOOKS=[]; DESK_Z=0.; TOP=0.; ZM=2.45; ZB=3.25; ZP=.15; RN=.285      # mouth, board, plate surface, neck bore
SH0,SH1,OUT=12,54,44      # shaking from, to; flow starts
who=dict(Bob=('ep005:K',(2.62,-1.0,0,150),0),Luna=('ep009:U',(-2.62,-1.0,0,20),0)); bn=((-1.2,-7.,4.4),(0,-.2,2.0),300)
SHOTS={s:dict(N=n,who=['Bob','Luna'],cast=who,bounce=bn) for s,n in(('H',130),('T',150),('E',130))}
def rock(s,f): return 0. if s!='T' else .075*sm(SH0,SH0+5,f)*(1-sm(SH1-8,SH1,f))*math.sin((f-SH0)*2*math.pi/9)
def tip(s,f):
    """how far the ketchup hangs below the mouth"""
    if s=='H': return .16+.05*sm(1,130,f)
    if s=='E': return .60+.05*sm(1,130,f)
    t=max(0,f-OUT)/30; return min(ZM-ZP-.03,.21+.10*sm(SH0,OUT,f)+.45*t+4.2*t*t)
HIT=next(f for f in range(OUT,150) if tip('T',f)>=ZM-ZP-.03)
def vol(s,f): return 0. if s=='H' else (1. if s=='E' else max(0.,(f-HIT)/(150-HIT))**.85)
def set_(G):
    K=Kit(G); bpy=K.bpy; shot=G['shot']; K.park(); gl=K.mat('glass',(.97,.99,.985),rough=0,trans=1,ior=1.47); ke=K.mat('ketchup',(.36,.012,.006),rough=.20,sss=.18,sssr=(.12,.015,.008),coat=.35,bump=(26,.10)); wd=K.wood('pine'); wh=K.mat('china',(.84,.83,.80),rough=.14,coat=.5); lb=K.mat('label',(.82,.76,.62),rough=.55); gr=K.mat('labelgreen',(.05,.20,.07),rough=.5)
    K.lathe('plate',tight([(0,.05),(1.0,.05),(1.02,.0),(1.10,.0),(1.14,.05),(1.95,.27),(2.0,.30),(1.98,.325),(1.90,.32),(1.30,.165),(1.1,ZP),(0,ZP)]),wh,(0,0,0),128)
    # stand
    n=64; a=np.linspace(0,2*np.pi,n,endpoint=False); sq=np.array([[np.clip(2.8*math.cos(q),-2.02,2.02),np.clip(2.8*math.sin(q),-1.42,1.42)] for q in a]); ci=.47*np.stack([np.cos(a),np.sin(a)],1); V=[]
    for z in(ZB,ZB+.16): V+=[(x,y,z) for x,y in sq]+[(x,y,z) for x,y in ci]
    F=[]
    for j in range(n): k=(j+1)%n; F+=[(j,n+j,n+k,k),(2*n+j,2*n+k,3*n+k,3*n+j),(j,k,2*n+k,2*n+j),(n+j,3*n+j,3*n+k,n+k)]
    o=K.mesh('board',V,F,wd,False); b=o.modifiers.new('b','BEVEL'); b.width=.02; b.segments=3; b.limit_method='ANGLE'
    for i,(x,y) in enumerate(((-1.82,-1.22),(1.82,-1.22),(1.82,1.22),(-1.82,1.22))): K.lathe(f'leg{i}',tight([(0,0),(.075,0),(.085,.012),(.085,ZB-.002),(0,ZB-.001)]),wd,(x,y,0),32)
    # bottle, mouth down
    out=[(RN+.005,ZM),(RN+.055,ZM+.01),(RN+.065,ZM+.04),(RN+.065,ZM+.10),(RN+.03,ZM+.13),(RN+.03,ZB-.02),(.40,ZB+.10),(.56,ZB+.42),(.74,ZB+.95),(.80,ZB+1.25),(.80,ZB+2.95),(.76,ZB+3.04),(.62,ZB+3.08),(0,ZB+3.02)]; inn=[(0,ZB+2.94),(.66,ZB+2.95),(.735,ZB+2.88),(.735,ZB+1.25),(.675,ZB+.96),(.50,ZB+.44),(.335,ZB+.09),(RN,ZB-.04),(RN,ZM+.02),(RN+.005,ZM)]
    B=[K.lathe('bottle',tight(out+inn),gl,(0,0,0),96),K.lathe('blabel',[(.802,ZB+1.42),(.806,ZB+1.425),(.806,ZB+2.72),(.802,ZB+2.725)],lb),K.lathe('bband1',[(.808,ZB+1.52),(.808,ZB+1.66)],gr),K.lathe('bband2',[(.808,ZB+2.48),(.808,ZB+2.62)],gr)]; B[0].visible_shadow=False
    mv=lambda f:rot((0,0,ZB+.1),(0,1,0),rock(shot,f)); props.ride(K,B,mv)
    # ketchup: filling, neck and hanging part in one skin
    m=64; an=np.linspace(0,2*np.pi,m,endpoint=False); top0=ZB+2.60; ez=np.array([ZB+.09,ZB+.44,ZB+.96,ZB+1.25]); er=np.array([.335,.50,.675,.735]); rin=lambda z:np.interp(z,np.r_[ZM,ZB-.04,ez],np.r_[RN,RN,er])+.003; fr=[]; nh=46
    for f in range(K.F0,K.F0+K.T):
        q=vol(shot,f); T_=top0-.55*q; zi=np.r_[T_,T_,T_-.02,np.linspace(T_-.06,ZM+.01,34)]; ri=np.r_[0,rin(T_)-.05,rin(T_)-.01,rin(zi[3:])]; L=tip(shot,f); u=np.linspace(0,1,nh); z=ZM-L*u; flow=0. if shot!='T' else sm(OUT,OUT+14,f); land=shot=='T' and f>=HIT
        neck=RN+.02*np.sin(np.pi*np.minimum(1,u*L/.25)); thin=1-(.46*flow*np.minimum(1,(u*L)/1.6)**.6 if shot=='T' else (.55*np.sin(np.pi*np.clip(u*1.05,0,1))**2 if shot=='E' else 0)); r=neck*thin*(1+.05*flow*np.sin(u*L*7+f*.5)); rt=min(.27,L*.9); d=(1-u)*L; r=r if land else r*np.sqrt(np.clip(1-(1-np.minimum(1,d/rt))**2,0,1)); r=np.maximum(r,1e-4)
        w=(u**2.4)*flow*.13*sm(HIT-3,HIT+8,f); cx=w*np.cos(f*.42+u*2.5); cy=w*np.sin(f*.42+u*2.5); R=np.r_[ri,r]; Z=np.r_[zi,z]; CX=np.r_[0*ri,cx]; CY=np.r_[0*ri,cy]; P=np.stack([(R[:,None]*np.cos(an)+CX[:,None]),(R[:,None]*np.sin(an)+CY[:,None]),np.repeat(Z[:,None],m,1)],-1).reshape(-1,3); M=mv(f); k=np.clip((P[:,2]-(ZM-.9))/.9,0,1)[:,None]; P=P*(1-k)+(P@M[:3,:3].T+M[:3,3])*k; fr.append(P)
    nr=len(fr[0])//m; o=K.mesh('ketchup',fr[0],[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(nr-1) for j in range(m)],ke); K.anim(o,fr)
    # pile: spreads as the cube root of what has landed, with the folds of the coiling thread
    nr,m=60,144; an=np.linspace(0,2*np.pi,m,endpoint=False); s=np.linspace(0,1,nr); fr=[]
    for f in range(K.F0,K.F0+K.T):
        q=vol(shot,f); R0=1.42*max(q,1e-3)**.36; H=.52*max(q,1e-3)**.30; S_,A_=np.meshgrid(s,an,indexing='ij'); rr=S_*R0*(1+.045*np.sin(3*A_+.6)+.03*np.sin(5*A_+2)*S_); h=H*np.maximum(0,1-S_**2.3)**.62; fold=.050*np.sin(S_*R0*17-A_-(f if shot=='T' else 150)*.42*(1-S_)**2)*np.minimum(1,(1-S_)*5)*np.exp(-S_*1.1)*min(1,q*6); z=ZP-.02+h+fold; z=np.where(q<=0,-3,np.maximum(z,ZP-.03)); fr.append(np.stack([rr*np.cos(A_),rr*np.sin(A_),z],-1).reshape(-1,3))
    o=K.mesh('pile',fr[0],[(i*m+j,(i+1)*m+j,(i+1)*m+(j+1)%m,i*m+(j+1)%m) for i in range(nr-1) for j in range(m)],ke); K.anim(o,fr); print('HIT plate at frame',HIT)
def faces(G,shot):
    face,eyes,blink=G['face'],G['eyes'],G['blink']; w=lambda *a:list(a); T=shot=='T'; e=shot=='E'
    face('Bob',dict(browInnerUp=w((1,.3),(50,.8 if T or e else .3),(108,1. if T else .6)),eyeWide=w((1,.1),(HIT-6,.2),(HIT+6,.9 if T else .2),(140,.6 if T else .3)),jawOpen=w((1,.02),(HIT-4,.05),(HIT+10,.42 if T else .05),(140,.25 if T else .1)),mouthSmile=w((1,.2),(60,.0 if T else .2),(130,.8 if e else 0)),eyeBlink=blink([22,84,112,138])))
    face('Luna',dict(browInnerUp=w((1,.2),(46,.5),(108,.4)),eyeWide=w((1,.1),(46,.2),(HIT+8,.6 if T else .2),(140,.3)),mouthSmile=w((1,.3),(50,.5),(100,1.)),eyeBlink=blink([12,62,98,133])))
