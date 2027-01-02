"""Ep 53: Bob throws a sheet of paper as hard as he can: it flips, stalls and flops down in front of him. Luna folds the same sheet and throws it: it sails right across the desk, so low over Bob that he has to duck.
Scenes: S (flat sheet), P (folded). Their time runs 8 times slower than ours. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,runpy,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm
BOOKS=[]; DESK_Z=0.; TOP=0.; UP=np.array([0,0,1.]); _H=os.path.dirname(os.path.abspath(__file__)); _S=runpy.run_path(_H+'/solve.py'); REL=42; NS=dict(S=165,P=180); N=180; XT=-1.95; XR=dict(S=1.95,P=1.75); L2=.45; SD=.60; YH=-.17; fl=lambda f,x,y:(0.,UP)      # let go; where the thrower and the other one stand; half the sheet; size of the dart; line of flight
TH0=.20; VA=.20; V0=.70; A=_S['sheet'](N,TH0,v0=V0,va=VA)*[25,25,1]; A0,S0=.10,1.28; B=_S['dart'](N,A0,s0=S0)*[25,25,1]; VS,VD=V0*25/240,S0*25/240      # speeds in units per frame
ZS,ZD=1.40,1.50; BACK=dict(S=.36,P=.52)
def wind(f,v,d):      # way along the throw: rests, goes back, then speeds up evenly to v over d; 0 at the moment of letting go
    n=2*d/v; g=REL-n; return -d+.16*(1-sm(8,26,f))+(v/n*(f-g)**2/2 if f>g else 0)
def land():
    for k in range(N):
        x,z,th=A[k]; 
        if ZS+z-L2*abs(math.sin(th))<.015: return k
G0=land()
def spos(f):
    """centre and tilt of the flat sheet"""
    if f<REL: q=wind(f,VS,BACK['S']); return XT+.54+L2*math.cos(TH0)+q*math.cos(VA),ZS+q*math.sin(VA),TH0
    k=f-REL
    if k<=G0: x,z,th=A[k]; return XT+.54+L2*math.cos(TH0)+x,ZS+z,th
    x,z,th=A[G0]; w=(k-G0)/15.; e=round(th/math.pi)*math.pi; u=min(1,w)**2; t=th+(e-th)*u; vx=A[G0][0]-A[G0-1][0]; return XT+.54+L2*math.cos(TH0)+x+vx*6*(1-math.exp(-(k-G0)/6)),L2*abs(math.sin(t))+.015,t
def dpos(f):
    """middle and tilt of the dart"""
    if f<REL: q=wind(f,VD,BACK['P']); return XT+.76+q*math.cos(A0),ZD+q*math.sin(A0),A0
    x,z,th=B[min(f-REL,N-1)]; return XT+.76+x,ZD+z,th
def flat(f,Sm):      # both hands on the rear edge, then they stay open in the air and sink
    x,z,th=spos(min(f,REL)); d=np.array([math.cos(th),0,math.sin(th)]); n=np.array([-d[2],0,d[0]]); w=1-sm(REL+14,REL+34,f); dx=.06*sm(REL,REL+8,f); return {s:(np.array([x-L2*math.cos(th)+dx,0,z-L2*math.sin(th)])+d*.03-n*.012+np.array([0,k*.30,0]),tuple(d+[0,-k*.25,0]),tuple(n),w) for s,k in(('l',1),('r',-1))}
def spear(f,Sm):      # right hand pinches the keel
    x,z,th=dpos(min(f,REL)); d=np.array([math.cos(th),0,math.sin(th)]); w=1-sm(REL+12,REL+34,f); dx=.08*sm(REL,REL+6,f); return {'r':(np.array([x+dx,YH-.030,z-.13*SD*1.2])-d*.28,tuple(d+[0,.15,.25]),(0,1,0),w)}
def duck(f,Sm):      # both hands on the hat
    w=sm(REL+8,REL+20,f)*(1-sm(REL+62,REL+80,f)); return {s:(Sm+np.array([-.02,-k*.15,.36]),(-.25,k*.45,.85),(0,k*.75,-.6),w) for s,k in(('l',1),('r',-1))}
yw=lambda K_,a:(lambda f:(K_(f)[0]+a,)+tuple(K_(f)[1:]))      # the clips look 35 degrees aside: turn the head back
TAKES=dict(
 S=dict(N=NS['S'],cast=dict(Bob=dict(clip='shrug2',start=lambda i:12+max(0,i)*.4,x=XT,y=0,stand=(XT,0),aim=0,floor=fl,neck=.4,hold=flat,lift=lambda f:3*sm(6,24,f)*(1-sm(REL-10,REL,f))-15*sm(REL-10,REL,f)+4*sm(REL+20,REL+50,f),keys=lambda f:(-24*sm(128,144,f),-4+14*sm(REL+20,REL+55,f)-14*sm(128,144,f),0)),
                            Luna=dict(clip='scare2',start=lambda i:150+max(0,i)*.4,x=XR['S'],y=.1,stand=(XR['S'],.1),aim=185,floor=fl,neck=.4,keys=lambda f:(0,-3+12*sm(REL+20,REL+55,f)-10*sm(120,140,f),0)))),
 P=dict(N=NS['P'],cast=dict(Luna=dict(clip='scare2',start=lambda i:150+max(0,i)*.3,x=XT,y=0,stand=(XT,0),aim=0,floor=fl,neck=.4,curl=(46,60,40),hold=spear,lift=lambda f:5*sm(6,24,f)*(1-sm(REL-8,REL+2,f))-16*sm(REL-8,REL+2,f)+8*sm(REL+24,REL+50,f),keys=lambda f:(0,-5,0)),
                            Bob=dict(clip='shrug2',start=lambda i:12+max(0,i)*.4,x=XR['P'],y=YH,stand=(XR['P'],YH),aim=180,floor=fl,neck=.4,hold=duck,lift=lambda f:-34*sm(REL+8,REL+22,f)*(1-sm(REL+50,REL+74,f)),keys=lambda f:(66*sm(REL+60,REL+80,f),-4+20*sm(REL+10,REL+22,f)*(1-sm(REL+50,REL+70,f))-6*sm(REL+66,REL+84,f),0)))))
for T_ in TAKES.values():
    for c in T_['cast'].values(): c['keys']=yw(c['keys'],33)
bn=((-1.2,-6.4,4.2),(0,-.2,1.2),300)
SHOTS={s:dict(N=NS[s],who=['Bob','Luna'],bounce=bn) for s in TAKES}
def set_(G):
    K=Kit(G); shot=G['shot']; K.park(); TT=range(K.F0,K.F0+K.T); pa=K.mat('paper',(.90,.52,.06),rough=.85); K.bpy.data.materials['paper']
    if shot=='S':      # flat sheet, 3.6 x 4.8 cm, with a faint curl
        n=13; u=np.linspace(-1,1,n)*L2; fr=[]
        for f in TT:
            x,z,th=spos(f); c,s=math.cos(th),math.sin(th); q0=min(1,max(0,(f-REL-G0)/15)) if f>REL+G0 else 0.; h=.022*(1-(u/L2)**2)*(1-2*(c<0)*q0); X=x+u*c-h*s; Z=np.maximum(z+u*s+h*c,.010); fr.append(np.concatenate([np.stack([X,np.full(n,q),Z],1) for q in np.linspace(-.6,.6,7)]))
        o=K.mesh('sheet',fr[0],[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(6) for i in range(n-1)],pa); K.anim(o,fr); return
    # folded dart, 8 cm: keel, two wings, and the folded-over layers that make the nose heavy
    V=[(1.1,0,0),(-.9,.012,0),(-.9,.60,.11),(-.9,-.012,0),(-.9,-.60,.11),(-.9,.006,-.34),(-.9,-.006,-.34),(.75,.010,-.13),(.75,-.010,-.13)]; F=[(0,1,2),(0,4,3),(0,7,5,1),(0,3,6,8)]
    a=K.mesh('dart',V,F,pa,False); V2=[(1.08,.004,.008),(-.35,.020,.010),(-.55,.33,.075),(1.08,-.004,.008),(-.35,-.020,.010),(-.55,-.33,.075)]; b=K.mesh('dartfold',V2,[(0,1,2),(3,5,4)],pa,False)
    for o in(a,b): md=o.modifiers.new('t','SOLIDIFY'); md.thickness=.008
    for f in TT:
        x,z,th=dpos(f)
        for o in(a,b): o.scale=(SD,)*3; o.location=(x,YH,z); o.rotation_euler=(.03*math.sin(f*.05),-th,0); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
def faces(G,shot):
    face,b=G['face'],G['blink']; w=lambda *a:list(a); N=NS[shot]
    if shot=='S':
        face('Bob',dict(mouthPress=w((1,.3),(REL-10,.9),(REL+2,.2)),browDownLeft=w((1,.4),(REL,.8),(REL+20,.1)),browDownRight=w((1,.4),(REL,.8),(REL+20,.1)),mouthSmile=w((REL,.2),(REL+14,.7),(REL+34,.0)),browInnerUp=w((REL+20,.2),(REL+44,1.),(N,.8)),jawOpen=w((REL+20,.0),(REL+44,.45),(REL+80,.1)),mouthFrown=w((REL+44,.0),(REL+70,.8),(N,.8)),eyeBlink=b([18,66,104,146])))
        face('Luna',dict(mouthSmile=w((1,.3),(REL+40,.5),(REL+70,1.),(N,.8)),jawOpen=w((REL+50,.0),(REL+74,.3),(N,.05)),browInnerUp=w((1,.2),(80,.5)),eyeBlink=b([30,84,138])))
    else:
        face('Luna',dict(mouthPress=w((1,.2),(REL-8,.5),(REL+2,.0)),mouthSmile=w((1,.5),(REL+10,.6),(REL+40,1.),(N,1.)),jawOpen=w((REL+20,.0),(REL+44,.4),(N,.2)),eyeBlink=b([16,78,130,168])))
        face('Bob',dict(eyeWide=w((REL-4,.1),(REL+8,1.),(REL+60,.4),(REL+84,.6)),browInnerUp=w((REL-4,.2),(REL+8,1.),(N,.7)),jawOpen=w((REL,.0),(REL+10,.7),(REL+50,.3),(REL+84,.5),(N,.2)),mouthSmile=w((REL+64,.0),(REL+92,.8),(N,1.)),eyeBlink=b([14,REL+28,118,160])))
if __name__=='__main__': print('sheet lands',G0,'frames after',round(spos(REL+G0)[0]-XT,2),'rests',[round(v,2) for v in spos(160)],'dart over Bob',[(f,round(dpos(f)[0],2),round(dpos(f)[1],2)) for f in(REL,60,75,80,85,90,120)],'pull starts',round(REL-2*.36/VS),round(REL-2*.52/VD))
