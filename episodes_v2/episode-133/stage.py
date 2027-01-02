"""Ep 133: Bob squeezes a row of loose stones between his hands: a bridge. He lets go, and the middle falls. Luna's stones are wedges on a wooden form: she pulls the form out, the arch stays; Bob sets a brass weight on top and pushes with both hands, and not one stone moves.
Scenes: F (flat row), A (arch). Units: people 1.7 tall; z 0 = floor."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,idle,smooth as sm,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; UP=np.array([0,0,1.]); NS=dict(F=150,A=290); MB=.5; TZ=.74; YA=-.05      # table; the bridges stand a little in front of the middle
# --- F: five loose blocks; the outer ones rest on two posts
CU=.100; PH=.15; XP=.215; REL=56; SLOW=1.8; G_=9.8/(30*SLOW)**2      # block, post height, post centre; he lets go; time slowed
def fall(i,f):      # middle blocks: drop, small bounce, small turn
    t=f-REL-(0,1.2,.5)[i]; h=PH
    if t<=0: return h,0.
    t0=math.sqrt(2*h/G_)
    if t<t0: return h-.5*G_*t*t,.5*t/t0
    v=.16*G_*t0; u=t-t0; return max(0.,v*u-.5*G_*u*u),.5+.5*sm(0,2*v/G_,u)
def block(i,f):      # middle of block i, turn about z
    x=(i-2)*CU
    if i in(0,4): return np.array([x+(1 if i else -1)*.0015*sm(REL,REL+6,f),YA,TZ+PH+CU/2]),0.
    z,u=fall(i-1,f); return np.array([x+(-.007,.002,.007)[i-1]*u,YA+(-.006,.008,-.004)[i-1]*u,TZ+z+CU/2]),(.040,-.055,.030)[i-1]*u
def bob_f(f,Sm):
    u=1-sm(REL-1,REL+7,f); w=1-sm(REL+34,REL+62,f); o={}; sh=.0015*math.sin(f*.9)*sm(14,40,f)*(f<REL)
    for k,d in(('l',1),('r',-1)): o[k]=((d*(2.5*CU+.020+.085*(1-u)),YA+.020+sh,TZ+PH+CU/2+.006+.05*(1-u)),(-.10*d,-.97,.12),(-d,-.05,0),w)
    return o
# --- A: nine wedges on a half-round form
R1,R2,D,NW=.190,.275,.150,9; ZS=TZ+.060; P0,P1=46,92; SHIFT=.235; YF=YA+D/2      # radii, depth, stones; spring line; the form is pulled out from P0 to P1, this far
form=lambda f:SHIFT*sm(P0,P1,f)
WR,WH=.055,.080; W0,W1,W2=112,130,166; XW=np.array([-.455,-.060,TZ]); ztop=ZS+R2-WR*WR/2/R2*.5; WT=np.array([0,YA,ztop])      # brass weight: taken, lifted, set down
def weight(f): u=sm(W1,W2-6,f); d=sm(W2-10,W2,f); p=XW+(WT-XW)*u; p[2]=XW[2]+(WT[2]+.045-XW[2])*sm(W1,W1+18,f)-.045*d; return p
def luna_a(f,Sm):
    h=np.array([0,YF+.060+form(f),ZS+.070]); u=sm(8,34,f); w=u*(1-sm(P1+6,P1+32,f)); o={}
    for k,d in(('l',-1),('r',1)): o[k]=(h+[-d*.050,.045,.030+.05*(1-u)],(-.15 if k=='l' else .15,-.80,-.55),(0,-.50,-.86),w)
    return o
def bob_a(f,Sm):
    p=weight(f); g=sm(W0-20,W0,f); q=sm(W2+4,W2+22,f); e=sm(262,284,f); top=WT+[0,0,WH+.030]; pr=.004*math.sin(f*.5)*sm(W2+22,W2+40,f); grab=p+[-.010,.050,WH+.040+.06*(1-g)]; a=grab*(1-q)+(top+[-.025,.040,.014+pr])*q
    b=top+[.030,.050,.045+.10*(1-q)+pr]; return {'l':(a,(.45,-.80,-.40),(.05,-.35,-.94),g*(1-e)),'r':(b+np.array([-.25,.08,-.10])*(1-q),(.55,-.75,-.30),(.05,-.30,-.95),q*(1-e))}
f0=lambda f,x,y:(0.,UP)
yw=lambda K_,a:(lambda f:(K_(f)[0]+a,)+tuple(K_(f)[1:]))      # the clips look 35 degrees aside: turn the head back
TAKES=dict(
 F=dict(N=NS['F'],cast=dict(Bob=dict(clip='shrug2',start=lambda i:12+max(0,i)*.28,floor=f0,neck=.4,curl=(6,8,6),x=.0,y=.36,stand=(.0,.36),aim=-90,hold=bob_f,lift=-2,keys=lambda f:(-2+28*sm(REL+44,REL+58,f),-12+4*sm(60,100,f)-5*sm(REL,REL+8,f)*(1-sm(REL+30,REL+46,f))+10*sm(REL+34,REL+54,f),0)),
  Luna=dict(clip='scare2',start=idle(.25),floor=f0,neck=.4,curl=(16,20,14),x=.56,y=.40,stand=(.56,.40),aim=-122,lift=0,keys=lambda f:(60*sm(85,145,f)+4,-8+6*sm(REL+30,REL+50,f),0)))),
 A=dict(N=NS['A'],cast=dict(Luna=dict(clip='scare2',start=idle(.21),floor=f0,neck=.4,curl=(40,52,36),x=.05,y=.62,stand=(.05,.62),aim=-110,hold=luna_a,lift=lambda f:-7*sm(8,34,f)*(1-sm(P0,P1,f)),keys=lambda f:(60*sm(85,145,f)-16*sm(W0,W1,f)*(1-sm(250,266,f)),-8+6*sm(P1,P1+20,f),0)),
  Bob=dict(square=lambda f:-90+42*sm(150,178,f),clip='shrug2',start=lambda i:12+max(0,i)*.22,floor=f0,neck=.4,curl=(22,30,22),x=-.40,y=.36,stand=(-.40,.36),aim=-74,hold=bob_a,lift=lambda f:-4*sm(W2+6,W2+26,f)*(1-sm(262,284,f)),keys=lambda f:(2+16*sm(1,20,f)*(1-sm(W0-20,W0-4,f))+14*sm(W1,W2,f),-10+4*sm(60,100,f)-4*sm(W0-20,W0,f)*(1-sm(W1,W2,f))+10*sm(264,284,f),0)))))
for T_ in TAKES.values():
    for c in T_['cast'].values(): c['keys']=yw(c['keys'],33)
bn=((-1.2,-6.4,4.2),(0,-.2,1.5),300)
SHOTS={s:dict(N=NS[s],who=['Bob','Luna'],bounce=bn) for s in TAKES}
def set_(G):
    K=Kit(G); s=G['shot']; K.park(); TT=range(K.F0,K.F0+K.T); fo=K.wood('form',(.62,.42,.22),(.84,.64,.40),axis=0,rough=.55); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); T=[K.mat(f'stone{i}',c,rough=.85,noise=(28.,d,8),bump=(80,.35)) for i,(c,d) in enumerate((((.44,.40,.34),(.60,.56,.48)),((.36,.34,.31),(.52,.49,.44)),((.50,.43,.33),(.64,.57,.45))))]; key=K.mat('keystone',(.55,.22,.13),rough=.85,noise=(28.,(.70,.34,.20),8),bump=(80,.35))
    wd=K.wood('board',(.40,.22,.10),(.62,.40,.21),axis=0,rough=.5)
    def prism(nm,P,m,at,bv=.004):
        q=len(P); o=K.mesh(nm,[(x,y,z) for y in(-D/2,D/2) for x,z in P],[tuple(range(q)),tuple(range(q,2*q))[::-1]]+[(i,i+q,(i+1)%q+q,(i+1)%q) for i in range(q)],m,False,at); b=o.modifiers.new('b','BEVEL'); b.width=bv; b.segments=2; b.angle_limit=.6; return o
    if s=='F':
        for d in(-1,1): K.box(f'post{d}',(.10,.13,PH),(d*XP,YA,TZ+PH/2),T[1],.006)
        for i in range(5):
            o=K.box(f'cube{i}',(CU-.0012,CU,CU-.0008),(0,0,0),T[(i*2+1)%3],.005)
            for f in TT: p,a=block(i,f); o.location=tuple(p); o.rotation_euler=(0,0,a); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
    else:
        da=math.pi/NW
        for i in range(NW):
            an=np.linspace(math.pi-i*da-.0012,math.pi-(i+1)*da+.0012,7); f_=lambda r:[(r*math.cos(a),r*math.sin(a)) for a in an]; prism(f'wedge{i}',f_(R1)+f_(R2)[::-1],key if i==NW//2 else T[(i*2)%3],(0,YA,ZS))
        for d in(-1,1): K.box(f'pier{d}',(R2-R1+.016,D+.012,ZS-TZ-.0004),(d*(R1+R2)/2,YA,(ZS+TZ)/2),T[1],.006); K.box(f'butt{d}',(.050,D+.03,.135),(d*(R2+.0345),YA,TZ+.0675),wd,.005)      # feet, and the blocks that keep them from sliding apart
        an=np.linspace(0,math.pi,40); a0=R1-.0012; o=prism('formarch',[(a0*math.cos(a),a0*math.sin(a)) for a in an]+[(-a0,-ZS+TZ+.0006),(a0,-ZS+TZ+.0006)],fo,(0,0,0),.003); h=[K.cyl(f'hrod{d}',.007,.055,(0,0,0),br,(math.pi/2,0,0),.001,24) for d in(-1,1)]+[K.cyl('hbar',.011,.20,(0,0,0),wd,(0,math.pi/2,0),.003,32)]
        for f in TT:
            y=YA+form(f); o.location=(0,y,ZS); o.keyframe_insert('location',frame=f)
            for j,q in enumerate(h): q.location=((-.07,.07,0)[j],y+D/2+(.0275 if j<2 else .060),ZS+.070); q.keyframe_insert('location',frame=f)
        w=K.lathe('weight',tight([(0,0),(WR-.006,0),(WR,.006),(WR,WH-.006),(WR-.006,WH),(.018,WH),(.013,WH+.006),(.013,WH+.016),(.022,WH+.022),(.026,WH+.032),(.022,WH+.042),(0,WH+.046)],mn=.002),br,n=80)
        for f in TT: w.location=tuple(weight(f)+[0,0,.0004]); w.keyframe_insert('location',frame=f)
    tp=K.wood('tablew',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); tl=K.wood('tablel',(.45,.27,.13),(.70,.48,.27),axis=2,rough=.5)
    K.box('tab',(1.14,.44,.04),(0,-.02,TZ-.02),tp,.006); K.box('apron',(1.04,.02,.07),(0,-.21,TZ-.075),tp,.003); [K.box(f'tleg{sx}{sy}',(.05,.05,TZ-.04),(sx*.52,-.02+sy*.17,(TZ-.04)/2),tl,.006) for sx in(-1,1) for sy in(-1,1)]
def faces(G,shot):
    face,b=G['face'],G['blink']; w=lambda *a:list(a); N=NS[shot]
    if shot=='F':
        face('Bob',dict(mouthSmile=w((1,.7),(REL-4,.8),(REL+5,.0)),mouthPress=w((1,.3),(REL-4,.4),(REL,.0)),eyeWide=w((REL,.0),(REL+7,1.),(REL+50,.2)),jawOpen=w((REL+2,.0),(REL+9,.55),(REL+40,.1)),browInnerUp=w((REL,.1),(REL+10,1.),(N,.9)),mouthFrown=w((REL+20,.0),(REL+48,.8),(N,.8)),eyeBlink=b([18,REL+14,REL+48,REL+80]))); face('Luna',dict(mouthSmile=w((1,.3),(REL+10,.2),(REL+44,.8),(N,.9)),browInnerUp=w((1,.3),(REL+8,.8),(N,.4)),eyeWide=w((REL,.0),(REL+9,.6),(REL+36,.1)),eyeBlink=b([26,REL+15,REL+60])))
    else:
        face('Luna',dict(mouthSmile=w((1,.4),(P0,.3),(P1+6,1.),(N,1.)),mouthPress=w((P0-10,.0),(P0+10,.5),(P1,.0)),browInnerUp=w((P0,.2),(P1,.6),(N,.5)),jawOpen=w((P1,.0),(P1+12,.3),(P1+40,.0),(240,.0),(256,.3)),eyeBlink=b([22,70,118,162,210,262]))); face('Bob',dict(browInnerUp=w((1,.5),(P0+14,.9),(P1+10,1.),(W2,.5),(262,1.),(N,.9)),eyeWide=w((P0,.0),(P1,1.),(W0,.2),(256,.1),(272,.9),(N,.4)),jawOpen=w((P0+20,.0),(P1,.5),(W0,.1),(258,.0),(272,.5),(N,.3)),mouthPress=w((W2+10,.0),(W2+30,1.),(252,1.),(262,.0)),mouthSmile=w((264,.0),(284,.8),(N,.9)),eyeBlink=b([30,P1+14,W1+6,W2+20,232,270])))
if __name__=='__main__': print('blocks land at',round(REL+math.sqrt(2*PH/G_),1),'arch top',round(ZS+R2,3),'weight kg',round(math.pi*WR**2*WH*8500,1),'stone kg',round(2400*D*math.pi*(R2**2-R1**2)/2/NW,2))
