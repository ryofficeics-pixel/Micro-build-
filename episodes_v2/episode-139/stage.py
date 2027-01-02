"""Ep 139: what makes a whip crack. Bob swings the whip slowly: it flops. Luna throws her hand forward and stops it: a loop runs down the whip, the thin tip passes the speed of sound (ring of squeezed air), and Bob covers his ears.
Scenes: B (Bob), L (Luna). The whip is worked out in solve.py; the throw goes towards the camera's left, so that the arm never hides the face. Units: m; people 1.7 tall; z 0 = floor."""
import sys,os,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,idle,smooth as sm
BOOKS=[]; DESK_Z=0.; TOP=0.; UP=np.array([0,0,1.]); NS=dict(B=185,L=270); MB=.5; PSI=math.radians(210); E1=np.array([math.cos(PSI),math.sin(PSI),0]); LEFT=np.array([-E1[1],E1[0],0]); BODY=np.array([.34,.0,0]); SH=dict(B=BODY-LEFT*.25+[0,0,1.40],L=BODY-LEFT*.22+[0,0,1.27]); ARM=dict(B=1.,L=.95); HN=.17; VS=340.      # way of the throw; shoulders; handle; speed of sound
W_=os.environ.get('MB_V2_WORK','/tmp')+'/v4/ep139/'; O_={s:np.load(W_+f'whip_{n}.npz')['o'] for s,n in(('B','S'),('L','F'))}; P_={s:o[:,2:].reshape(len(o),-1,2) for s,o in O_.items()}
KC=int(np.argmax(O_['L'][:,1])); TC=O_['L'][KC,0]; TF,TS=.085,1.1; REL=dict(B=38,L=40)
CR=next((f for f in range(41,200) if f>=128),128)      # film frame of the crack
def smooth_through(X,Y):      # smooth rising curve through the points, never turning back
    X,Y=np.array(X,float),np.array(Y,float); h=np.diff(X); d=np.diff(Y)/h; m=np.zeros(len(X)); m[-1]=d[-1]
    for i in range(1,len(X)-1): m[i]=0 if d[i-1]*d[i]<=0 else (2*h[i]+h[i-1]+h[i]+2*h[i-1])/((2*h[i]+h[i-1])/d[i-1]+(h[i]+2*h[i-1])/d[i])
    def f(x): i=min(max(0,int(np.searchsorted(X,x))-1),len(h)-1); t=(x-X[i])/h[i]; return Y[i]*(1+2*t)*(1-t)**2+h[i]*m[i]*t*(1-t)**2+Y[i+1]*t*t*(3-2*t)+h[i]*m[i+1]*t*t*(t-1)
    return f
TM=dict(B=lambda f:max(0.,min(2.6,(f-REL['B'])/30/1.75)),L=(lambda p:(lambda f:float(p(min(280,max(-60,f))))))(smooth_through([-60,REL['L'],70,106,CR,CR+13,CR+40,CR+90,280],[0,0,.34*TC,TC-.0072,TC,TC+.0046,TC+.0165,TC+.0480,TC+.0720])))
def ss(x): u=min(1,max(0,x)); return u*u*(3-2*u)
def arm(p): u=ss(p); a=math.radians(122+(20-122)*u); r=.33+.13*math.sin(math.pi/2*min(1,2*u)); b=math.radians(150+(24-150)*ss(p*1.15-.15)); return np.array([r*math.cos(a),r*math.sin(a)]),b      # the same as in solve.py
to=lambda shot,P:SH[shot]+np.asarray(P)[...,:1]*E1+np.asarray(P)[...,1:2]*UP
def grip(shot,f): h,b=arm(TM[shot](f)/(TS if shot=='B' else TF)); return h*ARM[shot],b      # hand in the plane of the throw, handle angle
def whip(shot,f):
    o=O_[shot]; t=TM[shot](f); i=min(max(1,int(np.searchsorted(o[:,0],t))),len(o)-1); u=min(1,max(0,(t-o[i-1,0])/(o[i,0]-o[i-1,0]))); P=P_[shot][i-1]*(1-u)+P_[shot][i]*u; h0,_=arm(t/(TS if shot=='B' else TF)); h,_=grip(shot,f); return P+(h-h0)
def hold(shot):
    def h(f,Sm):
        g,b=grip(shot,f); a=b-math.radians(62); return {'r':(to(shot,g)-LEFT*.022,tuple(math.cos(a)*E1+math.sin(a)*UP),tuple(LEFT),1.)}
    return h
