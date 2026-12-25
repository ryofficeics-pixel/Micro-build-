"""Ep 36: a Cartesian diver. A pencil presses the rubber lid of a full jar, the air in the diver shrinks, it sinks; let go, it rises. Motion solved, shown SLOW times slower. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); import props; from props import Kit,smooth as sm,glassware,liquid,watch
BOOKS=[]; DESK_Z=0.; TOP=0.; RJ,HJ=.98,3.1; LV=2.52; SLOW=1.6; P1,P2,P3=12,20,84; DP=7000.; DH=1.02      # press starts, is full, ends; pressure added (Pa); diver height
who=dict(Bob=('ep005:K',(1.95,-1.15,0,170),0),Luna=('ep009:U',(-1.95,-1.10,0,0),0)); bn=((-1.2,-6.4,4.2),(0,-.2,1.6),300)
SHOTS={s:dict(N=n,who=['Bob','Luna'],cast=who,bounce=bn) for s,n in(('H',130),('T',160))}
ZT=.14+LV-.03-DH; ZB=.14+.02      # diver's lowest point when floating at the top / resting on the floor
press=lambda shot,f:0. if shot=='H' else sm(P1,P2,f)*(1-sm(P3,P3+8,f))
def dive(n=230):
    """diver: 1.00 g, solid volume .55 ml + air V. Air follows Boyle's law with depth and the added pressure; drag and carried water included. z of its foot in units; V share"""
    m=1.00e-3; Vs=.55e-6; V0=.47e-6; z=ZT; w=0.; dt=1/30/SLOW/40; O=[]; A=5.0e-5
    for f in range(-39,n-39):
        O.append((z,v if f>-39 else 1.))
        for _ in range(40):
            d=(LV+.14-z-DH*.75)*.04; P=101325+DP*press('T',f)+9810*d; v=101325/P; a=(1000*(Vs+V0*v)*9.81-m*9.81-.5*1000*.9*A*w*abs(w))/(m*1.5); w+=a*dt; z+=w*dt/.04
            if z>ZT: z=ZT; w=min(0,w)
            if z<ZB: z=ZB; w=max(0,-.2*w)
    return np.array(O)
D_=dive()
def set_(G):
    K=Kit(G); shot=G['shot']; K.park(); wt=K.mat('water',(.80,.94,.98),rough=0,trans=1,ior=1.333); glassware(K,'jar',(0,0,0),RJ,HJ); liquid(K,'waterJ',(0,0,0),RJ,HJ,lambda f:LV,wt)
    rb=K.mat('balloon',(.62,.04,.05),rough=.28,coat=.4,sss=.2,sssr=(.4,.05,.04)); a=np.linspace(0,2*np.pi,72,endpoint=False); rs=[0,.10,.16,.24,.36,.52,.70,.86,.95,1.0]; Ro=RJ+.05; fr=[]
    for f in range(K.F0,K.F0+K.T):
        d=.20*press(shot,f); V=[]
        for r in rs: q=r*Ro; h=HJ+.015-(d if q<.12 else d*(1-math.log(max(q,.12)/.12)/math.log(Ro/.12))); V+=[(q*math.cos(t),q*math.sin(t),h) for t in a]
        for q,h in((Ro+.022,HJ-.01),(Ro+.026,HJ-.06),(Ro+.022,HJ-.13),(Ro+.028,HJ-.155),(Ro+.022,HJ-.18)): V+=[(q*math.cos(t)*(1+(.004*math.sin(9*t) if h<HJ-.1 else 0)),q*math.sin(t),h+(.018*math.sin(7*t+1) if h<HJ-.14 else 0)) for t in a]
        fr.append(np.array(V))
    n=len(rs)+5; o=K.mesh('membrane',fr[0],[(i*72+j,(i+1)*72+j,(i+1)*72+(j+1)%72,i*72+(j+1)%72) for i in range(n-1) for j in range(72)],rb); K.anim(o,fr); K.tube('bandring',[((Ro+.03)*math.cos(t),(Ro+.03)*math.sin(t),HJ-.09) for t in np.linspace(0,2*np.pi,80)],.028,K.mat('band',(.70,.52,.20),rough=.5),10)
    # diver: rubber bulb on a small glass tube, brass nut as weight; the water inside the tube climbs as the air shrinks
    bulb=K.mat('bulb',(.80,.10,.03),rough=.4,coat=.3); tg=K.mat('tubeglass',(.95,.98,.98),rough=0,trans=1,ior=1.47); br=K.mat('brass',(.78,.56,.20),rough=.25,metal=1); yl=K.mat('stripe',(.90,.72,.05),rough=.5)
    L=[K.lathe('diverbulb',[(0,DH),(.07,DH-.01),(.125,DH-.06),(.145,DH-.14),(.135,DH-.26),(.105,DH-.36),(.12,DH-.38),(.12,DH-.44),(.095,DH-.45)],bulb,(0,0,0),40),K.lathe('divertube',[(.092,DH-.44),(.092,.20),(.05,.06),(.036,.0),(.026,.0),(.040,.07),(.078,.21),(.078,DH-.44)],tg,(0,0,0),40),K.lathe('divernut',[(.095,.22),(.155,.22),(.165,.235),(.165,.335),(.155,.35),(.095,.35)],br,(0,0,0),6),K.lathe('diverstripe',[(.0935,.42),(.0955,.425),(.0955,.475),(.0935,.48)],yl,(0,0,0),40)]
    for q in L: q.visible_shadow=q.name!='divertube'
    ps=[K.lathe('pencilE',[(0,0),(.07,0),(.105,.03),(.11,.07),(.11,.22)],K.mat('rubber',(.62,.17,.16),rough=.8),(0,0,0),40),K.lathe('pencilF',[(.115,.20),(.12,.21),(.12,.27),(.112,.29),(.12,.31),(.12,.40),(.115,.41)],K.mat('ferrule',(.70,.66,.50),rough=.25,metal=1),(0,0,0),40),K.lathe('pencilB',[(.118,.40),(.118,14.)],K.mat('pencilbody',(.05,.20,.42),rough=.35,coat=.5),(0,0,0),6)]
    for f in range(K.F0,K.F0+K.T):
        z=D_[min(f+39,len(D_)-1),0] if shot=='T' else ZT-.012*(1+math.sin(f*.16))
        for q in L: q.location=(.012*math.sin(f*.09),.01*math.cos(f*.07),z); q.rotation_euler=(.02*math.sin(f*.11),.025*math.sin(f*.083),f*.004); q.keyframe_insert('location',frame=f); q.keyframe_insert('rotation_euler',frame=f)
        gap=40. if shot=='H' else 1.2*(1-sm(-24,P1,f))**2+1.2*sm(P3+8,P3+30,f)**2; h=HJ+.018-.20*press(shot,f)+gap
        for q in ps: q.location=(0,0,h); q.keyframe_insert('location',frame=f)
def faces(G,shot): watch(G,44,shot=='T')
if __name__=='__main__': print([(f,D_[f+39].round(3).tolist()) for f in(12,24,40,60,80,100,120,150)],'top',ZT,'floor',ZB)
