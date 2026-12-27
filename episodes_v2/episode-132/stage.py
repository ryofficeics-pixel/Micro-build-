"""Ep 132: a heavy weight and a tiny bead on one rope over a round post. Half a turn: the weight falls and yanks the bead up. Three more turns: the same bead holds it. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch
BOOKS=[]; DESK_Z=0.; TOP=0.; N=430; REL=150; SLOW=2.2; G_=245.; MU=.30; R=.26; RR=.030; ZB=2.72; XB=1.38; ZH=1.80; ZN=1.22; RN=.15; ZT=ZB-math.sqrt((R+RN)**2-(R+RR)**2); HR,HH=.36,.66; RATIO=230.; PITCH=.085      # friction, post radius, rope radius, post height, centers of the two posts, start height of weight and bead (centers), height where the bead jams under the post, weight size; weight : bead
grip=lambda turns:math.exp(MU*2*math.pi*turns)
acc=G_*(RATIO-grip(.5))/(RATIO+grip(.5))/(30*SLOW)**2; UP=ZT-ZN; TF=math.sqrt(2*UP/acc); JAM=REL+TF
def drop(f):
    """how far the left rope has run; the bead jams under the post, the rope gives a little and swings back"""
    t=f-REL
    if t<=0: return 0.
    if t<TF: return .5*acc*t*t
    q=t-TF; return UP+.045*math.exp(-q/9)*math.sin(q*.75)
who=dict(Bob=('ep005:K',(-3.05,-1.75,0,-50),0),Luna=('ep009:U',(3.05,-1.75,0,-145),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def rope(x,turns,s,y0=-.20):
    """points from the weight, up the left side, round the post, down the right side to the bead"""
    a=np.linspace(math.pi,math.pi-2*math.pi*turns,int(20*2*turns)+1); y=y0+PITCH*np.clip((math.pi-a)/(2*math.pi)-.0,0,None)*(1 if turns>1 else 0); r=R+RR
    zh=ZH-s+HH/2+.10; zn=ZN+s+RN-.01; P=[(x-r,y0,zh+(ZB-zh)*u) for u in np.linspace(0,1,8)[:-1]]+[(x+r*math.cos(q),yy,ZB+r*math.sin(q)) for q,yy in zip(a,y)]+[(x+r,y[-1],ZB+(zn-ZB)*u) for u in np.linspace(0,1,8)[1:]]
    return np.array(P),y[-1]
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); wd=K.wood('stand',(.40,.22,.10),(.62,.40,.21),axis=0,rough=.5); wz=K.wood('postw',(.40,.22,.10),(.62,.40,.21),axis=2,rough=.5); wy=K.wood('roundp',(.55,.34,.17),(.78,.56,.32),axis=1,rough=.45); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); st=K.mat('steel',(.62,.63,.66),rough=.25,metal=1); rp=[K.mat('ropea',(.72,.10,.05),rough=.75),K.mat('ropeb',(.04,.22,.60),rough=.75)]; q=(math.pi/2,0,0)
    K.box('base',(4.75,1.9,.12),(0,.15,.06),wd,.03)
    for i,(x,tu) in enumerate(((-XB,.5),(XB,3.5))):
        K.box(f'post{i}',(.30,.24,ZB+.30),(x,.62,.12+(ZB+.30)/2),wz,.03); K.cyl(f'round{i}',R,1.12,(x,0-.02,ZB),wy,q,.03,96); K.cyl(f'rim{i}',R+.05,.05,(x,-.56,ZB),br,q,.012,96)
        A=[rope(x,tu,drop(f) if i==0 else 0.) for f in TT]; K.tube(f'rope{i}',np.array([a[0] for a in A]),RR,rp[i],10); yn=A[0][1]; r=R+RR
        h=[K.cyl(f'heavy{i}',HR,HH,(0,0,0),br,bev=.03,n=96),K.cyl(f'neck{i}',.07,.12,(0,0,0),br,bev=.015,n=40)]; nt=K.lathe(f'bead{i}',[(RN*math.sin(v),-RN*math.cos(v)) for v in np.linspace(0,math.pi,48)],K.mat('beadm',(.88,.56,.03),rough=.3,coat=.5),(0,0,0),64); ey=K.lathe(f'knot{i}',[(.05*math.sin(v),-.05*math.cos(v)) for v in np.linspace(0,math.pi,20)],rp[i],(0,0,0),24)
        # movable support under the heavy weight
        zs=ZH-HH/2; sp=[K.box(f'plate{i}',(.68,.52,.05),(0,0,0),wd,.012),K.box(f'leg{i}',(.12,.12,zs-.05-.12),(0,0,0),wz,.015),K.box(f'shoe{i}',(.40,.46,.07),(0,0,0),wd,.015)]
        for f in TT:
            s=drop(f) if i==0 else 0.; sw=0 if i==0 else .010*math.sin((f-REL)*.16)*math.exp(-(f-REL)/70) if f>REL else 0
            for o,z in zip(h,(ZH,ZH+HH/2+.05)): o.location=(x-r+sw,-.20,z-s); o.keyframe_insert('location',frame=f)
            for o,dz in((nt,0.),(ey,-RN-.01)): o.location=(x+r,yn,ZN+s+dz); o.keyframe_insert('location',frame=f)
            d=1.02*sm(REL-9,REL+1,f)+1.0*0
            for o,z in zip(sp,(zs-.026,.12+(zs-.17)/2,.155)): o.location=(x-r-d,-.20,z); o.keyframe_insert('location',frame=f)
def faces(G,shot): watch(G,REL+40,True)
if __name__=='__main__':
    print('half a turn holds',round(grip(.5),2),'x; one turn',round(grip(1),2),'x; 3.5 turns',round(grip(3.5)),'x; needed',RATIO); print('bead jams at frame',round(JAM,1),'weight falls',round(UP*40),'mm, ends',round(ZH-UP-HH/2-.12,2),'above the base; turns needed',round(math.log(RATIO)/MU/2/math.pi,2))
