"""Ep 16: a big old silver coin spins down beside Bob and Luna. Units: 1 = 4 cm; z 0 = desk. Motion: spin.py (4 times slower)."""
import sys,math,os,runpy,numpy as np; sys.path.insert(0,'pipeline/v4'); import props; from props import Kit,smooth as sm
BOOKS=[]; DESK_Z=0.; TOP=0.; _H='episodes_v2/episode-016'; SP=runpy.run_path(_H+'/spin.py'); R,TH=SP['R'],SP['TH']
bn=((-1.2,-5.0,2.6),(0,-.2,1.),300); K1=('ep005:K',(1.55,-.25,0,165),0); U1=('ep009:U',(-1.5,-.25,0,10),0)
SHOTS=dict(S=dict(N=130,who=['Bob','Luna'],cast=dict(Bob=K1,Luna=U1),bounce=bn),F=dict(N=130,who=['Bob','Luna'],cast=dict(Bob=K1,Luna=U1),bounce=bn),
 E=dict(N=108,who=['Bob','Luna'],cast=dict(Bob=('ep005:K',(1.25,-.35,0,160),0),Luna=('ep009:U',(0,0,TH,-60),0)),bounce=bn))
def set_(G):
    K=Kit(G); bpy=K.bpy; shot=G['shot']; K.park(); n=K.T; st=39
    if shot=='S': q=SP['solve'](n,1.40,end=.62)
    elif shot=='F': q=SP['solve'](n,.68,stop=39+96)
    else: q=np.zeros((n,3)); q[:,1]=.6
    print('TILT',np.degrees(q[39::16,0]).round(0)); ag=K.mat('silver',(.66,.65,.62),rough=.24,metal=1,bump=(60,.05)); dk=K.mat('tarnish',(.20,.19,.17),rough=.5,metal=1)
    # generic medal: raised rim with beads, reeded edge, sun with rays on one side, a leaf wreath on the other
    c=K.lathe('coin',[(0,-TH*.30),(R*.88,-TH*.30),(R*.90,-TH*.5),(R*.985,-TH*.5),(R,-TH*.40),(R,TH*.40),(R*.985,TH*.5),(R*.90,TH*.5),(R*.88,TH*.30),(0,TH*.30)],ag); P=[c]
    for i in range(110): a=i/110*2*math.pi; o=K.box(f'reed{i}',(.012,.010,TH*.74),(0,0,0),ag,.002); o.data.transform(K.M.Rotation(a,4,'Z')@K.M.Translation((R,0,0))); P.append(o)
    for s in(1,-1):
        h=TH*.30*s
        for i in range(48): a=i/48*2*math.pi; o=K.cyl(f'bead{i}',.011,.012,(0,0,0),ag,bev=.004,n=12); o.data.transform(K.M.Translation((R*.83*math.cos(a),R*.83*math.sin(a),h))); P.append(o)
        if s>0:
            o=K.lathe('sun',[(0,.018),(R*.20,.014),(R*.26,0)],ag); o.data.transform(K.M.Translation((0,0,h))); P.append(o)
            for i in range(16): a=i/16*2*math.pi; l=R*(.40 if i%2 else .30); V=[(R*.29,-.022,0),(R*.29,.022,0),(R*.29+l,0,0),(R*.29+l*.25,0,.018)]; o=K.mesh(f'ray{i}',V,[(0,2,3),(1,3,2),(0,3,1)],ag); o.data.transform(K.M.Translation((0,0,h))@K.M.Rotation(a,4,'Z')); P.append(o)
        else:
            for i in range(26):
                g=-1 if i%2 else 1; a=-math.pi/2+g*(.25+(i//2)*.20); V=[(0,0,0),(.05,.022,.004),(.105,0,0),(.05,-.022,.004),(.05,0,.016)]; o=K.mesh(f'leaf{i}',V,[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],ag); o.data.transform(K.M.Translation((R*.60*math.cos(a),R*.60*math.sin(a),h))@K.M.Rotation(math.pi,4,'X')@K.M.Rotation(-(a+g*math.pi/2+g*(.5 if (i//2)%2 else -.5)),4,'Z')); P.append(o)
    root=bpy.data.objects.new('coin_root',None); K.col.objects.link(root)
    for o in P: o.parent=root
    root.rotation_mode='QUATERNION'; prev=None
    for i in range(n):
        a,ph,ps=q[i]; f=K.F0+i; m=K.M.Rotation(ph,3,'Z')@K.M.Rotation(a,3,'Y')@K.M.Rotation(-ps,3,'Z'); u=m.to_quaternion()
        if prev and prev.dot(u)<0: u.negate()
        prev=u.copy(); root.rotation_quaternion=u; root.location=(0,0,R*math.sin(a)+TH/2*math.cos(a)); root.keyframe_insert('rotation_quaternion',frame=f); root.keyframe_insert('location',frame=f)
def faces(G,shot):
    face,eyes,blink=G['face'],G['eyes'],G['blink']; w=lambda *a:list(a); e=1 if shot=='E' else 0
    face('Bob',dict(browInnerUp=w((1,.3),(50,.8),(108,.6)),eyeWide=w((1,.2),(50,.6),(108,.4)),jawOpen=w((1,.02),(50,.16),(108,.06)),mouthSmile=w((1,.2+.4*e),(108,.4+.5*e)),eyeBlink=blink([22,58,94])))
    face('Luna',dict(browInnerUp=w((1,.2),(60,.4),(108,.3)),eyeWide=w((1,.1),(50,.3),(108,.2)),mouthSmile=w((1,.3+.3*e),(108,.5+.4*e)),eyeBlink=blink([16,62,96])))
