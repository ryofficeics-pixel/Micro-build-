"""Ep 107: two balloons, each under a plate with a brass weight, come down together: one onto a single nail, one onto a hundred. The single nail pops its balloon (time slowed for the pop); on the bed of nails the other one only gets flatter, even with a second weight on top. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; N=300; G=245.; XL,XR_=-1.42,1.42; ZT=.92; GAP0=1.55; VD=1.15; RB=.98; A1=.48      # places; nail tips; start gap; lowering (units/s); balloon; radius of the flat patch that carries 500 g at 4 kPa
PF,PS,SLOWP=46,22,90.      # pop: frame, how many frames are slowed, and how much
def clock(f):      # seconds since the start
    if f<PF: return max(0.,f)/30
    if f<PF+PS: return PF/30+(f-PF)/30/SLOWP
    return PF/30+PS/30/SLOWP+(f-PF-PS)/30
VOL=4/3*math.pi*RB**3
def patch(h):      # flat radius of the squeezed balloon with height h, same volume
    lo,hi=0.,2.; z=np.linspace(-h/2,h/2,201); s=np.sqrt(np.maximum(0,h*h/4-z*z))
    for _ in range(40):
        a=(lo+hi)/2; v=np.trapezoid(np.pi*(a+s)**2,z) if hasattr(np,'trapezoid') else np.trapz(np.pi*(a+s)**2,z); lo,hi=(a,hi) if v<VOL else (lo,a)
    return a
HH=np.linspace(.8,2*RB,120); AA=np.array([patch(h) for h in HH]); h_of=lambda a:float(np.interp(a,AA[::-1],HH[::-1])); a_of=lambda h:float(np.interp(h,HH,AA)); H1,H2=h_of(A1),h_of(A1*2**.5)
T2=(168,204)      # the second weight is set down
def right(f):      # height of the plate over the nails: follows the cords, then stands on the balloon
    t=clock(f); g=GAP0+2*RB-VD*t; h=g if g>H1+.12 else H1+.12*math.exp(-(H1+.12-g)/.12)
    u=clock(f)-clock(T2[1]); 
    if u>0: h-= (H1-H2)*(1-math.exp(-7*u)*math.cos(13*u))
    return h
def left(f): t=clock(f); g=GAP0+2*RB-VD*t; return max(g,.86) if g>1. else .86+.14*math.exp(-(1.-g)/.14)
def meridian(h,n=44):      # half outline of the balloon, bottom middle to top middle: radius, height over the tips
    if h>=2*RB: a=np.linspace(-np.pi/2,np.pi/2,2*n); return RB*np.cos(a),h-RB+RB*np.sin(a)
    a=a_of(h); k=n//2; q=np.linspace(-np.pi/2,np.pi/2,2*n-2*k); return np.r_[np.linspace(0,a,k,endpoint=False),a+h/2*np.cos(q),np.linspace(a,0,k,endpoint=False)[::1]],np.r_[np.zeros(k),h/2+h/2*np.sin(q),np.full(k,h)]
who=dict(Bob=('ep005:K',(-3.25,-1.5,0,-40),0),Luna=('ep009:U',(3.25,-1.5,0,-150),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.2),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G_):
    K=Kit(G_); K.park(); TT=range(K.F0,K.F0+K.T); wd=K.wood('postw',(.18,.09,.04),(.38,.21,.10),axis=0,rough=.45); st=K.mat('steel',(.75,.75,.77),rough=.16,metal=1); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); rl=K.mat('rubl',(.78,.02,.03),rough=.16,trans=.35,ior=1.12,sss=.3,sssr=(.3,.05,.05),coat=.5); rr=K.mat('rubr',(.02,.16,.70),rough=.16,trans=.35,ior=1.12,sss=.3,sssr=(.05,.08,.3),coat=.5); ac=K.mat('plate',(.80,.80,.80),rough=.3,metal=1); co=K.mat('cord',(.80,.76,.66),rough=.9); g=np.random.default_rng(2)
    nails=[(XL,0.)]+[(XR_+(i-4.5)*.22,(j-4.5)*.22) for i in range(10) for j in range(10)]; V=[]; F=[]; prof=[(.030,.30),(.030,ZT-.13),(.022,ZT-.085),(.0035,ZT-.004),(.0,ZT)]; m=14
    for x,y in nails:
        o=len(V); V+=[(x+r*math.cos(2*math.pi*i/m),y+r*math.sin(2*math.pi*i/m),z) for r,z in prof for i in range(m)]; F+=[(o+k*m+i,o+k*m+(i+1)%m,o+(k+1)*m+(i+1)%m,o+(k+1)*m+i) for k in range(len(prof)-1) for i in range(m)]
    K.mesh('nails',V,F,st)
    for nm,x in(('L',XL),('R',XR_)):
        K.box('board'+nm,(2.55,2.4,.34),(x,0,.17),wd,.03)
        for s in(-1,1): K.cyl(f'rod{nm}{s}',.035,5.35,(x+s*1.17,0,2.95),st,bev=.01); K.cyl(f'col{nm}{s}',.075,.10,(x+s*1.17,0,ZT+.80),br,bev=.015)
        K.box('cross'+nm,(2.55,.16,.13),(x,0,5.62),wd,.02)
    def rig(nm,x,zf):      # plate, weight, cords
        p=K.box('pl'+nm,(2.55,.62,.07),(x,0,0),ac,.012); c_=K.cyl('disc'+nm,.86,.082,(x,0,0),ac,bev=.012,n=96); w=K.cyl('w1'+nm,.62,.74,(x,0,0),br,bev=.04,n=96); kb=K.lathe('kn'+nm,tight([(0,0),(.10,0),(.07,.05),(.07,.09),(.13,.13),(.13,.18),(.08,.21),(0,.21)]),br,(x,0,0),48); C=[]
        for f in TT:
            z=ZT+zf(f)
            for o,d in((p,.035),(c_,.035),(w,.44),(kb,.81)): o.location=(x,0,z+d); o.keyframe_insert('location',frame=f)
            C.append([[(x+s*1.02,.0,z+.07),(x+s*1.02,0,(z+5.5)/2+.035),(x+s*1.02,0,5.56)] for s in(-1,1)])
        for i,s in enumerate((-1,1)): K.tube(f'cord{nm}{s}',np.array([c[i] for c in C]),.014,co,8)
        return w
    rig('L',XL,left); rig('R',XR_,right)
    w2=K.cyl('w2',.62,.74,(XR_,0,0),br,bev=.04,n=96); k2=K.lathe('kn2',tight([(0,0),(.10,0),(.07,.05),(.07,.09),(.13,.13),(.13,.18),(.08,.21),(0,.21)]),br,(XR_,0,0),48); line2=K.cyl('line2',.014,5.,(XR_,0,0),co,bev=.003)
    for f in TT:
        z=ZT+right(f)+1.0; u=max(0,5.5*(1-sm(T2[0]-60,T2[1],f))); 
        for o,d in((w2,.40),(k2,.77),(line2,3.45)): o.location=(XR_,0,z+d+u); o.keyframe_insert('location',frame=f)
    # balloons
    na=120; an=np.linspace(0,2*np.pi,na,endpoint=False); ca,sa=np.cos(an),np.sin(an); NX=np.array(nails[1:])-[XR_,0]
    def skin(r,z,x): return np.concatenate([np.c_[x+q*ca,q*sa,np.full(na,ZT+w)] for q,w in zip(r,z)])
    k=len(meridian(1.8)[0]); Fq=[(i*na+j,i*na+(j+1)%na,(i+1)*na+(j+1)%na,(i+1)*na+j) for i in range(k-1) for j in range(na)]; fr=[]
    for f in TT:
        h=right(f); r,z=meridian(h); V=skin(np.maximum(r,1e-3),z,XR_)
        if h<2*RB:
            low=V[:,2]<ZT+.12; P=V[low][:,:2]-[XR_,0]; d=np.sqrt(((P[:,None]-NX[None])**2).sum(2)).min(1); k_=min(1,(2*RB-h)/.12); V[low,2]+=.030*k_*np.exp(-(d/.045)**2)-.016*k_*np.minimum(1,d/.10)*(np.hypot(*P.T)<a_of(h)+.05)
        V[:,2]=np.minimum(V[:,2],ZT+h-.002); fr.append(V)
    o=K.mesh('balloonR',fr[0],Fq,rr); K.anim(o,fr); fr=[]; rag=None; ph=g.uniform(0,6.28,8); hp=left(PF)
    for f in TT:
        h=left(f); tp=(f-PF)
        if tp<=0: r,z=meridian(h); fr.append(skin(np.maximum(r,1e-3),z+(0 if h<2*RB else 0),XL)); continue
        # the hole runs from the nail round to the neck; the rubber behind its edge is gathered into the rim
        r0,z0=meridian(hp); s=np.r_[0,np.cumsum(np.hypot(np.diff(r0),np.diff(z0)))]; s/=s[-1]; e=min(.93,.93*(tp/15.)**.85); q=e+(1-e)*s; w=.10*max(0,1-e)+.02; edge=np.exp(-(q-e)/w); R=np.interp(q,s,r0); Z=np.interp(q,s,z0); V=[]
        for i in range(k):
            wob=1+edge[i]*(.10*np.sin(5*an+ph[0])+.07*np.sin(9*an+ph[1]+tp*.2)+.05*np.sin(17*an+ph[2]))*min(1,tp/4); V.append(np.c_[XL+R[i]*wob*ca,R[i]*wob*sa,ZT+Z[i]+edge[i]*(.10*np.sin(7*an+ph[3])+.05*np.sin(13*an+ph[4]))*min(1,tp/5)])
        V=np.concatenate(V); V[:,2]=np.minimum(V[:,2],ZT+hp-.004)+(h-hp)
        if tp>12:      # what is left hangs, crumpled, from the plate
            u=sm(12,PS,tp); c=V-[XL,0,ZT+h]; c[:,:2]*=1-.35*u; c[:,2]=c[:,2]*(1+.3*u)-.10*u*(1+np.sin(4*np.tile(an,k)+ph[5]))*np.repeat(edge,na); V=c+[XL,0,ZT+h]
        fr.append(V)
    o=K.mesh('balloonL',fr[0],Fq,rl); K.anim(o,fr)
def faces(G_,shot): watch(G_,PF-4,True)
if __name__=='__main__':
    print('flat patch for 1 and 2 weights',round(A1,2),round(A1*2**.5,2),'heights',round(H1,2),round(H2,2)); print([(f,round(left(f),2),round(right(f),2)) for f in(0,20,40,44,46,60,68,75,80,90,110,160,204,208,212,220,240)]); n=lambda a:sum(math.hypot((i-4.5)*.22,(j-4.5)*.22)<a for i in range(10) for j in range(10)); print('nails under the patch',n(A1),n(A1*2**.5))
