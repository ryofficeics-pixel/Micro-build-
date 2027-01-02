"""Ep 134: loose round sticks woven over and under each other (Leonardo's bridge). On the table Luna presses on a small one: it holds. Bob lifts it by its middle stick to look: it falls apart in his hands. Then the big one carries Bob.
Scenes: T (small, on the table), S (big, Bob on top). The bridge is worked out in units of its own; QS makes them metres. Solved by solve.py (MuJoCo) into bridge_T.npz, bridge_S.npz. Units: people 1.7 tall; z 0 = floor."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4')
BOOKS=[]; DESK_Z=0.; TOP=0.; UP=np.array([0,0,1.]); NS=dict(T=235,S=215); MB=.5; SLOW=dict(T=1.5,S=1.); QS=dict(T=.120,S=.270); TZ=.80; YT=-.06
D=.10; r=D/2; TH=math.radians(24); RHO=2*D/(1-math.cos(TH)); BANK=.50; Z3=BANK+r; ZC=Z3-RHO*math.cos(3*TH); EXT,EXO=.18,.00; LANE=(.38,.50,.62); DK=(1.9,1.5)      # stick thickness, turn from stick to stick, circle through the cross sticks (a stick lies under one cross stick and over its two neighbors); banks; how far sticks stick out; side by side places; board on top
at=lambda i,rad=RHO:(rad*math.sin(i*TH),ZC+rad*math.cos(i*TH))
TIP=ZC+RHO+D*math.cos(TH)+EXT*math.sin(TH)+r*math.cos(TH)      # highest points: the ends of the two sticks beside the middle one
def sticks():      # name, middle, direction, length, radius
    O=[]; c=RHO*math.sin(TH)
    for i in range(-3,4): x,z=at(i); O.append((f'cross{i+3}',(x,0,z),(0,1.,0),1.90 if i==0 else 1.60,r-.0005))
    for i in range(-2,3):
        a,b=-c-(EXO if i==-2 else EXT),c+(EXO if i==2 else EXT); x,z=at(i,RHO-D); m=(a+b)/2; x+=m*math.cos(i*TH); z-=m*math.sin(i*TH)
        for s in(-1,1): O.append((f'stick{i+2}{"ab"[s>0]}',(x,s*LANE[(i+2)%3],z),(math.cos(i*TH),0,-math.sin(i*TH)),b-a,r-.0005))
    return O
def sm(a,b,x): t=min(1,max(0,(x-a)/(b-a))); return t*t*(3-2*t)
PR0,PR1=34,92; LIFT=136; UPH=.20      # Luna presses; Bob lifts
press=lambda f:60.*sm(PR0,PR0+10,f)*(1-sm(PR1-12,PR1,f))*(1+.25*math.sin((f-PR0)*.35))
up=lambda f:UPH*sm(LIFT,LIFT+34,f)
BOUNCE=(74,92,110,128); load=lambda f:800.*(1+.35*sum(math.sin((f-a)/18*2*math.pi)*(0<=f-a<18) for a in BOUNCE))      # Bob's weight in newtons; he bounces in the knees
FN=lambda s:os.path.join(os.environ.get('MB_V2_WORK','.'),f'v4/ep134/bridge_{s}.npz'); _C={}
def body(s,nm,f):
    if s not in _C: _C[s]=np.load(FN(s))['O']
    O=_C[s]; i=-1 if nm=='deck' else [b[0] for b in sticks()].index(nm); return O[int(min(max(0,f+39),len(O)-1)),i]
OFF=dict(T=np.array([0,YT,TZ]),S=np.array([0,0,0.]))
mid=lambda f:body('T','cross3',f)[:3]+OFF['T']      # the red stick in the middle
ztop=lambda f:body('S','deck',f)[2]+.04*QS['S']      # top of the board under Bob
def luna_t(f,Sm): u=sm(PR0-22,PR0,f)*(1-sm(PR1,PR1+24,f)); n=sm(PR0-8,PR0,f)*(1-sm(PR1,PR1+8,f)); t=mid(min(f,LIFT))+[-.01,.030,(D+EXT*math.sin(TH)+r)*QS['T']+.022+.07*(1-n)]; return {'r':(t,(.35,-.92,-.10),(.05,-.10,-1.),u)}
def bob_t(f,Sm):
    u=sm(LIFT-40,LIFT-10,f); m=mid(f)+[0,.95*QS['T']-.012,0]; o={'r':(m+[-.012-.07*(1-u),.050+.03*(1-u),-.030-.02*(1-u)],(.30,-.93,.20),(.20,.25,.95),u)}; o['l']=(m+[.055+.07*(1-u),.050+.05*(1-u),-.012],(-.60,-.78,.15),(-.75,.35,.55),u); return o
def arms(f,Sm):      # out for balance, then up
    w=.05*math.sin(f*.33); v=sm(150,170,f); o={}
    for k,d in(('l',1),('r',-1)): a=Sm+np.array([d*.46,-.10,-.04+d*w+.06*sm(70,80,f)]); b=Sm+np.array([d*.26,-.12,.42]); o[k]=(a*(1-v)+b*v,tuple(np.array([d*.95,-.25,.15+d*w])*(1-v)+np.array([d*.35,-.10,.92])*v),tuple(np.array([0,-.1,-1.])*(1-v)+np.array([0,-1.,0])*v),1.)
    return o
def deck(f): M=np.eye(4); M[2,3]=ztop(f); return M
f0=lambda f,x,y:(0.,UP)
yw=lambda K_,a:(lambda f:(K_(f)[0]+a,)+tuple(K_(f)[1:]))      # the clips look 35 degrees aside: turn the head back
from props import Kit,idle,tight
TAKES=dict(
 T=dict(N=NS['T'],cast=dict(Luna=dict(clip='scare2',start=idle(.23),floor=f0,neck=.4,curl=(10,14,10),x=-.22,y=.38,stand=(-.22,.38),aim=-78,hold=luna_t,lift=lambda f:-5*sm(PR0-22,PR0,f)*(1-sm(PR1,PR1+24,f)),keys=lambda f:(60*sm(85,145,f)+2+6*sm(PR1,LIFT,f)-22*sm(LIFT+56,LIFT+72,f)*0,-8-4*sm(PR0-10,PR0+6,f)*(1-sm(PR1,PR1+14,f))+4*sm(LIFT+50,LIFT+70,f),0)),
  Bob=dict(square=lambda f:-100-27*sm(96,118,f),clip='shrug2',start=lambda i:12+max(0,i)*.24,floor=f0,neck=.4,curl=(44,54,34),x=.24,y=.40,stand=(.24,.40),aim=-102,hold=bob_t,lift=lambda f:-4*sm(LIFT-40,LIFT-10,f)*(1-sm(LIFT,LIFT+30,f)),keys=lambda f:(-10+6*sm(LIFT-30,LIFT-6,f)+26*sm(LIFT+62,LIFT+78,f)*0,-10+4*sm(60,100,f)-3*sm(LIFT-20,LIFT,f)+7*sm(LIFT+52,LIFT+72,f),0)))),
 S=dict(N=NS['S'],cast=dict(Bob=dict(clip='shrug2',start=lambda i:12+max(0,i)*.20,floor=f0,neck=.4,curl=(12,18,14),x=0,y=.02,stand=(0,.02),aim=-90,hold=arms,carry=deck,lift=0,keys=lambda f:(-6+14*sm(1,40,f)-8*sm(140,156,f),-14+4*sm(60,100,f)+12*sm(140,156,f),0)),
  Luna=dict(clip='scare2',start=idle(.22),floor=f0,neck=.4,curl=(16,20,14),x=.62,y=.34,stand=(.62,.34),aim=-116,lift=0,keys=lambda f:(60*sm(85,145,f)-4,8+4*sm(140,156,f),0)))))
for T_ in TAKES.values():
    for c in T_['cast'].values(): c['keys']=yw(c['keys'],33)
bn=((-1.2,-6.4,4.2),(0,-.2,1.5),300)
SHOTS={s:dict(N=NS[s],who=['Bob','Luna'],bounce=bn) for s in TAKES}
def set_(G):
    K=Kit(G); s=G['shot']; q=QS[s]; o3=OFF[s]; K.park(); TT=range(K.F0,K.F0+K.T); wd=K.wood('bank',(.36,.20,.09),(.58,.37,.19),axis=0,rough=.5); st=K.wood('stick',(.60,.40,.20),(.86,.66,.42),axis=2,rough=.5); cr=K.mat('cross',(.72,.10,.05),rough=.35,coat=.4)
    for d in(-1,1): K.box(f'bank{d}',(.95*q,2.0*q,BANK*q-.0004),(d*(1.98+.475)*q,o3[1],o3[2]+BANK*q/2),wd,.03*q); K.box(f'stop{d}',(.10*q,1.8*q,.09*q),(d*(at(3)[0]+r+.052)*q,o3[1],o3[2]+(BANK+.045)*q),wd,.012*q)
    for nm,c,d,l,rr in sticks():
        o=K.cyl(nm,(rr-.0005)*q,l*q,(0,0,0),cr if nm[0]=='c' else st,None,.014*q,32); o.rotation_mode='QUATERNION'; pq=None
        for f in TT:
            b=body(s,nm,f); o.location=tuple(b[:3]+o3); w=b[3:] if pq is None or np.dot(pq,b[3:])>=0 else -b[3:]; pq=w; o.rotation_quaternion=tuple(w); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_quaternion',frame=f)
    if s=='S':
        o=K.box('deck',(DK[0]*q,DK[1]*q,.08*q),(0,0,0),wd,.01*q); o.rotation_mode='QUATERNION'
        for f in TT: b=body(s,'deck',f); o.location=tuple(b[:3]); o.rotation_quaternion=tuple(b[3:]); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_quaternion',frame=f)
    else:
        tp=K.wood('tablew',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); tl=K.wood('tablel',(.45,.27,.13),(.70,.48,.27),axis=2,rough=.5)
        K.box('tab',(1.14,.44,.04),(0,-.02,TZ-.02),tp,.006); K.box('apron',(1.04,.02,.07),(0,-.21,TZ-.075),tp,.003); [K.box(f'tleg{sx}{sy}',(.05,.05,TZ-.04),(sx*.52,-.02+sy*.17,(TZ-.04)/2),tl,.006) for sx in(-1,1) for sy in(-1,1)]
def faces(G,shot):
    face,b=G['face'],G['blink']; w=lambda *a:list(a); N=NS[shot]; L_=LIFT
    if shot=='T':
        face('Luna',dict(mouthSmile=w((1,.5),(PR1,.8),(L_,.5),(L_+12,.0),(L_+50,.1),(L_+76,.7)),browInnerUp=w((1,.3),(L_,.6),(L_+14,1.),(N,.6)),eyeWide=w((L_,.1),(L_+12,.9),(L_+50,.2)),jawOpen=w((L_+4,.0),(L_+14,.5),(L_+44,.1)),eyeBlink=b([20,70,112,L_+20,L_+62]))); face('Bob',dict(browInnerUp=w((1,.4),(60,.8),(L_,.3),(L_+14,1.),(N,1.)),eyeWide=w((40,.0),(60,.5),(L_,.1),(L_+12,1.),(L_+60,.5)),jawOpen=w((L_+4,.0),(L_+16,.6),(L_+60,.15)),mouthSmile=w((60,.1),(L_-10,.6),(L_+4,.3),(L_+12,.0)),mouthFrown=w((L_+20,.0),(L_+46,.8),(N,.7)),eyeBlink=b([26,82,L_-14,L_+24,L_+56,L_+84])))
    else:
        face('Bob',dict(browInnerUp=w((1,1.),(140,.8),(N,.5)),eyeWide=w((1,.8),(70,1.),(136,.4),(N,.2)),jawOpen=w((1,.2),(76,.5),(136,.2),(154,.5),(N,.35)),mouthSmile=w((90,.0),(140,.6),(156,1.),(N,1.)),eyeBlink=b([24,58,100,144,186]))); face('Luna',dict(mouthSmile=w((1,.5),(140,.9),(N,1.)),browInnerUp=w((1,.3),(80,.6),(N,.5)),eyeBlink=b([32,76,122,168])))
if __name__=='__main__':
    for s in NS: q=QS[s]; print(s,'span',round(2*at(3)[0]*q,2),'stick mm',round(D*q*1000,1),'longest',round((2*RHO*math.sin(TH)+2*EXT)*q,2),'crown',round((ZC+RHO)*q+OFF[s][2],3),'tips',round(TIP*q+OFF[s][2],3))
