"""Ep 186: a copper and a nickel wire twisted together; the tip in a flame drives a meter. Units: 1 = 4 cm; z 0 = desk."""
import sys,os,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,candle,curve
BOOKS=[]; DESK_Z=0.; TOP=0.; N=590; REL=146; OUT=376; ON2=486; F0=-60; XC,ZT=-1.55,1.92; XM,ZM,RM=1.45,1.62,.92      # flame on, blown out, on again; flame, tip of the wires; meter: place and radius
H_=[0.]
lit=lambda f:sm(REL-1,REL+8,f)*(1-sm(OUT-1,OUT+5,f))+sm(ON2-1,ON2+8,f)
for f in range(F0+1,N+80): H_.append(H_[-1]+(lit(f)-H_[-1])/(56. if lit(f)>.5 else 26.))
heat=lambda f:H_[min(f-F0,len(H_)-1)]
needle=lambda f:math.radians(48-96*(.94*heat(f)+.008*math.sin(.35*f)*heat(f)))          # 48 deg left = zero, right = full
who=dict(Bob=('ep005:K',(-2.75,-1.55,0,-32),0),Luna=('ep009:U',(2.75,-1.60,0,-150),0)); bn=((-1.2,-6.4,5.2),(0,-.2,1.6),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); wd=K.wood('base',(.30,.16,.07),(.50,.31,.15),axis=0,rough=.45); wz=K.wood('postw',(.30,.16,.07),(.50,.31,.15),axis=2,rough=.45); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); cu=K.mat('copper',(.90,.36,.16),rough=.28,metal=1); ni=K.mat('nickel',(.78,.77,.74),rough=.25,metal=1); wh=K.mat('dialm',(.90,.88,.80),rough=.6); bk=K.mat('blackm',(.03,.03,.035),rough=.4,coat=.4); red=K.mat('redm',(.72,.03,.02),rough=.35)
    candle(K,(XC,0,0),1.16,lit,.70,.23,26.,lambda f:.96)
    # wires: twisted tip, then apart, held by a wooden post, down to the two brass posts of the meter
    tip=np.array([XC-.02,0,ZT]); tw=[]; n=60
    for s in(0,1):
        P=[]
        for i in range(n): u=i/(n-1); a=2*math.pi*4.5*u+s*math.pi; P.append(tip+[.62*u,.034*math.cos(a),.22*u+.034*math.sin(a)])
        e=np.array(P[-1]); y=-.13 if s else .13; Q=curve([e,(XC+.90,y*1.2,ZT+.36),(-.35,y*1.6,ZT+.52),(.02,y*2,ZT+.30),(.30,-.30,.95),(XM-.62+s*1.24*0,-.42,.55),(XM-.30+s*.60,-.62,.34)],90,11); K.tube('wire'+'ab'[s],np.vstack([P,Q[2:]]),.040,ni if s else cu,10)
    gl=K.mat('tipm',(.5,.3,.2),rough=.5,metal=.6,emit=((1.,.14,.02),0.)); em=next(q for q in gl.node_tree.nodes if q.type=='BSDF_PRINCIPLED').inputs['Emission Strength']; K.lathe('bead',[(max(1e-4,.062*math.sin(a)),-.062*math.cos(a)) for a in np.linspace(0,math.pi,20)],gl,tuple(tip),24)
    for f in TT: em.default_value=1.6*heat(f)**3; em.keyframe_insert('default_value',frame=f)
    xp=-.35; K.cyl('pfoot',.42,.10,(xp,0,.05),wd,None,.02,56); K.box('ppost',(.18,.18,ZT+.44),(xp,0,(ZT+.44)/2+.04),wz,.02); K.box('pclip',(.26,.62,.16),(xp,0,ZT+.54),wd,.03)
    # meter: a round dial on a wooden block
    K.box('mbase',(2.1,1.65,.16),(XM,.02,.08),wd,.03); K.box('mblock',(1.0,.36,ZM-RM+.55),(XM,.49,(ZM-RM+.55)/2+.12),wz,.03)
    K.lathe('mcase',[(0,-.20),(RM,-.20),(RM+.07,-.16),(RM+.07,.10),(RM+.03,.14),(RM-.04,.14),(RM-.05,.06),(0,.06)],br,(XM,.10,ZM),96,(math.pi/2,0,0)); K.lathe('dial',[(0,.061),(RM-.055,.061),(RM-.055,.066),(0,.066)],wh,(XM,.10,ZM),96,(math.pi/2,0,0)); yd=.10-.066; pv=np.array([XM,yd,ZM-.36])
    for i in range(9):
        a=math.radians(48-12*i); d=np.array([-math.sin(a),0,math.cos(a)]); L=.10 if i%4 else .17; K.box(f'tick{i}',(.022 if i%4 else .034,.008,L),tuple(pv+d*(1.04-L/2)+[0,-.004,0]),red if i>5 else bk,0,(0,-a,0))
    nd=K.box('needle',(.042,.012,1.02),(0,0,0),red,.003)
    def fn(f): a=needle(f); return tuple(pv+np.array([-math.sin(a),0,math.cos(a)])*.42+[0,-.022,0]),(0,-a,0)
    K.key(nd,fn); K.cyl('hub',.075,.05,tuple(pv+[0,-.03,0]),bk,(math.pi/2,0,0),.01,32)
    for s in(0,1): K.cyl(f'bp{s}',.075,.24,(XM-.30+s*.60,-.62,.27),br,None,.02,32); K.cyl(f'bk{s}',.10,.08,(XM-.30+s*.60,-.62,.42),bk,None,.015,32)
def faces(G,shot): watch(G,REL+26,True)
if __name__=='__main__': print([(f,round(heat(f),2),round(math.degrees(needle(f)))) for f in(1,150,170,200,234,260,346,380,400,440,474,520,574)])
