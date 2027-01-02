"""Ep 46: Luna hangs a spoon from a string and presses the ends of the string to her ears; Bob pokes the spoon with a matchstick. He hears a tiny clink, she hears church bells. Then they swap places. The shaking climbs the string; hardly any of it gets into the air.
Scenes: H (Luna listens, Bob pokes), G (swapped). Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm
BOOKS=[]; DESK_Z=0.; TOP=0.; UP=np.array([0,0,1.]); LSP=3.05; SC=.72; ZB=1.90; YF=-.22; D_=.62; XT=1.46; NS=dict(H=170,G=200); HIT=dict(H=[36,112],G=[46,122]); HI=dict(H='Luna',G='Bob'); LO=dict(H='Bob',G='Luna'); YS=-.45      # spoon length and scale; stand; its front edge; ears to knot; place of the one with the stick; pokes
w_=math.sqrt(9.81/((D_+LSP*SC*.62)*.04))/30/2.2      # pendulum, 2.2 times slower
th=lambda shot,f:sum(.085*math.sin(w_*(f-h))*math.exp(-(f-h)/200) for h in HIT[shot] if f>=h)
def gap(shot,f):      # match head to spoon: rests, is drawn back, pokes, rests again
    g=.13
    for h in HIT[shot]: g+=.11*(sm(h-22,h-9,f)-sm(h-9,h-1,f))-.13*sm(h-9,h-1,f)+.17*sm(h+1,h+13,f)-.04*sm(h+13,h+26,f)
    return g
RB_=LSP*SC; BX=lambda shot,f:.245+gap(shot,f); DR=np.array([-1.,0,-.20]); DR/=np.linalg.norm(DR); LM=.92
tipm=lambda shot,f:np.array([BX(shot,f)+.045,YS,.80+.0])
def poke(shot):
    def g(f,Sm): t=tipm(shot,f); return {s:(t-DR*(.69+.13*(k<0))+np.array([0,-k*.034,0]),tuple(-np.array([1.,0,0])+[0,0,.35]),(0,k,0),1.,5.) for s,k in(('l',1),('r',-1))}
    return g
def ears(f,Sm): return {s:(Sm+np.array([k*.135,-.075,.165]),(-k*.10,.35,1.),(-k,.05,0),1.) for s,k in(('l',1),('r',-1))}
fl=lambda f,x,y:(0.,UP); fu=lambda f,x,y:(ZB,UP)
def up(nm,st,**k): return dict(dict(clip='scare2' if nm=='Luna' else 'shrug2',start=st,x=0,y=-.03,stand=(0,-.03),aim=-90,floor=fu,neck=.4,hold=ears),**k)
def low(nm,shot,st,**k): return dict(dict(clip='scare2' if nm=='Luna' else 'shrug2',start=st,x=XT,y=YS+.11,stand=(XT,YS+.11),aim=180,floor=fl,neck=.4,curl=(62,74,50),hold=poke(shot)),**k)
lean=lambda shot,a:lambda f:a-40*(.13-gap(shot,f))
yw=lambda K_,a:(lambda f:(K_(f)[0]+a,)+tuple(K_(f)[1:]))      # the clips look 35 degrees aside: turn the head back
TAKES=dict(
 H=dict(N=NS['H'],cast=dict(Luna=up('Luna',lambda i:150+max(0,i)*.15,lift=lambda f:-20-4*math.sin(f*.13)*sm(40,56,f),keys=lambda f:(0,2-9*(sm(38,50,f)-sm(92,108,f)),5*math.sin(f*.09)*sm(40,60,f))),
                            Bob=low('Bob','H',lambda i:12+max(0,i)*.4,lift=lean('H',-9),keys=lambda f:(88*(sm(58,72,f)-sm(90,102,f))+60*sm(132,146,f),4-10*(sm(50,64,f)-sm(90,104,f))-8*sm(130,146,f),0)))),
 G=dict(N=NS['G'],cast=dict(Bob=up('Bob',lambda i:12+max(0,i)*.15,lift=lambda f:-23-4*math.sin(f*.16)*sm(50,66,f),keys=lambda f:(10*math.sin((f-50)*.17)*sm(56,72,f),18+2*sm(48,60,f)+11*sm(106,136,f),6*math.sin(f*.16)*sm(56,76,f))),
                            Luna=low('Luna','G',lambda i:150+max(0,i)*.3,lift=lean('G',-9),keys=lambda f:(8*sm(70,84,f)*(1-sm(100,112,f))+26*sm(140,156,f),4-13*(sm(66,80,f)-sm(98,112,f))-11*sm(140,156,f),0)))))
bn=((-1.2,-6.4,4.2),(0,-.2,2.0),300)
SHOTS={s:dict(N=NS[s],who=['Bob','Luna'],bounce=bn) for s in TAKES}
def spoon(K,m,n=70,k=17):
    """a teaspoon hanging by its handle: end of the handle at (0,0,0), bowl down"""
    V=[]; L=LSP
    for i in range(n):
        s=i/(n-1); z=-L*s; hb=.60; w=.115-.055*sm(.03,.55,s)+(.0 if s<hb else 0); 
        if s>hb: u=(s-hb)/(1-hb); w=max(.045*(1-u)**6+.36*math.sin(math.pi*min(1,u)**.82)**.75,.002)
        w*=1 if s>.02 else .75+12*s; dp=0 if s<hb else .17*math.sin(math.pi*((s-hb)/(1-hb))**.9); y0=.12*math.sin(math.pi*s*1.0)*.6-(.10*sm(.45,.62,s))
        for j in range(k): t=j/(k-1)*2-1; V.append((w*t,y0+dp*(1-t*t)+(.02*(t*t) if s<hb else 0),z))
    o=K.mesh('spoon',V,[(i*k+j,i*k+j+1,(i+1)*k+j+1,(i+1)*k+j) for i in range(n-1) for j in range(k-1)],m); md=o.modifiers.new('t','SOLIDIFY'); md.thickness=.032; md.offset=0; b=o.modifiers.new('b','BEVEL'); b.width=.008; b.segments=2; b.limit_method='ANGLE'; return o
for T_ in TAKES.values():
    for c in T_['cast'].values(): c['keys']=yw(c['keys'],33)
def set_(G):
    K=Kit(G); shot=G['shot']; K.park(); TT=range(K.F0,K.F0+K.T); wd=K.wood('stand',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); st=K.mat('steel',(.72,.72,.73),rough=.16,metal=1); tm=K.mat('string',(.80,.74,.62),rough=.9)
    K.box('stand',(1.20,.86,ZB),(0,YF+.43,ZB/2),wd,.03)
    q=np.load(os.environ['MB_V2_WORK']+f'/v4/ep046/perf_{shot}.npz',allow_pickle=True); n=HI[shot]; PL,PR=q[n+'_palm_l'],q[n+'_palm_r']; at=lambda A,f:np.asarray(A[min(max(f-1,0),len(A)-1)],float)
    sp=spoon(K,st); sp.scale=(SC,)*3; sp.rotation_mode='XYZ'; S_=[K.tube(f'string{i}',[(0,0,0),(0,0,.5),(0,0,1)],.011,tm,10) for i in(0,1)]; kn=K.lathe('knot',[(0,-.035),(.026,-.02),(.032,0),(.026,.02),(0,.035)],tm,(0,0,0),16)
    for o in S_: o.rotation_mode='QUATERNION'
    for f in TT:
        a,b=at(PL,f),at(PR,f); m=(a+b)/2; t=th(shot,f); z0=2.72; k=np.array([m[0]*.3-math.sin(t)*D_,YS,z0+D_*(1-math.cos(t))]); kn.location=k; kn.keyframe_insert('location',frame=f); sp.location=k+[0,0,.02]; tz=.25+sum(.22*math.sin(.05*(f-h))*math.exp(-(f-h)/160) for h in HIT[shot] if f>=h); sp.rotation_euler=(0,t,tz)
        for z in('location','rotation_euler'): sp.keyframe_insert(z,frame=f)
        for o,e in zip(S_,(a,b)):
            e=e+np.array([0,-.03,-.03]); d=e-k; o.location=k; o.rotation_quaternion=K.V(d).to_track_quat('Z','Y'); o.scale=(1,1,float(np.linalg.norm(d)))
            for z in('location','rotation_quaternion','scale'): o.keyframe_insert(z,frame=f)
    mw=K.wood('match',(.72,.52,.30),(.90,.74,.50),rough=.6); R=.030; V=[(x,y,z) for z in(0,LM) for x,y in((-R,-R),(R,-R),(R,R),(-R,R))]; mb=K.mesh('matchb',V,[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],mw,False); mh=K.lathe('matchh',[(0,-.055),(.030,-.045),(.046,-.01),(.048,.03),(.040,.09),(.030,.13),(0,.13)],K.mat('mhead',(.52,.05,.035),rough=.75),(0,0,0),20)
    for o in(mb,mh): o.rotation_mode='QUATERNION'; o.rotation_quaternion=K.V(-DR).to_track_quat('Z','Y')
    for f in TT:
        p=tipm(shot,f)
        for o in(mb,mh): o.location=p; o.keyframe_insert('location',frame=f)
def faces(G,shot):
    face,b=G['face'],G['blink']; w=lambda *a:list(a); N=NS[shot]; u,l=HI[shot],LO[shot]; h,h2=HIT[shot]
    face(u,dict(eyeWide=w((h,.0),(h+5,1.),(h+40,.5),(h2,.3),(h2+5,1.),(N,.5)),browInnerUp=w((h,.2),(h+6,1.),(h+50,.5),(h2+6,1.),(N,.6)),jawOpen=w((h,.0),(h+6,.6),(h+34,.15),(h2,.1),(h2+6,.65),(N,.3)),mouthSmile=w((1,.2),(h+4,.1),(h+30,.9),(N,1.)),eyeBlink=b([18,h+46,h2-14,N-14])))
    if shot=='H': face(l,dict(mouthPress=w((1,.4),(h,.5),(h+10,.0)),browDownLeft=w((1,.2),(h+16,.1),(h+34,.8),(h2,.4),(N,.7)),browDownRight=w((1,.2),(h+16,.1),(h+34,.1),(h2,.4),(N,.1)),mouthFrown=w((h+10,.0),(h+30,.6),(N,.6)),eyeBlink=b([20,70,104,150])))
    else: face(l,dict(mouthSmile=w((1,.6),(h,.5),(h+20,1.),(N,1.)),jawOpen=w((h+10,.0),(h+26,.3),(h+50,.1),(h2+16,.35)),eyeSquint=w((1,.1),(h+26,.4)),eyeBlink=b([26,86,140,182])))
if __name__=='__main__': print('swing',round(2*math.pi/w_),'frames; gap',[round(gap('H',f),2) for f in(1,20,27,35,36,50,70)])
