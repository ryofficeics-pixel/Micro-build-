"""Ep 161: lamp light on a small solar panel runs a motor with a fan; a card over the panel stops it. Units: 1 = 4 cm; z 0 = desk."""
import sys,os,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,lampstand,curve
BOOKS=[]; DESK_Z=0.; TOP=0.; N=580; REL=162; CV=368; UN=466; F0=-60; TAU=15.; VM=27.; PX,PZ=-1.12,.98; TILT=math.radians(42); FX_,FZ=1.32,1.62
lamp=lambda f:sm(REL-1,REL+1,f); cover=lambda f:sm(CV,CV+16,f)*(1-sm(UN,UN+14,f)); light=lambda f:lamp(f)*(1-.985*sm(.45,.95,cover(f)))
W_=[0.]; A_=[0.]
for f in range(F0+1,N+80): W_.append(W_[-1]+(VM*light(f)-W_[-1])/TAU); A_.append(A_[-1]+(W_[-1] if W_[-1]>.35 else 0.))
def ang(f): return math.radians(A_[f-F0]+20)
who=dict(Bob=('ep005:K',(-2.65,-1.75,0,-30),0),Luna=('ep009:U',(2.65,-1.65,0,-150),0)); bn=((-1.2,-6.4,5.2),(0,-.2,1.6),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G):
    K=Kit(G); K.park(); wd=K.wood('base',(.30,.16,.07),(.50,.31,.15),axis=0,rough=.45); wz=K.wood('postw',(.30,.16,.07),(.50,.31,.15),axis=2,rough=.45); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); bk=K.mat('dark',(.03,.03,.035),rough=.4,coat=.3); al=K.mat('alu',(.75,.76,.78),rough=.25,metal=1); cell=K.mat('cell',(.012,.03,.13),rough=.18,coat=1.,noise=(9,(.02,.06,.24),4)); sv=K.mat('silver',(.80,.82,.85),rough=.3,metal=1); wh=K.mat('blade',(.85,.50,.06),rough=.4,coat=.4); cardm=K.mat('cardm',(.84,.82,.76),rough=.8)
    K.box('slab',(5.2,1.7,.112),(.05,.10,.056),wd,.03)
    # panel: frame, 4 x 3 cells with thin silver fingers
    R=np.array([[1,0,0],[0,math.cos(TILT),-math.sin(TILT)],[0,math.sin(TILT),math.cos(TILT)]]); C=np.array([PX,-.05,PZ]); rx=(TILT,0,0); pt=lambda x,y,z:tuple(C+R@np.array([x,y,z]))
    K.box('panel',(2.02,1.52,.08),pt(0,0,0),al,.02,rx); K.box('back',(1.92,1.42,.02),pt(0,0,.045),K.mat('sheetw',(.65,.68,.72),rough=.5),0,rx)
    for i in range(4):
        for j in range(3): K.box(f'cell{i}{j}',(.445,.445,.012),pt((i-1.5)*.475,(j-1)*.468,.060),cell,.008,rx,2)
    V=[];F=[]
    for i in range(4):
        for j in range(3):
            for q in range(5):
                cx,cy=(i-1.5)*.475,(j-1)*.468-.17+.085*q; b=len(V); V+=[pt(cx+a,cy+c,.068) for a,c in((-.21,-.004),(.21,-.004),(.21,.004),(-.21,.004))]; F.append((b,b+1,b+2,b+3))
            for q in(-.10,.10): cx,cy=(i-1.5)*.475+q,(j-1)*.468; b=len(V); V+=[pt(cx+a,cy+c,.0695) for a,c in((-.010,-.215),(.010,-.215),(.010,.215),(-.010,.215))]; F.append((b,b+1,b+2,b+3))
    K.mesh('fingers',V,F,sv,False)
    for s in(-1,1): K.box(f'leg{s}',(.12,.12,1.30),(PX+s*.80,.50,.72),wz,.02); K.box(f'toe{s}',(.12,.16,.30),(PX+s*.80,-.52,.23),wz,.02)
    # motor on a post, fan with three blades
    K.box('mpost',(.26,.26,FZ-.30),(FX_,.30,(FZ-.30)/2+.10),wz,.02); K.cyl('motor',.30,.66,(FX_,.22,FZ),al,(math.pi/2,0,0),.04,48); K.cyl('shaft',.035,.30,(FX_,-.22,FZ),br,(math.pi/2,0,0),.008,20)
    V=[];F=[]; nr,nw=14,7
    for b in range(3):
        a=2*math.pi*b/3; e=np.array([math.sin(a),0,math.cos(a)]); s=np.array([math.cos(a),0,-math.sin(a)]); o=len(V)
        for i in range(nr):
            u=i/(nr-1); r=.08+.86*u; w=.13+.17*math.sin(math.pi*min(1,.18+.80*u)); w*=math.sqrt(max(0,1-max(0,(u-.86)/.14)**2*.8)); tw=math.radians(48-26*u)
            for j in range(nw): v=(j/(nw-1)-.5)*2; V.append(e*r+s*(v*w*math.cos(tw))+np.array([0,v*w*math.sin(tw)+.03*(1-v*v),0]))
        F+=[(o+i*nw+j,o+i*nw+j+1,o+(i+1)*nw+j+1,o+(i+1)*nw+j) for i in range(nr-1) for j in range(nw-1)]
    fan=K.mesh('fan',V,F,wh,True,(FX_,-.36,FZ)); fan.modifiers.new('s','SOLIDIFY').thickness=.018; K.key(fan,lambda f:((FX_,-.36,FZ),(0,ang(f),0))); K.lathe('hub',[(0,-.16),(.06,-.15),(.11,-.10),(.13,0),(.13,.12),(0,.12)],br,(FX_,-.36,FZ),40,(-math.pi/2,0,0))
    # wires
    for i,(m,dx) in enumerate(((K.mat('wred',(.62,.03,.02),rough=.45),.10),(K.mat('wblk',(.02,.02,.025),rough=.45),-.10))):
        p0=np.array(pt(.96,.35+dx*2.2,-.02)); P=curve([p0,p0+[.16,.02,-.18],[PX+1.36,.15+dx,.32],[.50,-.18+dx*1.6,.125],[.86,-.05+dx*1.6,.125],[1.05+dx*.4,.34,.55],[FX_-.20+dx*.6,.52,FZ-.32],[FX_+dx*.8,.545,FZ-.06]],160); K.tube(f'wire{i}',P,.026,m)
    lampstand(K,(PX,-.72,3.15),(PX,-.05,PZ),lambda f:230.*lamp(f),1.15,wz,wd)
    # the card, on a stick, comes from the left
    z=2.12; h=[K.box('card',(1.95,1.62,.03),(0,0,0),cardm,.006),K.cyl('stick',.045,2.6,(0,0,0),wd,(0,math.pi/2,0),.01,24)]
    for o,dx,dz,r in((h[0],0,0,(0,0,0)),(h[1],-2.0,-.062,(0,math.pi/2,0))): K.key(o,lambda f,dx=dx,dz=dz,r=r:((PX+dx-4.6*(1-cover(f)),-.28,z+dz),r))
def faces(G,shot): watch(G,REL+10,True)
if __name__=='__main__': print([(f,round(W_[f-F0],1),round(light(f),2)) for f in(150,170,190,236,300,368,384,400,430,465,480,510)])
