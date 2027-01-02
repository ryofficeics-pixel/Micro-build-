"""Ep 50: Bob shoves a jar lid with a bottle neck on it: it stops dead, every time. Luna puts a balloon on the neck; the air leaks out under the lid, it rides on a film of air, and the two of them pass it to and fro like an air hockey puck.
Scenes: S (shove, stop), G (glide and catch). Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; UP=np.array([0,0,1.]); R=.50; RN=.17; HN=1.12; ZH=.96; XE,DX=1.10,.28; TP=14; V=2*DX/TP; NS=dict(S=165,G=250)      # lid, neck, hands; where it is held, length of a push, frames, speed
# the air film (SI): 15 g, lid 2 cm radius, hole 4 mm radius, leak 30 cubic cm per second
MU,Q,M=1.8e-5,30e-6,.015; A_=R*.04; LN=math.log(A_/.004); PR=M*9.81*2*LN/(math.pi*(A_**2-.004**2)); HF=(6*MU*Q*LN/(math.pi*PR))**(1/3); TAU=M*HF/(MU*math.pi*A_**2); STOP=(V*.04*30)**2/(2*.3*9.81)      # film thickness, seconds to lose most of its speed; sliding without the film
T1=24; TG=(2*(XE-DX))/V; T2=T1+TP+TG+TP; T3=T2+20; T4=T3+TP+TG+TP; T5=T4+20
def gx(f):
    """x of the lid in G: Luna pushes, Bob stops it and pushes it back, Luna stops it, pushes again"""
    def leg(u):      # from +XE to -XE
        if u<=0: return XE
        if u<TP: return XE-V*u*u/(2*TP)
        if u<TP+TG: return XE-DX-V*(u-TP)
        w=min(u-TP-TG,TP); return -XE+DX-V*w+V*w*w/(2*TP)
    if f<T3: return leg(f-T1)
    if f<T5: return -leg(f-T3)
    return leg(f-T5)
SH=[(30,42,.14),(92,105,.16)]; XS=-.45      # Bob's two shoves: from, to, how far
def sx(f): return XS+sum(d*((min(max(f,a),b)-a)/(b-a))**2 for a,b,d in SH)
pos=dict(S=sx,G=gx)
def palms(shot,who):
    k=1 if who=='Luna' else -1
    def g(f,Sm):
        x=pos[shot](f)
        if shot=='G': c=min(max(k*x,XE-DX),XE+.02); off=.05*sm(.02,.3,(XE-DX)-k*x); z=ZH+.05*sm(.1,.8,(XE-DX)-k*x); px=k*(c+RN+.004+off); w=1.
        else: px=x-RN-.004; z=ZH; back=max([sm(b+1,b+10,f)*(1-sm(b+24,b+40,f)) for a,b,d in SH]); px-=.10*back; w=1-sm(122,134,f)
        return {s:(np.array([px,-k*q*.095,z]),(-k*.45,0,1.),(-k,0,0),w) for s,q in(('l',1),('r',-1))}
    return g
fl=lambda f,x,y:(0.,UP); PX=1.73
yw=lambda K_,a:(lambda f:(K_(f)[0]+a,)+tuple(K_(f)[1:]))      # the clips look 35 degrees aside: turn the head back
def lg(who):
    k=1 if who=='Luna' else -1; return lambda f:(-18 if k>0 else -21)-(46 if k>0 else 56)*(XE-min(max(k*gx(f),XE-DX),XE))
def ls(f): return -19-85*(sx(f)-XS)*(1-sm(118,132,f))+13*sm(122,136,f)
def two(f,Sm):      # after the second shove: what is wrong with you?
    o=palms('S','Bob')(f,Sm)
    if f>122: v=sm(124,138,f); o={s:(Sm+np.array([.28,q*.36,-.10]),(.6,q*.3,.35),(0,0,-1.) if 0 else (-.2,0,1.),v) for s,q in(('l',1),('r',-1))}
    return o
TAKES=dict(
 S=dict(N=NS['S'],cast=dict(Bob=dict(clip='shrug2',start=lambda i:12+max(0,i)*.3,x=XS-.65,y=0,stand=(XS-.65,0),aim=0,floor=fl,neck=.4,lift=ls,keys=lambda f:(-44*sm(128,144,f),4-4*sm(128,142,f),0),hold=two),
                            Luna=dict(clip='scare2',start=lambda i:150+max(0,i)*.4,x=PX,y=.1,stand=(PX,.1),aim=190,floor=fl,neck=.4,keys=lambda f:(0,2+3*math.sin(f*.1),0)))),
 G=dict(N=NS['G'],cast=dict(Bob=dict(clip='shrug2',start=lambda i:12+max(0,i)*.2,x=-1.72,y=0,stand=(-1.72,0),aim=0,floor=fl,neck=.4,lift=lg('Bob'),keys=lambda f:(-10*sm(150,170,f),0,0),hold=palms('G','Bob')),
                            Luna=dict(clip='scare2',start=lambda i:150+max(0,i)*.15,x=PX,y=0,stand=(PX,0),aim=180,floor=fl,neck=.4,lift=lg('Luna'),keys=lambda f:(12*sm(40,56,f)*(1-sm(130,150,f)),0,0),hold=palms('G','Luna')))))
for T_ in TAKES.values():
    for c in T_['cast'].values(): c['keys']=yw(c['keys'],33)
bn=((-1.2,-6.4,4.2),(0,-.2,1.2),300)
SHOTS={s:dict(N=NS[s],who=['Bob','Luna'],bounce=bn) for s in TAKES}
def set_(G):
    K=Kit(G); shot=G['shot']; K.park(); TT=range(K.F0,K.F0+K.T); lid=K.mat('lid',(.62,.05,.04),rough=.3,coat=.4); wh=K.mat('lidw',(.88,.86,.80),rough=.35,coat=.3); pl=K.mat('neck',(.80,.90,.96),rough=.05,trans=1,ior=1.2); cp=K.mat('ring',(.05,.22,.55),rough=.35,coat=.3); L=[]
    L.append(K.lathe('lid',[(0,.012),(R-.05,.012),(R-.015,.004),(R,.02),(R,.15),(R-.03,.18),(R-.10,.185),(R-.13,.165),(0,.165)],lid,(0,0,0),120)); L.append(K.lathe('lidtop',[(R-.15,.166),(R-.19,.174),(0,.174)],wh,(0,0,0),90))
    z0=.174; out=[(.325,z0),(.335,z0+.05),(.32,z0+.16),(.255,z0+.36),(.19,z0+.50),(.155,z0+.56),(.15,HN)]; inn=[(.125,HN),(.128,z0+.56),(.16,z0+.49),(.225,z0+.35),(.29,z0+.16),(.305,z0+.04),(0,z0+.02)]
    L.append(K.lathe('bneck',tight(out+inn),pl,(0,0,0),80)); L.append(K.lathe('bring',[(.15,z0+.57),(.195,z0+.575),(.20,z0+.60),(.195,z0+.63),(.15,z0+.635)],cp,(0,0,0),64)); L.append(K.lathe('bcap',[(.152,.84),(RN-.004,.845),(RN,.86),(RN,1.02),(RN-.004,1.035),(.152,1.04)],cp,(0,0,0),64))
    if shot=='G':
        m=K.mat('balloon',(.96,.52,.04),rough=.14,coat=.6,trans=.35,ior=1.05); nq,n=64,72; fr=[]
        for f in TT:
            k=1.-.16*(f/NS['G']); rb=.41*k**.5; hb=.56*k**.5; P=[]
            zt=HN-.11
            for j in range(n):
                u=j/(n-1)
                if u<.16: r,z=RN+.006+.004*math.sin(u/.16*math.pi),zt+.20*(u/.16)
                else:
                    a=(u-.16)/.84*math.pi; c=(1-math.cos(a))/2; r=rb*math.sin(a)**.85*(1-.10*math.cos(a)) if u<1 else 0.; z=zt+.20+2*hb*c; r=max(r,(RN+.006)*(1-sm(0,.10,c)))
                P.append((r if u<1 else 1e-4,z))
            a=np.array(P); q=np.linspace(0,2*np.pi,nq,endpoint=False); x=gx(f); v=(gx(f+1)-gx(f-1))/2; bend=-.9*v*sm(0,1,(a[:,1]-zt)/1.6)      # the balloon leans back a little
            fr.append(np.stack([np.outer(a[:,0],np.cos(q))+x+bend[:,None],np.outer(a[:,0],np.sin(q)),np.repeat(a[:,1:],nq,1)],2).reshape(-1,3))
        o=K.mesh('balloon',fr[0],[(j*nq+i,j*nq+(i+1)%nq,(j+1)*nq+(i+1)%nq,(j+1)*nq+i) for j in range(n-1) for i in range(nq)],m); K.anim(o,fr)
    for f in TT:
        for o in L: o.location=(pos[shot](f),0,0); o.keyframe_insert('location',frame=f)
def faces(G,shot):
    face,b=G['face'],G['blink']; w=lambda *a:list(a); N=NS[shot]
    if shot=='S':
        face('Bob',dict(mouthPress=w((1,.2),(26,.5),(40,.9),(52,.2),(90,.5),(104,1.),(116,.0)),browDownLeft=w((1,.2),(40,.9),(60,.5),(104,1.),(126,.2)),browDownRight=w((1,.2),(40,.9),(60,.5),(104,1.),(126,.2)),cheekPuff=w((30,.0),(42,.5),(56,.0),(92,.0),(104,.8),(118,.0)),browInnerUp=w((120,.0),(138,.9)),mouthFrown=w((50,.0),(70,.5),(140,.8)),jawOpen=w((116,.0),(132,.5),(150,.2)),eyeBlink=b([22,64,112,150])))
        face('Luna',dict(mouthSmile=w((1,.3),(60,.4),(140,.8)),browInnerUp=w((40,.2),(70,.7)),eyeBlink=b([34,86,138])))
    else:
        face('Luna',dict(mouthSmile=w((1,.6),(40,1.),(N,1.)),jawOpen=w((36,.0),(50,.35),(90,.1),(160,.1),(172,.4),(N,.2)),browInnerUp=w((1,.3),(60,.5)),eyeBlink=b([16,70,128,190,232])))
        face('Bob',dict(eyeWide=w((20,.1),(48,.9),(88,.3)),browInnerUp=w((20,.3),(48,1.),(100,.4)),jawOpen=w((30,.0),(50,.6),(84,.2),(112,.1),(124,.5),(170,.2),(214,.5)),mouthSmile=w((60,.0),(92,.8),(N,1.)),eyeBlink=b([24,92,146,206])))
if __name__=='__main__': print('film mm',round(HF*1e3,3),'keeps gliding s',round(TAU),'without film stops after mm',round(STOP*1e3,2),'speed cm/s',round(V*4*30,1),'times',T1,T2,T3,T4,T5)
