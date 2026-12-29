"""Ep 183: light mill: four vanes, black on one side and silver on the other, in a glass ball with little air; in lamp light the black sides move away from the light. Units: 1 = 4 cm; z 0 = desk."""
import sys,os,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,torch
BOOKS=[]; DESK_Z=0.; TOP=0.; N=580; REL=156; F0=-60; TAU=26.; VM=10.5; RG,ZG=1.22,2.12; W_=[0.]; A_=[20.]
light=lambda f:sm(REL-1,REL+1,f)
for f in range(F0+1,N+80): W_.append(W_[-1]+(VM*light(f)-W_[-1])/TAU); A_.append(A_[-1]+W_[-1])
def ang(f): return math.radians(A_[f-F0]+.8*math.sin(.05*f)*(1-light(f)))
who=dict(Bob=('ep005:K',(-1.75,-1.80,0,-25),0),Luna=('ep009:U',(2.35,-1.65,0,-150),0)); bn=((-1.2,-6.4,5.2),(0,-.2,1.6),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); wd=K.wood('base',(.30,.16,.07),(.50,.31,.15),axis=0,rough=.45); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); gl=K.mat('glass',(.97,.99,1.),rough=0,trans=1,ior=1.45); blk=K.mat('soot',(.012,.012,.012),rough=.95,spec=.1); sil=K.mat('silver',(.86,.87,.88),rough=.22,metal=1)
    # bulb: ball, neck and foot in one piece of glass, open below into the wooden base
    a=np.linspace(math.radians(1),math.radians(162),46); t=.018; o=[(RG*math.sin(q),RG*math.cos(q)) for q in a]; i=[((RG-t)*math.sin(q),(RG-t)*math.cos(q)) for q in a]; r0,z0=o[-1]; r1,z1=i[-1]
    neck=[(r0*(1-.32*sm(0,.30,u)),z0-u) for u in np.linspace(.03,.50,10)]; nin=[(r-t,z) for r,z in neck]; P=[(0,RG)]+o+neck+[(r,z) for r,z in nin[::-1]]+i[::-1]+[(0,RG-t)]; b=K.lathe('bulb',P[::-1],gl,(0,0,ZG),128); b.visible_shadow=False
    zb=ZG+z0-.50; K.lathe('foot',[(0,0),(.86,0),(.90,.04),(.90,.12),(.84,.17),(.50,.22),(.42,.30),(.40,zb-.02),(.36,zb+.05),(.30,zb+.05),(.30,zb-.06),(0,zb-.06)],wd,(0,0,0),96)
    K.box('card',(3.5,.05,3.7),(0,1.75,1.97),K.mat('cardm',(.80,.70,.50),rough=.85),.015); [K.box(f'cf{s}',(.16,.75,.12),(s*1.35,1.75,.06),wd,.02) for s in(-1,1)]
    # needle and wheel
    K.lathe('needle',[(0,zb-.1),(.045,zb-.1),(.040,ZG-.55),(.022,ZG-.35),(.004,ZG+.055),(0,ZG+.06)],br,(0,0,0),24); rot=[K.lathe('cup',[(0,.105),(.05,.095),(.075,.05),(.08,0),(.07,0),(.062,.045),(.03,.078),(0,.08)],br,(0,0,0),32)]
    q=.52; RV=.66
    for k in range(4):
        a_=k*math.pi/2; e=np.array([math.cos(a_),math.sin(a_),0]); s=np.array([-math.sin(a_),math.cos(a_),0]); D=[(-1,0),(0,-1),(1,0),(0,1)]      # vanes stand on their corners
        rot.append(K.mesh(f'arm{k}',[e*r+np.array([0,0,.05])+s*x*.012+np.array([0,0,y*.012]) for r in(.06,RV-q*.72) for x,y in((-1,-1),(1,-1),(1,1),(-1,1))],[(j,(j+1)%4,4+(j+1)%4,4+j) for j in range(4)],br,False))
        for nm,m,d in(('sil',sil,.010),('blk',blk,-.010)):
            V=[e*(RV+u*q*.72)+np.array([0,0,.05+v*q*.72])+s*d for u,v in D]+[e*(RV+u*q*.72)+np.array([0,0,.05+v*q*.72]) for u,v in D]; rot.append(K.mesh(f'{nm}{k}',V,[(0,1,2,3)]+[(j,(j+1)%4,4+(j+1)%4,4+j) for j in range(4)],m,False))
    for x in rot: K.key(x,lambda f:((0,0,ZG),(0,0,ang(f))))
    # lamp on a block, front left
    at=(-1.95,-1.30,1.92); d=np.array([0,0,ZG])-np.array(at); d/=np.linalg.norm(d); c=np.array(at)-d*.95; K.box('lampst',(.40,.40,c[2]-.12),(c[0],c[1],(c[2]-.12)/2),K.wood('postw',(.30,.16,.07),(.50,.31,.15),axis=2,rough=.45),.03,(0,0,math.atan2(d[1],d[0]))); torch(K,'torch',lambda f:at,lambda f:330.*light(f),(0,0,ZG),r=.24,size=.05,cone=52)
    e=next(n for n in K.bpy.data.materials['torchL'].node_tree.nodes if n.type=='EMISSION').inputs[1]
    for f in TT: e.default_value=.1+16*light(f); e.keyframe_insert('default_value',frame=f)
def faces(G,shot): watch(G,REL+16,True)
if __name__=='__main__': print([(f,round(W_[f-F0],1)) for f in(150,170,190,232,300,400)])
