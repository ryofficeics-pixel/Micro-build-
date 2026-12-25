"""Ep 86: a paper ramp with a red edge winds round a rod and its edge becomes a screw thread. Next to it a real screw turns; the nut cannot turn with it, so it climbs that ramp and carries an iron weight up. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; N=300; XR,RR=-.40,.24; BP,HP_=4*math.pi*RR,1.85; ZB=.24; WR=(18,112); XS=1.42; LEAD,RS,TD=.36,.26,.085; ZS0,ZS1=.20,3.05; TU=(122,268); TURNS=3.6; ZN0=.55      # rod; paper ramp: base (two turns) and height; screw: rise per turn, core radius, thread depth; turning; nut's start
turn=lambda f: TURNS*2*math.pi*sm(TU[0],TU[1],f)
wind=lambda f: BP*sm(WR[0],WR[1],f)
nut=lambda f: ZN0+LEAD*turn(f)/(2*math.pi)
who=dict(Bob=('ep005:K',(-1.95,-1.75,0,-45),0),Luna=('ep009:U',(2.95,-1.3,0,-150),0)); bn=((-1.2,-6.4,4.2),(0,-.2,1.6),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); wx=K.wood('dstand',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); wd=K.wood('rod',(.55,.36,.19),(.80,.60,.38),axis=2,rough=.5); st=K.mat('steel',(.74,.74,.76),rough=.17,metal=1); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); ir=K.mat('iron',(.045,.05,.06),rough=.42,coat=.25); pa=K.mat('paper',(.90,.89,.85),rough=.8); rd=K.mat('edge',(.80,.05,.03),rough=.5)
    K.box('board',(4.9,1.5,.12),(-.35,.10,.06),wx,.02); K.cyl('table1',.46,.08,(XR,0,.16),st,bev=.015)
    ro=[K.cyl('wrod',RR-.004,2.55,(XR,0,.20+1.275),wd,bev=.02),K.box('wkey',(.70,.10,.09),(XR,0,2.80),br,.02),K.cyl('wknob',.055,.26,(XR,0,2.95),wd,bev=.02)]; [setattr(v,'co',v.co+K.V((.29,0,0))) for v in ro[2].data.vertices]
    for f in TT:
        for o in ro: o.rotation_euler=(0,0,wind(f)/RR); o.keyframe_insert('rotation_euler',frame=f)
    # the paper ramp and its red edge
    ns,nz=150,8; s=np.linspace(0,BP,ns); h=HP_*(1-s/BP)+.004
    def lie(f,s,z,out=0.):
        w=wind(f); a=-math.pi/2+(w-s)/RR; r=RR+.003+.004*(BP-s)/BP*0+.005*s/(2*math.pi*RR)+out; on=s<w; return np.stack([XR+np.where(on,r*np.cos(a),-(s-w)),np.where(on,r*np.sin(a),-(RR+.003+.005*min(w,BP)/(2*math.pi*RR))-out),ZB+z],1)
    fr=[]; ed=[]
    for f in TT: fr.append(np.concatenate([lie(f,s,h*j/(nz-1)) for j in range(nz)])); ed.append(np.concatenate([lie(f,s,np.maximum(0,h-.05),.004),lie(f,s,h+.006,.004)]))
    o=K.mesh('ramp',fr[0],[(j*ns+i,j*ns+i+1,(j+1)*ns+i+1,(j+1)*ns+i) for j in range(nz-1) for i in range(ns-1)],pa); K.anim(o,fr); o=K.mesh('ramped',ed[0],[(i,i+1,ns+i+1,ns+i) for i in range(ns-1)],rd); K.anim(o,ed)
    # the screw: radius follows a rounded thread that climbs LEAD per turn (right-handed)
    na=60; zz=np.linspace(ZS0,ZS1,int((ZS1-ZS0)/LEAD*26)); a=np.linspace(0,2*math.pi,na,endpoint=False); Z,A=np.meshgrid(zz,a,indexing='ij'); u=((Z/LEAD-A/(2*math.pi))%1); t=np.abs(u-.5)*2; pr=np.clip((t-.30)/.30,0,1); pr=pr*pr*(3-2*pr); R=RS+TD*pr; R*=np.where(Z>ZS1-.06,1-.5*(Z-ZS1+.06)/.06*.3,1); V=np.stack([R*np.cos(A),R*np.sin(A),Z],-1).reshape(-1,3); m=len(zz)
    sc=K.mesh('screw',V,[(i*na+j,i*na+(j+1)%na,(i+1)*na+(j+1)%na,(i+1)*na+j) for i in range(m-1) for j in range(na)]+[tuple((m-1)*na+j for j in range(na))],st); sc.location=(XS,0,0); kn=[sc,K.box('crank',(1.05,.13,.10),(XS,0,ZS1+.05),br,.03),K.cyl('cknob',.075,.34,(XS,0,ZS1+.27),wd,bev=.03),K.cyl('ccap',.17,.16,(XS,0,ZS1+.06),br,bev=.02),K.cyl('table2',.48,.08,(XS,0,.16),st,bev=.015)]; [setattr(v,'co',v.co+K.V((.44,0,0))) for v in kn[2].data.vertices]; [setattr(v,'co',v.co+K.V((.18,0,0))) for v in kn[1].data.vertices]
    for f in TT:
        for o in kn: o.rotation_euler=(0,0,-turn(f)); o.keyframe_insert('rotation_euler',frame=f)
    ri=RS+TD+.004; nt=[(K.lathe('nut',tight([(RS+.01,0),(.50,0),(.52,.02),(.52,.24),(.50,.26),(RS+.01,.26)]),br,(0,0,0),6),0.),(K.lathe('weight',tight([(ri+.05,.262),(.86,.262),(.90,.30),(.90,.70),(.86,.74),(.60,.74),(.57,.70),(.46,.70),(.43,.74),(ri+.05,.74),(ri+.05,.262)]),ir,(0,0,0),96),0.),(K.box('stay',(.12,.62,.12),(0,0,0),br,.02),.13)]; K.cyl('guide',.045,3.0,(XS,.72,1.6),st)
    for f in TT:
        for o,d in nt: o.location=(XS,.42 if o.name.startswith('stay') else 0,nut(f)+d); o.keyframe_insert('location',frame=f)
def faces(G,shot): watch(G,WR[1]-10,True)
if __name__=='__main__': print('ramp angle',round(math.degrees(math.atan2(HP_,BP)),1),'screw angle',round(math.degrees(math.atan2(LEAD,2*math.pi*(RS+TD/2))),1),'rise',round(nut(300)-nut(0),2),'hand to load',round(2*math.pi*.62/LEAD,1))
