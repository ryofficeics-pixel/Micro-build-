"""Ep 42: Luna's box camera has no lens, just a pinhole. Bob waves and dances in front of it; inside he hangs upside down. Luna pulls the paper back with both hands and he grows. Bob is really photographed from the pinhole, frame by frame (post.py); every point of the screen shows what a straight line through the hole meets.
Scenes: H (he waves, she peeks in), T (she pulls, he dances). Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm
BOOKS=[]; DESK_Z=0.; TOP=0.; HO=np.array([0.,0.,.86]); A=np.array([.8,-.6,0.]); W=np.array([.6,.8,0.]); UP=np.array([0,0,1.]); LB,HB,WB=1.60,1.62,1.60; DB=1.95; FOV=.95      # hole; direction hole -> Bob; sideways; box length, height, width; distance to Bob
PB=HO+A*DB; RODL,RODZ=.78,.98; NS=dict(H=160,T=190); Q1,Q2=42,112; fl=lambda f,x,y:(0.,np.array([0,0,1.]))
def dist(shot,f): return 1.05 if shot=='H' else .88+.52*sm(Q1,Q2,f)      # hole to screen
at=lambda a,w,z=0.: HO*[1,1,0]-A*a+W*w+UP*z
def rod(f,Sm):      # both hands on the handle of the screen
    a=dist('T',f)+RODL; w=sm(2,16,f)*(1-sm(Q2+14,Q2+36,f)); return {s:(at(a-.02-.09*(k<0),k*.034,RODZ),tuple(A+[0,0,.35]),tuple(-k*W),w) for s,k in(('l',1),('r',-1))}
def dance(f,Sm):      # both arms high, swinging from side to side
    w=sm(4,24,f); q=f*2*math.pi/52; sw=math.sin(q); return {s:(Sm-W*(k*.31+.10*sw)+UP*(.44-.07*abs(sw)+.05*k*sw)-A*.06,tuple(-W*(.45*sw)+UP),tuple(-A*.9+W*k*.3),w) for s,k in(('l',1),('r',-1))}
LH,LT=at(2.25,-.62),at(2.16,0.)
TAKES=dict(
 H=dict(N=NS['H'],cast=dict(Bob=dict(clip='wave1',start=lambda i:12+48*(.5-.5*math.cos(max(0,i)*2*math.pi/96)),x=PB[0],y=PB[1],stand=(PB[0],PB[1]),aim=143,floor=fl,neck=.4),
                            Luna=dict(clip='scare2',start=lambda i:150+max(0,i)*.5,x=LH[0],y=LH[1],stand=(LH[0],LH[1]),aim=-12,floor=fl,neck=.4,lift=lambda f:-10+5*math.sin(f*.5)*sm(30,44,f)*(1-sm(96,120,f)),keys=lambda f:(0,-4,0)))),
 T=dict(N=NS['T'],cast=dict(Bob=dict(clip='shrug2',start=lambda i:12+max(0,i)*.5,hold=dance,lift=4,x=PB[0],y=PB[1],stand=(PB[0],PB[1]),aim=143,floor=fl,neck=.4),
                            Luna=dict(clip='shrug2',start=lambda i:12+max(0,i)*.5,x=LT[0],y=LT[1],stand=(LT[0],LT[1]),aim=-37,floor=fl,neck=.4,lift=lambda f:-24+28*sm(Q1,Q2,f),keys=lambda f:(-22*sm(Q2+10,Q2+30,f),-4,0),hold=rod))))
bn=((-1.2,-6.4,4.2),(0,-.2,1.2),300)
SHOTS={s:dict(N=NS[s],who=['Bob','Luna'],bounce=bn) for s in TAKES}
def set_(G):
    K=Kit(G); shot=G['shot']; K.park(); bpy=K.bpy; TT=range(K.F0,K.F0+K.T); ins=K.mat('blackcard',(.022,.021,.020),rough=.9); br=K.mat('carton',(.40,.26,.15),rough=.85); yaw=math.atan2(-A[1],-A[0])
    def P(a,w,z): return HO*[1,1,0]-A*a+W*w+UP*z
    def slab(n,a0,a1,w0,w1,z0,z1,m): V=[P(a,w,z) for a in(a0,a1) for w in(w0,w1) for z in(z0,z1)]; return K.mesh(n,V,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m,False)
    h=WB/2; t=.035; slab('floorc',0,LB,-h,h,.004,t,ins); slab('roofc',0,LB,-h,h,HB-t,HB,ins); slab('roofo',-.001,LB+.001,-h-.001,h+.001,HB,HB+.012,br); slab('sidec',0,LB,h-t,h,t,HB-t,ins); slab('endc',LB-t,LB,-h,h,t,HB-t,ins)
    # front wall with the hole: four pieces around a square opening, covered by a small foil with a round hole
    q=.10; z=HO[2]
    for i,(w0,w1,z0,z1) in enumerate(((-h,-q,t,HB-t),(q,h,t,HB-t),(-q,q,t,z-q),(-q,q,z+q,HB-t))): slab(f'front{i}',0,t,w0,w1,z0,z1,ins); slab(f'fronto{i}',-.012,0,w0-(w0==-h)*.001,w1,z0-(z0==t)*t,z1+(z1==HB-t)*t,br)
    n=48; R=.014; V=[]; fo=K.mat('foil',(.70,.71,.73),rough=.28,metal=1)
    for r in(R,.13): V+=[P(-.016,r*math.cos(a)*(1 if r==R else 1/max(abs(math.cos(a)),abs(math.sin(a)))),z+r*math.sin(a)*(1 if r==R else 1/max(abs(math.cos(a)),abs(math.sin(a))))) for a in np.linspace(0,2*np.pi,n,endpoint=False)]
    K.mesh('foil',V,[(j,(j+1)%n,n+(j+1)%n,n+j) for j in range(n)],fo,False)
    # the screen: white paper in a frame, sliding in the box; its picture comes from the images made by post.py
    m,tr,p=K.nt('screen'); N=tr.nodes.new; k=tr.links.new; tr.nodes.remove(p); u=next(x for x in tr.nodes if x.type=='OUTPUT_MATERIAL'); ge=N('ShaderNodeNewGeometry')
    def vm(op,a,b):
        x=N('ShaderNodeVectorMath'); x.operation=op
        for i,y in enumerate((a,b)): k(y,x.inputs[i]) if hasattr(y,'links') else setattr(x.inputs[i],'default_value',tuple(y))
        return x.outputs['Value' if op=='DOT_PRODUCT' else 'Vector']
    def mt(op,a,b):
        x=N('ShaderNodeMath'); x.operation=op
        for i,y in enumerate((a,b)): k(y,x.inputs[i]) if hasattr(y,'links') else setattr(x.inputs[i],'default_value',y)
        return x.outputs[0]
    d=vm('SUBTRACT',tuple(HO),ge.outputs['Position']); da=vm('DOT_PRODUCT',d,A); cm=N('ShaderNodeCombineXYZ')
    for i,e in((0,-W),(1,UP)): k(mt('ADD',mt('DIVIDE',mt('DIVIDE',vm('DOT_PRODUCT',d,e),da),2*FOV),.5),cm.inputs[i])
    ti=N('ShaderNodeTexImage'); ti.name='pin'; ti.extension='EXTEND'; k(cm.outputs[0],ti.inputs[0]); em=N('ShaderNodeEmission'); k(ti.outputs[0],em.inputs[0]); k(mt('DIVIDE',1.9,mt('MULTIPLY',da,da)),em.inputs[1]); df=N('ShaderNodeBsdfDiffuse'); df.inputs[0].default_value=(.10,.10,.10,1); ad=N('ShaderNodeAddShader'); k(em.outputs[0],ad.inputs[0]); k(df.outputs[0],ad.inputs[1]); k(ad.outputs[0],u.inputs[0])
    g=h-t-.02; fw=K.wood('frame',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); pp=slab('paper',0,.012,-g+.04,g-.04,t+.05,HB-t-.06,m); L=[pp]+[slab(f'fr{i}',-.012,.04,*c,fw) for i,c in enumerate(((-g,-g+.05,t+.002,HB-t-.02),(g-.05,g,t+.002,HB-t-.02),(-g+.05,g-.05,t+.002,t+.052),(-g+.05,g-.05,HB-t-.07,HB-t-.02)))]
    rd=K.tube('rod',[at(.02,0,RODZ),at(RODL,0,RODZ)],.030,K.wood('rodwood',(.55,.30,.12),(.78,.52,.28),rough=.5),14); L.append(rd)
    for f in TT:
        for o in L: o.location=-A*dist(shot,f); o.keyframe_insert('location',frame=f)
def faces(G,shot):
    face,b=G['face'],G['blink']; w=lambda *a:list(a); N=NS[shot]
    if shot=='H':
        face('Bob',dict(mouthSmile=w((1,.8),(N,1.)),jawOpen=w((1,.1),(30,.3),(80,.1),(120,.3)),browInnerUp=w((1,.3),(N,.4)),eyeBlink=b([24,76,130])))
        face('Luna',dict(mouthSmile=w((1,.6),(40,1.),(N,1.)),jawOpen=w((10,.05),(36,.45),(70,.2),(100,.5),(140,.25)),eyeSquint=w((1,.1),(40,.6),(N,.4)),browInnerUp=w((1,.4),(50,.2)),eyeBlink=b([18,72,126])))
    else:
        face('Bob',dict(mouthSmile=w((1,.8),(N,1.)),jawOpen=w((1,.1),(60,.35),(110,.15),(150,.4)),browOuterUpLeft=w((1,.2),(90,.5)),eyeBlink=b([30,88,142])))
        face('Luna',dict(mouthPress=w((1,.3),(Q2-10,.3),(Q2,.0)),mouthSmile=w((60,.2),(Q2,.8),(N,1.)),eyeWide=w((60,.0),(Q2,.4),(N,.1)),jawOpen=w((Q2-6,.0),(Q2+12,.35),(N,.15)),eyeBlink=b([22,74,Q2+24,170])))
if __name__=='__main__': print('Bob',PB.round(2),'Luna',LT.round(2),'picture height at f 1,160:',[round(1.7*dist('T',f)/DB,2) for f in(1,160)])
