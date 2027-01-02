"""Ep 136: a floating table (tensegrity). Bob looks for its legs, sets a heavy brass weight on it and pushes with both hands: no wobble. Only strings touch the top, and the whole top hangs from one short red string in the middle. Luna snips it.
Scene S. The table is worked out at 1 = 4 cm and made larger by Q; it stands on a low table. Units: people 1.7 tall; z 0 = floor."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,idle,smooth as sm,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; UP=np.array([0,0,1.]); N=300; NS=dict(S=N); MB=.5; Q=.165; TZ=.64; YT=-.05      # size factor; low table; the floating table stands a little in front of the middle
W0,W1,W2=26,44,88; P0,P1=104,152; CUT=222; SLOW=2.; g_=9.8/Q/(30*SLOW)**2; T_=.16; H=2.35; RA=1.18; HU=1.38; HL=.98      # plate thickness, underside of the top, radius of the outer strings, tip of the lower arm, tip of the upper arm (it is the lower one: the string between them pulls)

PUT=(W1,W2); WR,WH=.052,.085      # brass weight (metres): taken, lifted, set down; Bob pushes; Luna cuts
sag=lambda f:.012*sm(PUT[1]-4,PUT[1]+3,f)*(1+.8*math.exp(-max(0,f-PUT[1])/9)*math.cos(.7*(f-PUT[1])))*(f<CUT)      # the strings stretch a hair under the weight
FALL=HU-HL-.0      # after the cut the upper arm drops until the plates' hooks meet
def drop(f):
    if f<CUT: return sag(f)
    t=f-CUT; z=.5*g_*t*t+.012; m=H-T_-HL_TOP
    if z<m: return z
    t0=math.sqrt(2*(m-.012)/g_); v=.22*g_*t0; u=t-t0; return m-max(0,v*u-.5*g_*u*u)
HL_TOP=1.62      # height of the lower frame's own top: the falling plate comes to rest on it

zs=lambda u:TZ+.0004+Q*u      # from table units to the room
ztop=lambda f:zs(H+T_)-Q*drop(f)
XW=np.array([-.46,.08,TZ+.20]); WT=np.array([-.045,YT+.02,0.])
def weight(f):
    u=sm(W1+6,W2-6,f); p=XW+(WT-XW)*u; z1=ztop(f) if f>=W2 else zs(H+T_); p[2]=XW[2]+(z1+.05-XW[2])*sm(W1,W1+24,f)-.05*sm(W2-10,W2,f) if f<W2 else z1; return p
SS=.090; ZC_=(HL_TOP-.17+HL+.07)/2+.06; AIM=math.radians(-128)      # scissors: size per unit, height of the cut, direction they point
def snip(f):      # pivot of the scissors
    b=1-sm(CUT-44,CUT-12,f)+sm(CUT+14,CUT+44,f); d=np.array([math.cos(AIM),math.sin(AIM),0]); return np.array([0,YT,zs(ZC_)])-d*(1.02*SS+.26*b)+[.05*b,0,.10*b]
def bob_h(f,Sm):
    p=weight(f); g=sm(W0-18,W0+6,f); e=sm(W2+4,W2+18,f); w=sm(P0-16,P0,f)*(1-sm(P1,P1+18,f)); pr=.003*math.sin(f*.45)*w; a=p+[-.008,.045,WH+.036+.06*(1-g)]; b=np.array([-.135,YT+.06,ztop(1)+.022+.07*(1-w)+pr]); c=np.array([.085,YT+.06,ztop(1)+.022+.07*(1-w)+pr]); m=max(w,0)
    return {'r':(a*(1-e)+b*e,tuple(np.array([.12,-.86,-.42])*(1-e)+np.array([.05,-.98,-.15])*e),tuple(np.array([.0,-.35,-.94])*(1-e)+np.array([0,.05,-1.])*e),g*(1-sm(P1+4,P1+26,f))),'l':(c,(-.05,-.98,-.15),(0,.05,-1.),sm(W2,P0-4,f)*(1-sm(P1+4,P1+26,f)))}
def luna_h(f,Sm):
    d=np.array([math.cos(AIM),math.sin(AIM),0]); s_=snip(f); u=sm(CUT-74,CUT-44,f)*(1-sm(CUT+46,CUT+70,f)); return {'r':(s_-d*(.070)+[.0,.0,.014],tuple(d*.95-[0,0,.28]),(-.55*d[1]*-1,.55*d[0]*-1,-.80),u)}
f0=lambda f,x,y:(0.,UP)
yw=lambda K_,a:(lambda f:(K_(f)[0]+a,)+tuple(K_(f)[1:]))      # the clips look 35 degrees aside: turn the head back
TAKES=dict(S=dict(N=N,cast=dict(
 Bob=dict(clip='shrug2',start=lambda i:12+max(0,i)*.20,floor=f0,neck=.4,curl=dict(r=(18,24,18),l=(8,12,8)),x=-.24,y=.38,stand=(-.24,.38),aim=-82,hold=bob_h,lift=lambda f:-4*sm(W0-18,W0+6,f)*(1-sm(W2,P0,f))-4*sm(P0-10,P0+4,f)*(1-sm(P1,P1+18,f)),keys=lambda f:(4-18*sm(W0-18,W0,f)*(1-sm(W1+6,W2-10,f))+10*sm(CUT-50,CUT-30,f),-9+6*sm(60,100,f)+4*sm(CUT+30,CUT+50,f),0)),
 Luna=dict(clip='scare2',start=idle(.21),floor=f0,neck=.4,curl=(44,54,30),x=.38,y=.49,stand=(.38,.49),aim=-112,hold=luna_h,lift=lambda f:-4*sm(CUT-50,CUT-16,f)*(1-sm(CUT+14,CUT+40,f)),keys=lambda f:(60*sm(85,145,f)+2-14*sm(CUT+34,CUT+50,f),-8-4*sm(CUT-50,CUT-24,f)*(1-sm(CUT+10,CUT+34,f))+4*sm(CUT+30,CUT+50,f),0)))))
for T__ in TAKES.values():
    for c in T__['cast'].values(): c['keys']=yw(c['keys'],33)
bn=((-1.2,-6.4,4.2),(0,-.2,1.5),300)
SHOTS=dict(S=dict(N=N,who=['Bob','Luna'],bounce=bn))
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); root=K.bpy.data.objects.new('tableroot',None); K.col.objects.link(root); root.scale=(Q,)*3; root.location=(0,YT,TZ+.0004); had=set(K.bpy.data.objects)
    wd=K.wood('plate',(.45,.27,.13),(.72,.50,.29),axis=0,rough=.45); wl=K.wood('plate2',(.30,.16,.07),(.52,.32,.17),axis=0,rough=.45); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); C=[K.mat('red',(.78,.05,.03),rough=.6),K.mat('blue',(.03,.20,.66),rough=.6)]; q=(math.pi/2,0,0)
    # lower frame: plate, post on the left, arm to the middle; upper frame: plate, post on the right, arm to the middle underneath the lower arm
    K.cyl('plateL',1.42,T_,(0,0,T_/2),wl,None,.03,128); K.box('postL',(.17,.30,HL_TOP-T_),(-.62,0,(HL_TOP+T_)/2),wl,.02); K.box('armL',(.79,.28,.166),(-.62+.085+.235,0,HL_TOP-.087),wl,.02)
    up=[K.cyl('topplate',1.42,T_,(0,0,H+T_/2),wd,None,.03,128),K.box('topost',(.17,.30,H-(HL-.10)),(.62,0,(H+HL-.10)/2),wd,.02),K.box('toparm',(.79,.28,.166),(.62-.085-.235,0,HL-.013),wd,.02)]
    zU=HL_TOP-.17; zD=HL+.07      # string from the lower arm's underside down to the upper arm's top
    for o in up: z0=o.location.copy(); K.key(o,lambda f,z0=z0:((z0.x,z0.y,z0.z-drop(f)),None))
    K.lathe('eyeL',[(.0,-.05),(.045,-.03),(.05,0),(0,.02)],br,(0,0,zU),24); e=K.lathe('topeye',[(.0,.05),(.045,.03),(.05,0),(0,-.02)],br,None or (0,0,zD),24); K.key(e,lambda f:((0,0,zD-drop(f)),None))
    # the middle string: whole, then two ends
    m=24; P=[]; P2=[]
    for f in TT:
        a,b=zU-.03,zD-drop(f)+.03; c=(a+b)/2+.06; t=max(0,f-CUT)
        if t==0: u=np.linspace(0,1,m); P.append(np.c_[0*u,0*u,a+(c-a)*u]); P2.append(np.c_[0*u,0*u,b+(c-b)*u])
        else:
            L1=a-c_; u=np.linspace(0,1,m); sw=.5*math.exp(-t/22)*math.sin(.42*t); P.append(np.c_[L1*u*np.sin(sw*u),0*u,a-L1*u*np.cos(sw*u)]); r=.085; k=sm(0,10,t); th=u*3.6*k; z=np.cumsum(np.r_[0,np.cos(th[1:])])*L2/(m-1); x=np.cumsum(np.r_[0,np.sin(th[1:])])*L2/(m-1); P2.append(np.c_[x,0*u-.0,np.maximum(b+z,b-.02)])
        if t==0: c_=c; L2=c-b
    K.tube('midstring',np.array(P),.022,C[0],10); K.tube('midstring2',np.array(P2),.022,C[0],10)
    # three outer strings, slack after the cut
    for i in range(3):
        a=math.radians(90+120*i); x,y=RA*math.cos(a),RA*math.sin(a); L=H-T_; F=[]
        for f in TT:
            d=drop(f); h=L-d; ex=max(0,L-h-.02); u=np.linspace(0,1,40); bow=math.sqrt(max(0,ex)*L*.40); s=np.sin(np.pi*u); F.append(np.c_[x+bow*math.cos(a)*s,y+bow*math.sin(a)*s,T_+h*u-.10*bow*np.sin(2*np.pi*u)])
        K.tube(f'cord{i}',np.array(F),.020,C[1],8); K.cyl(f'studb{i}',.05,.05,(x,y,T_+.02),br,None,.01,24); s=K.cyl(f'topstud{i}',.05,.05,(x,y,H-.02),br,None,.01,24); K.key(s,lambda f,x=x,y=y:((x,y,H-.02-drop(f)),None))
    for o in set(K.bpy.data.objects)-had:
        if o.parent is None: o.parent=root
    w=K.lathe('weight',tight([(0,0),(WR-.005,0),(WR,.005),(WR,WH-.005),(WR-.005,WH),(.016,WH),(.011,WH+.005),(.011,WH+.014),(.019,WH+.019),(.023,WH+.028),(.019,WH+.037),(0,WH+.040)],mn=.002),br,n=80); K.key(w,lambda f:(tuple(weight(f)+[0,0,.0004]),None))
    # scissors in her hand: they close at CUT
    sr=K.bpy.data.objects.new('sciroot',None); K.col.objects.link(sr); sr.scale=(SS,)*3; sr.rotation_euler=(0,0,AIM)
    for f in TT: sr.location=tuple(snip(f)); sr.keyframe_insert('location',frame=f)
    an=np.linspace(0,2*math.pi,28,endpoint=False); q8=np.linspace(0,2*math.pi,8,endpoint=False)
    for d in(-1,1):      # blade from the pivot (x 0) to the tip (x 1.2), handle ring behind the pivot
        P=[(-.42,-.13),(-.05,-.06),(1.15,.0),(1.22,.02),(.05,.075),(-.40,-.05)]; V=[(x,y+d*.013,z) for y in(-.011,.011) for x,z in P]; F=[tuple(range(6)),tuple(range(11,5,-1))]+[(i,i+6,(i+1)%6+6,(i+1)%6) for i in range(6)]
        n0=len(V); V+=[(-.60+(.20+.035*math.cos(b))*math.cos(a),d*.013+.035*math.sin(b),-.17+(.15+.035*math.cos(b))*math.sin(a)) for a in an for b in q8]; F+=[(n0+i*8+k,n0+((i+1)%28)*8+k,n0+((i+1)%28)*8+(k+1)%8,n0+i*8+(k+1)%8) for i in range(28) for k in range(8)]
        o=K.mesh(f'blade{d}',[(x,y,z*(-d)) for x,y,z in V],F,K.mat('blade',(.74,.76,.79),rough=.42,metal=.25),True); o.data.materials.append(C[1])
        for f in o.data.polygons:
            f.material_index=int(f.index>=8); f.use_smooth=f.index>=8
        o.parent=sr; op=lambda f:.26*(1-sm(CUT-9,CUT,f))*1.; K.key(o,lambda f,d=d:((0,0,0),(0,d*(.02+op(f)),0)))
    tp=K.wood('tablew',(.40,.22,.10),(.62,.40,.21),axis=0,rough=.5); tl=K.wood('tablel',(.40,.22,.10),(.62,.40,.21),axis=2,rough=.5)
    K.box('wblock',(.15,.15,.20),(XW[0],XW[1],TZ+.10),wl,.008); K.box('tab',(1.24,.50,.04),(0,-.03,TZ-.02),tp,.006); K.box('apron',(1.14,.02,.07),(0,-.25,TZ-.075),tp,.003); [K.box(f'tleg{sx}{sy}',(.05,.05,TZ-.04),(sx*.57,-.03+sy*.20,(TZ-.04)/2),tl,.006) for sx in(-1,1) for sy in(-1,1)]
def faces(G,shot):
    face,b=G['face'],G['blink']; w=lambda *a:list(a)
    face('Bob',dict(browInnerUp=w((1,.8),(W0,.3),(W2+10,.8),(P0,.3),(P1+14,1.),(CUT-30,.5),(CUT+8,1.),(N,1.)),eyeWide=w((1,.4),(W0,.0),(W2+8,.5),(P0,.1),(CUT-20,.3),(CUT+6,1.),(N,.5)),mouthPress=w((P0-8,.0),(P0+10,1.),(P1-4,1.),(P1+6,.0)),jawOpen=w((1,.15),(W0,.0),(P1+4,.0),(P1+16,.35),(CUT-20,.1),(CUT+8,.6),(N,.2)),mouthSmile=w((P1+20,.0),(CUT-40,.5),(CUT+2,.2),(CUT+8,.0)),mouthFrown=w((CUT+20,.0),(CUT+44,.6),(N,.6)),eyeBlink=b([20,58,92,P1+10,CUT-40,CUT+18,CUT+56]))); face('Luna',dict(mouthSmile=w((1,.5),(P1,.7),(CUT-30,1.),(CUT+20,1.),(N,1.)),browInnerUp=w((1,.3),(P0,.6),(CUT-30,.3),(CUT+10,.7),(N,.5)),eyeWide=w((CUT,.0),(CUT+8,.5),(N,.1)),jawOpen=w((CUT+2,.0),(CUT+12,.3),(CUT+40,.1)),eyeBlink=b([26,74,128,CUT-52,CUT+24,CUT+62])))
if __name__=='__main__': print('top at',round(ztop(1),3),'falls mm',round((H-T_-HL_TOP)*Q*1000),'lands',round(math.sqrt(2*(H-T_-HL_TOP)/g_)+CUT,1),'cut height',round(zs(ZC_),3),'weight kg',round(math.pi*WR**2*WH*8500,1),'scissors',snip(1).round(2),snip(CUT).round(2))
