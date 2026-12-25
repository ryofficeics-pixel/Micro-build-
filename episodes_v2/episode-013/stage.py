"""Ep 13: six wooden dominoes, each half as tall again; Bob tips the first. Units: 1 = 4 cm; z 0 = desk. Motion: chain.py (slow motion 1/2.5)."""
import sys,math,os,runpy,numpy as np; sys.path.insert(0,'pipeline/v4'); import props; from props import Kit,smooth as sm
_H=os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else 'episodes_v2/episode-013'; CH=runpy.run_path(os.path.join(_H,'chain.py')); H,TH,WD,X=CH['H'],CH['TH'],CH['WD'],CH['X']
W_=os.environ['MB_V2_WORK']+'/v4/'; TOP=0.; BOOKS=[]; DESK_Z=0.; T0=25
D_=np.load(W_+'ep007/perf_R.npz',allow_pickle=True); px=D_['push_x']; p0=D_['Bob_pose'][40,list(D_['Bob_names']).index('pelvis'),0,3]
BX=X[0]-TH[0]-(px[T0-1]-p0)-.01      # hips on frame 1 so that his palms meet the first domino on frame T0
HZ=.92; push=lambda f:0. if f<T0 else math.asin(min(.5,(px[int(min(f,149))]-px[T0-1])/HZ))
XL=X[5]; bn=((-.5,-5.4,3.4),(.4,0,1.2),340)
SHOTS=dict(G=dict(N=108,who=['Bob','Luna'],cast=dict(Bob=('ep005:K',(XL-TH[5]-1.35,-1.1,0,18),0),Luna=('ep009:U',(XL-TH[5]-2.35,-.55,0,42),0)),bounce=((XL-3.,-6,3.4),(XL-1.5,0,1.4),340)),
 D=dict(N=190,who=['Bob'],cast=dict(Bob=('ep007:R',(BX,0,0,0),0)),bounce=bn),
 E=dict(N=108,who=['Bob','Luna'],cast=dict(Bob=('ep005:K',(1.15,-1.5,0,-75),0),Luna=('ep009:U',(.10,-1.6,0,-32),0)),bounce=((-.5,-6.2,3.),(.6,-1,1.2),320)))
COL=[(.62,.035,.03),(.72,.30,.03),(.70,.50,.06),(.06,.30,.12),(.03,.16,.42),(.62,.035,.03)]
def set_(G):
    K=Kit(G); bpy=K.bpy; shot=G['shot']; K.park(); st,pl=G['st'],G['place']; pl(st['eraser'],-4.8,2.6,rz=.4); pl(st['pencil_new_a'],-8.4,5.6,rz=1.2); pl(st['pen_fancy'],-6.9,7.2,rz=1.0)
    for o in bpy.data.objects:      # keep the shelf books clear of the big one
        if o.name.startswith('book_'): o.location.y+=2.5
    if shot=='D':
        A,h=CH['solve'](range(1,G['T']-39),T0,push); print('HITS',h); A=np.concatenate([np.repeat(A[:1],40,0),A])[:G['T']]
    else: A=np.zeros((G['T'],6)) if shot=='G' else np.repeat(CH['group'](5,math.pi/2)[None] if False else np.array(CH['group'](5,math.pi/2))[None],G['T'],0)
    pip=K.mat('pips',(.88,.84,.74),rough=.45)
    for i in range(6):
        h,t,w=H[i],TH[i],WD[i]; m=K.wood(f'dom{i}',tuple(c*.72 for c in COL[i]),COL[i],axis=2,rough=.36,scale=1.6/h**.5); o=K.box(f'domino{i}',(t,w,h),(0,0,0),m,min(.05,.10*t+.012)); o.data.transform(K.M.Translation((-t/2,0,h/2)))      # origin on the front bottom edge
        parts=[o]
        def pips(n,zc):
            q=w*.25; P={1:[(0,0)],2:[(-q,-q),(q,q)],3:[(-q,-q),(0,0),(q,q)],4:[(-q,-q),(q,q),(-q,q),(q,-q)],5:[(-q,-q),(q,q),(-q,q),(q,-q),(0,0)],6:[(-q,-q),(q,q),(-q,q),(q,-q),(-q,0),(q,0)]}[n]
            for y,z in P:
                for side in(0,1): c=K.cyl(f'pip{i}',w*.075,.012,(0,0,0),pip,bev=.003,n=32); c.data.transform(K.M.Translation((.002 if side else -t-.002,y,zc+z))@K.M.Rotation(math.pi/2,4,'Y')); parts.append(c)
        pips(i+1,h*.75); pips(6-i if 6-i>0 else 1,h*.27)
        for side in(0,1): c=K.box(f'bar{i}',(.012,w*.74,h*.012),(0,0,0),pip,0); c.data.transform(K.M.Translation((.002 if side else -t-.002,0,h/2))); parts.append(c)
        for c in parts:
            if shot=='D':
                shake=0.
                K.key(c,lambda f,i=i:((X[i],0,.0),(0,float(A[min(max(f-G['F0'],0),len(A)-1),i]),0)))
            else: c.location=(X[i],0,0); c.rotation_euler=(0,float(A[0,i]),0)
def faces(G,shot):
    face,eyes,blink=G['face'],G['eyes'],G['blink']; w=lambda *a:list(a)
    if shot=='D': face('Bob',dict(browDownLeft=w((1,.4),(40,.4),(60,0)),browDownRight=w((1,.4),(40,.4),(60,0)),mouthPress=w((1,.4),(40,.5),(60,.0)),browInnerUp=w((44,0),(70,.8),(150,.8)),eyeWide=w((44,0),(70,.6),(150,.5)),mouthSmile=w((1,0),(50,.1),(90,.8),(150,.9)),eyeBlink=blink([12,58,100]))); return
    face('Bob',dict(browInnerUp=w((1,.6),(50,.9),(108,.7)),eyeWide=w((1,.3),(50,.6),(108,.4)),jawOpen=w((1,.05),(50,.18),(108,.08)),mouthSmile=w((1,.1 if shot=='G' else .6),(108,.2 if shot=='G' else .95)),eyeBlink=blink([22,58,94])))
    face('Luna',dict(browInnerUp=w((1,.3),(60,.6),(108,.5)),mouthSmile=w((1,.2 if shot=='G' else .7),(108,.6 if shot=='G' else .95)),eyeWide=w((1,.2),(50,.4),(108,.2)),eyeBlink=blink([16,62,96])))
