"""Ep 157: a clear tube with a magnet inside rocks on a stand; the magnet slides through a copper coil and a street lamp flashes at every pass. Units: 1 = 4 cm; z 0 = desk."""
import sys,os,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch
BOOKS=[]; DESK_Z=0.; TOP=0.; N=470; REL=108; SLOW=4.; XT,ZT=-.75,2.35; HL=1.75; HM=.38; RT=.36; RM=.26; LX,LY,LZ=2.55,.1,2.55; FAST=262      # rocking starts; slow motion; pivot; half length of the tube and magnet; radii; lamp; from here on it rocks faster
END=HL-.10-HM
def rock():
    """tilt angle per frame: rest leaning left, then flips; quicker and steeper from FAST on"""
    t=[-20.]*(N+60); cur=-20.; f=REL
    while f<N+20:
        fast=f>=FAST-10; P=46 if fast else 72; T=13 if fast else 20; new=(30. if fast else 20.)*(1 if cur<0 else -1)
        for i in range(f,min(len(t),f+P)): t[i]=cur+(new-cur)*sm(0,T,i-f)
        cur=new; f+=P
    return np.radians(np.array(t))
TILT=rock()
def slide():
    """magnet along the tube: gravity along the slope, a little friction, soft bumpers, drag from its own current"""
    g=245/(30*SLOW)**2; s=-END; v=0.; S=[]; E=[]; h=.05
    for f in range(N+59):
        for i in range(20):
            a=TILT[f]+(TILT[f+1]-TILT[f])*i*h; b=.55; dp=-3*s/b**2*(1+(s/b)**2)**-2.5; e=dp*v; ac=g*math.sin(a)-.06*g*math.tanh(v/.004)-.010*dp*e; v+=ac*h; s+=v*h
            if abs(s)>END: s=math.copysign(END,s); v=-.22*v if abs(v)>.01 else 0.
        S.append(s); E.append(e)
    return np.array(S),np.array(E)
