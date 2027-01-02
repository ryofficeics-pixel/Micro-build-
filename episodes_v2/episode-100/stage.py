"""Ep 100: Bob stands on a turning plate and swings his arms: he only wiggles. Then he gives Luna one push. She turns slowly, two brass weights far out in her hands; she pulls them in and spins three times as fast; she stretches her arms again and slows down.
Scenes: B (Bob wiggles), S (Luna spins). Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,idle,smooth as sm,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; UP=np.array([0,0,1.]); NS=dict(B=150,S=330); ZP=.085; RP=.36; RO,RI=.40,.10; PUSH_=(8,24); IN=(112,134); OUT=(226,250); MB=4.5; IB=1.2; OM0=1.7; DRAG=.03      # plate; hands out and in (sideways); push; weights drawn in, let out; kilograms of a weight, body and plate (kg m2), spin after the push (rad/s)
r_=lambda f: RO-(RO-RI)*(sm(*IN,f)-sm(*OUT,f)); fwd=lambda f: .06+.15*(1-(r_(f)-RI)/(RO-RI))
side=lambda f: .20+r_(f) if r_(f)>.2 else .055+(r_(f)-RI)*3.45      # how far out the hands are
inert=lambda f: IB+2*(MB+1.2)*(side(f)**2+fwd(f)**2)
def solve():
    a=0.; O=[]; sub=20; dt=1/30/sub; L=0.
    for f in range(-39,NS['S']+6):
        O.append((a,L/inert(f)))
        for j in range(sub): t=f+j/sub; L=L*(1-DRAG*dt)+(OM0*inert(0)*(sm(*PUSH_,t+1/sub)-sm(*PUSH_,t)) if 0<t<40 else 0); a+=L/inert(t)*dt
    return O
SO=solve(); at=lambda f:SO[int(min(max(0,f+39),len(SO)-1))]
sway=lambda f: sm(24,40,f)*(1-sm(104,122,f))*math.sin((f-24)*2*math.pi/34.)      # Bob's arms to and fro
turn=lambda shot,f: at(f)[0] if shot=='S' else -math.radians(17)*sway(f)+math.radians(3)*sm(110,130,f)
def carry(shot):
    def c(f): a=turn(shot,f); M=np.eye(4); M[:2,:2]=[[math.cos(a),-math.sin(a)],[math.sin(a),math.cos(a)]]; return M
    return c
def weights(f,Sm):      # before the turning: she looks at the camera
    return {s:(np.array([k*side(f),Sm[1]-fwd(f)-.02,Sm[2]-.03-.12*(1-(r_(f)-RI)/(RO-RI))]),(k*(r_(f)-RI)/(RO-RI),-.55,.25),(0,-.15,-1.) if r_(f)>.3 else (-k*.5,.3,-.8),1.) for s,k in(('l',1),('r',-1))}
HAND=lambda f:np.array([math.cos(at(f)[0]+math.pi)*(.20+RO),math.sin(at(f)[0]+math.pi)*(.20+RO),ZP+1.33])      # about where her right hand is
def give(f,Sm): w=sm(1,5,f)*(1-sm(20,40,f)) if f>0 else 1.; g=HAND(min(f,19)); return {'r':(g+np.array([-.07,.06+.02*sm(18,28,f),-.01]),(.85,-.35,.25),(.25,-.96,0),max(w,1-sm(0,1,f)))}
def swing(f,Sm): u=sway(f); w=sm(6,22,f)*(1-sm(118,136,f)); return {s:(Sm+np.array([.34*u+k*.10,-.34+.10*abs(u),-.18]),(.55*u,-.9,.1),(-k*.9,0,-.3),w) for s,k in(('l',1),('r',-1))}
f0=lambda f,x,y:(0.,UP); fp=lambda f,x,y:(ZP,UP)
yw=lambda K_,a:(lambda f:(K_(f)[0]+a,)+tuple(K_(f)[1:]))      # the clips look 35 degrees aside: turn the head back
bob=lambda **q:dict(dict(clip='shrug2',start=lambda i:12+max(0,i)*.25,neck=.4),**q)
luna=lambda **q:dict(dict(clip='scare2',start=idle(.22),neck=.4),**q)
TAKES=dict(
 B=dict(N=NS['B'],cast=dict(Bob=bob(square='hands',x=0,y=0,stand=(0,0),aim=-90,floor=fp,start=lambda i:12+max(0,i)*.28,hold=swing,curl=(12,18,14),carry=carry('B'),keys=lambda f:(12*sway(f)+30*sm(116,132,f),-6+4*sm(60,100,f)+12*sm(112,128,f),0)),Luna=luna(x=1.02,y=.12,stand=(1.02,.12),aim=196,floor=f0,keys=lambda f:(56*sm(85,145,f),-3+2*sm(100,120,f),0)))),
 S=dict(N=NS['S'],cast=dict(Luna=luna(x=0,y=0,stand=(0,0),aim=-90,floor=fp,hold=weights,curl=(52,66,50),carry=carry('S'),keys=lambda f:(60*sm(85,145,f),-3+2*sm(90,120,f),0)),Bob=bob(x=-1.02,y=.27,stand=(-1.02,.27),aim=-12,floor=f0,hold=give,curl=(8,12,8),lift=lambda f:-6+5*sm(24,46,f),keys=lambda f:(8-10*sm(30,60,f),-4+5*sm(60,100,f)+4*sm(190,210,f),0)))))
for T_ in TAKES.values():
    for c in T_['cast'].values(): c['keys']=yw(c['keys'],33)
bn=((-1.2,-6.4,4.2),(0,-.2,1.5),300)
SHOTS={s:dict(N=NS[s],who=['Bob','Luna'],bounce=bn) for s in TAKES}
def set_(G_):
    K=Kit(G_); shot=G_['shot']; K.park(); import mathutils as mu; TT=range(K.F0,K.F0+K.T); wd=K.wood('postw',(.18,.09,.04),(.38,.21,.10),axis=0,rough=.45); wp=K.wood('platew',(.55,.35,.17),(.78,.55,.32),axis=0,rough=.42); st=K.mat('steel',(.72,.72,.74),rough=.12,metal=1); br=K.mat('brass',(.80,.56,.20),rough=.18,metal=1); rd=K.mat('redp',(.72,.04,.03),rough=.35,coat=.4); wh=K.mat('whitep',(.90,.89,.85),rough=.4)
    K.lathe('base',tight([(0,0),(.25,0),(.26,.006),(.25,.030),(.10,.036),(.10,ZP-.036),(0,ZP-.036)],mn=.03),wd,(0,0,0),96); K.lathe('bearing',tight([(0,ZP-.046),(.16,ZP-.046),(.165,ZP-.042),(.165,ZP-.034),(0,ZP-.034)],mn=.03),st,(0,0,0),96)
    o=[K.lathe('plate',tight([(0,ZP-.034),(RP-.006,ZP-.034),(RP,ZP-.028),(RP,ZP-.006),(RP-.006,ZP),(0,ZP)],mn=.03),wp,(0,0,0),128)]
    for i in range(12): q=K.box(f'tick{i}',(.045,.012,.002),(0,0,0),rd if i%12==9 else wh,.0005); q.data.transform(mu.Matrix.Rotation(2*math.pi*i/12,4,'Z')@mu.Matrix.Translation((RP-.035,0,ZP+.0008))); o.append(q)
    for f in TT:
        for q in o: q.rotation_euler=(0,0,turn(shot,f)); q.keyframe_insert('rotation_euler',frame=f)
    for s,k in(('l',1),('r',-1)):      # brass dumb-bells
        W=[K.cyl(f'bar{s}',.014,.15,(0,0,0),st,(0,0,0),.003)]+[K.cyl(f'bell{s}{j}',.052,.050,(0,0,0),br,(0,0,0),.010) for j in(-1,1)]
        for w,z in zip(W,(0,-.090,.090)): w.data.transform(mu.Matrix.Translation((0,0,z)))
        if shot=='B':
            for w in W: w.location=(.62+k*.10,-.40-.05*k,.053); w.rotation_euler=(math.pi/2,0,.5+k*.2)
            continue
        D=G_['perf'] if 'perf' in G_ else np.load(G_['ED']+'perf_S.npz') if 'ED' in G_ else np.load(__import__('os').path.join(__import__('os').environ['MB_V2_WORK'],'v4/ep100/perf_S.npz')); P=D[f'Luna_palm_{s}']; names=list(D['Luna_names'])
        for f in TT:
            i=int(np.clip(f-1,0,len(P)-1)); a=turn('S',f); R=mu.Matrix.Rotation(a,4,'Z'); p=mu.Vector(P[i])+R@mu.Vector((0,-.012,-.022)); u=(r_(f)-RI)/(RO-RI); d=R@mu.Vector((0,-1,.0))*u+R@mu.Vector((k*.25,0,1))*(1-u); q=mu.Vector((0,0,1)).rotation_difference(d)
            for w in W: w.rotation_mode='QUATERNION'; w.location=p; w.rotation_quaternion=q; w.keyframe_insert('location',frame=f); w.keyframe_insert('rotation_quaternion',frame=f)
def faces(G_,shot):
    face,b=G_['face'],G_['blink']; w=lambda *a:list(a); N=NS[shot]
    if shot=='B':
        face('Bob',dict(mouthPress=w((20,.2),(40,.8),(104,.8),(118,.1)),browDown=w((24,.1),(44,.7),(104,.7),(116,.0)),browInnerUp=w((112,.0),(128,1.),(N,1.)),jawOpen=w((112,.0),(130,.4),(N,.2)),mouthFrown=w((110,.0),(134,.4)),eyeBlink=b([16,58,90,124,142]))); face('Luna',dict(mouthSmile=w((1,.3),(60,.7),(110,1.),(N,1.)),browInnerUp=w((40,.1),(70,.7)),eyeBlink=b([26,74,120])))
    else:
        face('Luna',dict(mouthSmile=w((1,.5),(90,.7),(130,.6),(160,1.),(N,1.)),eyeWide=w((112,.0),(136,.9),(210,.4),(250,.0)),browInnerUp=w((112,.1),(136,.9),(N,.5)),jawOpen=w((112,.0),(138,.5),(220,.35),(250,.15)),eyeBlink=b([24,70,104,160,208,262,304]))); face('Bob',dict(mouthSmile=w((1,.4),(40,.6),(110,.6),(136,.1),(190,.8),(N,1.)),browInnerUp=w((116,.1),(138,1.),(N,.7)),eyeWide=w((116,.0),(138,1.),(220,.5),(260,.1)),jawOpen=w((116,.0),(140,.6),(200,.35),(N,.25)),eyeBlink=b([30,78,124,176,222,272,310])))
if __name__=='__main__': print('inertia',round(inert(0),2),round(inert(180),2),[(f,'%.1f rad/s %d deg'%(at(f)[1],math.degrees(at(f)[0])%360)) for f in(0,30,60,90,112,134,180,226,250,300,329)],'turns',[(f,round(at(f)[0]/6.283,1)) for f in(112,134,226,329)])
