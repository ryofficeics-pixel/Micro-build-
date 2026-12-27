"""Ep 57: two eggs lie in two half-full glasses. The left one gets plain water, the right one very salty water. Only the right egg is lifted. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,glassware,liquid,Pour
BOOKS=[]; DESK_Z=0.; TOP=0.; SLOW=1.5; RG,HG=1.16,4.15; XL,XR=-1.35,1.35; B0,ADD=1.75,1.75; F1,F2=26,150; EA,EB=.70,.535; N=260; FLR=.14      # glass, first depth, water added, pour, egg half length and half width
who=dict(Bob=('ep005:K',(-2.45,-1.75,0,-50),0),Luna=('ep009:U',(2.60,-1.75,0,-145),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
PO=Pour(12.8,SLOW,F1,F2,ADD,rs=.085); VE=4/3*math.pi*EA*EB*EB*64; DE=1.083; DS=1.20      # egg volume cm3, density; brine
def dens(f): a=PO.level(f); A=math.pi*(RG-.04)**2*64; v0=A*B0-VE; return (v0+A*a*DS)/(v0+A*a)
def solve(n=N+45,sub=40):
    z=FLR*4+EB*4; v=0.; dt=1/30/SLOW/sub; O=[]; m=DE*VE
    for f in range(-39,n-39):
        top=(FLR+B0+PO.level(f))*4; rh=dens(f) if f>F1 else 1.; O.append((z/4,rh))
        for _ in range(sub):
            up=top-z; hh=(EB+.13*sm(0,1.2,z/4-FLR-EB))*4; s=min(1,max(0,(up+hh)/(2*hh))); s=s*s*(3-2*s); F=(rh*s*VE-m)*981-.5*rh*.55*math.pi*EA*EB*16*v*abs(v)*max(s,.1)-90*v; v+=F/(m+.6*rh*VE*s)*dt; z+=v*dt
            if z<(FLR+EB)*4+.02: z=(FLR+EB)*4+.02; v=max(0,-.1*v)
    return np.array(O)
SO=solve(); LIFT=int(np.argmax(SO[:,0]>SO[0,0]+.06))-39
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); wt=K.mat('water',(.86,.96,.985),rough=0,trans=1,ior=1.333); sh=K.mat('eggshell',(.80,.52,.34),rough=.55,sss=.12,sssr=(.3,.12,.06),noise=(26.,(.74,.46,.29),4.)); sa=K.mat('salt',(.94,.94,.94),rough=.6); ds=K.mat('dish',(.05,.20,.38),rough=.2,coat=.7)
    q=np.linspace(0,math.pi,64); P=[(EB*math.sin(t)*(1+.16*math.cos(t)*-1*.9),-EA*math.cos(t)) for t in q]
    for i,x in enumerate((XL,XR)):
        gl=glassware(K,f'glass{i}',(x,0,0),RG,HG); liquid(K,f'water{i}',(x,0,0),RG,HG,lambda f:B0+PO.level(f),wt,wave=PO.wave); PO.stream(K,f'stream{i}',wt,z0=FLR+B0-.02,at=(x,.72)); e=K.lathe(f'egg{i}',P,sh,(0,0,0),80); e.rotation_mode='XYZ'
        for f in TT:
            k=min(f+39,len(SO)-1); z=SO[k,0] if i else SO[0,0]; u=sm(0,1.2,z-SO[0,0]); j=PO.wave(max(f,1),0,0)/.016*sm(F1,F1+20,f)*(1-sm(F2+10,F2+60,f)); e.location=(x+.02*j*(0 if i else 1)+.05*u*math.sin(f*.045),-.12,z); e.rotation_euler=(.25*u,math.radians(90-62*u)+.02*j,(.35 if i else 2.5)+.5*u); e.keyframe_insert('location',frame=f); e.keyframe_insert('rotation_euler',frame=f)
    # a dish of salt by the right glass
    dx,dy=0.05,-1.75; K.lathe('dish',[(0,.05),(.30,.05),(.34,0),(.40,0),(.42,.05),(.62,.24),(.66,.27),(.62,.28),(.40,.10),(0,.09)],ds,(dx,dy,0),72); rn=np.random.default_rng(3); n=1500; r=.52*np.sqrt(rn.uniform(0,1,n)); a=rn.uniform(0,6.283,n); h=.09+.34*np.exp(-(r/.26)**2)*rn.uniform(.88,1.0,n); h=np.maximum(h,.115+.82*np.clip(r-.40,0,1)); C=np.array([(sx,sy,sz) for sx in(-1,1) for sy in(-1,1) for sz in(-1,1)])*.011; FB=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]; V=[];
    for i in range(n): t=rn.uniform(0,3.1); c,s=math.cos(t),math.sin(t); V.append(np.c_[C[:,0]*c-C[:,1]*s,C[:,0]*s+C[:,1]*c,C[:,2]]+[dx+r[i]*math.cos(a[i]),dy+r[i]*math.sin(a[i]),h[i]])
    K.mesh('saltgrains',np.concatenate(V),[tuple(v+8*i for v in f) for i in range(n) for f in FB],sa,False); K.lathe('saltheap',[(.415,.09)]+[(x,.08+.335*math.exp(-(x/.26)**2)) for x in np.linspace(.40,.001,24)],sa,(dx,dy,0),64)
def faces(G,shot): watch(G,LIFT+6,True)
if __name__=='__main__':
    print('stream lands',round(PO.ta),round(PO.tb),'lifts at',LIFT)
    for f in range(20,260,14): print(f,'egg',SO[f+39].round(3),'surface',round(FLR+B0+PO.level(f),2))
