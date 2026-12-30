"""Ep 198: a red-hot ball at the focus of one dish lights a match at the focus of another; a card between them stops it. Units: 1 = 4 cm; z 0 = desk."""
import sys,os,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,flame
BOOKS=[]; DESK_Z=0.; TOP=0.; N=600; REL=140; LIT=300; NEW=356; CARD=372; UP=500; LIT2=548; XD,ZA,RD,FO=2.55,1.95,1.12,.80; ZT=4.75       # ball comes down; match lights; new match; card in, card up; second match lights; dishes: place, axis, radius, focal length
XB,XM=-(XD-FO),XD-FO
def zball(f): return ZA+1.75*(1-sm(REL,REL+34,f))+.012*math.sin(.10*f)*(1-sm(REL,REL+30,f))
def lit(f): return sm(LIT-1,LIT+9,f) if f<NEW else sm(LIT2-1,LIT2+9,f)
def smoke(f): return sm(LIT-40,LIT-6,f) if f<NEW else sm(LIT2-30,LIT2-4,f)
def zcard(f): return ZA+.05+(7.6*(1-sm(CARD-4,CARD+28,f)) if f<UP-10 else 7.6*sm(UP,UP+30,f))
who=dict(Bob=('ep005:K',(-1.05,-1.75,0,-20),0),Luna=('ep009:U',(2.95,-1.70,0,-155),0)); bn=((-1.2,-6.4,5.2),(0,-.2,1.6),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); wd=K.wood('base',(.30,.16,.07),(.50,.31,.15),axis=0,rough=.45); wz=K.wood('postw',(.30,.16,.07),(.50,.31,.15),axis=2,rough=.45); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); mi=K.mat('mirror',(.93,.93,.94),rough=.03,metal=1); st=K.mat('steel',(.5,.5,.53),rough=.3,metal=1)
    # dishes: hollow side towards the middle
    u=np.linspace(0,RD,40); P=[(max(q,1e-4),q*q/(4*FO)) for q in u]; e=P[-1]; P=P+[(e[0]+.03,e[1]+.01),(e[0]+.03,e[1]-.03)]+[(q,q*q/(4*FO)-.035) for q in u[::-1]]; P[-1]=(1e-4,-.035)
    for s in(-1,1):
        K.lathe(f'dish{s}',P,mi,(s*XD,0,ZA),128,(0,-s*math.pi/2,0)); K.lathe(f'rim{s}',[(RD+.015,e[1]-.045),(RD+.055,e[1]-.045),(RD+.055,e[1]+.025),(RD+.015,e[1]+.025),(RD+.015,e[1]-.045)],br,(s*XD,0,ZA),128,(0,-s*math.pi/2,0)); K.cyl(f'back{s}',.16,.24,(s*(XD+.13),0,ZA),wd,(0,math.pi/2,0),.03,40); K.box(f'dpost{s}',(.17,.17,ZA-.06),(s*(XD+.17),0,(ZA-.06)/2+.08),wz,.02); K.cyl(f'dfoot{s}',.46,.11,(s*(XD+.10),0,.055),wd,None,.02,56)
    # red-hot ball on a wire, from a beam
    hot=K.mat('hot',(.16,.15,.145),rough=.5,metal=.6,emit=((1.,.09,.008),1.35)); RB=.23; b=K.lathe('ball',[(max(1e-4,RB*math.sin(a)),-RB*math.cos(a)) for a in np.linspace(0,math.pi,40)],hot,(0,0,0),64); K.key(b,lambda f:((XB,0,zball(f)),(0,0,0))); y=K.lathe('eye',[(0,RB-.01),(.045,RB-.01),(.045,RB+.06),(0,RB+.07)],st,(0,0,0),24); K.key(y,lambda f:((XB,0,zball(f)),(0,0,0))); K.tube('wire',np.array([np.linspace((XB,0,zball(f)+RB+.05),(XB,0,ZT),6) for f in TT]),.016,st)
    P_=K.bpy.data.lights.new('ballL','POINT'); P_.color=(1.,.28,.07); P_.energy=16; P_.shadow_soft_size=.23; o=K.bpy.data.objects.new('ballL',P_); K.col.objects.link(o); o.visible_camera=False; o.visible_glossy=False; b.visible_shadow=False
    for f in TT: o.location=(XB,0,zball(f)); o.keyframe_insert('location',frame=f)
    for s in(-1,1): K.box(f'post{s}',(.18,.18,ZT+.02),(s*2.55,1.35,(ZT+.02)/2+.08),wz,.02); K.box(f'pf{s}',(.62,.9,.10),(s*2.55,1.35,.05),wd,.02)
    K.box('beam',(5.5,.17,.17),(0,1.35,ZT+.115),wd,.02); K.box('arm',(.15,1.52,.15),(XB,.62,ZT+.10),wz,.02); K.cyl('hook',.06,.10,(XB,0,ZT),br,None,.015,24)
    # match in a brass foot, head at the focus; turns black once it burns
    zh=ZA-.05; mw=K.wood('matchw',(.62,.44,.24),(.78,.60,.36),axis=2,rough=.7); K.box('match',(.065,.065,zh-.30),(XM,0,(zh-.30)/2+.28),mw,.008); K.lathe('mhold',[(0,0),(.34,0),(.36,.03),(.36,.08),(.12,.13),(.09,.34),(0,.34)],br,(XM,0,0),48)
    hm=K.mat('headm',(.55,.04,.03),rough=.7); bs=next(q for q in hm.node_tree.nodes if q.type=='BSDF_PRINCIPLED').inputs['Base Color']; hd=K.lathe('head',[(0,-.13),(.045,-.12),(.066,-.06),(.068,.0),(.05,.06),(0,.085)],hm,(XM,0,zh+.02),32)
    for f in TT: k=lit(f); bs.default_value=tuple(np.array([.55,.04,.03])*(1-k)+np.array([.02,.017,.015])*k)+(1,); bs.keyframe_insert('default_value',frame=f)
    flame(K,(XM,0,zh-.09),lit,.74,26.)
    # card on two threads: comes down between the dishes
    cd=K.box('card',(.05,1.9,2.5),(0,0,0),K.mat('cardm',(.10,.24,.42),rough=.85),.01); K.key(cd,lambda f:((0,0,zcard(f)),(0,0,0)))
    for q in(-1,1): K.tube(f'thr{q}',np.array([np.linspace((0,q*.6,zcard(f)+1.25),(0,q*.6,zcard(f)+9.),5) for f in TT]),.012,K.mat('cord',(.62,.52,.36),rough=.9))
def faces(G,shot): watch(G,REL+24,True)
if __name__=='__main__': print([(f,round(zball(f),2),round(lit(f),2),round(zcard(f),2)) for f in(1,150,180,298,304,355,358,380,400,490,515,550,580)])
