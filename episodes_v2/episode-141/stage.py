"""Ep 141: Heron's fountain. Bob looks for the pump: no plug, no battery, nothing. He leans over the spout; Luna opens the clip, water falls into the closed bottom jar, the squeezed air pushes the water of the middle jar up, and Bob gets it in the face.
Scene T. The fountain is worked out in its own units and made larger by Q; it stands on a low table. Units: people 1.7 tall; z 0 = floor."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,idle,smooth as sm,glassware,liquid,curve
BOOKS=[]; DESK_Z=0.; TOP=0.; UP=np.array([0,0,1.]); N=330; NS=dict(T=N); MB=.5; Q=.20; TZ=.50; YT=-.04; SLOW=2.; DT=1/(30*SLOW); G_=9.8/Q; OPEN=112; ZC,ZB,ZA=.12,1.72,3.36; RJ,HJ=.72,1.10; RA,HA=1.12,.56; WA=.27; ZW=ZA+.14+WA; ZN=ZW+.13; B0,C0=.80,.05; RN=.052; LOSS=.60; CLIPZ=2.35      # feet of the three vessels; jars, bowl; depth and level of the bowl's water; spout; first depths in the two jars; spout radius; share of the push left after friction
def run():
    b,c=B0,C0; O=[]; AJ=math.pi*(RJ-.05)**2
    for f in range(-60,N+61):
        t=(f-OPEN-26)*DT; head=(ZW-(ZC+.14+c))-(ZN-(ZB+.14+b)); v=math.sqrt(max(0.,2*G_*head*LOSS))*(1-math.exp(-max(0,t)/.10)) if t>0 else 0.; O.append((b,c,v)); d=v*math.pi*RN**2*DT/AJ*1.; b-=d
        c+=d if f>OPEN+14 else 0.
    return np.array(O)
O_=run(); st=lambda f:O_[int(min(max(round(f)+60,0),len(O_)-1))]; hj=lambda f:st(f)[2]**2/(2*G_)
W=lambda x,y,z:np.array([Q*x,YT+Q*y,TZ+.0004+Q*z]); CL=W(-.88,0,CLIPZ); HITF=OPEN+40      # the clip; about when the jet is up
def luna_h(f,Sm):
    u=sm(OPEN-46,OPEN-16,f)*(1-sm(OPEN+74,OPEN+100,f)); sq=.010*sm(OPEN-6,OPEN+1,f); return {'l':(CL+[-.070+sq-.06*(1-u),.030,.012+.03*(1-u)],(.95,-.28,-.10),(-.28,-.95,0),u)}
lean=lambda f:sm(40,74,f)*(1-sm(HITF-6,HITF+7,f))      # Bob over the spout, then quickly back
def bob_h(f,Sm):
    u=sm(HITF-4,HITF+8,f)*(1-sm(HITF+56,HITF+82,f)); return {k:((BX+d*.17,.20,1.42),(d*-.15,-.25,.95),(0,-1.,.15),u) for k,d in(('l',1),('r',-1))}
BX=.13
f0=lambda f,x,y:(0.,UP)
yw=lambda K_,a:(lambda f:(K_(f)[0]+a,)+tuple(K_(f)[1:]))      # the clips look 35 degrees aside: turn the head back
TAKES=dict(T=dict(N=N,cast=dict(
 Bob=dict(clip='shrug2',start=lambda i:12+max(0,i)*.20,floor=f0,neck=.4,curl=(10,14,10),x=BX,y=.44,stand=(BX,.44),aim=-98,hold=bob_h,lift=lambda f:-10*lean(f)+4*sm(HITF-2,HITF+8,f)*(1-sm(HITF+40,HITF+70,f)),keys=lambda f:(-10+10*lean(f)-30*sm(HITF+70,HITF+90,f)*(1-sm(292,310,f)),-4+4*lean(f)+8*sm(60,100,f)*(1-sm(155,175,f))+6*sm(HITF-4,HITF+6,f)-2*sm(HITF+70,HITF+90,f),0)),
 Luna=dict(square=-64,clip='scare2',start=idle(.21),floor=f0,neck=.4,curl=(40,50,30),x=-.50,y=.34,stand=(-.50,.34),aim=-58,hold=luna_h,lift=lambda f:-2*sm(OPEN-46,OPEN-16,f)*(1-sm(OPEN+74,OPEN+100,f)),keys=lambda f:(60*sm(85,145,f)-4,-5-5*sm(OPEN-40,OPEN-16,f)*(1-sm(OPEN+6,OPEN+24,f)),0)))))
for T_ in TAKES.values():
    for c in T_['cast'].values(): c['keys']=yw(c['keys'],33)
bn=((-1.2,-6.4,4.2),(0,-.2,1.5),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],bounce=bn))
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); root=K.bpy.data.objects.new('froot',None); K.col.objects.link(root); root.scale=(Q,)*3; root.location=(0,YT,TZ+.0004); had=set(K.bpy.data.objects); wa=K.mat('water',(.06,.42,.95),rough=.02,trans=.55,ior=1.33,coat=.3); dr=K.mat('drops',(.30,.62,.98),rough=.03,trans=.5,ior=1.33,coat=.4); gl=K.mat('glass',(.97,.99,.985),rough=0,trans=1,ior=1.45); tg=K.mat('tubeglass',(.97,.99,.985),rough=0,trans=1,ior=1.2); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); re=K.mat('clipred',(.80,.06,.04),rough=.35,coat=.4); wd=K.wood('base',(.36,.20,.09),(.58,.37,.19),axis=0,rough=.5); wz=K.wood('postw',(.36,.20,.09),(.58,.37,.19),axis=2,rough=.5)
    # stand
    K.box('foot',(2.5,2.1,.12),(0,.15,.06),wd,.03); K.box('shelfB',(2.02,1.9,.10),(0,.22,ZB-.05),wd,.025); K.box('shelfA',(2.35,2.2,.10),(0,.10,ZA-.05),wd,.025); [K.box(f'post{s}',(.20,.20,ZA-.10),(s*.80,1.02,(ZA-.10)/2),wz,.025) for s in(-1,1)]
    glassware(K,'jarC',(0,0,ZC),RJ,HJ,gl); glassware(K,'jarB',(0,0,ZB),RJ,HJ,gl); glassware(K,'bowl',(0,0,ZA),RA,HA,gl)
    for nm,z in(('C',ZC),('B',ZB)): K.lathe('lid'+nm,[(0,HJ-.10),(RJ-.06,HJ-.10),(RJ-.05,HJ-.01),(RJ+.075,HJ-.01),(RJ+.085,HJ+.0),(RJ+.085,HJ+.055),(RJ+.07,HJ+.07),(0,HJ+.07)],br,(0,0,z),96)
    liquid(K,'waterC',(0,0,ZC),RJ,HJ,lambda f:st(f)[1],wa,wave=lambda f,r,a:.012*math.sin(12*r-.7*f)*math.exp(-1.2*r)*sm(OPEN+16,OPEN+30,f)); liquid(K,'waterB',(0,0,ZB),RJ,HJ,lambda f:st(f)[0],wa); liquid(K,'waterA',(0,0,ZA),RA,HA,lambda f:WA,wa,wave=lambda f,r,a:(.017*math.sin(13*r-.75*f+2*math.sin(a*3))+.009*math.sin(21*r+.5*f+3*a))*sm(OPEN+34,OPEN+60,f)*(.4+.6*min(1,hj(f)*1.5)))
    # tubes: water down on the left, air up on the right, spout in the middle
    rt=.058; ww=.024; zc=ZC+HJ; zb=ZB+HJ
    L=curve([(-.88,0,ZA+.16),(-.88,0,ZB+.0),(-.88,0,zc+.32),(-.80,0,zc+.20),(-.52,0,zc+.20),(-.44,0,zc+.12),(-.44,0,ZC+.20)],160,9); R_=curve([(.44,0,zc-.12),(.44,0,zc+.14),(.52,0,zc+.22),(.80,0,zc+.22),(.88,0,zc+.34),(.88,0,zb+.12),(.80,0,zb+.20),(.52,0,zb+.20),(.44,0,zb+.12),(.44,0,zb-.13)],180,9); C_=np.array([(0,0,z) for z in np.linspace(ZB+.20,ZN,60)])
    for nm,P in(('tubeL',L),('tubeR',R_),('tubeM',C_)): o=K.tube(nm,P,rt+ww,tg,24); o.visible_shadow=False
    K.lathe('nozzle',[(rt+ww,-.20),(rt+ww+.035,-.18),(rt+ww+.035,-.10),(RN+.03,.0),(RN+.004,.0),(RN+.004,-.02)],br,(0,0,ZN),40)
    for x,z in((-.44,zc+.07),(.44,zc+.07),(.44,zb+.07),(0,zb+.07)): K.lathe(f'seal{x}{z:.1f}',[(rt+ww-.004,0),(rt+ww+.06,0),(rt+ww+.05,.05),(rt+ww-.004,.06)],re,(x,0,z),32)
    dl=np.r_[0,np.cumsum(np.linalg.norm(np.diff(L,axis=0),axis=1))]; ic=float(np.interp(-CLIPZ,-L[:,2],dl)); cut=lambda P,d,a,b,n:np.stack([np.interp(np.linspace(a,b,n),d,P[:,i]) for i in range(3)],1)
    def front(f): t=max(0.,(f-OPEN)*DT); return min(dl[-1],ic+4*t+.5*G_*.5*t*t)
    K.tube('waterL',[cut(L,dl,.0,front(f),110) for f in TT],rt+.003,wa,20)
    def top(f): return min(ZN,ZB+.14+st(f)[0]+(ZN-(ZB+.14+B0))*sm(OPEN+12,OPEN+27,f)) if f<OPEN+27 else ZN
    K.tube('waterM',[[(0,0,z) for z in np.linspace(ZB+.21,top(f),30)] for f in TT],rt+.003,wa,20)
    # the clip on the left tube
    K.box('clipbar',(.40,.07,.07),(-.88,.17,CLIPZ),br,.012); K.box('cliparm',(.055,.82,.055),(-.84,.58,CLIPZ),br,.012)
    for d in(-1,1):
        o=K.box(f'clip{d}',(.20,.42,.10),(0,0,0),re,.03)
        for v in o.data.vertices: v.co.x+=d*.10; v.co.y-=.08
        K.key(o,lambda f,d=d:((-.88+d*(.052+.075*sm(OPEN-3,OPEN+2,f)),0,CLIPZ),(0,0,-d*.16*sm(OPEN-3,OPEN+2,f))))
    # the jet and the drops it throws
    k=20; q=np.linspace(0,2*math.pi,k,endpoint=False); n=40; fr=[]
    for f in TT:
        h=hj(f)*.86; v0=max(st(f)[2],1e-3); V=[]
        for u in np.linspace(0,1,n):
            z=u*h; v=math.sqrt(max(v0*v0*.16,v0*v0-2*G_*z)); r=RN*math.sqrt(v0/v)*(1+.10*u*math.sin(9*z-1.9*f)+.06*u*math.sin(23*z-2.6*f)); r*=min(1,(1-u)*9+.12)**.5 if h>.02 else .02; wx=.03*u*u*math.sin(.31*f+5*z); V.append(np.c_[wx+r*np.cos(q),.02*u*u*math.cos(.27*f)+r*np.sin(q),np.full(k,ZN-.02+z)])
        fr.append(np.concatenate(V))
    o=K.mesh('jet',fr[-1],[(a*k+j,a*k+(j+1)%k,(a+1)*k+(j+1)%k,(a+1)*k+j) for a in range(n-1) for j in range(k)]+[tuple((n-1)*k+j for j in range(k))],wa); o.visible_shadow=False; K.anim(o,fr)
    th=np.linspace(0,np.pi,6); be=np.linspace(0,2*np.pi,8,endpoint=False); U=np.array([(math.sin(a)*math.cos(b),math.sin(a)*math.sin(b),math.cos(a)) for a in th for b in be]); D=150; fr=[]; P_=30.
    for f in TT:
        V=[]
        for j in range(D):
            c=(f+j*P_/D)//P_; e=c*P_-j*P_/D; g=np.random.default_rng(int(7919*(c+10)+j)); v=st(e)[2]*g.uniform(.86,1.03); a=g.uniform(0,6.283); s=g.uniform(.016,.040); t=(f-e)*DT; T=(v+math.sqrt(v*v+2*G_*(ZN-ZW)))/G_ if v>4 else 0.; w=min(g.uniform(.4,2.6),.80/max(T,.05)); z=ZN+v*t-.5*G_*t*t; tv=v/G_
            ok=v>4 and .72*tv<t<T; V.append(U*s*min(1,(t-.72*tv)*30+.2)+[w*t*math.cos(a),w*t*math.sin(a),z] if ok else U*.0005+[0,0,ZA+.2])
        fr.append(np.concatenate(V))
    o=K.mesh('drops',fr[-1],[(j*48+a*8+b,j*48+(a+1)*8+b,j*48+(a+1)*8+(b+1)%8,j*48+a*8+(b+1)%8) for j in range(D) for a in range(5) for b in range(8)],dr); o.visible_shadow=False; K.anim(o,fr)
    for o in set(K.bpy.data.objects)-had:
        if o.parent is None: o.parent=root
    tp=K.wood('tablew',(.40,.22,.10),(.62,.40,.21),axis=0,rough=.5); tl=K.wood('tablel',(.40,.22,.10),(.62,.40,.21),axis=2,rough=.5); K.box('tab',(1.10,.56,.04),(0,YT+.02,TZ-.02),tp,.006); K.box('apron',(1.0,.02,.07),(0,YT-.22,TZ-.075),tp,.003); [K.box(f'tleg{a}{b}',(.05,.05,TZ-.04),(a*.50,YT+.02+b*.23,(TZ-.04)/2),tl,.006) for a in(-1,1) for b in(-1,1)]
def faces(G,shot):
    face,b=G['face'],G['blink']; w=lambda *a:list(a); h=HITF
    face('Bob',dict(browInnerUp=w((1,.8),(70,.7),(h-10,.6),(h,1.),(N,.7)),mouthPucker=w((40,.0),(70,.4),(h-10,.4),(h-4,.0)),eyeSquint=w((50,.0),(74,.5),(h-10,.4),(h-2,.0),(h+3,.9),(h+22,.7),(h+36,.0)),eyeWide=w((h-9,.0),(h-3,.9),(h+2,.0),(h+40,.0),(h+52,.9),(N,.4)),jawOpen=w((1,.1),(h-5,.1),(h+3,.7),(h+30,.5),(h+60,.35),(N,.3)),mouthFrown=w((1,.3),(60,.2),(h-10,.0)),mouthSmile=w((h+20,.0),(h+56,.7),(h+90,1.),(N,1.)),eyeBlink=b([22,58,h+4,h+12,h+20,h+66,h+110]))); face('Luna',dict(mouthSmile=w((1,.4),(OPEN-20,.7),(h-4,.6),(h+12,1.),(N,1.)),browInnerUp=w((1,.3),(h+8,.8),(h+60,.4)),eyeWide=w((h-4,.1),(h+6,.7),(h+50,.1)),jawOpen=w((h,.0),(h+12,.5),(h+60,.25),(N,.15)),eyeBlink=b([30,86,h+34,h+84,h+126])))
if __name__=='__main__':
    for f in(60,113,150,200,260,330): print(f,'middle jar',round(st(f)[0],2),'bottom jar',round(st(f)[1],2),'jet cm',round(hj(f)*Q*100,1))
    print('spout z',W(0,0,ZN).round(3),'jet top',round(W(0,0,ZN+max(hj(f) for f in range(N)))[2],2),'clip',CL.round(3),'litres of middle jar',round(math.pi*(RJ*Q)**2*B0*Q*1000,1))
