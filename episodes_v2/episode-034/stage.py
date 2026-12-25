"""Ep 34: a boiled and a raw egg are spun by the same fingers; then both are stopped and let go. Shell and liquid solved as two bodies that drag on each other, shown SLOW times slower. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); import props; from props import Kit,smooth as sm
BOOKS=[]; DESK_Z=0.; TOP=0.; XE=1.18; SLOW=4.; W0=2*math.pi*4.; IL=.62; TAU=.25; FR=.30; T1,T2,T3=16,24,40      # liquid share of the turning mass, drag time, slowing on the desk; pencil lands, eggs stopped, pencil lifts
who=dict(Bob=('ep005:K',(-2.35,-1.30,0,-55),0),Luna=('ep009:U',(2.35,-1.30,0,-140),0)); bn=((-1.2,-6.4,4.0),(0,-.2,1.0),300)
SHOTS={s:dict(N=n,who=['Bob','Luna'],cast=who,bounce=bn) for s,n in(('H',150),('T',150))}
def spin(raw,shot,n=200):
    """turn angle of the shell per frame. Fingers bring both shells to the same speed over ten frames"""
    il=IL if raw else 0.; is_=1-il; ws=wl=0.; a=0.; out=[]; dt=1/30/SLOW/20
    s0=-10 if shot=='H' else -90      # in T they were spun earlier, so the liquid has caught up
    for f in range(-110,n-39):
        if f>=-39: out.append(a)
        for _ in range(20):
            t=(is_*il/TAU)*(wl-ws) if raw else 0.; q=t
            if shot=='T' and T1<=f<T2: ws*=math.exp(-dt*90)
            hold=shot=='T' and T2<=f<T3
            ws=0. if hold else ws+q/is_*dt
            if f<s0+10: ws=W0*min(1,max(0,(f-s0)/10))
            if raw: wl-=t/il*dt
            if f>=s0+10 and not hold: s=FR*W0*.25*dt; ws=max(0,ws-s) if ws>0 else ws
            a+=ws*dt
    return np.array(out)
def set_(G):
    K=Kit(G); bpy=K.bpy; shot=G['shot']; K.park(); A,B=.72,.55
    u=np.linspace(-math.pi/2,math.pi/2,70); prof=[(max(0,B*math.cos(t)*(1-.13*math.sin(t))) if abs(math.cos(t))>1e-6 else 0,A*math.sin(t)) for t in u]
    def egg(nm,c0,c1,band):
        m,t,p=K.nt('egg'+nm); n=t.nodes.new; k=t.links.new; tc=n('ShaderNodeTexCoord'); no=n('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=11; no.inputs['Detail'].default_value=5; k(tc.outputs['Object'],no.inputs['Vector']); r=n('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.35; e[0].color=(*c0,1); e[1].position=.65; e[1].color=(*c1,1); k(no.outputs[0],r.inputs[0])
        sx=n('ShaderNodeSeparateXYZ'); k(tc.outputs['Object'],sx.inputs[0]); ad=n('ShaderNodeMath'); ad.operation='SUBTRACT'; k(sx.outputs[2],ad.inputs[0]); ad.inputs[1].default_value=.27; ab=n('ShaderNodeMath'); ab.operation='ABSOLUTE'; k(ad.outputs[0],ab.inputs[0]); lt=n('ShaderNodeMath'); lt.operation='LESS_THAN'; k(ab.outputs[0],lt.inputs[0]); lt.inputs[1].default_value=.055
        x=n('ShaderNodeMix'); x.data_type='RGBA'; k(lt.outputs[0],x.inputs[0]); k(r.outputs[0],x.inputs[6]); x.inputs[7].default_value=(*band,1); k(x.outputs[2],p.inputs['Base Color']); p.inputs['Roughness'].default_value=.42; p.inputs['Subsurface Weight'].default_value=.12; p.inputs['Subsurface Radius'].default_value=(.2,.1,.05)
        b=n('ShaderNodeBump'); b.inputs['Strength'].default_value=.10; b.inputs['Distance'].default_value=.004; no2=n('ShaderNodeTexNoise'); no2.inputs['Scale'].default_value=60; k(tc.outputs['Object'],no2.inputs['Vector']); k(no2.outputs[0],b.inputs['Height']); k(b.outputs[0],p.inputs['Normal']); return m
    er=K.mat('rubber',(.62,.17,.16),rough=.8); fe=K.mat('ferrule',(.70,.66,.50),rough=.25,metal=1); bd=K.mat('pencilbody',(.72,.40,.03),rough=.35,coat=.5)
    for nm,raw,x,c0,c1,bnd,a0 in(('boiled',False,-XE,(.50,.27,.15),(.60,.36,.22),(.03,.12,.42),.4),('raw',True,XE,(.52,.29,.17),(.62,.38,.24),(.52,.03,.02),.4)):
        o=K.lathe('egg'+nm,prof,egg(nm,c0,c1,bnd),(x,0,B),96); o.rotation_mode='XYZ'; a=spin(raw,shot)
        for i in range(K.T): o.rotation_euler=(0,math.pi/2,a0+a[min(i,len(a)-1)]); o.keyframe_insert('rotation_euler',frame=K.F0+i)
        P=[K.lathe('pencil'+nm+'E',[(0,0),(.07,.0),(.105,.03),(.11,.07),(.11,.22)],er,(x,0,0),40),K.lathe('pencil'+nm+'F',[(.115,.20),(.12,.21),(.12,.27),(.112,.29),(.12,.31),(.12,.40),(.115,.41)],fe,(x,0,0),40),K.lathe('pencil'+nm+'B',[(.118,.40),(.118,14.)],bd,(x,0,0),6)]
        for f in range(K.F0,K.F0+K.T):
            h=40. if shot=='H' else 2*B+.004+1.7*(1-sm(-14,T1,f))**2+1.7*sm(T3,T3+22,f)
            for p in P: p.location.z=h; p.keyframe_insert('location',index=2,frame=f)
def faces(G,shot):
    face,eyes,blink=G['face'],G['eyes'],G['blink']; w=lambda *a:list(a); T=shot=='T'
    face('Bob',dict(browInnerUp=w((1,.4),(60,.8),(120,.5)),eyeWide=w((1,.1),(60,.7 if T else .3),(120,.3)),jawOpen=w((1,.02),(66,.28 if T else .05),(110,.05)),mouthSmile=w((1,.3),(70,.1),(130,.5)),eyeBlink=blink([10,74,108,138])))
    face('Luna',dict(browInnerUp=w((1,.2),(46,.4),(108,.3)),mouthSmile=w((1,.3),(60,.6),(100,1.)),eyeBlink=blink([12,62,98,133])))
if __name__=='__main__':
    for s in 'HT':
        for raw in(False,True): a=spin(raw,s); v=np.diff(a)*30*SLOW/2/math.pi; print(s,'raw' if raw else 'boiled','turns/s at frames 1,15,30,50,70,100',[round(v[39+f],2) for f in(1,15,30,50,70,100)],'turned after stop deg',round(math.degrees(a[39+110]-a[39+T3])))
