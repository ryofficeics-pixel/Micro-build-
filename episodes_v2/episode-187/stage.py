"""Ep 187: an iron ball on a wire, held aside by a magnet over a flame: red hot it is let go, a little cooler it is caught again. Units: 1 = 4 cm; z 0 = desk."""
import sys,os,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,candle
BOOKS=[]; DESK_Z=0.; TOP=0.; N=610; REL=152; GO=298; ZP,L,RB=5.0,3.05,.18; XM=1.20; A0=math.asin((XM-RB)/L); W0=math.sqrt(245/900./L); PER=2*math.pi/W0; ZB=ZP-L*math.cos(A0)       # flame on; let go; pivot, wire, ball; face of the magnet; angle while held
CAT=GO+round(6*PER); GO2=526          # caught again after six swings; second time let go
def swing(t): return A0*math.exp(-t/420.)*math.cos(W0*t)
def ang(f):
    if f<GO: return A0
    if f<CAT-3: return swing(f-GO)
    if f<GO2: q=min(1.,max(0.,(f-CAT+3)/3.)); return swing(CAT-3-GO)*(1-q*q)+A0*q*q
    return swing(f-GO2)
def heat(f):
    """0 cold, 1 = the point where iron lets go"""
    if f<GO: return sm(REL,GO-6,f)
    if f<CAT: return 1-.22*(1-math.exp(-(f-GO)/70.))
    if f<GO2: return .82+.18*sm(CAT,GO2-4,f)
    return 1-.22*(1-math.exp(-(f-GO2)/70.))
def ball(f): a=ang(f); return (L*math.sin(a),0,ZP-L*math.cos(a)),(0,-a,0)
who=dict(Bob=('ep005:K',(-1.55,-1.75,0,-35),0),Luna=('ep009:U',(2.85,-1.65,0,-150),0)); bn=((-1.2,-6.4,5.2),(0,-.2,1.6),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); wd=K.wood('base',(.30,.16,.07),(.50,.31,.15),axis=0,rough=.45); wz=K.wood('postw',(.30,.16,.07),(.50,.31,.15),axis=2,rough=.45); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); st=K.mat('steel',(.55,.55,.58),rough=.25,metal=1)
    im=K.mat('iron',(.16,.155,.15),rough=.42,metal=.9,emit=((1.,.085,.006),0.)); e=next(q for q in im.node_tree.nodes if q.type=='BSDF_PRINCIPLED').inputs['Emission Strength']
    for f in TT: e.default_value=1.1*max(0,(heat(f)-.45)/.55)**2.2; e.keyframe_insert('default_value',frame=f)
    b=K.lathe('ball',[(max(1e-4,RB*math.sin(a)),-RB*math.cos(a)) for a in np.linspace(0,math.pi,40)],im,(0,0,0),64); K.key(b,ball); y=K.lathe('eye',[(0,RB-.01),(.035,RB-.01),(.035,RB+.05),(0,RB+.06)],st,(0,0,0),24); K.key(y,ball)
    K.tube('wire',np.array([np.linspace((0,0,ZP),(lambda a:((L-RB-.05)*math.sin(a),0,ZP-(L-RB-.05)*math.cos(a)))(ang(f)),6) for f in TT]),.019,st)
    # stand of the pendulum
    K.box('post',(.20,.20,ZP+.02),(-1.55,1.15,(ZP+.02)/2+.08),wz,.02); K.box('pf',(1.2,1.0,.12),(-1.55,1.15,.06),wd,.02); K.box('beam',(1.80,.18,.18),(-.75,1.15,ZP+.10),wd,.02); K.box('arm',(.17,1.30,.17),(.02,.55,ZP+.096),wz,.02); K.cyl('hook',.07,.12,(0,0,ZP+.02),br,None,.02,32)
    # bar magnet: red half to the ball, blue half behind, in a wooden clamp
    ln=.80; red=K.mat('redm',(.66,.025,.02),rough=.35,coat=.4); blu=K.mat('bluem',(.02,.10,.48),rough=.35,coat=.4); K.box('magr',(ln,.40,.40),(XM+ln/2,0,ZB),red,.03); K.box('magb',(ln,.40,.40),(XM+1.5*ln+.002,0,ZB),blu,.03); xc=XM+1.45*ln
    K.box('clamp',(.30,.62,.60),(xc,0,ZB),wd,.03); K.box('mpost',(.24,.24,ZB-.30),(xc,0,(ZB-.30)/2+.06),wz,.02); K.box('mfoot',(1.0,1.1,.12),(xc,0,.06),wd,.02)
    # flame just under the ball: shorter while the ball sits in it
    xb=XM-RB; hold=lambda f:1-min(1.,abs(ball(f)[0][0]-xb)/.45); candle(K,(xb,0,0),ZB-RB-.62,lambda f:sm(REL-1,REL+8,f),.80,.23,30.,lambda f:.80+.22*(1-hold(f)))
def faces(G,shot): watch(G,GO+4,True)
if __name__=='__main__': print(round(PER,1),'caught at',CAT,round(math.degrees(A0),1),'ball at',round(ZB,2),[(f,round(math.degrees(ang(f)),1),round(heat(f),2)) for f in(1,200,297,305,309,320,CAT-4,CAT-3,CAT-2,CAT-1,CAT,500,GO2+5,600)])