BX=np.array([-.66,.78]); BA=math.radians(-62); BD=np.array([math.cos(BA),math.sin(BA),0]); BL=np.array([-BD[1],BD[0],0])
def ears(f,Sm): u=sm(CR+1,CR+12,f)*(1-sm(246,268,f)); c=np.array([*BX,1.545])+BD*.02; return {k:(c+BL*d*.118,tuple(BL*d*-.10+np.array([0,0,.98])-BD*.12),tuple(-BL*d),u) for k,d in(('l',1),('r',-1))}
f0=lambda f,x,y:(0.,UP)
yw=lambda K_,a:(lambda f:(K_(f)[0]+a,)+tuple(K_(f)[1:]))      # the clips look 35 degrees aside: turn the head back
bob=lambda **q:dict(dict(clip='shrug2',start=lambda i:12+max(0,i)*.24,floor=f0,neck=.4),**q)
luna=lambda **q:dict(dict(clip='scare2',start=idle(.22),floor=f0,neck=.4),**q)
st=tuple(BODY[:2]); G_=dict(r=(62,76,48),l=(18,24,16)); R=REL
TAKES=dict(
 B=dict(N=NS['B'],cast=dict(Bob=bob(x=st[0],y=st[1],stand=st,aim=214,hold=hold('B'),curl=G_,lift=lambda f:3-6*sm(R['B'],R['B']+50,f),keys=lambda f:(6+24*sm(128,146,f),-4+5*sm(60,100,f)-6*sm(70,100,f)*(1-sm(128,146,f)),0)),Luna=luna(x=-.66,y=.78,stand=(-.66,.78),aim=-58,keys=lambda f:(60*sm(85,145,f)+2,-5,0)))),
 L=dict(N=NS['L'],cast=dict(Luna=luna(x=st[0],y=st[1],stand=st,aim=214,hold=hold('L'),curl=G_,lift=lambda f:3-5*sm(R['L'],CR-20,f),keys=lambda f:(60*sm(85,145,f)+6-18*sm(222,240,f),-3+4*sm(222,240,f),0)),Bob=bob(x=BX[0],y=BX[1],stand=tuple(BX),aim=-62,hold=ears,curl=(10,14,10),lift=lambda f:-3*sm(CR,CR+8,f)*(1-sm(246,266,f)),keys=lambda f:(6,-4+6*sm(60,100,f)-5*sm(CR,CR+8,f)*(1-sm(240,262,f)),0)))))
for T_ in TAKES.values():
    for c in T_['cast'].values(): c['keys']=yw(c['keys'],33)
