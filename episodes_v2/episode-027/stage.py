"""Ep 27: a sugar cube and the same cube crushed, each in its own glass of water. Every surface loses thickness at the same rate. Time lapse. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); import props; from props import Kit,smooth as sm,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; XG=1.02; RG=.86; HG=2.05; ZS=1.55; CUBE=.40; GRAIN=.0125; RATIO=CUBE/GRAIN      # 1.6 cm cube, 0.5 mm grains: 32 times the surface, 32 times faster gone
who=dict(Bob=('ep005:K',(-2.30,-.80,0,-40),0),Luna=('ep009:U',(2.25,-.85,0,-128),0)); bn=((-1.2,-6.,3.4),(0,-.2,1.2),300)
SHOTS={s:dict(N=n,who=['Bob','Luna'],cast=who,bounce=bn) for s,n in(('H',130),('T',150),('E',120))}
def gone(s,f): return .02 if s=='H' else (1.6+.8*f/120 if s=='E' else .02+1.25*max(0,f)/110)      # time in units of the life of one average grain
def set_(G):
    K=Kit(G); bpy=K.bpy; shot=G['shot']; K.park(); gl=K.mat('glass',(.97,.99,.985),rough=0,trans=1,ior=1.47); wt=K.mat('water',(.965,.99,.995),rough=0,trans=1,ior=1.333); rng=np.random.default_rng(27)
    m,t,p=K.nt('sugar'); n=t.nodes.new; k=t.links.new; p.inputs['Base Color'].default_value=(.90,.885,.85,1); p.inputs['Roughness'].default_value=.32; p.inputs['Subsurface Weight'].default_value=.25; p.inputs['Subsurface Radius'].default_value=(.06,.055,.05); tc=n('ShaderNodeTexCoord'); v=n('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=62; k(tc.outputs['Object'],v.inputs['Vector']); b=n('ShaderNodeBump'); b.inputs['Strength'].default_value=.6; b.inputs['Distance'].default_value=.03; k(v.outputs[0],b.inputs['Height']); k(b.outputs[0],p.inputs['Normal'])
    for sg in(-1,1):
        rw=lambda z:RG-.075+.060*(z-.24)/(HG-.25)+.004
        o=K.lathe(f'glass{sg}',tight([(0,0),(RG-.10,0),(RG-.04,.05),(RG+.03,HG-.02),(RG+.015,HG),(RG-.015,HG-.01),(RG-.075,.24),(RG-.13,.17),(0,.16)]),gl,(sg*XG,0,0)); o.visible_shadow=False
        w=K.lathe(f'water{sg}',tight([(0,.155),(RG-.128,.165),(RG-.071,.24),(rw(ZS),ZS+.02),(rw(ZS)-.05,ZS-.004),(0,ZS-.006)]),wt,(sg*XG,0,0)); w.visible_shadow=False
    # cube: thickness lost on every face is time * half a grain; corners round off
    q=26; g=np.linspace(-1,1,q); V=[];F=[]
    for ax in range(3):
        for s in(-1,1):
            b0=len(V)
            for a in g:
                for c in g: e=[0,0,0]; e[ax]=s; e[(ax+1)%3]=a*s; e[(ax+2)%3]=c; V.append(e)
            F+=[(b0+i*q+j,b0+(i+1)*q+j,b0+(i+1)*q+j+1,b0+i*q+j+1) for i in range(q-1) for j in range(q-1)]
    V=np.array(V,float); key=np.round(V,4); u,inv=np.unique(key,axis=0,return_inverse=True); inv=inv.ravel(); F=[tuple(inv[list(f)]) for f in F]; V=u; U=V/np.linalg.norm(V,axis=1)[:,None]; N=rng.uniform(-1,1,len(V)); fr=[]
    for f in range(K.F0,K.F0+K.T):
        T=gone(shot,f); a=CUBE/2-T*GRAIN/2; r=.035+.05*T/2.4; I=np.clip(V*a,-(a-r),a-r); d=V*a-I; L=np.linalg.norm(d,axis=1)[:,None]; P=np.where(L>1e-9,I+d/np.maximum(L,1e-9)*r,V*a); P=P+U*N[:,None]*.006; c,s=math.cos(.55),math.sin(.55); fr.append(np.stack([P[:,0]*c-P[:,1]*s-XG,P[:,0]*s+P[:,1]*c-.10,P[:,2]+a+.165],1))
    o=K.mesh('cube',fr[0],F,m); K.anim(o,fr)
    # crushed: grains of mixed size, stirred slowly; each lives as long as it is thick
    ng=7000; h=np.clip(rng.lognormal(0,.28,ng),.45,1.9); th=rng.uniform(0,2*np.pi,ng); rad=.66*np.sqrt(rng.uniform(0,1,ng)); lift=rng.exponential(.10,ng)+.02*rng.uniform(0,1,ng); sp=.010*(1.2-rad)*rng.uniform(.8,1.2,ng); R=rng.normal(0,1,(ng,4)); R/=np.linalg.norm(R,axis=1)[:,None]; w_,x,y,z=R.T; M=np.stack([1-2*(y*y+z*z),2*(x*y-z*w_),2*(x*z+y*w_),2*(x*y+z*w_),1-2*(x*x+z*z),2*(y*z-x*w_),2*(x*z-y*w_),2*(y*z+x*w_),1-2*(x*x+y*y)],1).reshape(-1,3,3)
    C=np.array([(a,b_,c) for a in(-1,1) for b_ in(-1,1) for c in(-1,1)],float); Q=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]; B=np.einsum('nij,kj->nki',M,C); fr=[]; D=1.45
    for i in range(K.T):
        f=K.F0+i; s=np.maximum(0,h-gone(shot,f)); a=th+i*sp; rr=rad*(1+.04*np.sin(i*.05+th*3)); c=np.stack([XG+rr*np.cos(a),rr*np.sin(a),.172+s*GRAIN*D*.8+np.minimum(1.1,lift*(1+1.2*sm(0,60,i)))*(.75+.25*np.sin(i*.06+th*5))],1); P=B*(s*GRAIN*D/2)[:,None,None]+c[:,None]; P[s<=.02]=[0,0,-8]; fr.append(P.reshape(-1,3))
    o=K.mesh('grains',fr[0],[tuple(j*8+q_ for q_ in f_) for j in range(ng) for f_ in Q],m,False); K.anim(o,fr); print('LEFT grains at 1/75/110',[(h>gone(shot,f)).mean().round(2) for f in(1,75,110)],'cube left',round(1-gone(shot,110)/RATIO,3))
def faces(G,shot):
    face,eyes,blink=G['face'],G['eyes'],G['blink']; w=lambda *a:list(a); e=shot!='H'
    face('Bob',dict(browInnerUp=w((1,.3),(50,.7 if e else .3),(108,.8 if e else .4)),eyeWide=w((1,.1),(50,.4),(108,.3)),jawOpen=w((1,.02),(50,.12 if e else .03),(100,.05)),mouthFrownLeft=w((1,0),(60,.35 if e else 0)),mouthFrownRight=w((1,0),(60,.35 if e else 0)),mouthSmile=w((1,.3),(40,0. if e else .3)),eyeBlink=blink([22,74,108])))
    face('Luna',dict(browInnerUp=w((1,.2),(46,.4),(108,.3)),eyeWide=w((1,.1),(46,.3),(90,.2)),mouthSmile=w((1,.3),(50,.7),(100,1.)),eyeBlink=blink([12,62,98])))
