"""Ep 124: where does a broom balance? Bob guesses the middle of its length: the heavy brush drops to the floor. Luna shuts her eyes, lays the broom on two hands far apart and slides them together: the hand that carries less rubs less, so it slides first; they take turns and always meet under the balance point.
Scenes: P (Bob), L (Luna). Units: people 1.7 tall; z 0 = floor; broom along x, the brush on camera-right."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,idle,smooth as sm,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; UP=np.array([0,0,1.]); NS=dict(P=190,L=290); MB=.5; LP,RP,MP=1.25,.0125,.34; MH,XH=.36,.05      # pole: length, radius, mass; brush: mass, its middle behind the pole's end
XC=(MP*LP/2+MH*(LP+XH))/(MP+MH); DM=XC-LP/2; IB=MP*(LP**2/12+(XC-LP/2)**2)+MH*(.03**2+(LP+XH-XC)**2); M_=MP+MH      # balance point from the far end; its distance from the middle; turning inertia
# --- L: two hands pushed in evenly
GO,STOP=78,196; A0,A1=.385,.046; C0=.125; MS,MK=.36,.26; HX=.20; YB=.0; ZL=1.12      # hands start and stop this far from the middle between them; balance point starts off centre; sticking and sliding friction of wood on skin
half=lambda f:A0+(A1-A0)*(lambda u:u*u*(3-2*u)*.35+.65*u)(min(1,max(0,(f-GO)/(STOP-GO))))
def slide():
    c=C0; O=[]; stick=None; SW=[]
    for f in range(-39,NS['L']+6):
        O.append((half(f),c,stick)); sub=60
        for q in range(sub):
            a0,a1=half(f+q/sub),half(f+(q+1)/sub); d=a0-a1
            if d<=0: continue
            n1,n2=(a0-c)/(2*a0),(c+a0)/(2*a0)      # share of the weight on the hand at -a and at +a
            if stick is None: stick=1 if n2>n1 else -1; SW.append(f)
            s_,h_=(n1,n2) if stick==1 else (n2,n1)
            if MK*s_>MS*h_: stick=-stick; SW.append(f)
            c+=-d*stick      # the broom rides along with the hand that sticks
    return O,SW
SO,SW=slide(); s_=lambda f:SO[int(min(max(0,f+39),len(SO)-1))]
# --- P: tipping off one hand, a stiff body in the picture plane
REL=52; SLOW=1.5; PX,ZP=-.10,1.16
def tip():
    th=0.; x,z=PX+DM,ZP; vx=vz=w=0.; O=[]; sub=400; dt=1/30/SLOW/sub; pts=[(-XC+.0,RP),(-XC+.3,RP),(-XC+.6,RP),(-XC+.9,RP),(LP-XC+.02,.03),(LP-XC+.15,.045)]; X0=PX+DM
    for f in range(-39,NS['P']+6):
        O.append((x,z,th))
        if f<REL: continue
        for _ in range(sub):
            Fx,Fz,T=0.,-9.8*M_,0.; c,s=math.cos(th),math.sin(th)
            l=(PX-x)*c+(ZP-RP-z)*s; h=-(PX-x)*s+(ZP-RP-z)*c+RP      # hand in the broom's own frame: along, and above the pole's underside
            if 0<h<.03 and -XC<l<LP-XC:
                n=(-s,c); vn=-(vx*n[0]+vz*n[1]+w*l); fn=max(0.,9000*h+60*vn); vt=vx*c+vz*s; ft=-max(-.45*fn,min(.45*fn,60*vt)); px,pz=fn*n[0]+ft*c,fn*n[1]+ft*s; Fx+=px; Fz+=pz; T+=fn*l
            for a,r in pts:
                rx,rz=a*c,a*s; d=r-(z+rz)
                if d>0:
                    v1,v2=vx-w*rz,vz+w*rx; fn=max(0.,2600*d-26*v2); ft=-max(-.35*fn,min(.35*fn,30*v1)); Fx+=ft; Fz+=fn; T+=rx*fn-rz*ft
            vx+=Fx/M_*dt; vz+=Fz/M_*dt; w+=T/IB*dt; w*=1-.15*dt; x+=vx*dt; z+=vz*dt; th+=w*dt
    return O
PO=tip(); pt=lambda f:PO[int(min(max(0,f+39),len(PO)-1))]; HIT=next(i-39 for i,o in enumerate(PO) if o[1]+(LP-XC+.15)*math.sin(o[2])<.06)
def broom(shot,f):      # balance point (x,y,z) and tilt
    if shot=='P': x,z,t=pt(f); return np.array([x,YB,z]),t
    return np.array([HX+s_(f)[1],YB,ZL]),0.
def under(x,z): return np.array([x,YB+.050,z-RP-.012]),np.array([0,-1.,.04]),np.array([0,0,1.])      # flat hand under the pole
def hands_p(f,Sm):
    x,z,t=pt(f); g=(PX+.30,YB+.045,ZP+RP+.030); u=1-sm(REL-5,REL+12,f); p,q,n=under(PX,ZP); return {'r':(p,q,n,1.),'l':(np.array(g)+[.06*(1-u),.06*(1-u),.16*(1-u)],(-.10,-.98,-.15),(0,.10,-1.),max(u,1-sm(REL+30,REL+56,f)))}
T1,T2=STOP+26,STOP+48      # she takes one hand away, the other goes under the balance point
def hands_l(f,Sm):
    a=half(f); e=sm(STOP+8,T1-4,f); xr,xl=HX-a,HX+a; c=HX+s_(f)[1]; pr,q,n=under(xr,ZL); pl,_,_=under(xl+(c-xl)*sm(T1-2,T1+12,f),ZL); g=sm(T1-4,T2,f); return {'r':(pr+np.array([-.24,-.02,.05])*g-[0,0,.05*math.sin(math.pi*min(1,g*2))],(-.45*g,-1+.3*g,.04+.5*g),(.15*g,-.2*g,1.),1.),'l':(pl,q,n,1.)}
f0=lambda f,x,y:(0.,UP)
yw=lambda K_,a:(lambda f:(K_(f)[0]+a,)+tuple(K_(f)[1:]))      # the clips look 35 degrees aside: turn the head back
bob=lambda **q:dict(dict(clip='shrug2',start=lambda i:12+max(0,i)*.25,floor=f0,neck=.4,curl=(10,12,8)),**q)
luna=lambda **q:dict(dict(clip='scare2',start=idle(.2),floor=f0,neck=.4,curl=(10,12,8)),**q)
TAKES=dict(
 P=dict(N=NS['P'],cast=dict(Bob=bob(x=-.10,y=.38,stand=(-.10,.38),aim=-90,hold=hands_p,lift=0,keys=lambda f:(4+14*sm(HIT-10,HIT+4,f)-10*sm(HIT+40,HIT+54,f),-6-3*sm(REL+8,HIT,f)+8*sm(60,100,f)+12*sm(HIT+34,HIT+52,f),0)),Luna=luna(x=.62,y=.42,stand=(.62,.42),aim=-122,lift=0,keys=lambda f:(60*sm(85,145,f),-4-8*sm(REL+10,HIT,f)*(1-sm(HIT+30,HIT+46,f)),0)))),
 L=dict(N=NS['L'],cast=dict(Luna=luna(x=.20,y=.36,stand=(.20,.36),aim=-90,hold=hands_l,lift=0,keys=lambda f:(60*sm(85,145,f)*1.-26*sm(T2+4,T2+18,f),0-4*sm(STOP+2,STOP+14,f)*(1-sm(T2,T2+12,f)),0)),Bob=bob(x=-.50,y=.42,stand=(-.50,.42),aim=-62,lift=0,keys=lambda f:(0,-6+4*sm(60,100,f)+4*sm(T2,T2+16,f),0)))))
for T_ in TAKES.values():
    for c in T_['cast'].values(): c['keys']=yw(c['keys'],33)
bn=((-1.2,-6.4,4.2),(0,-.2,1.5),300)
SHOTS={s:dict(N=NS[s],who=['Bob','Luna'],bounce=bn) for s in TAKES}
def set_(G):
    K=Kit(G); shot=G['shot']; K.park(); TT=range(K.F0,K.F0+K.T); root=K.bpy.data.objects.new('broomroot',None); K.col.objects.link(root); root.rotation_mode='XYZ'; had=set(K.bpy.data.objects)
    wd=K.wood('polew',(.62,.42,.22),(.82,.62,.38),axis=2,rough=.42); hd=K.wood('headw',(.45,.27,.13),(.66,.43,.24),axis=1,rough=.5); br=K.mat('bristle',(.66,.50,.24),rough=.8); rd=K.mat('redm',(.72,.04,.03),rough=.3,coat=.4)
    L=LP+.02; o=K.lathe('pole',tight([(0,0),(RP*.6,0),(RP,.008),(RP,L-.001),(0,L)],mn=.002),wd,n=48); o.rotation_euler=(0,math.pi/2,0); o.location=(-XC,0,0)
    o=K.lathe('cap',tight([(0,-.003),(RP*.75,-.003),(RP+.003,.006),(RP+.003,.07),(0,.07)],mn=.0015),rd,n=48); o.rotation_euler=(0,math.pi/2,0); o.location=(-XC-.001,0,0)
    K.box('head',(.040,.30,.055),(LP-XC+.020,0,0),hd,.008)
    rng=np.random.default_rng(4); V,F=[],[]
    for i in range(900):      # bristles, a little splayed
        y0,z0=rng.uniform(-.140,.140),rng.uniform(-.021,.021); l=.105*rng.uniform(.96,1.03); dy,dz=y0*.16+rng.normal(0,.003),z0*.55+rng.normal(0,.002); r=.0011; b=len(V)
        for t in(0,.5,1.):
            q=np.array([LP-XC+.038+l*t,y0+dy*t*t,z0+dz*t*t]); V+=[q+[0,r*math.cos(a),r*math.sin(a)] for a in(0,2.094,4.189)]
        F+=[(b+3*j+a,b+3*j+(a+1)%3,b+3*j+3+(a+1)%3,b+3*j+3+a) for j in(0,1) for a in range(3)]+[(b+8,b+7,b+6)[::-1]]
    me=K.bpy.data.meshes.new('bristles'); me.from_pydata([tuple(v) for v in V],[],F); o=K.bpy.data.objects.new('bristles',me); K.col.objects.link(o); me.materials.append(br)
    for o in set(K.bpy.data.objects)-had: o.parent=root
    for f in TT: p,t=broom(shot,f); root.location=tuple(p); root.rotation_euler=(0,-t,0); root.keyframe_insert('location',frame=f); root.keyframe_insert('rotation_euler',frame=f)
def faces(G,shot):
    face,b=G['face'],G['blink']; w=lambda *a:list(a); N=NS[shot]
    if shot=='P':
        face('Bob',dict(mouthSmile=w((1,.7),(REL,.7),(REL+14,.0),(N,.0)),eyeWide=w((REL+4,.0),(REL+16,1.),(HIT+30,.4)),jawOpen=w((REL+6,.0),(REL+18,.6),(HIT+10,.5),(HIT+36,.0)),browInnerUp=w((REL,.1),(REL+14,1.),(N,.9)),mouthFrown=w((HIT+14,.0),(HIT+40,.8),(N,.8)),eyeBlink=b([18,HIT+1,HIT+36,HIT+72]))); face('Luna',dict(mouthSmile=w((1,.3),(HIT,.1),(HIT+30,.8),(N,.9)),browInnerUp=w((REL,.2),(HIT,.9),(N,.4)),eyeWide=w((REL+6,.0),(HIT,.7),(HIT+30,.1)),eyeBlink=b([26,HIT+1,HIT+44])))
    else:
        face('Luna',dict(mouthSmile=w((1,.5),(GO,.35),(STOP,.5),(STOP+20,.8),(T2+6,1.),(N,1.)),eyeBlink=w((1,.0),(50,.0),(55,1.),(STOP+12,1.),(STOP+19,.0),(T2+20,.0),(T2+22,1.),(T2+25,.0),(N,.0)),browInnerUp=w((40,.1),(70,.35),(STOP,.5),(T2,.7),(N,.5)),jawOpen=w((T2,.0),(T2+8,.35),(N,.2)),eyeWide=w((STOP+18,.0),(STOP+26,.5),(N,.2)))); face('Bob',dict(browInnerUp=w((1,.4),(GO+40,.8),(STOP+10,1.),(N,.8)),eyeWide=w((STOP,.0),(T1+8,.9),(N,.4)),jawOpen=w((STOP+10,.0),(T1+10,.5),(N,.3)),mouthSmile=w((T1,.0),(T2+10,.8),(N,1.)),eyeBlink=b([20,66,110,150,STOP+6,T2+14])))
if __name__=='__main__':
    print('balance point',round(DM,3),'m from the middle towards the brush; tip hits the floor at',HIT,'taking turns at',sorted(set(SW)),'end offset',round(SO[-1][1],3)); print('fall',[(f,)+tuple(np.round(pt(f),2).tolist()) for f in range(REL,190,8)])
    for f in range(70,200,14): a,c,k=s_(f); print(f,round(a,3),round(c,3),'left share %.0f %%'%(100*(a-c)/2/a),k)
