"""Ep 50: two equal discs get the same push from a ruler. One carries a balloon that leaks air through its middle and rides on a film of air; the other just lies there. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch
BOOKS=[]; DESK_Z=0.; TOP=0.; SLOW=2.; R=1.0; MUF=.30; X0=-2.35; XE=3.05; YG,YP=1.05,-1.12; VP=.078; P0,P1=34,58; E_=.82; G_=9.81/.04/(30*SLOW)**2
who=dict(Bob=('ep005:K',(1.05,-2.25,0,155),0),Luna=('ep009:U',(2.35,-2.05,0,-140),0)); bn=((-1.2,-6.4,4.2),(0,-.2,1.2),300)
SHOTS=dict(T=dict(N=230,who=['Bob','Luna'],cast=who,bounce=bn))
# the air film (SI): disc 20 g, 4 cm radius, hole 4 mm radius, balloon leak 30 cubic cm per second
MU,Q,M=1.8e-5,30e-6,.020; LN=math.log(.04/.004); PR=M*9.81*2*LN/(math.pi*(.04**2-.004**2)); HF=(6*MU*Q*LN/(math.pi*PR))**(1/3); TAU=M*HF/(MU*math.pi*.04**2)      # pressure in the middle, film thickness, seconds to lose most of its speed
def solve(n=275):
    """x of the ruler face, the gliding disc and the plain one"""
    xr=X0-R; g=p=X0; vg=vp=0.; O=[]; dr=1/(TAU*30*SLOW)
    for f in range(-39,n-39):
        O.append((xr,g,p)); v=VP*sm(P0,P0+16,f)*(1 if f<P1 else 0); xr+=v
        vg*=1-dr; g+=vg; vp=max(0,vp-MUF*G_); p+=vp
        if g-R<xr: g=xr+R; vg=max(v,-E_*vg if v==0 else v)
        if p-R<xr: p=xr+R; vp=max(vp,v)
        if g+R>XE: g=XE-R; vg=-E_*vg
    return np.array(O)
SO=solve()
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); wd=K.wood('ruler',(.62,.42,.20),(.82,.62,.36),axis=1,rough=.45); ds=K.mat('disc',(.80,.82,.86),rough=.16,metal=1); lb=K.mat('label',(.90,.88,.83),rough=.6); cb=K.mat('capblue',(.02,.15,.42),rough=.35); rb=K.mat('balloon',(.80,.05,.04),rough=.16,coat=.6,sss=.15,sssr=(.3,.05,.03)); er=K.mat('eraserw',(.86,.86,.84),rough=.7); sl=K.mat('sleeve',(.04,.20,.45),rough=.5); ink=K.mat('ink',(.03,.03,.03),rough=.6)
    ru=K.box('ruler',(.12,4.9,.55),(0,0,.285),wd,.015); mk=[K.box(f'rulmark{i}',(.004,.012,.22 if i%5==0 else .13),(0,0,0),ink,0) for i in range(45)]
    def disc(n): return [K.lathe('disc'+n,[(.19,.018),(.19,.004),(.196,0),(R-.006,0),(R,.006),(R,.024),(R-.006,.03),(.196,.03),(.19,.026),(.19,.018)],ds,(0,0,.012),128),K.lathe('label'+n,[(.40,.0305),(.41,.0325),(.62,.0325),(.63,.0305)],lb,(0,0,.012),96),K.lathe('cap'+n,[(.36,.03),(.37,.04),(.37,.27),(.34,.31),(.16,.32),(.15,.36),(.15,.52),(.13,.54),(0,.54)],cb,(0,0,.012),72)]
    A=disc('G'); B=disc('P'); n=64; pr=np.linspace(0,1,40); fr=[]
    for f in TT:      # balloon: leaks from the push on; volume gives its size
        t=max(0,f-(P0-20))/(30*SLOW); V=4/3*math.pi*1.12**3-30e-6/6.4e-5*t*1.0; r=(V/(4/3*math.pi))**(1/3); th=np.pi*(1-pr); rr=r*np.sin(th)*(1-.10*np.cos(th)*-1*(np.cos(th)<0)); zz=.62+r*1.06*(1-np.cos(np.pi-th))
        k=np.maximum(rr,.17*(pr<.5)+0.); zz=np.where(pr<.06,.36+pr/.06*(zz[2]-.36),zz); w=.02*math.sin(f*.21)*(1 if f>P0 else .3); a=np.linspace(0,2*np.pi,n,endpoint=False); fr.append(np.stack([k[:,None]*np.cos(a)+w*(zz[:,None]-.5),k[:,None]*np.sin(a),np.repeat(zz[:,None],n,1)],2).reshape(-1,3))
    bl=K.mesh('balloon',fr[0],[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(39) for j in range(n)],rb); K.anim(bl,fr); rg=K.lathe('balloonring',[(.17+.035*math.cos(u),.40+.035*math.sin(u)) for u in np.linspace(0,2*math.pi,17)],rb,(0,0,0),48)
    K.box('bumper',(1.3,2.5,.85),(XE+.65,YG,.425),er,.10); K.box('sleeve',(1.32,1.5,.87),(XE+.65,YG,.437),sl,.02)
    for f in TT:
        xr,g,p=SO[min(f+39,len(SO)-1)]; ru.location=(xr-.06,0,.285); ru.keyframe_insert('location',frame=f)
        for i,o in enumerate(mk): o.location=(xr+.001,-2.2+i*.1,.56-(.11 if i%5==0 else .065)); o.keyframe_insert('location',frame=f)
        for o in A+[bl,rg]: o.location=(g,YG,.012+(.006 if f>P0-20 else 0)); o.keyframe_insert('location',frame=f)
        for o in B: o.location=(p,YP,.006); o.keyframe_insert('location',frame=f)
def faces(G,shot): watch(G,P1+6,True)
if __name__=='__main__':
    print('film mm',round(HF*1000,3),'pressure Pa',round(PR),'coasts s',round(TAU))
    for f in range(30,230,16): print(f,[round(float(v),2) for v in SO[f+39]])
