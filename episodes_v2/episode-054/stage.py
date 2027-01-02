"""Ep 54: from the very top of a shelf Luna drops a strip of paper. Folded shut it comes down like a stone and smacks down right behind Bob, who leaps away in fright. With two wings open it spins all by itself, comes down three times slower, and Bob gets dizzy watching.
Scenes: U (up on the shelf), S (shut, Bob below), O (open, Bob below). Their time runs 8 times slower than ours. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,runpy,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm
BOOKS=[]; DESK_Z=0.; TOP=0.; UP=np.array([0,0,1.]); _H=os.path.dirname(os.path.abspath(__file__)); _S=runpy.run_path(_H+'/solve.py'); BL=.92; LB=_S['RB']*25; HD=_S['H']*25; CONE=math.radians(7); PIT=_S['PITCH']; NS=dict(U=150,S=215,O=215)
O_,C_=_S['drop'](330,True),_S['drop'](330,False); LO,LC=[int(np.argmax(q[:,0]<=-_S['H']+1e-9)) for q in(O_,C_)]; REL=dict(U=52,S=58-LC,O=122-LO); ZS=3.3; HU=ZS+.46      # shelf, lower tip of the strip in her hands
XH,YH=dict(U=0.,S=0.,O=-.15),dict(U=-.40,S=0.,O=0.)
def topple(f,l,end): t=max(0.,f-l-4)/22.; return end*min(1.,t*t)-(0 if t<1 else .035*end*abs(math.sin((t-1)*7))*math.exp(-(t-1)*3))
def zt(shot,f):
    """height of the lower tip"""
    k=min(max(0,f-REL[shot]),329)
    if shot=='U': return HU+C_[k,0]*25
    return .04+HD+(O_ if shot=='O' else C_)[k,0]*25
fl=lambda f,x,y:(0.,UP); fu=lambda f,x,y:(ZS,UP); XB=dict(S=-.52,O=1.80)
def pinch(f,Sm):      # the strip between her palms, until she opens them
    g=.012+.26*sm(REL['U'],REL['U']+5,f); w=1-sm(REL['U']+30,REL['U']+50,f); return {s:(np.array([-k*g*-1,YH['U']+.02,HU+BL-.14]),(-k*.15,-.8,.55),(-k,0,0),w) for s,k in(('l',1),('r',-1))}
def ready(f,Sm):      # palms up, ready to catch; then he throws them up
    w=1-sm(36,52,f); return {s:(Sm+np.array([-.36,-k*.15,-.16]),(-.90,0,.35),(-.25,0,-.95),w) for s,k in(('l',1),('r',-1))}
def guide(f,Sm):      # both hands hover round the slow one on its way down
    z=min(max(zt('O',f)+.55,.95),1.66); w=sm(20,40,f)*(1-sm(150,172,f)); return {s:(np.array([XB['O']-.46,-k*.22,z]),(-.8,k*.2,.5),(-.45,k*.25,.8),w) for s,k in(('l',1),('r',-1))}
yw=lambda K_,a:(lambda f:(K_(f)[0]+a,)+tuple(K_(f)[1:]))      # the clips look 35 degrees aside: turn the head back
spin=lambda f:O_[min(max(0,f-REL['O']),329),1]
TAKES=dict(
 U=dict(N=NS['U'],cast=dict(Luna=dict(clip='scare2',start=lambda i:150+max(0,i)*.3,x=0,y=.10,stand=(0,.10),aim=-90,floor=fu,neck=.4,hold=pinch,lift=lambda f:-7-10*sm(REL['U']+4,REL['U']+22,f),keys=lambda f:(33+66*sm(70,140,f),2+26*sm(REL['U']+2,REL['U']+18,f)+12*sm(85,110,f),0)))),
 S=dict(N=NS['S'],cast=dict(Bob=dict(clip='surp1',start=lambda i:82+.4*min(max(0,i),60)+max(0,i-60)*.95,x=XB['S'],y=0,stand0=(XB['S'],0),aim=180,floor=fl,neck=.4,hold=ready,keys=lambda f:(0,-24*(1-sm(44,56,f))+8*sm(160,185,f),0)))),
 O=dict(N=NS['O'],cast=dict(Bob=dict(clip='shrug2',start=lambda i:12+max(0,i)*.3,x=XB['O'],y=0,stand=(XB['O'],0),aim=180,floor=fl,neck=.4,hold=guide,lift=lambda f:6*(1-sm(60,100,f))-10*sm(90,118,f)+8*sm(150,176,f),
                            keys=lambda f:(33+(16*math.sin(f*.42)*sm(30,50,f)+14*math.sin(f*.30)*sm(140,156,f))*(1-sm(190,212,f)),-34*(1-sm(50,110,f))+18*sm(70,112,f)-14*sm(146,170,f),(10*math.cos(f*.42)*sm(30,50,f)*(1-sm(128,142,f))+13*math.cos(f*.30)*sm(140,156,f))*(1-sm(190,212,f)))))))
TAKES['S']['cast']['Bob']['keys']=yw(TAKES['S']['cast']['Bob']['keys'],0)
bn=((-1.2,-6.4,4.2),(0,-.2,1.6),300)
SHOTS={s:dict(N=NS[s],who=list(TAKES[s]['cast']),bounce=bn) for s in TAKES}
def set_(G):
    K=Kit(G); shot=G['shot']; K.park(); TT=range(K.F0,K.F0+K.T); wt=K.mat('paper',(.92,.90,.85),rough=.85); rd=K.mat('paperred',(.80,.07,.05),rough=.8); st=K.mat('steel',(.7,.7,.72),rough=.22,metal=1)
    def heli(n,shut):
        """origin = lower tip of the body, so that landing and leaning turn about it"""
        P=[]; w=.25; c=_S['CH']*25
        P.append(K.mesh(n+'body',[(-w,0,BL),(w,0,BL),(w,0,BL-.27),(-w,0,BL-.27),(-.115,0,BL-.36),(.115,0,BL-.36),(.115,0,0),(-.115,0,0)],[(0,1,2,3),(3,2,5,4),(4,5,6,7)],wt,False)); P.append(K.mesh(n+'flap',[(-.115,-.012,BL-.39),(.0,-.016,BL-.39),(.0,-.016,.02),(-.115,-.012,.02)],[(0,1,2,3)],wt,False))
        for d in(-1,1):
            V=[]; F=[]
            for i in range(9):
                s=i/8*LB
                for q in(0,1):
                    if shut: V.append((d*.012+d*.05*math.sin(i/8*3.1)*.6,0,0)); V[-1]=(d*(q*w),d*(.012+.05*math.sin(i/8*3.1)),BL+s)
                    else: a=(q-.5)*c; V.append((0,0,0)); V[-1]=(d*(c/2*.0+w/2)+d*a*math.cos(PIT)*.9, d*s*math.cos(CONE), BL+s*math.sin(CONE)+a*math.sin(PIT)*min(1,s*3))
            F=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(8)]; o=K.mesh(f'{n}wing{d}',V,F,wt); o.data.materials.append(rd); o.data.polygons.foreach_set('material_index',[1 if i in(5,6,7) or i==2 else 0 for i in range(8)]); P.append(o)
        for o in P: md=o.modifiers.new('t','SOLIDIFY'); md.thickness=.007
        q=[(a*.62,b*.62) for a,b in [(-.10,.30),(-.10,.02),(-.07,-.05),(.07,-.05),(.10,.02),(.10,.42),(.07,.50),(-.03,.50),(-.06,.44),(-.06,.10)]]; P.append(K.tube(n+'clip',[(x,-.022 if i<5 else .022,z) for i,(x,z) in enumerate(q)],.010,st,8)); return P
    P=heli('strip',shot!='O'); turn=0. if shot=='U' else .55
    if shot=='U':
        wd=K.wood('shelf',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); K.box('shelf',(5.2,1.5,.16),(0,.60,ZS-.08),wd,.03)
        for s in(-1,1): K.box(f'post{s}',(.22,1.3,ZS-.16),(s*2.1,.62,(ZS-.16)/2),wd,.03)
    for f in TT:
        k=max(0,f-REL[shot]); z=zt(shot,f); M=K.M.Translation((XH[shot],YH[shot],z+.02))
        if shot=='O': M=M@K.M.Rotation(spin(f)+.6,4,'Z')@K.M.Rotation(topple(k,LO,math.atan2(BL,LB*.98)*.98),4,'X')
        elif shot=='S': M=M@K.M.Rotation(turn,4,'Z')@K.M.Rotation(-topple(k,LC,math.radians(89)),4,'X')
        for o in P: o.rotation_mode='XYZ'; o.matrix_world=M; o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
def faces(G,shot):
    face,b=G['face'],G['blink']; w=lambda *a:list(a); N=NS[shot]
    if shot=='U': face('Luna',dict(mouthSmile=w((1,.5),(44,.7),(80,1.)),browInnerUp=w((1,.3),(60,.6),(90,1.)),jawOpen=w((52,.0),(64,.3),(84,.1),(96,.5),(N,.2)),eyeWide=w((84,.0),(94,.7),(N,.4)),eyeBlink=b([20,70,126])))
    elif shot=='S': face('Bob',dict(mouthSmile=w((1,.7),(50,.6),(60,.0)),eyeWide=w((52,.1),(62,1.),(130,.7),(N,.5)),browInnerUp=w((1,.4),(62,1.),(N,.8)),jawOpen=w((54,.0),(63,.9),(100,.5),(N,.3)),eyeBlink=b([20,112,160])))
    else: face('Bob',dict(browInnerUp=w((1,.9),(60,.6),(N,.5)),eyeWide=w((1,.5),(60,.5),(120,.2),(140,.6),(180,.1)),mouthSmile=w((40,.0),(90,.7),(N,1.)),jawOpen=w((1,.3),(60,.35),(126,.4),(150,.2),(N,.3)),eyeSquint=w((140,.0),(156,.5),(190,.2)),eyeBlink=b([26,74,136,166,200])))
if __name__=='__main__': print('falls for',LO,'(open)',LC,'(shut) frames; lands',REL['O']+LO,REL['S']+LC,'speeds',O_[LO-1,2].round(2),C_[LC-1,2].round(2),'turns a second',round(O_[LO-1,3]/6.283,1),'tip at',[(f,round(zt('O',f),2)) for f in(60,80,100,120)])
