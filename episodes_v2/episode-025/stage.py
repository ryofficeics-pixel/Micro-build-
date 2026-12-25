"""Ep 25: raisins ride bubbles up in fizzy water, lose them at the top and sink again. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); import props; from props import Kit,smooth as sm,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; RG=1.0; HG=2.95; ZF=.17; ZS=2.45; NR=9; RR=.115
who=dict(Bob=('ep005:K',(1.95,-.75,0,150),0),Luna=('ep009:U',(-1.85,-.75,0,20),0)); bn=((-1.2,-6.,3.4),(0,-.2,1.3),300)
SHOTS={s:dict(N=n,who=['Bob','Luna'],cast=who,bounce=bn) for s,n in(('H',150),('T',150))}
def dance(seed,T):
    """vertical motion of each raisin: share of gas g grows while covered, net lift ~ g-need; drag gives a steady speed; most gas is lost at the surface"""
    rng=np.random.default_rng(seed); need=rng.uniform(.27,.33,NR); g=rng.uniform(.0,.42,NR); z=np.where(g>need,rng.uniform(.6,2.2,NR),ZF+RR); z[::3]=rng.uniform(.8,2.,len(z[::3])); an=np.arange(NR)*2*np.pi/(NR-1)+rng.uniform(-.1,.1,NR); ra=np.where(np.arange(NR)==NR-1,0,.62+rng.uniform(-.03,.03,NR)); x=ra*np.cos(an); y=ra*np.sin(an); sp=rng.uniform(.8,1.25,NR); wait=np.zeros(NR); pop=np.zeros(NR,bool); low=rng.uniform(.04,.14,NR); hold=rng.integers(4,14,NR); Z=[];GG=[]
    for f in range(T+240):
        v=np.sign(g-need)*np.sqrt(np.abs(g-need))*.085*sp; top=ZS-RR*.7; z=z+v; at=z>=top; z=np.clip(z,ZF+RR*.8,top); wait=np.where(at,wait+1,0); pop=(pop|(at&(wait>hold)))&(g>low); g=np.where(pop,g-.040,g+.0026*sp); g=np.clip(g,.02,.5); Z.append(z.copy()); GG.append(g.copy())
    Z=np.array(Z)[240:]; k=np.hanning(9);k/=k.sum(); Zs=np.stack([np.convolve(np.pad(Z[:,i],4,mode='edge'),k,'valid') for i in range(NR)],1); return x,y,Zs,np.array(GG)[240:]
def ico(n=2):
    p=(1+5**.5)/2; V=[(-1,p,0),(1,p,0),(-1,-p,0),(1,-p,0),(0,-1,p),(0,1,p),(0,-1,-p),(0,1,-p),(p,0,-1),(p,0,1),(-p,0,-1),(-p,0,1)]; V=[np.array(v)/math.sqrt(1+p*p) for v in V]; F=[(0,11,5),(0,5,1),(0,1,7),(0,7,10),(0,10,11),(1,5,9),(5,11,4),(11,10,2),(10,7,6),(7,1,8),(3,9,4),(3,4,2),(3,2,6),(3,6,8),(3,8,9),(4,9,5),(2,4,11),(6,2,10),(8,6,7),(9,8,1)]
    for _ in range(n):
        M={}; N=[]
        def mid(a,b):
            k=(min(a,b),max(a,b))
            if k not in M: q=V[a]+V[b]; V.append(q/np.linalg.norm(q)); M[k]=len(V)-1
            return M[k]
        for a,b,c in F: d,e,f=mid(a,b),mid(b,c),mid(c,a); N+=[(a,d,f),(b,e,d),(c,f,e),(d,e,f)]
        F=N
    return np.array(V),F
def set_(G):
    K=Kit(G); bpy=K.bpy; shot=G['shot']; K.park(); gl=K.mat('glass',(.97,.99,.985),rough=0,trans=1,ior=1.47); wt=K.mat('fizz',(.965,.99,.995),rough=0,trans=1,ior=1.333); bu=K.mat('gas',(1,1,1),rough=0,trans=1,ior=.75); ra=K.mat('raisin',(.036,.012,.014),rough=.48,coat=.12)
    o=K.lathe('glass',tight([(0,0),(RG-.10,0),(RG-.04,.05),(RG+.03,HG-.02),(RG+.015,HG),(RG-.015,HG-.01),(RG-.075,.24),(RG-.13,.17),(0,.16)]),gl); o.visible_shadow=False; rw=lambda z:RG-.075+.060*(z-.24)/2.70+.004
    w=K.lathe('water',tight([(0,.155),(RG-.128,.165),(RG-.071,.24),(rw(ZS),ZS+.02),(rw(ZS)-.05,ZS-.004),(0,ZS-.006)]),wt); w.visible_shadow=False
    x,y,Z,GS=dance(25,K.T); rng=np.random.default_rng(7); V,F=ico(3); nv=len(V); SH=[]
    for i in range(NR):      # wrinkled, a little long
        ph=rng.uniform(0,6.3,(9,)); k=rng.normal(0,4.6,(9,3)); n=sum(np.abs(np.sin(V@k[j]+ph[j])) for j in range(9))/9; SH.append(V*(.52+.85*n)[:,None]*np.array([1.28,.92,.82])*RR)
    V1,F1=ico(1); n1=len(V1); NB=22; bd=rng.normal(0,1,(NR,NB,3)); bd/=np.linalg.norm(bd,axis=2)[...,None]; bs=rng.uniform(.018,.036,(NR,NB)); thr=np.sort(rng.uniform(0,.42,(NR,NB)),1); rs=[];bb=[]; sp=rng.uniform(-.05,.05,(NR,3)); a0=rng.uniform(0,6.3,NR)
    NF=150; fx=rng.uniform(0,6.283,NF); fr_=.82*np.sqrt(rng.uniform(.02,1,NF)); fs=rng.uniform(.030,.060,NF); f0=rng.uniform(0,1,NF); fz=rng.uniform(.010,.024,NF)
    for i in range(K.T):
        R=[];B=[]
        for j in range(NR):
            a=a0[j]+i*sp[j,0]+.25*math.sin(i*.07+j); b=.5*math.sin(i*.05+j*2); c,s=math.cos(a),math.sin(a); M=np.array([[c,-s,0],[s,c,0],[0,0,1]])@np.array([[math.cos(b),0,math.sin(b)],[0,1,0],[-math.sin(b),0,math.cos(b)]]); p=np.array([x[j]+.03*math.sin(i*.06+j),y[j]+.03*math.cos(i*.05+j*2),Z[i,j]]); R.append(SH[j]@M.T+p)
            for q in range(NB): g=min(1,max(0,(GS[i,j]-thr[j,q])/.10)); r=bs[j,q]*g**.33 if g>0 else 0; B.append(V1*r+p+(M@(bd[j,q]*np.array([1.28,.92,.82])))*(RR*1.02+r*.7) if r>0 else V1*0+[0,0,-6])
        z=(f0+i*fs/2.25)%1; h=.19+z*(ZS-.20); 
        for q in range(NF): r=fz[q]*(.6+.6*z[q]); e=min(1,(1-z[q])*30); B.append(V1*r*e+[fr_[q]*math.cos(fx[q])+.02*math.sin(i*.25+q),fr_[q]*math.sin(fx[q]),h[q]-r-.012])
        rs.append(np.concatenate(R)); bb.append(np.concatenate(B))
    nb=NR*NB+NF; r=K.mesh('raisins',rs[0],[tuple(j*nv+q for q in t) for j in range(NR) for t in F],ra); K.anim(r,rs); b=K.mesh('bubbles',bb[0],[tuple(j*n1+q for q in t) for j in range(nb) for t in F1],bu); K.anim(b,bb); b.visible_shadow=False
    print('RAISIN at top / bottom frames',(Z>ZS-RR).mean(0).round(2),(Z<ZF+RR*1.1).mean(0).round(2))
def faces(G,shot):
    face,eyes,blink=G['face'],G['eyes'],G['blink']; w=lambda *a:list(a)
    face('Bob',dict(browInnerUp=w((1,.4),(50,.8),(108,.5)),eyeWide=w((1,.2),(50,.5),(108,.3)),jawOpen=w((1,.02),(50,.15),(100,.05)),mouthSmile=w((1,.3),(70,.6),(120,.9)),eyeBlink=blink([22,74,108,140])))
    face('Luna',dict(browInnerUp=w((1,.2),(46,.5),(108,.3)),eyeWide=w((1,.1),(46,.3),(90,.2)),mouthSmile=w((1,.4),(50,.6),(100,1.)),eyeBlink=blink([12,62,98,133])))
