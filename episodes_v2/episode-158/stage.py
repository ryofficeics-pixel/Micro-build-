"""Ep 158: a powered coil on the left; a lamp with only a loop of copper rolls closer on a little wagon and lights up; a wooden board between them changes nothing. Brightness = square of the coupling of two rings. Units: 1 = 4 cm; z 0 = desk."""
import sys,os,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,curve
BOOKS=[]; DESK_Z=0.; TOP=0.; N=560; REL=122; RC=.80; CZ=1.28; X1=-1.25; CW=-.42      # start of the roll, coil radius, height of the coils, first coil, second coil on the wagon
B0,B1=330,368
def wx(f): return 2.45*(1-sm(REL,REL+102,f))+.30*(.5-.5*math.cos(.075*max(0,f-436)))
def by(f): return 2.45*(1-sm(B0,B1,f))
def glow(f): d=wx(f)+CW-X1; return ((RC*RC+.83**2)/(RC*RC+d*d))**3
who=dict(Bob=('ep005:K',(-2.65,-1.70,0,-35),0),Luna=('ep009:U',(-1.72,-2.15,0,-30),0)); bn=((-1.2,-6.4,5.2),(0,-.2,1.8),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G):
    K=Kit(G); K.park(); bpy=K.bpy; TT=range(K.F0,K.F0+K.T); hx=(0,math.pi/2,0); wd=K.wood('base',(.36,.20,.09),(.58,.37,.19),axis=0,rough=.5); wz=K.wood('postw',(.36,.20,.09),(.58,.37,.19),axis=2,rough=.5); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); st=K.mat('steel',(.66,.67,.69),rough=.2,metal=1); bk=K.mat('dark',(.03,.03,.035),rough=.5); cu=K.mat('copper',(.86,.36,.14),rough=.28,metal=1); en=K.mat('enamel',(.10,.30,.24),rough=.25,coat=.6); re=K.mat('redm',(.80,.05,.04),rough=.3,coat=.4); cr=K.mat('cream',(.86,.80,.66),rough=.4)
    def coil(name,x,n=6,p=.045):
        m=n*64; P=[(x+p*(i/64-n/2),RC*math.sin(2*math.pi*i/64),CZ-RC*math.cos(2*math.pi*i/64)) for i in range(m+1)]; return K.tube(name,P,.021,cu,10)
    mv=[]                                                        # everything that rolls with the wagon (built at x = wagon centre 0)
    # first coil with its power box
    K.box('pbox',(.46,1.55,.34),(X1,0,.17),en,.04); K.box('ptop',(.34,.50,.10),(X1,0,.375),wz,.02); coil('coil1',X1)
    for s in(-1,1): K.box(f'pcl{s}',(.36,.09,.14),(X1,s*RC,CZ),bk,.02); K.box(f'pst{s}',(.12,.08,CZ-.26),(X1,s*(RC+.075),(CZ-.26)/2+.28),wz,.015)
    K.cyl('knob',.10,.08,(X1,-.80,.18),re,(math.pi/2,0,0),.02,40); pm=K.mat('pilot',(1.,.25,.12),rough=.3,emit=((1.,.16,.05),7.)); K.cyl('pilot',.045,.05,(X1+.14,-.79,.24),pm,(math.pi/2,0,0),.012,24)
    K.tube('cord',curve([(X1-.2,.35,.16),(X1-.7,.45,.05),(X1-1.6,.95,.045),(X1-3.2,1.2,.045),(X1-6,2.2,.045)],120),.045,bk,10)
    # track
    for s in(-1,1): K.box(f'rail{s}',(4.05,.05,.07),(1.43,s*.36,.075),st,.012)
    for i in range(8): K.box(f'tie{i}',(.16,1.05,.05),(-.42+i*.53,0,.025),wd,.01)
    # wagon with the second coil and the lamp
    mv+=[K.box('bed',(1.10,.62,.10),(0,0,.36),wd,.03),coil('coil2',CW),K.box('ccl',(.34,.46,.10),(CW+.08,0,.455),wz,.02)]
    mv+=[K.box(f'arm{s}',(.09,.07,.90),(CW,s*(RC+.01),.0+.86),wz,.012) for s in(-1,1)]+[K.box('cross',(.10,1.76,.09),(CW,0,.44),wz,.015)]
    LX,LZ=.26,1.42
    mv+=[K.lathe('lfoot',[(0,.405),(.20,.405),(.20,.45),(.09,.50),(.055,.58),(0,.58)],bk,(LX,0,0),40),K.cyl('lpost',.045,.60,(LX,0,.80),bk,None,.01,28),K.lathe('lcup',[(0,-.34),(.09,-.34),(.17,-.26),(.19,-.21),(0,-.21)],br,(LX,0,LZ),40),K.lathe('lhat',[(0,.42),(.05,.40),(.10,.32),(.40,.20),(.40,.17),(.10,.24),(0,.24)],bk,(LX,0,LZ),56)]
    mv+=[K.tube(f'lead{i}',curve([(CW+.10,y*.5,CZ-RC),(CW+.22,y,.50),(LX-.16,y,.50),(LX-.05,y*.6,.66),(LX-.05,y*.6,LZ-.30)],60),.018,cu,8) for i,y in enumerate((-.09,.09))]
    m=K.mat('globe',(1.,.93,.80),rough=.35,emit=((1.,.72,.36),1.)); gb=K.lathe('globeb',[(.10,-.22),(.20,-.16),(.27,-.04),(.27,.08),(.20,.20),(.10,.24)],m,(LX,0,LZ),64); gb.visible_shadow=False; mv.append(gb)
    es=next(q for q in m.node_tree.nodes if q.type=='BSDF_PRINCIPLED').inputs['Emission Strength']; ld=bpy.data.lights.new('lamp','POINT'); ld.color=(1.,.70,.38); ld.shadow_soft_size=.22; lo=bpy.data.objects.new('lamp',ld); K.col.objects.link(lo); lo.location=(LX,0,LZ); mv.append(lo)
    for f in TT: q=glow(f); es.default_value=.05+15*q; es.keyframe_insert('default_value',frame=f); ld.energy=1500*q; ld.keyframe_insert('energy',frame=f)
    for o in mv:
        b=tuple(o.location); r=tuple(o.rotation_euler); K.key(o,lambda f,b=b,r=r:((b[0]+wx(f),b[1],b[2]),r))
    for x in(-.33,.33):
        for s in(-1,1):
            o=K.lathe(f'wh{x}{s}',[(0,-.03),(.17,-.03),(.18,-.015),(.18,.015),(.17,.03),(0,.03)],re,(0,0,0),48); K.key(o,lambda f,x=x,s=s:((x+wx(f),s*.36,.295),(math.pi/2,wx(f)/.18,0)))
            o=K.box(f'sp{x}{s}',(.26,.05,.012),(0,0,0),cr,.004); K.key(o,lambda f,x=x,s=s:((x+wx(f),s*.394,.295),(0,wx(f)/.18,0))) if s<0 else None
            if s>0: bpy.data.objects.remove(o)
    # winding key at the back of the wagon: it turns while the wagon rolls
    for nm,o in(('kst',K.cyl('kst',.03,.26,(0,0,0),br,None,.006,20)),('kw1',K.lathe('kw1',[(.07,-.02),(.12,-.02),(.12,.02),(.07,.02),(.07,-.02)],br,(0,0,0),32)),('kw2',K.lathe('kw2',[(.07,-.02),(.12,-.02),(.12,.02),(.07,.02),(.07,-.02)],br,(0,0,0),32))):
        def fn(f,nm=nm):
            a=3.2*wx(f); x=.55+wx(f)
            if nm=='kst': return ((x+.10,0,.36),hx)
            s=-1 if nm=='kw1' else 1; return ((x+.22,s*.12*math.sin(a),.36+s*.12*math.cos(a)),(a,0,0)) if False else ((x+.22,s*.115*math.cos(a),.36+s*.115*math.sin(a)),(a,0,0))
        K.key(o,fn)
    # wooden board on a slide, pulled by a string
    XB=-.86
    for s in(-1,1): K.box(f'bsl{s}',(.05,3.3,.06),(XB+s*.10,1.05,.03),wd,.01)
    bd=K.box('board',(.075,1.96,1.98),(0,0,0),K.wood('bwood',(.50,.30,.13),(.74,.52,.29),axis=1,rough=.5),.025); K.key(bd,lambda f:((XB,by(f),1.09),(0,0,0)))
    K.cyl('hpost',.05,.55,(XB,-1.75,.275),st,None,.01,24); K.lathe('hring',[(.045,-.03),(.10,-.03),(.10,.03),(.045,.03),(.045,-.03)],br,(XB,-1.75,.50),32)
    V=[]
    for f in TT:
        a=np.array((XB,by(f)-.975,.45)); b=np.array((XB,-1.70,.50)); c=np.array((XB-.02,-1.84,.02)); vs=[]
        for p in(a,b,c): vs+=[p+np.array((.010*math.cos(t),0,.010*math.sin(t))) for t in(.8,2.4,4.0,5.5)]
        V.append(vs)
    o=K.mesh('string',V[0],[(i*4+j,i*4+(j+1)%4,(i+1)*4+(j+1)%4,(i+1)*4+j) for i in range(2) for j in range(4)],cr); K.anim(o,V)
def faces(G,shot): watch(G,REL,True)
if __name__=='__main__': print([(f,round(wx(f),2),round(glow(f),3)) for f in range(110,240,10)],[(f,round(glow(f),2)) for f in range(430,560,20)])
