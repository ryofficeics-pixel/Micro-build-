"""Ep 10: a jumbo paper clip floats under a horseshoe magnet, tied down by two threads, and Bob hangs from it. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); import props; from props import Kit,smooth as sm
BOOKS=[]; DESK_Z=0.; TOP=0.; UPZ=1.7; GAP=.13; ZP=2.75      # ZP: clip height in the shot without Bob
SHOTS=dict(H=dict(N=130,who=['Bob'],cast=dict(Bob=('ep008:D',(0,0,UPZ,0),0,'grip')),bounce=((-1.4,-5.0,4.2),(0,0,3.0),320)),
 P=dict(N=108,who=['Bob','Luna'],cast=dict(Bob=('ep005:K',(1.05,-.35,0,-110),0),Luna=('ep009:U',(-1.05,-.1,0,-20),0)),bounce=((1.4,-5.0,2.8),(0,0,1.4),320)),
 U=dict(N=108,who=['Luna'],cast=dict(Luna=('ep009:U',(0,0,0,-30),0)),bounce=((1.4,-4.6,2.4),(0,0,1.3),260)))
def gem(L=1.25,H=.24,r=.02):
    """gem clip outline in its own plane (u along, v up), v=0 is the lower outer wire"""
    P=[]; arc=lambda cu,cv,R,a,b:[(cu+R*math.cos(math.radians(q)),cv+R*math.sin(math.radians(q))) for q in np.linspace(a,b,16)]; a=H/2; h=L/2
    P+=[(-h*.35,0)]+arc(h-a,a,a,-90,90)+arc(-h+a*1.0+.0,a+.012,a-.012,90,270)[:-1]; P+=arc(h-.36,a,a-.045,-90,90)+[(-h*.45,H-.045)]; return P
def magnet(K,at):
    red=K.mat('magred',(.50,.012,.012),rough=.32,coat=.6,noise=(9,(.42,.010,.010))); st=K.mat('magsteel',(.62,.62,.63),rough=.28,metal=1,bump=(30,.12)); R,w,d=.36,.30,.36; Z=1.0; path=[(R,z) for z in np.linspace(0,Z,14)]+[(R*math.cos(a),Z+R*math.sin(a)) for a in np.linspace(0,math.pi,26)[1:-1]]+[(-R,z) for z in np.linspace(Z,0,14)]; V=[];F=[]; b=.035
    sec=[(-w/2+b,-d/2),(w/2-b,-d/2),(w/2,-d/2+b),(w/2,d/2-b),(w/2-b,d/2),(-w/2+b,d/2),(-w/2,d/2-b),(-w/2,-d/2+b)]; n=len(sec); pts=np.array(path); tg=np.gradient(pts,axis=0); tg/=np.linalg.norm(tg,axis=1)[:,None]
    for (x,z),t in zip(pts,tg):
        for s_,y in sec: V.append((x+t[1]*s_,y,z-t[0]*s_))
    for i in range(len(pts)-1): F+=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for j in range(n)]
    F+=[tuple(range(n))[::-1],tuple((len(pts)-1)*n+j for j in range(n))]; o=K.mesh('magnet',V,F,red,False,at); o.data.materials.append(st)
    for p in o.data.polygons:
        if p.center.z<.34: p.material_index=1
        p.use_smooth=len(p.vertices)==4
    return o
def set_(G):
    K=Kit(G); shot=G['shot']; K.park(); steel=K.mat('wire',(.70,.71,.73),rough=.16,metal=1); th=K.mat('cotton',(.80,.10,.07),rough=.9); g=np.array(gem()); S=np.linspace(0,1,24)
    pinm=K.mat('pin',(.03,.17,.45),rough=.25,coat=.6); needle=K.mat('needle',(.8,.8,.8),rough=.15,metal=1)
    def pin(i,x,y): K.lathe(f'pin{i}',[(0,.02),(.17,.02),(.18,.05),(.17,.08),(.09,.12),(.075,.30),(.10,.36),(.15,.39),(.16,.42),(.14,.45),(0,.46)],pinm,(x,y,.0)); return np.array([x,y,.16])
    if shot=='U': return
    if shot=='H':
        l,r=K.fist('Bob','l'),K.fist('Bob','r'); q=np.arange(K.T)<26; l=np.where(q[:,None],l[26],l); r=np.where(q[:,None],r[26],r); mid=(l+r)/2; d=l-r; d/=np.linalg.norm(d,axis=1)[:,None]; print('CLIP wobble',np.ptp(mid[40:],0).round(3),'z',mid[40:,2].mean().round(2))
        m0=mid[40:].mean(0); aa=np.degrees(np.arctan2(d[:,1],d[:,0])); print('ANGLE',np.ptp(aa[40:]).round(1),'tilt',np.degrees(np.arcsin(d[40:,2])).min().round(1),np.degrees(np.arcsin(d[40:,2])).max().round(1)); dm=d[40:].mean(0); dm/=np.linalg.norm(dm); dm[2]=0; dm/=np.linalg.norm(dm); d=dm+(d-dm)*.12; d/=np.linalg.norm(d,axis=1)[:,None]; up=np.array([0,0,1.])
    else:
        # the magnet is lifted a little; past the edge the clip drops (slow motion, 1/3 speed)
        dm=np.array([1,.0,0]); dm/=np.linalg.norm(dm); m0=np.array([0,.35,ZP]); up=np.array([0,0,1.]); f=np.arange(K.F0,K.F0+K.T); t0=62; g_=245/900/9; u=np.maximum(f-t0,0.); z=ZP-.5*g_*u*u; tl=math.sqrt(2*(ZP-.05)/g_)
        b=u-tl; vb=g_*tl*.28; z=np.where(b>0,np.maximum(.05,.05+vb*b-.5*g_*b*b),z); w_=.02*np.sin(f*.55)*(f<t0); mid=np.stack([m0[0]+w_*.4,np.full(len(f),m0[1])+.1*w_-.25*np.minimum(1,u/tl),z],1); roll=np.minimum(1,u/tl)*.35; d=np.stack([np.cos(roll*.8),np.sin(roll*.8)*.4,np.sin(roll)*np.where(b>0,np.maximum(0,1-b/6),1)],1); d/=np.linalg.norm(d,axis=1)[:,None]
    C=mid[:,None]+d[:,None]*g[None,:,0:1]+up*g[None,:,1:2]; K.tube('Bob_clip' if shot=='H' else 'clip',C,.022,steel,10)
    top=m0+up*(.24+.022+GAP); o=magnet(K,tuple(top)); a=math.atan2(dm[1],dm[0]); o.rotation_euler=(0,0,a); cord=K.mat('cord',(.42,.31,.18),rough=.9); lift=(lambda f:.22*sm(30,64,f)) if shot=='P' else (lambda f:0.)
    if shot=='P': K.key(o,lambda f:(tuple(top+up*lift(f)),(0,0,a)))
    K.tube('cord',[tuple(top+up*(1.40+z)) for z in np.linspace(0,14,8)],.03,cord,8)
    for i,sg in enumerate((1,-1)):
        e=mid+d*sg*.60+up*.10; p=pin(i,*(m0+dm*sg*1.15)[:2]); Ln=np.linalg.norm(e[40]-p)*1.004; L_=np.linalg.norm(e-p,axis=1); sag=np.sqrt(np.maximum(Ln**2-L_**2,0)*3/16); side=np.array([-dm[1],dm[0],0])*(-1 if i else -.6); X=p+(e-p)[:,None]*S[None,:,None]; hump=(4*S*(1-S))[None,:,None]*sag[:,None,None]; X=X+hump*side-np.array([0,0,1.])*np.minimum(hump*.8,np.maximum(X[...,2:3]-.02,0)*.9); X[...,2]=np.maximum(X[...,2],.02); K.tube(('Bob_thr%d' if shot=='H' else 'thr%d')%i,X,.012,th,6)
    if shot=='H':      # a long strip of card slides through the gap
        pm=K.mat('card',(.90,.80,.42),rough=.7,bump=(40,.15)); n=30; V=[(x,y,.03*math.sin(y*.8)*min(1,abs(y)/2)) for y in np.linspace(0,9,n) for x in(-.55,.55)]; s=K.mesh('strip',V,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n-1)],pm); s.modifiers.new('s','SOLIDIFY').thickness=.012; zc=float(top[2])-GAP*.5
        K.key(s,lambda f:((m0[0],m0[1]+2.6-3.3*sm(22,62,f)+3.2*sm(88,124,f),zc),(0,0,a)))
def faces(G,shot):
    face,eyes,blink=G['face'],G['eyes'],G['blink']; w=lambda *a:list(a)
    if shot in 'UP': face('Luna',dict(browInnerUp=w((1,.3),(30,.8),(108,.5)),browOuterUpLeft=w((1,.2),(30,.7),(108,.4)),eyeWide=w((1,.2),(30,.5),(64,.5),(70,.9),(108,.3)),jawOpen=w((1,.02),(30,.12),(64,.1),(72,.3),(108,.1)),mouthSmile=w((1,.1),(60,.4),(108,.8)),eyeBlink=blink([16,52,96])))
    if shot=='P': face('Bob',dict(browInnerUp=w((1,.4),(62,.5),(72,1.),(108,.5)),eyeWide=w((1,.2),(62,.2),(70,.9),(108,.3)),jawOpen=w((1,.05),(62,.05),(72,.4),(108,.12)),mouthSmile=w((1,.1),(80,.2),(108,.7)),eyeBlink=blink([22,58,94])))
    if shot=='H': face('Bob',dict(browInnerUp=w((1,.9),(60,.8),(130,.4)),eyeWide=w((1,.7),(60,.5),(130,.2)),jawOpen=w((1,.18),(50,.12),(130,.10)),mouthStretch=w((1,.4),(50,.2),(90,0)),mouthSmile=w((1,.0),(60,.2),(130,.8)),eyeBlink=blink([26,70,110])))
