"""Ep 29: Luna looks over a wall with two mirrors in a sliding cardboard tube. The view in the glass is real ray tracing. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); import props; from props import Kit,smooth as sm,rot
BOOKS=[]; DESK_Z=0.; TOP=0.; XM=-1.25; ZL,ZU=1.44,2.86; HM=.46; UP0,UP1=14,66; DROP=.62; BLOCK=1.36; HW=2.58
who=dict(Bob=('ep005:K',(2.25,.0,BLOCK,-62),0),Luna=('ep009:U',(-2.42,.0,0,40),0)); bn=((-1.2,-6.4,3.8),(0,-.2,1.6),300)
SHOTS={s:dict(N=n,who=['Bob','Luna'],cast=who,bounce=bn) for s,n in(('H',130),('T',150),('E',150))}
low=lambda s,f:DROP if s=='H' else (0. if s=='E' else DROP*(1-sm(UP0,UP1,f)))
def set_(G):
    K=Kit(G); bpy=K.bpy; shot=G['shot']; K.park(); cb=K.mat('cardboard',(.50,.33,.18),rough=.85,bump=(40,.12)); ci=K.mat('cardboardedge',(.40,.26,.14),rough=.9); mi=K.mat('mirror',(.94,.95,.95),rough=0,metal=1); fr=K.mat('mirrorback',(.05,.05,.055),rough=.4); wd=K.wood('wallwood',(.30,.15,.07),(.52,.30,.15),axis=1); bl=K.wood('block',(.62,.40,.20),(.80,.60,.36))
    t=.045
    # lower part, open towards the camera; upper part slides behind and inside it
    def part(tag,zc,sg):
        """sg -1: opening to Luna, light arrives from above; +1: opening over the wall, light leaves downwards"""
        o=[]; a=sg*math.pi/4
        o.append(K.box(f'mirror{tag}',(HM*2.62,HM*1.86,.022),(XM,0,zc),mi,0,(0,-math.pi/4,0)))
        n=np.array([-1,0,1])/math.sqrt(2)*(1 if sg<0 else -1); o.append(K.box(f'mirrorbk{tag}',(HM*2.70,HM*1.94,.05),tuple(np.array([XM,0,zc])-n*.038),fr,.006,(0,-math.pi/4,0)))
        return o
    w=HM+.03; y=HM+.02
    L=part('L',ZL,-1)+[K.box('tubeLback',(2*w,t,1.62),(XM,y+t/2,ZL-HM+.79),cb,.004),K.box('tubeLfar',(t,2*y,1.62),(XM+w+t/2,0,ZL-HM+.79),cb,.004),K.box('tubeLnear',(t,2*y,.62),(XM-w-t/2,0,ZL+HM+.36),cb,.004),K.box('tubeLbase',(2*w+2*t,2*y,t),(XM,0,ZL-HM-.03),cb,.004),K.box('foot',(1.0,.95,ZL-HM-.055),(XM,0,(ZL-HM-.055)/2),bl,.03)]
    U=part('U',ZU,1)+[K.box('tubeUback',(2*w-.03,t,1.62),(XM,y-t/2-.004,ZU+HM-.79),ci,.004),K.box('tubeUnear',(t,2*y-.10,.80),(XM-w+t/2+.004,-.02,ZU+HM-.38),ci,.004),K.box('tubeUtop',(2*w-.02,2*y-.06,t),(XM,-.01,ZU+HM+.03),ci,.004)]
    props.ride(K,U,lambda f:np.array([[1,0,0,0],[0,1,0,0],[0,0,1,-low(shot,f)],[0,0,0,1.]]))
    # wall of planks
    for i in range(3): K.box(f'plank{i}',(.20,3.1,HW/3-.012),(-.12,.25,HW/3*(i+.5)),wd,.025)
    for s in(-1,1): K.box(f'wallfoot{s}',(.72,.16,.16),(-.12,.25+s*1.30,.08),wd,.02)
    K.box('blockBob',(1.36,1.36,BLOCK),(2.25,.0,BLOCK/2),bl,.045)
def faces(G,shot):
    face,eyes,blink=G['face'],G['eyes'],G['blink']; w=lambda *a:list(a); T=shot!='H'
    face('Bob',dict(browInnerUp=w((1,.1),(50,.2),(108,.1)),eyeWide=w((1,.05),(108,.1)),jawOpen=w((1,.02),(100,.03)),mouthSmile=w((1,.4),(70,.6),(108,.7)),eyeBlink=blink([22,74,108,137])))
    face('Luna',dict(browInnerUp=w((1,.3),(46,.4),(80,.8 if T else .4),(130,.5)),eyeWide=w((1,.1),(60,.2),(80,.6 if T else .2),(120,.3)),mouthSmile=w((1,.1),(60,.2),(90,1. if T else .2)),eyeBlink=blink([12,52,98,134])))
