"""Ep 34: one egg is boiled, one is raw. Bob cannot tell; Luna and he give both the same push, then stop both with their hands: the raw one starts again under Bob's nose.
Scenes: A (Bob puzzled), S (the push), T (stop, hold, let go). Shell and liquid are two bodies that drag on each other, shown SLOW times slower. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm
BOOKS=[]; DESK_Z=0.; TOP=0.; SLOW=3.; W0=2*math.pi*2.6; IL=.62; TAU=.25; FR=.22; XE=.86; HP=.32; EA,EB=.50,.385; ZE=HP+EB      # liquid share of the turning mass, drag time, slowing on the wood; stands, half length and half width of an egg
NS=dict(A=130,S=170,T=215); PU=(26,35); T1,T2,T3=36,42,70; pi=math.pi; fl=lambda f,x,y:(0.,np.array([0,0,1.]))      # S: push between these frames. T: palms touch, eggs stopped, palms lift
def spin(raw,shot):
    """turn angle of the shell on frames 1..N"""
    n=NS[shot]; il=IL if raw else 0.; is_=1-il; ws=wl=0.; a=0.; out=[]; dt=1/30/SLOW/20; w0=W0
    if shot=='T': w0=W0*.62; ws=wl=w0; a=.6      # spun a while ago: the liquid has caught up
    if shot=='S': a=-.55      # a little turned, so that the hands reach it
    for f in range(1,n+1):
        out.append(a)
        if shot=='A': continue
        for _ in range(20):
            t=(is_*il/TAU)*(wl-ws) if raw else 0.; push=shot=='S' and PU[0]<=f<PU[1]; hold=shot=='T' and T2<=f<T3
            if push: ws=W0*(f+_/20-PU[0])/(PU[1]-PU[0])
            elif shot=='T' and T1<=f<T2: ws=w0*(1-(f+_/20-T1)/(T2-T1))
            elif hold: ws=0.
            elif shot!='S' or f>=PU[1]: ws+=t/is_*dt; ws=max(0,ws-FR*W0*.25*dt)
            if raw: wl-=t/il*dt
            a+=ws*dt
    return np.array(out)
SP={(r,s):spin(r,s) for r in(0,1) for s in NS}
def pushes(x,raw):      # right palm behind the near end of the egg, goes with it for a third of a turn
    def g(f,Sm):
        q=SP[raw,'S'][min(max(int(f),1),PU[1]-1)-1]; e=np.array([-math.cos(q),-math.sin(q),0]); t=np.array([math.sin(q),-math.cos(q),0]); gap=.10*(1-sm(PU[0]-12,PU[0],f)); p=np.array([x,0,ZE+.19])+.33*e-(.245+gap)*t
        return {'r':(p,(.25*e[0],.25*e[1]-.1,1.),t,sm(2,16,f)*(1-sm(PU[1]-1,PU[1]+13,f)))}
    return g
def stops(x,scare):
    def g(f,Sm):
        h=.17*(1-sm(T1-14,T1,f))+.22*sm(T3,T3+10,f); w=1-sm(T3+4,T3+(18 if scare else 30),f); o={s:((x+k*.13,.10+.10*sm(T3,T3+10,f),HP+2*EB+.015+h),(-k*.2,-1.,-.10),(0,0,-1),w) for s,k in(('l',1),('r',-1))}
        if scare:      # both hands up: it moves!
            v=sm(T3+10,T3+24,f)*(1-sm(T3+74,T3+100,f))
            if f>T3+14: o={s:(Sm+np.array([k*.24,-.34,.06]),(-k*.15,-.1,1.),(0,-1.,-.1),v) for s,k in(('l',1),('r',-1))}
        return o
    return g
Y=.66
TAKES=dict(
 A=dict(N=NS['A'],cast=dict(Bob=dict(clip='shrug1',start=lambda i:8+max(0,i)*.8,x=0,y=.42,stand=(0,.42),aim=-90,floor=fl,neck=.4,keys=lambda f:(-46*(sm(2,14,f)-sm(38,54,f))+46*(sm(38,54,f)-sm(78,92,f)),-13*(1-sm(78,92,f)),0)))),
 S=dict(N=NS['S'],cast=dict(Luna=dict(clip='scare2',start=lambda i:4+max(0,i)*.4,x=-XE-.12,y=Y,stand=(-XE-.12,Y),aim=-90,floor=fl,neck=.4,lift=lambda f:-27+20*sm(PU[1],PU[1]+26,f),keys=lambda f:(28*(sm(80,96,f)-sm(140,156,f)),-4,0),hold=pushes(-XE,0)),
                            Bob=dict(clip='shrug2',start=lambda i:12+max(0,i)*.5,x=XE-.12,y=Y,stand=(XE-.12,Y),aim=-90,floor=fl,neck=.4,lift=lambda f:-27+20*sm(PU[1],PU[1]+26,f),keys=lambda f:(-34*(sm(66,82,f)-sm(126,142,f)),-5,0),hold=pushes(XE,1)))),
 T=dict(N=NS['T'],cast=dict(Luna=dict(clip='scare2',start=lambda i:60+max(0,i)*.4,x=-XE,y=Y,stand=(-XE,Y),aim=-90,floor=fl,neck=.4,lift=lambda f:-22+16*sm(T3,T3+24,f),keys=lambda f:(36*(sm(T3+20,T3+34,f)),-4,0),hold=stops(-XE,0)),
                            Bob=dict(clip='shrug2',start=lambda i:12+max(0,i)*.5,x=XE,y=Y,stand=(XE,Y),aim=-90,floor=fl,neck=.4,lift=lambda f:-22+30*sm(T3+6,T3+20,f)-4*sm(T3+80,T3+104,f),keys=lambda f:(-30*sm(T3+92,T3+106,f),-6-8*sm(T3+6,T3+20,f),0),hold=stops(XE,1)))))
bn=((-1.2,-6.4,4.0),(0,-.2,1.0),300)
SHOTS={s:dict(N=NS[s],who=list(TAKES[s]['cast']),bounce=bn) for s in TAKES}
def set_(G):
    K=Kit(G); K.park(); shot=G['shot']; wd=K.wood('beech',(.50,.29,.13),(.76,.52,.29)); wb=K.wood('walnut',(.16,.085,.045),(.34,.19,.10))
    prof=[(max(0,EB*math.cos(t)*(1-.13*math.sin(t))) if abs(math.cos(t))>1e-6 else 0,EA*math.sin(t)) for t in np.linspace(-pi/2,pi/2,70)]
    def egg(nm,c0,c1,band):
        m,t,p=K.nt('egg'+nm); n=t.nodes.new; k=t.links.new; tc=n('ShaderNodeTexCoord'); no=n('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=14; no.inputs['Detail'].default_value=5; k(tc.outputs['Object'],no.inputs['Vector']); r=n('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.35; e[0].color=(*c0,1); e[1].position=.65; e[1].color=(*c1,1); k(no.outputs[0],r.inputs[0])
        sx=n('ShaderNodeSeparateXYZ'); k(tc.outputs['Object'],sx.inputs[0]); ad=n('ShaderNodeMath'); ad.operation='SUBTRACT'; k(sx.outputs[2],ad.inputs[0]); ad.inputs[1].default_value=.19; ab=n('ShaderNodeMath'); ab.operation='ABSOLUTE'; k(ad.outputs[0],ab.inputs[0]); lt=n('ShaderNodeMath'); lt.operation='LESS_THAN'; k(ab.outputs[0],lt.inputs[0]); lt.inputs[1].default_value=.038
        x=n('ShaderNodeMix'); x.data_type='RGBA'; k(lt.outputs[0],x.inputs[0]); k(r.outputs[0],x.inputs[6]); x.inputs[7].default_value=(*band,1); k(x.outputs[2],p.inputs['Base Color']); p.inputs['Roughness'].default_value=.42; p.inputs['Subsurface Weight'].default_value=.12; p.inputs['Subsurface Radius'].default_value=(.2,.1,.05)
        b=n('ShaderNodeBump'); b.inputs['Strength'].default_value=.10; b.inputs['Distance'].default_value=.004; no2=n('ShaderNodeTexNoise'); no2.inputs['Scale'].default_value=80; k(tc.outputs['Object'],no2.inputs['Vector']); k(no2.outputs[0],b.inputs['Height']); k(b.outputs[0],p.inputs['Normal']); return m
    for nm,raw,x,bnd in(('boiled',0,-XE,(.03,.12,.42)),('raw',1,XE,(.52,.03,.02))):
        K.lathe('stand'+nm,[(0,0),(.33,0),(.36,.02),(.36,.05),(.19,.09),(.16,.13),(.16,.17),(.22,.215),(.40,.26),(.42,.285),(.42,HP-.02),(.40,HP),(0,HP)],wd,(x,0,0),72); K.lathe('ring'+nm,[(.421,.272),(.428,.276),(.428,.294),(.421,.298)],wb,(x,0,0),72)
        o=K.lathe('egg'+nm,prof,egg(nm,(.50,.27,.15),(.60,.36,.22),bnd),(x,0,ZE),96); a=SP[raw,shot]; v=np.gradient(a)
        K.key(o,lambda f,a=a,x=x,raw=raw,v=v:(lambda i:((x,0,ZE),(.035*raw*math.sin(a[i]*1.0)*min(1,v[i]/.06),pi/2+.05*raw*math.sin(a[i]*.5+1)*min(1,v[i]/.06),pi+float(a[i]))))(min(max(f,1),NS[shot])-1))
def faces(G,shot):
    face,b=G['face'],G['blink']; w=lambda *a:list(a); N=NS[shot]
    if shot=='A':
        face('Bob',dict(browInnerUp=w((1,.4),(80,.5),(96,.9)),browDownLeft=w((1,.5),(70,.5),(90,.1)),eyeSquint=w((1,.4),(74,.4),(90,.0)),mouthPucker=w((1,.35),(70,.3),(90,.0)),mouthFrown=w((84,.0),(100,.7)),mouthPress=w((84,.0),(100,.5)),eyeBlink=b([20,46,84,118])))
    elif shot=='S':
        face('Luna',dict(mouthPress=w((1,.3),(38,.4),(50,.0)),mouthSmile=w((40,.1),(70,.8),(N,.9)),browOuterUpLeft=w((50,.1),(74,.5)),jawOpen=w((84,.0),(100,.2),(130,.05)),eyeBlink=b([14,52,94,140])))
        face('Bob',dict(mouthPress=w((1,.4),(38,.5),(52,.0)),browInnerUp=w((44,.1),(64,.8),(N,.7)),mouthFrown=w((50,.0),(80,.6),(N,.5)),eyeWide=w((50,.0),(66,.35),(120,.1)),jawOpen=w((56,.0),(70,.18),(100,.04)),eyeBlink=b([18,58,104,150])))
    else:
        face('Luna',dict(mouthSmile=w((1,.3),(T3,.4),(T3+26,1.),(N,1.)),jawOpen=w((T3+14,.0),(T3+30,.4),(T3+70,.15),(T3+100,.35),(N,.2)),eyeSquint=w((T3,.0),(T3+30,.5)),browOuterUpLeft=w((T3,.1),(T3+20,.5)),eyeBlink=b([20,58,T3+40,T3+96])))
        face('Bob',dict(mouthPress=w((1,.4),(T3,.3),(T3+6,.0)),browInnerUp=w((T3,.2),(T3+12,1.),(T3+70,.5)),eyeWide=w((T3,.0),(T3+12,.9),(T3+60,.3),(N,.0)),jawOpen=w((T3+2,.0),(T3+14,.6),(T3+46,.2),(T3+96,.3),(N,.15)),mouthSmile=w((T3+56,.0),(T3+96,.9),(N,1.)),eyeBlink=b([26,60,T3+48,T3+110])))
if __name__=='__main__':
    for s in 'ST':
        for r in(0,1): v=np.diff(SP[r,s])*30*SLOW/2/pi; print(s,'raw' if r else 'boiled','turns/s',[round(float(v[f]),2) for f in(20,39,60,72,80,100,140,165)])
    v=np.diff(SP[1,'S'])/np.diff(SP[0,'S']).clip(1e-9); print('raw/boiled share at real .25,.5,1 s after push',[round(float(v[PU[1]+int(q*90)]),2) for q in(.25,.5,1.)])
