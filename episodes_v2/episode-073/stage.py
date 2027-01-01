"""Ep 73: Bob bends a metal strip up with both hands until it touches a contact: the lamp lights, but the strip springs straight back. Luna lights a candle under it with a match. Nobody touches it, and it curls up all by itself. Click, light! Bob holds up his hands: it wasn't me.
The strip is two metals, brass below, invar steel on top; its heating and bending are solved. Scenes: H (Bob's hands), C (the candle, 4 x time lapse). Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,tight,candle,flame
BOOKS=[]; DESK_Z=0.; TOP=0.; UP=np.array([0,0,1.]); NS=dict(H=150,C=285); X0,LS,ZS=-.74,1.62,1.10; TK=.0004; HC=.47; XF=-.16; FL=.46; GAP=.25; LAPSE=4.; LIT=40      # clamp, free length, height of the strip; thickness in m; candle; gap to the contact; the wick catches fire
DA=(19.-1.5)*1e-6; RCP=.5*(8500*380+8100*515); KM=.5*(115+11); HL=34.; Q=62e3; TA=22.; M=59
def solve():
    dx=LS*.04/(M-1); x=np.linspace(0,LS*.04,M); T=np.full(M,TA); O=[]; sub=300; dt=LAPSE/30/sub; q=Q*np.exp(-((x-(XF-X0)*.04)/.0065)**2)
    for f in range(-39,NS['C']+6):
        k=1.5*DA*(T-TA)/TK; th=np.concatenate([[0],np.cumsum(.5*(k[1:]+k[:-1])*dx)]); s=x/(LS*.04); z=np.concatenate([[0],np.cumsum(.5*(np.sin(th)[1:]+np.sin(th)[:-1])*dx)])/.04; r=np.concatenate([[0],np.cumsum(.5*(np.cos(th)[1:]+np.cos(th)[:-1])*dx)])/.04; on=z[-1]>=GAP
        if on: z=z-(z[-1]-GAP)*(3*s**2-s**3)/2      # the contact holds the tip back
        O.append((X0+r,ZS+z,on,T.max())); lit=sm(LIT,LIT+20,f)
        for _ in range(sub):
            L=np.zeros(M); L[1:-1]=T[2:]-2*T[1:-1]+T[:-2]; L[0]=0; L[-1]=2*(T[-2]-T[-1]); T=T+dt*(KM/RCP*L/dx**2+(lit*q*(T<330)-HL*(T-TA))/(RCP*TK)); T[0]=TA+.6*(T[1]-TA)
    return O
SO=solve(); ON=next((f for f in range(NS['C']) if SO[f+39][2]),999)
U0,U1,U2=18,40,82      # Bob pushes, holds, lets go
def push(f):      # how high the tip is when Bob bends it; it rings when he lets go
    if f<U2: return GAP*min(1.,1.04*sm(U0,U1,f))+(.004*math.sin(f*1.3) if U0<f<U1 else 0)
    t=f-U2; return GAP*math.exp(-t/9.)*math.cos(1.15*t)
def shape(shot,f):
    if shot=='C': return SO[min(max(0,f+39),len(SO)-1)][:3]
    s=np.linspace(0,1,M); d=push(f); z=d*(3*s**2-s**3)/2; return X0+LS*s-.6*d*d/LS*s**3,ZS+z,(U1-2<=f<U2+1)
def lift_(f,Sm):      # both palms under the tip; he lets go and looks at his hands
    w=sm(2,14,f)*(1-sm(U2+1,U2+10,f)); v=sm(U2+6,U2+22,f)*(1-sm(138,150,f)); x,z,_=shape('H',min(f,U2)); 
    if v>w: return {s:(Sm+np.array([-.36,-k*.13,-.06]),(-.75,-k*.1,.50),(-.25,0,.97),v) for s,k in(('l',1),('r',-1))}
    return {s:(np.array([x[-1]-.06,-k*.075,z[-1]-.055]),(-.95,k*.20,.1),(0,0,1.),w) for s,k in(('l',1),('r',-1))}
AB=math.radians(222)      # in the candle scene Bob stands half turned to the camera
def notme(f,Sm):      # palms up to the camera: it wasn't me
    w=sm(ON+22,ON+38,f)*(1-sm(NS['C']-14,NS['C'],f)*0); a=.012*math.sin(f*.5); d=np.array([math.cos(AB),math.sin(AB),0]); l=np.array([-d[1],d[0],0]); return {s:(Sm+d*.24+l*k*.36+UP*(.02+a*k),tuple(d*.05+l*k*.14+UP*.97),tuple(d*.97+UP*.1),w) for s,k in(('l',1),('r',-1))}
TP0,TP1=22,48      # match at the wick
def match(f):      # tip and direction (from her hands to the tip)
    a=sm(4,TP0,f)*(1-sm(TP1,TP1+22,f)); W_=np.array([XF-.02,-.03,HC+.07]); p=np.array([-.38,-.36,1.84])*(1-a)+W_*a+np.array([0,0,.05*math.sin(math.pi*a)]); d0=np.array([.42,.10,.90]); d1=np.array([.76,.42,-.50]); d=d0/np.linalg.norm(d0)*(1-a)+d1/np.linalg.norm(d1)*a; return p,d/np.linalg.norm(d)
def torchy(f,Sm): p,d=match(f); return {s:(p-d*o-np.array([0,0,.0])+UP*.018,(.72,-k*.62,.25),(.1,-k*.5,-.85),1-sm(246,268,f)*0) for s,k,o in(('l',1,.80),('r',-1,.96))}
f0=lambda f,x,y:(0.,UP); XB,XL,YL=1.31,-1.14,-.40
yw=lambda K_,a:(lambda f:(K_(f)[0]+a,)+tuple(K_(f)[1:]))      # the clips look 35 degrees aside: turn the head back
TAKES=dict(
 H=dict(N=NS['H'],cast=dict(Bob=dict(clip='shrug2',start=lambda i:12+max(0,i)*.3,x=XB,y=0,stand=(XB,0),aim=180,floor=f0,neck=.4,curl=(10,14,8),hold=lift_,lift=lambda f:-9*sm(2,14,f)+9*sm(U0,U1,f)-4*sm(U2+6,U2+22,f),keys=lambda f:(46*sm(124,140,f),4-8*sm(U2+6,U2+22,f)+10*sm(122,138,f),0)),
                            Luna=dict(clip='scare2',start=lambda i:150+max(0,i)*.3,x=XL-.10,y=YL+.2,stand=(XL-.10,YL+.2),aim=8,floor=f0,neck=.4,keys=lambda f:(56*sm(70,125,f),-9+6*sm(110,130,f),0)))),
 C=dict(N=NS['C'],cast=dict(Luna=dict(clip='scare2',start=lambda i:150+max(0,i)*.25,x=XL,y=YL,stand=(XL,YL),aim=12,floor=f0,neck=.4,curl=(50,62,36),hold=torchy,lift=lambda f:-20*sm(4,TP0,f)*(1-sm(TP1,TP1+22,f)),keys=lambda f:(60*sm(85,145,f)-56*sm(ON+70,ON+88,f),-10+8*sm(ON+70,ON+88,f),0)),
                            Bob=dict(clip='shrug2',start=lambda i:12+max(0,i)*.25,x=XB+.06,y=.02,stand=(XB+.06,.02),aim=222,floor=f0,neck=.4,curl=(6,8,5),hold=notme,lift=lambda f:-13*sm(70,100,f)*(1-sm(ON,ON+8,f))+6*sm(ON,ON+8,f)*(1-sm(ON+30,ON+50,f)),keys=lambda f:(-38+50*sm(ON+22,ON+40,f),-4+8*sm(ON,ON+8,f),0)))))
for T_ in TAKES.values():
    for c in T_['cast'].values(): c['keys']=yw(c['keys'],33)
bn=((-1.2,-6.4,4.2),(0,-.2,1.5),300)
SHOTS={s:dict(N=NS[s],who=['Bob','Luna'],bounce=bn) for s in TAKES}
def set_(G):
    K=Kit(G); shot=G['shot']; K.park(); bpy=K.bpy; TT=range(K.F0,K.F0+K.T); wd=K.wood('stand',(.45,.27,.13),(.70,.48,.27),axis=2,rough=.5); wx=K.wood('base',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); st=K.mat('steel',(.72,.72,.74),rough=.25,metal=1); br=K.mat('brass',(.83,.56,.17),rough=.22,metal=1); iv=K.mat('invar',(.70,.71,.73),rough=.28,metal=1); bk=K.mat('blackp',(.03,.03,.035),rough=.4)
    # clamp on a post; the strip: brass below, invar on top (drawn thicker than it is)
    K.box('postL',(.22,.26,ZS-.02),(X0-.10,.02,(ZS-.02)/2),wd,.02); K.box('footL',(.62,.62,.08),(X0-.14,.06,.04),wx,.02); K.box('clampB',(.26,.30,.07),(X0-.07,0,ZS-.055),st,.012); K.box('clampT',(.26,.30,.07),(X0-.07,0,ZS+.055),st,.012); K.cyl('clampscrew',.045,.16,(X0-.07,0,ZS+.14),br)
    w,h=.105,.020; sec=lambda x,z,n,a,b:np.concatenate([np.stack([x+n[:,0]*c,np.full(len(x),y),z+n[:,1]*c],1)[:,None] for y,c in((-w,a),(w,a),(w,b),(-w,b))],1).reshape(-1,3); FA=[(4*i+j,4*i+(j+1)%4,4*i+4+(j+1)%4,4*i+4+j) for i in range(M-1) for j in range(4)]+[(0,1,2,3),(4*M-1,4*M-2,4*M-3,4*M-4)]
    for nm,a,b,m in(('brassstrip',-h,0,br),('invarstrip',0,h,iv)):
        fr=[]
        for f in TT: x,z,_=shape(shot,f); d=np.stack([np.gradient(x),np.gradient(z)],1); d/=np.linalg.norm(d,axis=1)[:,None]; fr.append(sec(x,z,np.stack([-d[:,1],d[:,0]],1),a,b))
        K.anim(K.mesh(nm,fr[0],FA,m,False),fr)
    # the contact comes from a post behind
    xt=float(shape('C',ON)[0][-1])-.07; zc=ZS+GAP+h; PY=.62; K.box('postR',(.18,.18,zc+.34),(xt,PY,(zc+.34)/2),wd,.02); K.box('footR',(.50,.50,.08),(xt,PY,.04),wx,.02); K.box('arm',(.12,PY+.06,.08),(xt,(PY-.06)/2+.0,zc+.27),br,.012); K.cyl('contact',.038,.30,(xt,0,zc+.18),br); K.lathe('contacttip',[(0,0),(.028,.012),(.036,.04),(0,.045)],st,(xt,0,zc-.003),24); K.cyl('contactnut',.065,.05,(xt,0,zc+.335),br,n=6)
    # lamp behind the middle, on a wooden block; battery and wires
    lx,ly,lz,k=.20,.92,.62,.74; K.box('lampblock',(.74,.60,lz),(lx,ly,lz/2),wx,.03); K.cyl('lampbase',.34*k,.22*k,(lx,ly,lz+.11*k),bk); K.cyl('lampsocket',.19*k,.34*k,(lx,ly,lz+.36*k),br); K.lathe('bulb',tight([(r*k,lz+(z-.14)*k) for r,z in[(0,.60),(.15,.62),(.19,.80),(.36,1.08),(.42,1.32),(.36,1.58),(.20,1.74),(0,1.79)]]),K.mat('bulbg',(.98,.99,.99),rough=0,trans=1,ior=1.08),(lx,ly,0),56).visible_shadow=False
    m,t,p=K.nt('fil'); t.nodes.remove(p); e=t.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(1,.62,.26,1); t.links.new(e.outputs[0],next(q for q in t.nodes if q.type=='OUTPUT_MATERIAL').inputs[0]); th=np.linspace(0,1,120); zf=lz+1.16*k; K.tube('filament',np.stack([lx-.11+.22*th,ly+.022*np.cos(th*70),zf+.022*np.sin(th*70)+.037*np.sin(np.pi*th)],1),.0075,m,6)
    for d in(-1,1): K.tube(f'lead{d}',np.array([(lx+d*.037,ly,lz+.48*k),(lx+d*.045,ly,lz+.86*k),(lx+d*.11,ly,zf)]),.009,st,6)
    l=bpy.data.lights.new('lamp','POINT'); l.color=(1.,.74,.42); l.shadow_soft_size=.08; lo=bpy.data.objects.new('lamp',l); K.col.objects.link(lo); lo.location=(lx,ly,zf+.01); v=0.
    for f in TT: v+=((1. if shape(shot,f)[2] else 0.)-v)*.55; l.energy=48*v; l.keyframe_insert('energy',frame=f); e.inputs[1].default_value=.02+45*v; e.inputs[1].keyframe_insert('default_value',frame=f)
    K.cyl('battery',.17,.72,(-.52,.95,.17),K.mat('batt',(.06,.10,.30),rough=.35,coat=.4),(0,math.pi/2,0)); K.cyl('battcap',.171,.16,(-.20,.95,.17),K.mat('battc',(.70,.42,.12),rough=.3,metal=1),(0,math.pi/2,0)); K.cyl('battnub',.06,.05,(-.10,.95,.17),st,(0,math.pi/2,0)); rw=K.mat('wirered',(.65,.03,.02),rough=.4); bw=K.mat('wireblack',(.02,.02,.025),rough=.4)
    from scipy.interpolate import CubicSpline
    for nm,P,m in(('wire1',[(X0-.10,.15,ZS-.05),(X0-.12,.40,.62),(-1.02,.72,.10),(-.94,.93,.13),(-.87,.95,.17)],bw),('wire2',[(-.08,.95,.17),(-.02,.80,.10),(.0,.66,.30),(.03,.70,lz+.06),(lx-.16,ly-.10,lz+.07)],rw),('wire3',[(xt,PY+.02,zc+.25),(xt-.04,PY+.18,zc-.10),(xt-.15,ly-.05,lz+.20),(lx+.38,ly,lz+.03),(lx+.20,ly,lz+.08)],rw)): P=np.array(P); u=np.linspace(0,1,len(P)); K.tube(nm,CubicSpline(u,P)(np.linspace(0,1,60)),.018,m,8)
    gap=lambda f:min(1.,(float(np.interp(XF,*shape(shot,f)[:2]))-h-HC-.06)/FL); candle(K,(XF,0,0),HC,(lambda f:sm(LIT-2,LIT+12,f)) if shot=='C' else (lambda f:0.),FL=FL,R=.17,power=14.,free=gap)
    if shot!='C': return
    wm=K.wood('matchw',(.62,.42,.22),(.86,.66,.42),axis=2,rough=.55); mo=K.box('matchstick',(.052,.052,1.12),(0,0,0),wm,.006); mh=K.lathe('matchhead',[(0,-.075),(.030,-.07),(.045,-.03),(.047,.01),(.032,.045),(0,.055)],K.mat('matchhd',(.06,.035,.03),rough=.9),(0,0,0),24); from mathutils import Vector
    mf=flame(K,(0,0,0),lambda f:1-sm(TP1+26,TP1+34,f),FL=.34,power=8.,tag='m'); ml=K.bpy.data.objects['flamelm']
    for f in TT:
        p,d=match(f); q=Vector(tuple(d)).to_track_quat('Z','Y').to_euler(); mo.location=p-d*.56; mo.rotation_euler=q; mh.location=p; mh.rotation_euler=q; mf.location=p+[.0,0,.0]; ml.location=p+[0,0,.2]
        for o in(mo,mh,mf,ml): o.keyframe_insert('location',frame=f)
        for o in(mo,mh): o.keyframe_insert('rotation_euler',frame=f)
def faces(G,shot):
    face,b=G['face'],G['blink']; w=lambda *a:list(a); N=NS[shot]
    if shot=='H':
        face('Bob',dict(mouthPress=w((4,.1),(U1-8,.9),(U2-2,.9),(U2+4,.0)),browDown=w((4,.1),(U1-8,.8),(U2-4,.8),(U2+4,.0)),eyeSquint=w((U0,.1),(U1,.6),(U2,.5),(U2+6,.0)),browInnerUp=w((U2,.1),(U2+10,1.),(N,.9)),eyeWide=w((U2,.0),(U2+5,.8),(N,.3)),jawOpen=w((U2,.0),(U2+6,.45),(120,.1),(140,.3)),eyeBlink=b([14,58,U2+1,118,144]))); face('Luna',dict(mouthSmile=w((1,.3),(50,.7),(N,.8)),browInnerUp=w((U2,.2),(U2+12,.9)),eyeBlink=b([30,72,112])))
    else:
        face('Luna',dict(mouthPress=w((1,.2),(TP0,.6),(TP1,.2)),mouthSmile=w((1,.3),(TP1+20,.6),(ON,.7),(ON+14,1.),(N,1.)),browInnerUp=w((TP1+20,.2),(ON,.8)),eyeBlink=b([12,64,110,160,210,258]))); face('Bob',dict(browInnerUp=w((40,.2),(90,.8),(ON,.7),(ON+5,1.),(N,1.)),eyeWide=w((70,.1),(100,.5),(ON-1,.5),(ON+3,1.),(ON+60,.6),(N,.5)),jawOpen=w((80,.05),(110,.25),(ON-1,.2),(ON+5,.8),(ON+34,.35),(N,.15)),mouthSmile=w((ON+40,.0),(ON+66,.8),(N,1.)),eyeBlink=b([24,74,120,ON+14,ON+50,ON+96])))
if __name__=='__main__':
    print('lamp on',ON,'flame seconds',round((ON-LIT)/30*LAPSE,1)); print([(f,round(float(SO[f+39][1][-1]-ZS),3),round(SO[f+39][3])) for f in range(40,285,20)],'tip x',SO[39+ON][0][-1].round(2) if ON<999 else None)
