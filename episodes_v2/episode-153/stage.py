"""Ep 153: two paper boats in a tray with two lanes. A drop of water falls behind the blue one, a drop of soap behind the red one: only red shoots off (Marangoni). Units: 1 = 4 cm; z 0 = desk."""
import sys,os,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,tank,pool,loft,lay,curve
BOOKS=[]; DESK_Z=0.; TOP=0.; N=440; REL=186; SLOW=2.2; HX,HY,HT=3.15,1.50,.56; LV=.40; X0=-2.05; YB,YR=-.78,.78; ZD=2.35; RD=.085; XD=X0-.60      # drops let go; slow motion; tray; water; start of the boats; lanes; dropper; drops fall behind the stern
GF=245/(30*SLOW)**2; TF=math.sqrt(2*(ZD-LV)/GF); HIT=REL+TF; XE=HX-.62
def run():
    """red: pull of the clean water ahead minus the soapy water behind (30 mN/m over a 2 cm stern at first, less as soap spreads), 1.2 g, water drag; soft stop at the wall"""
    x=X0; v=0.; o=[]
    for f in range(N+60):
        o.append(x)
        for _ in range(10):
            d=f-HIT
            if d>0: v+=((.030*.020*math.exp(-d/60)/.0012)/.04/(30*SLOW)**2-.022*v-.12*v*abs(v))*.1
            x+=v*.1
            if x>XE: x=XE; v=-.25*v
    return np.array(o)
