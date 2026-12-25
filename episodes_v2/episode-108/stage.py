"""Ep 108: two equal wooden hikers are let go just above soft snow in a tray, one on his bare feet, one on snowshoes. The first sinks in up to his belly, the second hardly marks the snow. Then both are lifted out and leave their prints. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,tight,tank
BOOKS=[]; DESK_Z=0.; TOP=0.; N=300; SLOW=4.; G=245.; REL=34; ZS=1.42; XL,XR_=-1.15,1.15; YP=-.15      # snow surface; places
LR,LL,LY=.065,.50,.12; BR=.20; SA,SB=.52,.125; GAP=.10      # leg radius, length, half distance; body radius; snowshoe half length and width; start height
C=1.18      # push of the snow per area and depth, in hiker's weights
UP=(196,262)      # lifted out again
A1=2*math.pi*LR**2; A2=2*math.pi*SA*SB; AB=math.pi*BR**2
def solve(shoe):
    d=-GAP; v=0.; O=[]; sub=60; dt=1/30/SLOW/sub; mx=0.
    for f in range(-39,N+6):
        O.append(d)
        if f<REL: continue
        for _ in range(sub):
            if v<=0 and d>0 and F>=1: v=0.; F=9.; break
            F=0. if d<0 else (C*30*(A2*d if shoe else A1*d+max(0,d-LL)*(AB-A1*.5))); v+=G*(1-F)*dt-9.*v*dt*(d>0); v=max(v,0.) if d>0 else v; d+=v*dt
    return O
F=0.; DL,DR=solve(False),solve(True); dep=lambda D,f:D[min(max(0,f+39),len(D)-1)]
lift=lambda f:3.4*sm(*UP,f)**1.6
who=dict(Bob=('ep005:K',(-1.45,-2.55,0,-25),0),Luna=('ep009:U',(1.65,-2.6,0,-155),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.0),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
HX,HY=2.45,1.12
def set_(G_):
    K=Kit(G_); K.park(); bpy=K.bpy; TT=range(K.F0,K.F0+K.T); wl=K.wood('dollw',(.66,.45,.25),(.88,.68,.44),axis=2,rough=.42); wb=K.wood('bent',(.50,.28,.12),(.72,.45,.22),axis=1,rough=.4); bk=K.mat('ink',(.02,.02,.022),rough=.35); co=K.mat('cord',(.80,.76,.66),rough=.9); lea=K.mat('lace',(.42,.24,.11),rough=.6); C_={'L':K.mat('coatl',(.72,.05,.03),rough=.55,bump=(70.,.15)),'R':K.mat('coatr',(.03,.17,.55),rough=.55,bump=(70.,.15))}; wh=K.mat('wool',(.86,.85,.80),rough=.95,bump=(60.,.4))
    m,t,p=K.nt('snow'); I=p.inputs; I['Base Color'].default_value=(.93,.95,.98,1); I['Roughness'].default_value=.55; I['Subsurface Weight'].default_value=.6; I['Subsurface Radius'].default_value=(.10,.12,.16); I['Subsurface Scale'].default_value=1.; n=t.nodes.new; tc=n('ShaderNodeTexCoord'); a_=n('ShaderNodeTexNoise'); a_.inputs['Scale'].default_value=55.; a_.inputs['Detail'].default_value=6.; a_.inputs['Roughness'].default_value=.8; bm=n('ShaderNodeBump'); bm.inputs['Distance'].default_value=.02; bm.inputs['Strength'].default_value=.55; t.links.new(tc.outputs['Object'],a_.inputs['Vector']); t.links.new(a_.outputs[0],bm.inputs['Height']); t.links.new(bm.outputs[0],p.inputs['Normal'])
    tank(K,'tray',HX,HY,1.72)
    nx,ny=200,92; X,Y=np.meshgrid(np.linspace(-HX+.02,HX-.02,nx),np.linspace(-HY+.02,HY-.02,ny),indexing='ij'); g=np.random.default_rng(4); W=np.zeros_like(X)
    for _ in range(26): k=g.normal(0,3.2,2); W+=.0075*np.sin(k[0]*X+k[1]*Y+g.uniform(0,6.28))
    for _ in range(60): cx,cy,r=g.uniform(-HX,HX),g.uniform(-HY,HY),g.uniform(.03,.07); W+=r*.35*np.exp(-((X-cx)**2+(Y-cy)**2)/r**2)
    st=lambda q,w:1/(1+np.exp(np.clip(q/w,-40,40)))      # 1 inside, 0 outside
    legs=[np.hypot(X-XL-s*LY,Y-YP) for s in(-1,1)]; body=np.hypot(X-XL,Y-YP); sh=[(np.sqrt(((X-XR_-s*.17)/SB)**2+((Y-YP+.02)/SA)**2)-1)*SB for s in(-1,1)]; rough=1+.18*np.sin(23*X+5*Y)*np.sin(19*Y-3*X); fr=[]
    for f in TT:
        dl=max(0,dep(DL,f)); dr=max(0,dep(DR,f)); H=ZS+W
        i1=np.maximum(st(legs[0]-LR-.018,.007),st(legs[1]-LR-.018,.007)); H=np.minimum(H,H*(1-i1)+(ZS-dl)*i1)
        bd=max(0,dl-LL); ib=st(body-(BR+.022)*rough**.3,.011)*(bd>0); H=np.where(ib>.01,np.minimum(H,H*(1-ib)+(ZS-bd)*ib),H); H+=.055*min(1,dl/.5)*np.exp(-((body-BR-.10)/.055)**2)*rough
        ir=np.maximum(st(sh[0]-.012,.008),st(sh[1]-.012,.008)); H=np.minimum(H,H*(1-ir)+(ZS-dr+.006*np.sin(60*(X+Y))*np.sin(60*(X-Y)))*ir); H+=.022*min(1,dr/.15)*np.maximum(np.exp(-((sh[0]-.055)/.03)**2),np.exp(-((sh[1]-.055)/.03)**2))*(ir<.3)
        T_=np.stack([X,Y,np.maximum(H,.13)],-1).reshape(-1,3); fr.append(T_)
    ed=[(i,0) for i in range(nx)]+[(nx-1,j) for j in range(1,ny)]+[(i,ny-1) for i in range(nx-2,-1,-1)]+[(0,j) for j in range(ny-2,0,-1)]; ei=[i*ny+j for i,j in ed]; e0=len(fr[0]); m_=len(ei); fr=[np.concatenate([v,np.c_[v[ei][:,:2],np.full(m_,.108)]]) for v in fr]
    F_=[(i*ny+j,(i+1)*ny+j,(i+1)*ny+j+1,i*ny+j+1) for i in range(nx-1) for j in range(ny-1)]+[(ei[(i+1)%m_],ei[i],e0+i,e0+(i+1)%m_) for i in range(m_)]+[tuple(e0+i for i in range(m_))[::-1]]; o=K.mesh('snow',fr[0],F_,m); K.anim(o,fr)
    for p_ in list(o.data.polygons)[(nx-1)*(ny-1):]: p_.use_smooth=False
    def hiker(nm,x,D,shoe):      # built standing on z = 0 at x = 0, face to the front
        P=[]; add=lambda o,d:([setattr(v,'co',v.co+K.V(d)) for v in o.data.vertices],P.append(o))
        for s in(-1,1): q=K.cyl(f'leg{nm}{s}',LR,LL+.05,(0,0,0),wl,bev=.012); add(q,(s*(.17 if shoe else LY)*(1 if not shoe else .75),0,(LL+.05)/2))
        z=np.linspace(0,.62,18); add(K.lathe('body'+nm,tight([(0,0)]+[(BR*(1-.28*(q/.62)**2),q) for q in z]+[(BR*.55,.65),(0,.65)]),C_[nm],(0,0,0),64),(0,0,LL)); hz=LL+.62+.17
        add(K.lathe('head'+nm,[(.20*math.cos(a),.20*math.sin(a)) for a in np.linspace(-math.pi/2,math.pi/2,40)],wl,(0,0,0),64),(0,0,hz)); add(K.lathe('scarf'+nm,[(.135+.05*math.cos(a),.05*math.sin(a)) for a in np.linspace(0,2*math.pi,21)],wh,(0,0,0),48),(0,0,LL+.62)); add(K.lathe('hat'+nm,[(.212,-.02),(.222,.02),(.216,.06),(.19,.12),(.13,.185),(.05,.215),(0,.22)],C_[nm],(0,0,0),64),(0,0,hz+.03)); add(K.lathe('brim'+nm,[(.212+.026*math.cos(a),.035*math.sin(a)) for a in np.linspace(0,2*math.pi,17)],wh,(0,0,0),64),(0,0,hz+.045)); add(K.lathe('pom'+nm,[(.06*math.cos(a),.06*math.sin(a)) for a in np.linspace(-1.57,1.57,16)],wh,(0,0,0),32),(0,0,hz+.28))
        for s in(-1,1): d=np.array([s*math.sin(.36)*math.cos(.05),-math.cos(.36)*math.cos(.05),-math.sin(.05)])*.197; add(K.lathe(f'eye{nm}{s}',[(.021*math.cos(a),.021*math.sin(a)) for a in np.linspace(-1.57,1.57,12)],bk,(0,0,0),16),(d[0],d[1],hz+d[2]))
        for s in(-1,1): q=K.tube(f'arm{nm}{s}',[(s*.15,0,LL+.52),(s*.25,-.04,LL+.36),(s*.27,-.10,LL+.20)],.048,C_[nm],12); P.append(q)
        if shoe:
            for s in(-1,1):
                a=np.linspace(0,2*np.pi,49); cx=s*.17; P.append(K.tube(f'hoop{s}',[(cx+(SB-.015)*math.cos(q),-.02+(SA-.015)*math.sin(q)*(1+.10*math.sin(q)),.022) for q in a],.020,wb,10))
                for u in np.linspace(-.82,.82,11):
                    w=(SB-.02)*math.sqrt(1-u*u); P.append(K.tube(f'la{s}{u:.2f}',[(cx-w,-.02+SA*u+.03,.022),(cx+w,-.02+SA*u-.03,.022)],.0065,lea,6)); P.append(K.tube(f'lb{s}{u:.2f}',[(cx-w,-.02+SA*u-.03,.022),(cx+w,-.02+SA*u+.03,.022)],.0065,lea,6))
                for u in(-.05,.13): P.append(K.box(f'bar{s}{u}',(2*SB-.02,.045,.022),(cx,u,.026),wb,.006))
        c=K.cyl('line'+nm,.011,8.,(0,0,0),co,bev=.002); add(c,(0,0,hz+.33+4.))
        off={o:o.location.copy() for o in P}
        for f in TT:
            z=ZS-dep(D,f)+lift(f)
            for o in P: o.location=off[o]+K.V((x,YP,z)); o.keyframe_insert('location',frame=f)
    hiker('L',XL,DL,False); hiker('R',XR_,DR,True)
def faces(G_,shot): watch(G_,REL+10,True)
if __name__=='__main__': print('areas legs, shoes',round(A1,4),round(A2,3),'times',round(A2/A1,1)); print([(f,round(dep(DL,f),2),round(dep(DR,f),2)) for f in(34,40,44,48,52,56,60,70,90,150)])