SL,EM=slide(); EM=EM/np.abs(EM[REL:FAST-12]).max()
_g=np.zeros(len(EM)); 
for i in range(1,len(EM)): _g[i]=max(min(2.,max(0.,abs(EM[i])-.12)/.88),_g[i-1]*.82)      # the lamp needs a least push and fades quickly
GLOW=_g; at=lambda A,f:float(A[min(max(int(round(f)),0),len(A)-1)])
who=dict(Bob=('ep005:K',(-2.75,-1.75,0,-30),0),Luna=('ep009:U',(1.35,-1.35,0,-35),0)); bn=((-1.2,-6.4,5.2),(0,-.2,1.8),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G):
    K=Kit(G); K.park(); bpy=K.bpy; TT=range(K.F0,K.F0+K.T); hx=(0,math.pi/2,0); wd=K.wood('base',(.36,.20,.09),(.58,.37,.19),axis=0,rough=.5); wz=K.wood('postw',(.36,.20,.09),(.58,.37,.19),axis=2,rough=.5); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); st=K.mat('steel',(.66,.67,.69),rough=.2,metal=1); bk=K.mat('dark',(.03,.03,.035),rough=.5); gl=K.mat('acryl',(.92,.96,1.),rough=.04,alpha=.06); cu=K.mat('copper',(.86,.36,.14),rough=.28,metal=1); re=K.mat('redm',(.80,.05,.04),rough=.3,coat=.4); bl=K.mat('bluem',(.05,.16,.70),rough=.3,coat=.4); rb=K.mat('rubber',(.10,.10,.11),rough=.7)
    tl=lambda f:at(TILT,f)
    def ride(o,s=0.,lift=0.): K.key(o,lambda f:((XT+s*math.cos(tl(f)),0,ZT-s*math.sin(tl(f))),(0,math.pi/2+tl(f),0)))
    o=K.lathe('tube',[(RT,-HL),(RT,HL),(RT-.03,HL),(RT-.03,-HL),(RT,-HL)],gl,(0,0,0),72); o.visible_shadow=False; ride(o)
    for i,z in enumerate((-HL,HL)): o=K.lathe(f'cap{i}',[(0,-.10),(RT+.02,-.10),(RT+.06,-.06),(RT+.06,.06),(RT+.02,.10),(0,.10)],br,(0,0,0),64); ride(o,z)
    # coil: many turns of copper between two flanges
    n=15; pr=[(RT+.012,-.34)]
    for k in range(n): z=-.32+.64*(k+.5)/n; pr+=[(RT+.10,z-.019),(RT+.122,z),(RT+.10,z+.019)]
    o=K.lathe('coil',pr+[(RT+.012,.34),(RT+.012,-.34)],cu,(0,0,0),96); ride(o)
    for i,z in enumerate((-.37,.37)): o=K.lathe(f'flange{i}',[(RT+.01,-.03),(RT+.19,-.03),(RT+.20,0),(RT+.19,.03),(RT+.01,.03),(RT+.01,-.03)],rb,(0,0,0),72); ride(o,z)
    # magnet: red half, blue half
    o=K.lathe('magnet',[(0,-HM),(RM-.03,-HM),(RM,-HM+.03),(RM,0),(RM,HM-.03),(RM-.03,HM),(0,HM)],re,(0,0,0),64); o.data.materials.append(bl)
    for p in o.data.polygons: p.material_index=1 if p.center.z>0 else 0
    K.key(o,lambda f:((lambda s,a:((XT+s*math.cos(a)-(RT-.03-RM)*math.sin(a)*.0,0,ZT-s*math.sin(a)-(RT-.035-RM)*math.cos(a)),(0,math.pi/2+a,0)))(at(SL,f),tl(f))))
    # stand: two posts, a fork that rocks, a drive wheel
    K.box('foot',(1.5,1.9,.14),(XT,0,.07),wd,.03)
    for i,y in enumerate((.72,)): K.box(f'post{i}',(.22,.12,ZT+.15),(XT,y,(ZT+.15)/2+.10),wz,.03); K.cyl(f'pin{i}',.07,.26,(XT,y*.92,ZT),st,(math.pi/2,0,0),.01,32)
    o=K.lathe('yoke',[(RT+.21,-.13),(RT+.27,-.13),(RT+.27,.13),(RT+.21,.13),(RT+.21,-.13)],br,(0,0,0),72); ride(o)
    # street lamp with wires from the coil
    K.lathe('lfoot',[(0,0),(.42,0),(.42,.07),(.30,.12),(.12,.18),(.07,.30),(0,.30)],bk,(LX,LY,0),48); K.cyl('lpost',.055,LZ-.45,(LX,LY,(LZ-.45)/2+.18),bk,None,.01,32); K.lathe('lcup',[(0,-.34),(.09,-.34),(.17,-.26),(.19,-.21),(0,-.21)],br,(LX,LY,LZ),48); K.lathe('lhat',[(0,.42),(.05,.40),(.10,.32),(.40,.20),(.40,.17),(.10,.24),(0,.24)],bk,(LX,LY,LZ),64)
    m=K.mat('globe',(1.,.93,.80),rough=.35,emit=((1.,.72,.36),1.)); o=K.lathe('globeb',[(.10,-.22),(.20,-.16),(.27,-.04),(.27,.08),(.20,.20),(.10,.24)],m,(LX,LY,LZ),64); o.visible_shadow=False; es=next(q for q in m.node_tree.nodes if q.type=='BSDF_PRINCIPLED').inputs['Emission Strength']; ld=bpy.data.lights.new('lamp','POINT'); ld.color=(1.,.70,.38); ld.shadow_soft_size=.22; lo=bpy.data.objects.new('lamp',ld); K.col.objects.link(lo); lo.location=(LX,LY,LZ)
    for f in TT: q=at(GLOW,f); es.default_value=.05+22*q; es.keyframe_insert('default_value',frame=f); ld.energy=3200*q; ld.keyframe_insert('energy',frame=f)
    for i,(c,y) in enumerate(((re,-.10),(bk,.10))):
        P=[(XT+.18*(i*2-1),.62,ZT-.30),(XT+.4,.95,1.2),(XT+.9,1.05+y,.05),(XT+2.0,.75+y,.035),(LX-.55,LY+.35+y,.035),(LX-.10,LY+.12+y*.4,.24),(LX-.06,LY+.05+y*.5,1.2),(LX-.07,LY+y*.5,LZ-.30)]; from props import curve; K.tube(f'wire{i}',curve(P,120),.022,c,8); K.tube(f'lead{i}',[(XT+.30*(i*2-1),.30,ZT-.40),(XT+.24*(i*2-1),.52,ZT-.40),(XT+.18*(i*2-1),.62,ZT-.30)],.022,c,8)
def faces(G,shot): watch(G,REL,True)
if __name__=='__main__':
    pk=[(f,round(GLOW[f],2)) for f in range(REL,N) if GLOW[f]>.25 and GLOW[f]>=GLOW[f-1] and GLOW[f]>GLOW[f+1]]; print('flashes',pk); print([(f,round(SL[f],2),round(math.degrees(TILT[f]))) for f in range(100,470,15)])
