"""Ep 109: two suction cups hang under a thick sheet of glass, a brass weight on each. A thread lifts the edge of the left one: air gets in, the cup pops open and drops. Then a new one is pushed up against the glass, let go, and holds. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; N=300; G=245.; SLOW=5.; ZG=3.55; XL,XR_=-1.12,1.12; REL=40; CUT=150; ZW=1.72; HW=.78; PAD=.14      # underside of the glass; places; edge lifted; second part; middle of a hanging weight, its height; felt pad on the desk
PR=(166,190,206,232)      # the new cup: comes up, is flat, relaxes and is let go, holder is down
def cup(q,n=26):
    """section of a cup stuck to a ceiling at z = 0, mouth up: q 0 = pressed flat, 1 = open bell. Inner then outer side, (radius, height)"""
    R=.70-.10*q; H=.045+.36*q; u=np.linspace(0,1,n); zi=-H*(1-u**2.4); ri=R*u; th=.085*(1-u)**.8+.014; ro=ri+th*.55*u; zo=zi-th*(1-.35*u); zo[-1]=-.006; ro[-1]=R+.012; return ri,zi,ro,zo
HANG=.24      # how far the weight pulls a stuck cup open
def fall():
    z=v=0.; O=[]; sub=60; dt=1/30/SLOW/sub
    lo=-(ZW-HW/2-PAD)
    for f in range(-39,N+6):
        O.append(z)
        if f<REL+2 or f>=CUT: continue
        for _ in range(sub):
            v-=G*dt; z+=v*dt
            if z<lo: z=lo; v=-.18*v if v<-4 else 0.
    return O,lo
FA,LO=fall()
def state(nm,f):
    """(open, cup lowered by, weight lowered by, lean) of a cup"""
    if nm=='R': return HANG,0.,0.,0.
    if f<CUT:
        k=max(0,f-REL); q=HANG if k==0 else HANG+(1-HANG)*(1-math.exp(-k/1.3)*math.cos(k*.9)); z=FA[f+39]; d=max(0,k-16); lean=1.42*sm(0,26,d) if d>0 else .06*math.sin(k*.5)*(k>0)
        return q,-z,-z,lean
    a,b,c,d=PR; up=1.75*(1-sm(a-60,a+2,f)); q=1-sm(a,b,f)*1. if f<b+4 else HANG*(1-math.exp(-(f-b-4)/3.)*math.cos((f-b-4)*.8)); return q,up,up,0.
who=dict(Bob=('ep005:K',(-1.95,-2.3,0,-30),0),Luna=('ep009:U',(2.00,-2.4,0,-155),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.2),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G_):
    K=Kit(G_); K.park(); from mathutils import Matrix as M; TT=range(K.F0,K.F0+K.T); wd=K.wood('postw',(.18,.09,.04),(.38,.21,.10),axis=2,rough=.45); wx=K.wood('dstand',(.18,.09,.04),(.38,.21,.10),axis=0,rough=.45); st=K.mat('steel',(.75,.75,.77),rough=.14,metal=1); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); gl=K.mat('sheet',(.97,.99,.985),rough=0,trans=1,ior=1.47); ru=K.mat('cuprub',(.86,.22,.06),rough=.22,trans=.45,ior=1.2,sss=.3,sssr=(.3,.1,.05),coat=.3); fe=K.mat('felt',(.045,.10,.075),rough=.95); co=K.mat('cord',(.80,.76,.66),rough=.9)
    g=K.box('sheet',(4.95,1.9,.24),(0,0,ZG+.12),gl,.02); g.visible_shadow=False
    for s in(-1,1): K.box(f'post{s}',(.32,1.7,ZG-.10),(s*2.30,0,(ZG-.10)/2),wd,.03); K.box(f'cap{s}',(.42,1.8,.10),(s*2.30,0,ZG-.055),wx,.02); K.cyl(f'mat{s}',.72,PAD,(s*1.12,0,PAD/2),fe,bev=.03,n=96)
    na=96; an=np.linspace(0,2*np.pi,na,endpoint=False); ca,sa=np.cos(an),np.sin(an); PV=ZW+HW/2+.30      # pivot: where the hook sits in the weight's ring
    for nm,x in(('L',XL),('R',XR_)):
        fr=[]; side=np.maximum(0,-ca)**12
        for f in TT:
            q,dc,dw,le=state(nm,f); ri,zi,ro,zo=cup(q); R=np.r_[ri,ro[::-1]]; Z=np.r_[zi,zo[::-1]]; pe=.17*sm(REL-7,REL,f)*(1-sm(REL,REL+4,f)) if nm=='L' and f<CUT else 0.; V=[]
            for r_,z in zip(R,Z): V.append(np.c_[r_*ca,r_*sa,ZG+z-pe*side*max(0,(r_-.38)/.3)-.002])
            V=np.concatenate(V); c,s=math.cos(-le),math.sin(-le); V=np.c_[V[:,0]*c+(V[:,2]-PV)*s,V[:,1],-V[:,0]*s+(V[:,2]-PV)*c+PV]; fr.append(V+[x,0,-dc])
        k=len(R); o=K.mesh('cup'+nm,fr[0],[(i*na+j,i*na+(j+1)%na,(i+1)*na+(j+1)%na,(i+1)*na+j) for i in range(k-1) for j in range(na)],ru); K.anim(o,fr)
        # stem and hook lean with the cup; they follow its middle
        stem=K.lathe('stem'+nm,tight([(0,.06),(.15,.06),(.15,-.02),(.11,-.06),(.11,-.12),(.15,-.15),(.15,-.22),(.10,-.26),(0,-.26)]),ru,(0,0,0),48); z0=ZG-PV-cup(HANG)[3][0]*0; hk=K.tube('hook'+nm,[(0,0,.05),(0,0,-.25)]+[(.085*math.sin(q_),0,-.335+.085*math.cos(q_)) for q_ in np.linspace(0,4.4,24)],.026,st,12); w=K.cyl('w'+nm,.60,HW,(0,0,0),br,bev=.04,n=96); ri_=K.lathe('rg'+nm,[(.115+.026*math.cos(q_),.026*math.sin(q_)) for q_ in np.linspace(0,2*math.pi,17)],br,(0,0,0),48); nk=K.cyl('nk'+nm,.05,.10,(0,0,0),br,bev=.01); ri_.data.transform(M.Rotation(math.pi/2,4,'X')@M.Rotation(math.pi/2,4,'Y')) if False else ri_.data.transform(M.Rotation(math.pi/2,4,'Y'))
        for f in TT:
            q,dc,dw,le=state(nm,f); hc=ZG+cup(q)[3][0]-PV; c,s=math.cos(-le),math.sin(-le)
            for o,d in((stem,hc),(hk,.415)): o.location=(x+d*s,0,PV-dc+d*c); o.rotation_euler=(0,-le,0); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
            for o,d in((w,ZW),(ri_,ZW+HW/2+.19),(nk,ZW+HW/2+.04)): o.location=(x,0,d-dw); o.keyframe_insert('location',frame=f)
        rod=K.cyl('shank'+nm,.045,1.,(0,0,0),st,bev=.008)
        for f in TT:      # shank between the stem and the hook, as long as needed
            q,dc,dw,le=state(nm,f); hi=ZG+cup(q)[3][0]-PV-.24; lo=.40; m_=(hi+lo)/2; c,s=math.cos(-le),math.sin(-le); rod.location=(x+m_*s,0,PV-dc+m_*c); rod.rotation_euler=(0,-le,0); rod.scale=(1,1,max(.05,hi-lo)); [rod.keyframe_insert(p_,frame=f) for p_ in('location','rotation_euler','scale')]
    # thread at the left cup's edge
    P=[]
    for f in TT:
        a_=np.array([XL-.655,0,ZG-.012-.14*sm(REL-7,REL,f)]) if f<REL+1 else np.array([XL-.655-1.0*(f-REL),0,ZG-.15-.25*(f-REL)]); a_=a_ if f<CUT else np.array([-30.,0,-5.]); P.append([a_,a_+[-.9,-.25,-.45],a_+[-6.,-1.7,-3.0]])
    K.tube('thread',np.array(P),.010,co,8)
    # the arm with a ring that pushes the new cup up; before that it is swung away behind its post
    yp=1.32; pst=K.cyl('gpost',.06,ZG-.25,(XL,yp,(ZG-.25)/2),st,bev=.01); K.cyl('gfoot',.42,.09,(XL,yp,.045),br,bev=.02,n=64); ar=[K.lathe('gring',[(.30+.03*math.cos(q_),.03*math.sin(q_)) for q_ in np.linspace(0,2*math.pi,17)],st,(0,0,0),64),K.cyl('garm',.03,yp-.30-.02,(0,0,0),st,bev=.006),K.cyl('gclamp',.12,.20,(0,0,0),br,bev=.02)]
    ar[0].data.transform(M.Translation((0,-yp,0))); ar[1].data.transform(M.Translation((0,-(yp-.30)/2,0))@M.Rotation(math.pi/2,4,'X'))
    for f in TT:
        q,dc,_,_=state('L',f); a0,b0,c0,d0=PR; zr=ZG-dc+float(np.interp(.30,cup(q if f<b0+4 else 0.)[2],cup(q if f<b0+4 else 0.)[3]))-.028; zr-=.62*sm(b0+4,d0,f)
        for o in ar: o.location=(XL,yp,zr if f>=CUT else 1.2); o.rotation_euler=(0,0,math.pi*.9 if f<CUT else 0); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
def faces(G_,shot): watch(G_,REL+4,True)
if __name__=='__main__': print('drop',round(-LO,2)); print([(f,)+tuple(round(x,2) for x in state('L',f)) for f in(38,40,41,43,46,50,54,56,60,66,80,100,152,166,178,190,196,206,240)]); A=math.pi*(.65*4)**2; print('cup area cm2',round(A,1),'most it can hold, N',round(A*1e-4*101000))
