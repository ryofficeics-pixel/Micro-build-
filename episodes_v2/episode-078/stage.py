"""Ep 78: two equal magnets dropped down two equal glass tubes. One tube wears copper rings. Copper is not magnetic, yet the magnet in it sinks as if through honey: its own motion drives currents round the rings, and they push back. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,clips,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; N=270; REL=50; DX=1.02; Z0,Z1=.72,5.0; RT,WT=.185,.028; RM,HM=.128,.26; ZF=.10+HM/2; ZH=Z1+.10+HM/2      # tubes; glass bore and wall; magnet; rest and start heights
NR=13; HR=.235; RC,WC=.215,.20; ZR=np.linspace(Z0+.22,Z1-.22,NR)      # copper rings
MASS=math.pi*(RM*.04)**2*HM*.04*7500; MOM=1.03e6*math.pi*(RM*.04)**2*HM*.04; SIG=5.8e7; G=9.81/.04
def drag(z):      # N s/m: flux change through each slice of copper, times the current it drives
    s=(ZR[:,None]+np.linspace(-HR/2,HR/2,9)[None]).ravel(); d=((s-z)*.04)[:,None]; a=((RC+WC*(np.arange(8)+.5)/8)*.04)[None]; dP=4e-7*math.pi*MOM*a**2/2*3*d/(a**2+d*d)**2.5; return float(np.sum(dP**2/(2*math.pi*a))*SIG*(WC*.04/8)*(HR*.04/9))
def solve(cu,sub=600):
    z,v,O=ZH,0.,[]; dt=1/30/sub; n=0
    for f in range(-39,N+6):
        O.append(z)
        if f<REL: continue
        k=drag(z) if cu else 0.
        for q in range(sub):
            if cu and q%60==0: k=drag(z)
            v+=(-G-k/MASS*v)*dt; z+=v*dt
            if z<ZF: z=ZF; v=-v*.22 if v<-12 else 0.
    return O
SC,SF=solve(1),solve(0); LAND=[next(f-39 for f,z in enumerate(s) if z<=ZF+.02) for s in(SF,SC)]
who=dict(Bob=('ep005:K',(-2.35,-1.9,0,-50),0),Luna=('ep009:U',(2.35,-1.9,0,-145),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.6),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G_):
    K=Kit(G_); K.park(); TT=range(K.F0,K.F0+K.T); gl=K.mat('tube',(.97,.985,.98),rough=0,trans=1,ior=1.47); cu=K.mat('copper',(.86,.38,.20),rough=.16,metal=1); mg=K.mat('nickel',(.78,.77,.75),rough=.10,metal=1); rd=K.mat('band',(.80,.03,.02),rough=.35,coat=.3); wd=K.wood('stand',(.45,.27,.13),(.70,.48,.27),axis=2,rough=.5); wx=K.wood('dstand',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); fe=K.mat('felt',(.04,.16,.10),rough=.95)
    K.box('base',(3.5,1.15,.08),(0,.12,.04),wx,.02); K.box('pole',(.17,.17,Z1-.1),(0,.45,(Z1-.1)/2+.08),wd,.02)
    for zz,nm in((Z0+.045,'lo'),(Z1-.045,'hi')):
        K.box('arm'+nm,(2*DX+.10,.13,.11),(0,.45,zz),wx,.02)
        for s in(-1,1): K.box(f'fore{nm}{s}',(.13,.20,.11),(s*DX,.45-.13,zz),wx,.015); K.lathe(f'collar{nm}{s}',[(RT+WT+.002,-.055),(RT+WT+.07,-.055),(RT+WT+.07,.055),(RT+WT+.002,.055),(RT+WT+.002,-.055)],K.mat('brass',(.80,.56,.20),rough=.24,metal=1),(s*DX,0,zz),48)
    for s,SO in((-1,SF),(1,SC)):
        x=s*DX; K.lathe(f'glass{s}',[(RT,Z0),(RT+WT,Z0),(RT+WT,Z1),(RT+WT*.5,Z1+.012),(RT,Z1),(RT,Z0)],gl,(x,0,0),64).visible_shadow=False; K.cyl(f'pad{s}',.36,.02,(x,0,.09),fe)
        if s>0:
            for i,z in enumerate(ZR): K.lathe(f'ring{i}',tight([(RC,-HR/2),(RC+WC-.012,-HR/2),(RC+WC,-HR/2+.012),(RC+WC,HR/2-.012),(RC+WC-.012,HR/2),(RC,HR/2),(RC,-HR/2)]),cu,(x,0,z),72)
        o=K.lathe(f'mag{s}',tight([(0,-HM/2),(RM-.012,-HM/2),(RM,-HM/2+.012),(RM,HM/2-.012),(RM-.012,HM/2),(0,HM/2)]),mg,(0,0,0),48); b=K.lathe(f'mark{s}',[(RM+.001,-.045),(RM+.004,-.04),(RM+.004,.04),(RM+.001,.045)],rd,(0,0,0),48)
        for f in TT:
            z=SO[min(max(0,f+39),len(SO)-1)]
            for q in(o,b): q.location=(x,0,z); q.keyframe_insert('location',frame=f)
        clips(K,f'tw{s}',(x,0,ZH),6.7,REL,RM)
def faces(G_,shot): watch(G_,REL+4,True)
if __name__=='__main__':
    print('mass %.1f g moment %.2f'%(MASS*1000,MOM),'land',LAND,'drag mid',round(drag(3.0),2),round(drag(3.14),2),'speed cm/s',round((SC[139]-SC[169])*4,1)); print([(f,round(SC[f+39],2),round(SF[f+39],2)) for f in range(48,265,18)])
