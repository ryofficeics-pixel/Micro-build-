"""Ep 31: a marble in a glass bowl always comes back; the same marble on the bowl turned over runs away. Rolling solved, shown SLOW times slower. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); import props; from props import Kit,smooth as sm,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; XB=1.55; RI=1.55; TH=.07; RM=.20; SLOW=3.; HB=1.12; TM=math.acos(1-HB/RI); BASE=.10      # inner sphere radius, wall, marble, bowl depth and its rim angle
G_=9.81/.04
def roll(sg,a0,f0,n=240):
    """rolling without slipping on a sphere: angle'' = -/+ 5g/(7L) sin(angle); rolling loss in the bowl. After the dome it rolls on over the desk. Returns x, z of the centre and the turn per frame"""
    L=RI-RM if sg>0 else RI+TH+RM; q,w=a0,0.; X=[];Z=[];T=[]; turn=0.; out=False; x=z=vx=vz=0.; dt=1/30/SLOW
    for f in range(-39,n-39):
        if not out: x,z=L*math.sin(q),((BASE+TH+RI)-L*math.cos(q) if sg>0 else HB-RI+L*math.cos(q))
        X.append(x);Z.append(z);T.append(turn)
        if f<f0: continue
        for _ in range(30):
            h=dt/30
            if not out:
                w+=(-sg*5*G_/(7*L)*math.sin(q)-(.55*w if sg>0 else 0))*h; q+=w*h; turn+=w*L/RM*h*(-1 if sg>0 else 1)
                if sg<0 and (z<=RM+.02 or w*w*L>G_*math.cos(q)): out=True; vx,vz=w*L*math.cos(q),-w*L*math.sin(q)      # it leaves the dome where the curve falls away faster than it can
                if not out: x,z=L*math.sin(q),((BASE+TH+RI)-L*math.cos(q) if sg>0 else HB-RI+L*math.cos(q))
            else:
                vz-=G_*h; x+=vx*h; z+=vz*h; turn+=vx/RM*h
                if z<RM: z=RM; vz=-.35*vz if vz<-2 else 0.
                vx*=1-.25*h
    return np.array(X),np.array(Z),np.array(T)
who=dict(Bob=('ep005:K',(.05,-1.75,0,-20),0),Luna=('ep009:U',(-2.45,-1.95,0,40),0)); bn=((-1.2,-6.6,4.2),(0,-.2,1.0),300)
SHOTS={s:dict(N=n,who=['Bob','Luna'],cast=who,bounce=bn) for s,n in(('H',130),('T',150))}
START=14
def track(shot,sg):
    if shot=='H': X,Z,T=roll(sg,.80 if sg>0 else .012,9999)
    else: X,Z,T=roll(sg,.80 if sg>0 else .10,START)
    return X,Z,T
def set_(G):
    K=Kit(G); bpy=K.bpy; shot=G['shot']; K.park(); gl=K.mat('glass',(.97,.99,.985),rough=0,trans=1,ior=1.47); q=np.linspace(0,TM,34); ro=RI+TH
    inn=[(RI*math.sin(a),RI-RI*math.cos(a)) for a in q]; out=[(ro*math.sin(a),RI-ro*math.cos(a)) for a in q]; rim=[(inn[-1][0]*.35+out[-1][0]*.65,HB+.022),(inn[-1][0]*.65+out[-1][0]*.35,HB+.022)]
    prof=out+rim+inn[::-1]
    a=K.lathe('bowl',[(r,z+BASE+TH) for r,z in prof],gl,(-XB,0,0),128); b=K.lathe('dome',[(r,HB+.022-z) for r,z in prof][::-1],gl,(XB,0,0),128); f=K.lathe('bowlfoot',tight([(0,.012),(.50,.012),(.53,0),(.62,0),(.64,.02),(.60,BASE+.05),(.42,BASE+.02),(0,BASE-.02)]),gl,(-XB,0,0),96)
    for o in(a,b,f): o.visible_shadow=False
    for nm,sg,x0,cols in(('A',1,-XB,((.02,.10,.42),(.85,.83,.78))),('B',-1,XB,((.50,.03,.02),(.88,.80,.62)))):
        m,t,p=K.nt('marble'+nm); n=t.nodes.new; k=t.links.new; tc=n('ShaderNodeTexCoord'); w=n('ShaderNodeTexWave'); w.inputs['Scale'].default_value=1.6; w.inputs['Distortion'].default_value=5; w.inputs['Detail'].default_value=2; k(tc.outputs['Object'],w.inputs['Vector']); r=n('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.35; e[0].color=(*cols[0],1); e[1].position=.55; e[1].color=(*cols[1],1); k(w.outputs[0],r.inputs[0]); k(r.outputs[0],p.inputs['Base Color']); p.inputs['Roughness'].default_value=.06; p.inputs['Coat Weight'].default_value=1
        o=K.lathe('marble'+nm,[(0,-RM)]+[(RM*math.cos(u),RM*math.sin(u)) for u in np.linspace(-1.5,1.5,30)]+[(0,RM)],m,(0,0,0),48); X,Z,T=track(shot,sg); o.rotation_mode='XYZ'
        for i in range(K.T): f=K.F0+i; j=min(i,len(X)-1); o.location=(x0+X[j],0,Z[j]); o.rotation_euler=(.5,T[j],.3); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
    X,Z,T=track('T',1); print('BOWL sweeps',np.round(X[39::12],2)[:10]); X,Z,T=track('T',-1); i=int(np.argmax(Z<=RM+.001)); print('DOME lands frame',i-39,'at x',round(XB+X[i],2),'end x',round(XB+X[-1],2))
def faces(G,shot):
    face,eyes,blink=G['face'],G['eyes'],G['blink']; w=lambda *a:list(a); T=shot=='T'
    face('Bob',dict(browInnerUp=w((1,.3),(40,.9 if T else .3),(108,.5)),eyeWide=w((1,.1),(40,.8 if T else .1),(108,.3)),jawOpen=w((1,.02),(44,.30 if T else .03),(100,.05)),mouthSmile=w((1,.3),(44,.0 if T else .3),(120,.4)),eyeBlink=blink([10,74,108,138])))
    face('Luna',dict(browInnerUp=w((1,.2),(46,.4),(108,.3)),eyeWide=w((1,.1),(46,.3),(90,.2)),mouthSmile=w((1,.3),(50,.6),(100,1.)),eyeBlink=blink([12,62,98,133])))