bn=((-1.2,-6.4,4.2),(0,-.2,1.5),300)
SHOTS={s:dict(N=NS[s],who=['Bob','Luna'],bounce=bn) for s in TAKES}
def set_(G):
    K=Kit(G); shot=G['shot']; K.park(); TT=range(K.F0,K.F0+K.T); le=K.mat('leather',(.42,.16,.05),rough=.5,coat=.25,bump=(160,.25)); re=K.mat('tip',(.85,.05,.03),rough=.5); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); hw=K.wood('handlew',(.20,.09,.04),(.40,.20,.09),axis=0,rough=.35)
    k=12; n=170; q=np.linspace(0,2*math.pi,k,endpoint=False); rr=np.interp(np.linspace(0,1,n),[0,.04,.10,.93,.935,.955,1.],[.0125,.0125,.0095,.0030,.0052,.0052,.0022]); fr=[]
    for f in TT:
        P=whip(shot,f); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; u=np.linspace(0,s[-1],n); C=np.c_[np.interp(u,s,P[:,0]),np.interp(u,s,P[:,1])]; h=np.array([1,2,3,2,1.])/9
        for _ in range(2): C[2:-2]=np.stack([np.convolve(C[:,i],h,'valid') for i in(0,1)],1)
        T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]+1e-9; N_=np.c_[-T[:,1],T[:,0]]; Q=to(shot,C); Nw=N_[:,:1]*E1+N_[:,1:]*UP; fr.append((Q[:,None]+rr[:,None,None]*(np.cos(q)[None,:,None]*Nw[:,None]+np.sin(q)[None,:,None]*LEFT)).reshape(-1,3))
    F=[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(n-1) for j in range(k)]+[tuple(range(k))[::-1],tuple((n-1)*k+j for j in range(k))]; o=K.mesh('whip',fr[0],F,le); o.data.materials.append(re); o.data.polygons.foreach_set('material_index',[int(i//k>.932*(n-1)) for i in range(len(o.data.polygons))]); K.anim(o,fr)
    from mathutils import Matrix as M
    root=K.bpy.data.objects.new('hroot',None); K.col.objects.link(root); root.rotation_mode='QUATERNION'
    for nm,r,L_,x,m in(('handle',.0135,HN+.10,(HN-.10)/2,hw),('hcap',.0175,.020,-.108,br),('hring',.0160,.014,HN-.006,br)): o=K.cyl(nm,r,L_,(0,0,0),m,bev=.003); o.data.transform(M.Translation((x,0,0))@M.Rotation(math.pi/2,4,'Y')); o.parent=root
    for f in TT:
        g,b=grip(shot,f); X=math.cos(b)*E1+math.sin(b)*UP; Y=LEFT; Z=np.cross(X,Y); root.location=tuple(to(shot,g)); root.rotation_quaternion=M(np.c_[X,Y,Z].tolist()).to_quaternion(); [root.keyframe_insert(c,frame=f) for c in('location','rotation_quaternion')]
    if shot=='L':      # the ring of squeezed air that leaves the tip at the speed of sound
        wh=K.mat('boom',(1,1,1),rough=.6,emit=((1,1,1),.9),alpha=.5); a=np.linspace(0,2*math.pi,72,endpoint=False); q8=np.linspace(0,2*math.pi,8,endpoint=False); c0=to('L',whip('L',CR)[-1]); fr=[]
        for f in TT:
            R_=VS*(TM['L'](f)-TC)+.012; w=.016*max(0.,1-R_/1.25)*(f>=CR); fr.append(np.array([c0+(R_+w*math.cos(b))*(math.cos(x)*E1+math.sin(x)*UP)+w*math.sin(b)*LEFT for x in a for b in q8]) if w>0 else np.zeros((576,3))+[0,3.,-2.])
        o=K.mesh('ring',fr[0],[(i*8+j,i*8+(j+1)%8,((i+1)%72)*8+(j+1)%8,((i+1)%72)*8+j) for i in range(72) for j in range(8)],wh); o.visible_shadow=False; K.anim(o,fr)
def faces(G,shot):
    face,b=G['face'],G['blink']; w=lambda *a:list(a); N=NS[shot]
    if shot=='B': face('Bob',dict(mouthSmile=w((1,.8),(70,.7),(105,.1),(N,.0)),browInnerUp=w((1,.2),(100,.3),(126,1.),(N,.9)),mouthFrown=w((110,.0),(136,.7),(N,.7)),eyeWide=w((1,.3),(40,.5),(110,.1)),eyeBlink=b([22,78,120,160]))); face('Luna',dict(mouthSmile=w((1,.3),(100,.4),(130,1.),(N,.9)),jawOpen=w((118,.0),(134,.35),(156,.1)),browInnerUp=w((1,.3),(120,.6),(N,.4)),eyeBlink=b([30,88,142])))
    else: face('Luna',dict(mouthPress=w((1,.2),(50,.8),(CR-6,.7),(CR+4,.0)),browDown=w((30,.0),(60,.6),(CR,.4),(CR+10,.0)),mouthSmile=w((CR,.0),(CR+16,.9),(N,1.)),eyeWide=w((CR-2,.0),(CR+8,.6),(CR+50,.1)),browInnerUp=w((CR+2,.0),(CR+14,.6),(N,.4)),eyeBlink=b([24,80,CR+36,CR+84]))); face('Bob',dict(eyeWide=w((1,.2),(CR-30,.4),(CR-1,.5),(CR+4,.0),(CR+40,.0),(CR+56,1.),(N,.5)),eyeSquint=w((CR,.0),(CR+5,1.),(CR+34,.8),(CR+50,.0)),eyeBlink=b([30,76]),jawOpen=w((CR-2,.05),(CR+8,.6),(CR+30,.4),(CR+60,.5),(N,.2)),browInnerUp=w((1,.3),(CR+2,.5),(CR+50,1.),(N,.9)),mouthSmile=w((CR+80,.0),(CR+110,.6),(N,.8))))
if __name__=='__main__':
    print('crack t',round(TC,4),'tip m/s',round(O_['L'][KC,1]),'at',to('L',whip('L',CR)[-1]).round(2),'ring at',[round(VS*(TM['L'](f)-TC),2) for f in(CR+1,CR+4,CR+8,CR+13)])
    for s in NS: A=np.array([to(s,whip(s,f)) for f in range(1,NS[s]+1)]); print(s,'x',A[...,0].min().round(2),A[...,0].max().round(2),'y',A[...,1].min().round(2),A[...,1].max().round(2),'z',A[...,2].min().round(2),A[...,2].max().round(2))
