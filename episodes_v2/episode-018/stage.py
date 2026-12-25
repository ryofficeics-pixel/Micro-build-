"""Ep 18: a round bulb full of water hangs on twine; through it Bob stands on his head. The picture is traced light through water (n 1.333), not a trick. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); import props; from props import Kit,smooth as sm
BOOKS=[]; DESK_Z=0.; TOP=0.; RD=.62; ZD=1.40; YB=4.9
bn=((-1.2,-5.0,2.6),(0,-.2,1.),300); U1=('ep009:U',(-1.35,.1,0,-8),0)
SHOTS=dict(H=dict(N=130,who=['Bob','Luna'],cast=dict(Bob=('ep005:K',(-.05,YB,0,-60),0),Luna=U1),bounce=bn),
 L=dict(N=108,who=['Bob','Luna'],cast=dict(Bob=('v3:C',(-1.45,YB,0,0),0),Luna=U1),bounce=bn),
 F=dict(N=130,who=['Bob','Luna'],cast=dict(Bob=('ep005:K',(-.05,YB,0,-60),0),Luna=('ep009:U',(-1.3,-.15,0,0),0)),bounce=bn))
def set_(G):
    K=Kit(G); bpy=K.bpy; shot=G['shot']; K.park(); w=K.mat('water',(.985,.995,1),rough=0,trans=1,ior=1.333); gl=K.mat('neck',(.97,.99,.98),rough=.02,trans=1,ior=1.47); ck=K.wood('stopper',(.50,.31,.15),(.70,.48,.26),2,rough=.8); tw=K.mat('twine',(.55,.40,.22),rough=.9)
    for o in bpy.data.objects:
        if o.name.startswith('book_') or o.name.startswith('cup') or 'saucer' in o.name.lower(): o.location.y+=3.4
    t=np.linspace(0,1,60)*2.90; K.lathe('bulb',[(RD*math.sin(a) if a>0 else 0,ZD-RD*math.cos(a)) for a in t]+[(.150,ZD+RD+.02),(.150,ZD+RD+.30),(0,ZD+RD+.30)],w)
    z=ZD+RD; K.lathe('neckglass',[(.153,z-.02),(.153,z+.62),(.20,z+.66),(.215,z+.70),(.20,z+.73),(.185,z+.68),(.175,z+.62),(.172,z-.01)],gl); K.cyl('stopper',.150,.42,(0,0,z+.66),ck,bev=.02,n=40)
    for i in range(3): K.tube(f'ring{i}',[(.20*math.cos(a),.20*math.sin(a),z+.50+i*.045) for a in np.linspace(0,2*np.pi,33)],.024,tw,8)
    for s in(1,-1): K.tube(f'line{s}',[(.2*s,0,z+.52),(.22*s,0,z+.75),(.12*s,0,z+1.3),(0,0,z+1.8)],.018,tw,8)
    K.tube('cord',[(0,0,z+1.75),(0,0,z+12)],.022,tw,8)
def faces(G,shot):
    face,eyes,blink=G['face'],G['eyes'],G['blink']; w=lambda *a:list(a)
    face('Bob',dict(browInnerUp=w((1,.4),(50,.8),(108,.6)),eyeWide=w((1,.2),(50,.5),(108,.3)),mouthSmile=w((1,.3),(70,.5),(108,.8)),eyeBlink=blink([22,64,98])))
    face('Luna',dict(browInnerUp=w((1,.2),(40,.6),(108,.4)),eyeWide=w((1,.1),(34,.4),(80,.2)),jawOpen=w((1,0),(36,.10),(70,.02)),mouthSmile=w((1,.3),(40,.4),(90,.9)),eyeBlink=blink([12,58,96])))
