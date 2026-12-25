"""Ep 97: a clear cup, half full, hangs on an arm. It swings, gets a push each time it passes the bottom, and with the third push goes right over the top, again and again. The water stays in. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; N=330; SLOW=5.; G=245.; ZC=3.05; RM=1.75; RC,HC,WC=.48,1.05,.035; LV=.50; BOT=RM+LV/2      # axle height; radius of the water's middle; cup radius, depth, wall; water depth; distance axle - cup floor (inside)
# energy that each push brings the cup to, in units of G*RM above the bottom
PUSH=[(.30,'swing'),(1.05,'swing'),(2.95,'over')]; REL=30; PHI0=math.radians(-24); ZONE=.50
def solve():
    a,w=PHI0,0.; m=math.tan(-PHI0); md=0.; O=[]; k=0; act=False; sub=80; dt=1/30/SLOW/sub; top=[]; mx=0.; low=9.; inz=False
    for f in range(-39,N+6):
        O.append((a,m,w))
        if f<REL: continue
        for _ in range(sub):
            c=(a+math.pi)%(2*math.pi)-math.pi; F=0.; z=abs(c)<ZONE
            if z and not inz: E0=.5*w*w*RM/G+1-math.cos(c); goal=PUSH[min(k,len(PUSH)-1)][0]; F0=max(0,goal-E0)/(2*ZONE)*G/RM*1.0; k+=1; act=k>0
            inz=z
            if z and act: F=F0*math.copysign(1,w)*math.sin(math.pi*(c*math.copysign(1,w)+ZONE)/(2*ZONE))*math.pi/2
            al=-G/RM*math.sin(a)+F; w+=al*dt; a+=w*dt
            xe=-G*math.sin(a)-RM*al; ze=G*math.cos(a)+RM*w*w; low=min(low,ze/G) if k>2 else low; q=1.84*max(ze,20.)/RC      # what the water feels, along and into the cup; its slosh rate squared
            tg=xe/max(ze,.05*G); md+=(q*(tg-m)-2*.22*math.sqrt(q)*md)*dt; m+=md*dt; mx=max(mx,abs(m))
    return O,mx,low
SO,MX,LOW=solve(); at=lambda f:SO[min(max(0,f+39),len(SO)-1)]
who=dict(Bob=('ep005:K',(-1.90,-1.9,0,-50),0),Luna=('ep009:U',(1.90,-1.95,0,-145),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.4),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G_):
    K=Kit(G_); K.park(); TT=range(K.F0,K.F0+K.T); wx=K.wood('dstand',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); wd=K.wood('postw',(.18,.09,.04),(.38,.21,.10),axis=2,rough=.45); st=K.mat('steel',(.70,.70,.72),rough=.14,metal=1); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); cl=K.mat('cupglass',(.985,.99,.99),rough=0,trans=1,ior=1.46); wa=K.mat('water',(.22,.62,.95),rough=0,trans=1,ior=1.333); rd=K.mat('redm',(.72,.03,.02),rough=.3,coat=.4)
    K.box('foot',(2.6,2.3,.16),(0,.75,.08),wx,.03); K.box('post',(.30,.30,ZC+.30),(0,1.05,(ZC+.30)/2+.14),wd,.03); K.cyl('axle',.07,1.75,(0,.22,ZC),st,(math.pi/2,0,0),.01); K.cyl('bush',.17,.12,(0,.85,ZC),br,(math.pi/2,0,0),.02)
    zb=-BOT; r=RC
    cup=K.lathe('cup',tight([(0,zb-WC),(r-.04,zb-WC),(r+WC-.01,zb-WC+.03),(r+WC,zb+.04),(r+WC,zb+HC-.02),(r+WC-.01,zb+HC),(r+.01,zb+HC),(r,zb+HC-.02),(r,zb+.05),(r-.05,zb),(0,zb)]),cl,(0,0,ZC),96); cup.visible_shadow=False
    parts=[cup]+[K.lathe('hoop',[(r+WC+.001,zb+HC-.16),(r+WC+.02,zb+HC-.155),(r+WC+.02,zb+HC-.045),(r+WC+.001,zb+HC-.04)],rd,(0,0,ZC),96)]
    for s in(-1,1):
        L=-(zb+HC-.10); b=K.box(f'arm{s}',(.075,.035,L),(0,0,ZC),st,.008); [setattr(v,'co',v.co+K.V((0,s*(r+WC+.03),-L/2))) for v in b.data.vertices]; parts.append(b)
    h=K.cyl('hub',.12,2*(r+WC)+.14,(0,0,ZC),br,bev=.015); h.data.transform(__import__('mathutils').Matrix.Rotation(math.pi/2,4,'X')); parts.append(h)
    na,nr=72,7; an=np.linspace(0,2*math.pi,na,endpoint=False); e=.004; rr=np.linspace(0,1,nr)[1:]; fr=[]
    for f in TT:
        a,m,w=at(f); m=max(-.95,min(.95,m)); V=[(0,0,zb-e)]+[(x*math.cos(t),x*math.sin(t),z) for x,z in((r-.055,zb-e),(r-.01,zb+.035),(r+e,zb+.055)) for t in an]
        for q in rr[::-1]: V+=[((r+e)*q*math.cos(t),(r+e)*q*math.sin(t),zb+LV+m*(r+e)*q*math.cos(t)+(.018*max(0,(q-.86)/.14)**2)) for t in an]
        V.append((0,0,zb+LV)); fr.append(np.array(V))
    k=3+len(rr); F=[(0,1+(j+1)%na,1+j) for j in range(na)]+[(1+i*na+j,1+i*na+(j+1)%na,1+(i+1)*na+(j+1)%na,1+(i+1)*na+j) for i in range(k-1) for j in range(na)]+[(1+(k-1)*na+j,1+(k-1)*na+(j+1)%na,1+k*na) for j in range(na)]
    o=K.mesh('water',fr[0],F,wa); K.anim(o,fr); o.visible_shadow=False; o.location=(0,0,ZC); parts.append(o)
    for f in TT:
        for o in parts: o.rotation_euler=(0,-at(f)[0],0); o.keyframe_insert('rotation_euler',frame=f)
def faces(G_,shot): watch(G_,140,True)
if __name__=='__main__':
    print('steepest water',round(math.degrees(math.atan(MX))),'deg; rises',round(MX*RC,2),'free',HC-LV,'; least push into the cup / g',round(LOW,2)); print([(f,round(math.degrees(at(f)[0])),round(math.degrees(math.atan(at(f)[1])))) for f in range(30,330,10)])
