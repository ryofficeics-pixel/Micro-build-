"""Ep 91: a model tower crane whose arm balances on a pin. A trolley carries a brass load outward; on the short arm an iron counterweight moves out at the same time and keeps it level. Then the load goes on alone, and the arm tips. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; N=320; SLOW=1.6; G=245.; ZP=3.95; LONG,SHORT=3.05,1.35; HB=.17      # height of the pin; arm lengths; half height of the arm
ML,MC,MA=100.,300.,60.; XA=.42; DROP=.62; ROPE=1.25      # grams: load with trolley, counterweight, arm; middle of the arm's mass; how far the whole mass hangs below the pin; rope
OUT=(34,128); ALONE=(172,204); x0,x1,x2=1.15,2.05,2.80
load=lambda f: x0+(x1-x0)*sm(*OUT,f)+(x2-x1)*sm(*ALONE,f)      # how far out the trolley is
cw=lambda f: (ML*(x0+(x1-x0)*sm(*OUT,f))+MA*XA)/MC      # where the counterweight has to be; after OUT it stays
PW,GAP=.50,.10; STOP=math.atan(GAP/PW)      # half width of the plate on the tower and gap to the arm: this is how far it can tip
def solve():
    a=0.; w=0.; O=[]; h=None; sub=40; dt=1/30/SLOW/sub
    for f in range(-39,N+6):
        O.append(a)
        for j in range(sub):
            t=f+j/sub; x,c=load(t),cw(t); I=ML*x*x+MC*c*c+MC*1.1+MA*2.2; T=G*((ML*x+MA*XA-MC*c)*math.cos(a)-(ML+MC+MA)*DROP*math.sin(a)); w+=(T/I-w*3.2)*dt; a+=w*dt
            if a>STOP:
                a=STOP
                if h is None: h=f
                w=-w*.22 if w>.25 else 0.
    from scipy.interpolate import CubicSpline      # the load swings on its rope
    fr=np.arange(-39,N+6); P=np.array([hook(load(f),b) for f,b in zip(fr,O)]); ts=fr/30/SLOW; acc=CubicSpline(ts,P)(np.linspace(ts[0],ts[-1],(len(ts)-1)*sub+1),2); th=0.; v=0.; S=[]
    for i in range(len(acc)):
        if i%sub==0: S.append(th)
        ax,az=np.clip(acc[i],-300,300); v+=(-((G+az)*math.sin(th)+ax*math.cos(th))/ROPE-v*.5)*dt; th+=v*dt
    return O,h,S
rot=lambda x,z,a:(x*math.cos(a)+z*math.sin(a),-x*math.sin(a)+z*math.cos(a))      # a > 0: long arm goes down
def hook(x,a): u,v=rot(x,-HB-.12,a); return u,ZP+v
SO,HIT,SW=solve(); at=lambda f:SO[min(max(0,f+39),len(SO)-1)]; sw=lambda f:SW[min(max(0,f+39),len(SW)-1)]
who=dict(Bob=('ep005:K',(-1.55,-1.75,0,-50),0),Luna=('ep009:U',(1.60,-1.8,0,-145),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.2),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def bars(L):      # square bars from point to point, as one mesh
    V=[];F=[]
    for p,q,w in L:
        p,q=np.array(p,float),np.array(q,float); d=q-p; d/=np.linalg.norm(d); u=np.cross(d,[0,1,0] if abs(d[1])<.9 else [1,0,0]); u/=np.linalg.norm(u); v=np.cross(d,u); n=len(V); V+=[e+w/2*(s*u+t*v) for e in(p,q) for s,t in((-1,-1),(1,-1),(1,1),(-1,1))]; F+=[tuple(n+i for i in t) for t in((3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7))]
    return np.array(V),F
def set_(G_):
    K=Kit(G_); K.park(); TT=range(K.F0,K.F0+K.T); ye=K.mat('crane',(.86,.50,.03),rough=.35,coat=.35); st=K.mat('steel',(.62,.63,.66),rough=.22,metal=1); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); ir=K.mat('iron',(.045,.05,.06),rough=.42,coat=.25); wx=K.wood('dstand',(.18,.09,.04),(.38,.21,.10),axis=0,rough=.45)
    K.box('base',(1.9,1.7,.22),(0,0,.11),wx,.04); w=.17; zt=ZP-HB-GAP; n=9; h=(zt-.06-.22)/n; L=[]
    for sx in(-1,1):
        for sy in(-1,1): L.append(((sx*w,sy*w,.20),(sx*w,sy*w,zt-.05),.05))
    c=[(-w,-w),(w,-w),(w,w),(-w,w)]
    for i in range(n):
        for j in range(4): a,b=c[j],c[(j+1)%4]; L+=[((*a,.22+i*h),(*b,.22+i*h),.03),((*(a if i%2 else b),.22+i*h),(*(b if i%2 else a),.22+(i+1)*h),.028)]
    K.mesh('mast',*bars(L),ye,False); K.box('plate',(2*PW,.46,.07),(0,0,zt-.035),st,.012); K.mesh('vee',*bars([((-.10,0,zt-.01),(0,0,ZP-.03),.055),((.10,0,zt-.01),(0,0,ZP-.03),.055)]),st,False)
    # arm: two flat frames joined on top, zigzag between the chords
    L=[]; y=.13; m=18; xs=np.linspace(-SHORT,LONG,m+1)
    for sy in(-1,1):
        L+=[((-SHORT,sy*y,-HB+.022),(LONG,sy*y,-HB+.022),.044),((-SHORT,sy*y,HB-.022),(LONG,sy*y,HB-.022),.044)]
        for i in range(m): L.append(((xs[i],sy*y,-HB+.022 if i%2 else HB-.022),(xs[i+1],sy*y,HB-.022 if i%2 else -HB+.022),.028))
    for i in range(0,m+1): L.append(((xs[i],-y,HB-.022),(xs[i],y,HB-.022),.026))
    arm=[K.mesh('arm',*bars(L),ye,False),K.cyl('pin',.045,.44,(0,0,0),br,(math.pi/2,0,0),.008)]
    tr=K.mesh('trolley',*bars([((-.16,s*.18,-HB-.03),(.16,s*.18,-HB-.03),.05) for s in(-1,1)]+[((s*.13,-.18,-HB-.055),(s*.13,.18,-HB-.055),.05) for s in(-1,1)]+[((0,-.18,-HB-.07),(0,.18,-HB-.07),.07)]),st,False)
    wt=[]
    for s in(-1,1): wt.append(K.box(f'slab{s}',(.50,.40,1.5),(0,0,0),ir,.03)); [setattr(v,'co',v.co+K.V((0,s*.46,-1.02))) for v in wt[-1].data.vertices]
    wt.append(K.mesh('hanger',*bars([((d,-.50,HB+.05),(d,.50,HB+.05),.06) for d in(-.15,.15)]+[((d,s*.46,HB+.05),(d,s*.46,-.30),.05) for d in(-.15,.15) for s in(-1,1)]),st,False))
    ld=K.lathe('load',tight([(0,0),(.27,0),(.285,.015),(.285,.62),(.27,.635),(.12,.65),(.07,.72),(.05,.80),(0,.82)]),br,(0,0,0),64); [setattr(v,'co',v.co+K.V((0,0,-.80))) for v in ld.data.vertices]; ro=[]
    for f in TT:
        a=at(f)
        for o in arm: o.location=(0,0,ZP); r=o.rotation_euler; o.rotation_euler=(r[0],a,0); o.keyframe_insert('rotation_euler',frame=f)
        u,v=rot(load(f),0,a); tr.location=(u,0,ZP+v); tr.rotation_euler=(0,a,0); u,v=rot(-cw(f),0,a)
        for o in wt: o.location=(u,0,ZP+v); o.rotation_euler=(0,a,0)
        hx,hz=hook(load(f),a); s=sw(f); e=(hx+ROPE*math.sin(s),0,hz-ROPE*math.cos(s)); ro.append(np.linspace((hx,0,hz),e,5)); ld.location=(hx+(ROPE+.0)*math.sin(s),0,hz-ROPE*math.cos(s)); ld.rotation_euler=(0,-s,0)
        for o in[tr,ld]+wt: o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
    K.tube('rope',np.array(ro),.014,K.mat('ropem',(.12,.11,.10),rough=.7),8)
def faces(G_,shot): watch(G_,ALONE[0]+10,True)
if __name__=='__main__': print('strikes the plate at',HIT,'max deg',round(math.degrees(STOP),1),[(f,round(math.degrees(at(f)),2),round(math.degrees(sw(f)),1)) for f in range(0,320,15)],'cw',round(cw(0),2),round(cw(150),2)); print('load bottom lowest',round(min(hook(load(f),at(f))[1] for f in range(320))-ROPE-.8,2))