XR=run(); xr=lambda f:float(np.interp(f,range(len(XR)),XR)); ARR=int(np.argmax(XR>XE-.01))
who=dict(Bob=('ep005:K',(-2.7,-2.75,0,-30),0),Luna=('ep009:U',(2.35,-2.75,0,-150),0)); bn=((-1.2,-6.4,5.2),(0,-.2,1.2),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); en=K.mat('enamel',(.86,.85,.80),rough=.2,coat=.6); wa=K.mat('water',(.06,.42,.95),rough=.02,trans=.5,ior=1.33,coat=.3); wd=K.wood('postw',(.36,.20,.09),(.58,.37,.19),axis=0,rough=.5); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); st=K.mat('steel',(.66,.67,.69),rough=.2,metal=1); gl=K.mat('glass',(.97,.99,1.),rough=0,trans=1,ior=1.45); pa=K.mat('paper',(.90,.88,.82),rough=.7); red=K.mat('redp',(.80,.06,.04),rough=.55); blu=K.mat('bluep',(.05,.20,.72),rough=.55); so=K.mat('soap',(.10,.62,.16),rough=.05,trans=.4,ior=1.4,coat=.5); dw=K.mat('dropw',(.25,.60,.98),rough=.02,trans=.7,ior=1.33,coat=.4); bk=K.mat('dark',(.03,.03,.035),rough=.5)
    tank(K,'tray',HX,HY,HT,(0,0,0),.09,.10,en).visible_shadow=True
    def wave(f,x,y):
        d=f-HIT; q=.004*math.sin(4*x-.12*f)*math.cos(3*y+.09*f)
        if d>0:
            for c,a in((YR,.030),(YB,.020)):
                if y*c>0: r=math.hypot(x-XD,y-c); q+=a*math.exp(-1.1*r)*math.sin(8*r-.55*d)*math.exp(-d/45)*sm(0,.35*d*.4+.1,.35*d*.4+.1-r+.5)
            b=xr(f); v=xr(f+1)-xr(f)
            if y>0 and x<b: q+=.55*v*math.exp(-(b-x)*.9)*math.cos(7*(b-x))*math.exp(-((abs(y-YR)-.38*(b-x))/.22)**2)
        return q
    pool(K,'pool',HX,HY,lambda f:LV,wa,(0,0,0),.10,None,wave,26); K.box('divide',(2*HX-.02,.07,HT-.12),(0,0,(HT-.12)/2+.11),wd,.015)
    # boats: a flat paper hull with a notch in the stern, mast and sail
    B=np.array([(-.50,-.30),(-.2,-.31),(.12,-.29),(.36,-.18),(.52,0),(.36,.18),(.12,.29),(-.2,.31),(-.50,.30),(-.50,.08),(-.37,.08),(-.37,-.08),(-.50,-.08)])
    for nm,y,c in(('blue',YB,blu),('red',YR,red)):
        hull=loft(K,'hull_'+nm,[lay(B*.97,-.05),lay(B,-.03),lay(B,.045),lay(B*.98,.06)],c); s0,s1=np.array([-.02,.14]),np.array([-.36,.24]); V=[]; n=14
        for i in range(n+1):
            u=i/n; zz=.20+.95*u; w=.44*(1-u)
            for j in range(9): q=j/8; V.append((.045+w*q*1.,.16*math.sin(math.pi*q)*(1-u),zz))
        sail=K.mesh('sail_'+nm,V,[(i*9+j,i*9+j+1,(i+1)*9+j+1,(i+1)*9+j) for i in range(n) for j in range(8)],pa); q=sail.modifiers.new('s','SOLIDIFY'); q.thickness=.014
        W=[(-.06-.30*(1-i/10)*k/6,.10*math.sin(math.pi*k/6)*(1-i/10),.20+.62*i/10) for i in range(11) for k in range(7)]; jib=K.mesh('jib_'+nm,W,[(i*7+j,i*7+j+1,(i+1)*7+j+1,(i+1)*7+j) for i in range(10) for j in range(6)],c); q=jib.modifiers.new('s','SOLIDIFY'); q.thickness=.014
        mast=K.cyl('mast_'+nm,.022,1.18,(0,0,.62),wd,None,.005,16); flag=K.mesh('flag_'+nm,[(.02,0,1.20),(.24,.02,1.13),(.02,0,1.06)],[(0,1,2)],c); q=flag.modifiers.new('s','SOLIDIFY'); q.thickness=.012
        for p in(hull,sail,jib,mast,flag):
            base=p.location.copy()
            def fn(f,nm=nm,y=y,base=base):
                x=xr(f) if nm=='red' else X0+.05*sm(HIT,HIT+70,f)+.012*math.sin(.05*f); v=(xr(f+1)-xr(f)) if nm=='red' else 0.; t=-1.1*v+.018*math.sin(.11*f+y); c,s=math.cos(t),math.sin(t); return ((x+base.x*c+base.z*s,y+base.y,LV+.02+.008*math.sin(.09*f+y)-base.x*s+base.z*c),(0,t,0))
            K.key(p,fn)
    # droppers and their drops
    K.box('dfoot',(.9,.6,.12),(XD,2.35,.06),wd,.02); K.cyl('drod',.06,3.1,(XD,2.35,1.6),st,None,.01,24); K.tube('darm',[(XD,2.35,2.95),(XD,YB+.17,2.95)],.04,st,12)
    for nm,y,c,b in(('w',YB,dw,blu),('s',YR,so,red)):
        at=(XD-.20,y,2.80); K.lathe('tip_'+nm,[(.035,-.34),(.055,-.34),(.075,-.12),(.110,0),(.110,.40),(.085,.40),(.085,0),(.05,-.12),(.035,-.34)],gl,(XD-.0,y,2.80),40); K.lathe('ring_'+nm,[(.115,.09),(.17,.09),(.17,.21),(.115,.21),(.115,.09)],br,(XD,y,2.80),40); K.lathe('fill_'+nm,[(0,-.32),(.032,-.32),(.048,-.12),(.082,.01),(.082,.30),(0,.30)],c,(XD,y,2.80),32); K.lathe('bulb_'+nm,[(0,.96),(.09,.93),(.15,.78),(.15,.58),(.125,.42),(.125,.36),(0,.36)],b,(XD,y,2.80),40)
        o=K.lathe('drop_'+nm,[(0,-RD),(RD*.6,-RD*.8),(RD,0),(RD*.75,RD*.7),(RD*.3,RD*1.25),(0,RD*1.5)],c,(0,0,0),32)
        K.key(o,lambda f,y=y:((XD,y,ZD-.5*GF*max(0,f-REL)**2) if f<HIT+1 else (XD,y,.02),(0,0,0)))
        if nm=='s':
            a=np.linspace(0,2*math.pi,72,endpoint=False); fr=[]
            for f in TT:
                d=max(0,f-HIT); R=min(2.2,.05+.10*d**.62); P=np.stack([np.clip(XD+R*np.cos(a)*1.5,-HX+.05,HX-.05),np.clip(YR+R*np.sin(a),.07,HY-.05),np.full(72,LV+.024 if d>0 else .02)],1); fr.append(np.concatenate([[[XD,YR,LV+.024 if d>0 else .02]],P]))
            sm_=K.mat('film',(.35,.95,.45),rough=.02,alpha=.13); f_=K.mesh('film',fr[0],[(0,i+1,(i+1)%72+1) for i in range(72)],sm_); f_.visible_shadow=False; K.anim(f_,fr)
    # finish post
    for y in(.17,HY-.10): K.cyl(f'fin{y>.5}',.03,.95,(HX-.12,y,HT+.35),wd,None,.006,16)
    ck=K.mat('ck1',(.03,.03,.035),rough=.6); w=(HY-.27)/8; V=[]; o=K.mesh('banner',[(HX-.12,.17+w*i,HT+.80-.10*j) for i in range(9) for j in range(4)],[(i*4+j,(i+1)*4+j,(i+1)*4+j+1,i*4+j+1) for i in range(8) for j in range(3)],pa,sm=False); o.data.materials.append(ck)
    for i,p in enumerate(o.data.polygons): p.material_index=(i//3+i%3)%2
    q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.016
def faces(G,shot): watch(G,HIT,True)
if __name__=='__main__': print('drops land',round(HIT,1),'red arrives',ARR,'top speed cm/s',round(np.diff(XR).max()*30*SLOW*4,1)); print([(f,round(XR[f],2)) for f in range(190,320,10)])
