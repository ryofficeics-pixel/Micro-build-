"""Ep 154: a glass dish of ferrofluid on a stand. A strong magnet rises under it; past a certain strength the flat liquid breaks into a crown of spikes that follow the magnet. Units: 1 = 4 cm; z 0 = desk."""
import sys,os,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch
BOOKS=[]; DESK_Z=0.; TOP=0.; N=530; REL=122; ZD=1.42; RD=1.62; LV=.16      # dish floor, dish radius, liquid depth
UP=lambda f: sm(REL,REL+84,f)-sm(452,512,f)
MX=lambda f: .62*(sm(312,344,f)-2*sm(352,396,f)+sm(402,432,f))
gap=lambda f: .10+.78*(1-UP(f))                                              # magnet top to dish
who=dict(Bob=('ep005:K',(-2.50,-1.65,0,-25),0),Luna=('ep009:U',(2.45,-1.65,0,-155),0)); bn=((-1.2,-6.4,5.2),(0,-.2,1.6),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
D=.285; P0=np.array([(D*(i+.5*(j%2)),D*.866*j) for i in range(-9,10) for j in range(-10,11)]); P0=P0[np.hypot(*P0.T)<1.9]      # spikes sit in a honeycomb that moves with the magnet
def surface(X,Y,f):
    """height and outward lean of the liquid"""
    B=(.10/gap(f))**.75; mx=MX(f); rx=X-mx; r=np.hypot(rx,Y); s=B*np.exp(-(r/.92)**2)                     # field strength over the dish (1 = right over the magnet when it is up)
    bulge=.13*B*np.exp(-(r/.80)**2)-.028*B; h=np.zeros_like(X)
    for i,(px,py) in enumerate(P0):
        q=math.hypot(px,py); b=B*math.exp(-(q/.92)**2); a=max(0.,b-.30)
        if a<=0 or math.hypot(px+mx,py)>RD-.12: continue
        a=.60*a**.5*(1+.05*math.sin(.35*f+1.7*i)); d=np.hypot(rx-px,Y-py); w=.115; h=np.maximum(h,a*(np.sqrt(1+(1.6)**2)-np.sqrt((d/w)**2*2.4+.03)*.62-.55)/1.27*(d<.32))
    h=np.maximum(h,0); wall=np.clip((RD-.03-np.hypot(X,Y))/.10,0,1); z=LV+(bulge+h)*wall+.0025*np.sin(5*X+.11*f)*np.cos(4*Y-.09*f)*(1-B)+.028*(1-wall)**2
    k=.42*h*wall/np.maximum(r,.05)*np.minimum(r/.9,1.2); return z,X+rx*k,Y+Y*k
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); wd=K.wood('base',(.36,.20,.09),(.58,.37,.19),axis=0,rough=.5); wz=K.wood('postw',(.36,.20,.09),(.58,.37,.19),axis=2,rough=.5); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); st=K.mat('steel',(.66,.67,.69),rough=.2,metal=1); gl=K.mat('dishg',(.92,.97,1.),rough=.03,alpha=.14,coat=.6); fe=K.mat('ferro',(.006,.006,.008),rough=.045,coat=1.); re=K.mat('redm',(.80,.05,.04),rough=.25,coat=.5); bl=K.mat('bluem',(.05,.16,.70),rough=.25,coat=.5)
    o=K.lathe('dish',[(0,-.05),(RD,-.05),(RD+.05,0),(RD+.06,.44),(RD+.03,.46),(RD+.005,.44),(RD,.03),(RD-.03,0),(0,0)],gl,(0,0,ZD),128); o.visible_shadow=False; K.lathe('drim',[(RD+.065,.43),(RD+.065,.47),(RD+.03,.485),(RD-.002,.47),(RD-.002,.445),(RD+.03,.462),(RD+.065,.43)],br,(0,0,ZD),128)
    # stand
    K.lathe('ring',[(RD-.10,-.13),(RD+.12,-.13),(RD+.13,-.12),(RD+.13,-.06),(RD+.12,-.052),(RD-.10,-.052),(RD-.10,-.13)],br,(0,0,ZD),128); K.lathe('sbase',[(0,0),(1.80,0),(1.86,.03),(1.86,.09),(1.80,.12),(0,.12)],wd,(0,0,0),128)
    for i in range(3): a=math.radians(90+120*i); K.cyl(f'leg{i}',.06,ZD-.24,((RD-.02)*math.cos(a),(RD-.02)*math.sin(a),(ZD-.24)/2+.11),wz,None,.012,32)
    # magnet on a lifting screw, on a small sled
    sl=K.box('sled',(.80,.62,.10),(0,0,0),wz,.02); K.key(sl,lambda f:((MX(f),0,.175),(0,0,0)))
    zt=lambda f: ZD-.055-gap(f)
    sc=K.cyl('screw',.07,.60,(0,0,0),st,None,.01,28); K.key(sc,lambda f:((MX(f),0,max(.40,zt(f)-.42-.26)),(0,0,-9*UP(f)))); nt=K.lathe('nut',[(.075,-.05),(.17,-.05),(.18,-.03),(.18,.03),(.17,.05),(.075,.05),(.075,-.05)],br,(0,0,0),6); K.key(nt,lambda f:((MX(f),0,.28),(0,0,-9*UP(f))))
    m=K.lathe('magnet',[(0,-.42),(.52,-.42),(.55,-.39),(.55,-.21),(.55,-.03),(.52,0),(0,0)],bl,(0,0,0),96); m.data.materials.append(re)
    for p in m.data.polygons: p.material_index=1 if p.center.z>-.21 else 0
    K.key(m,lambda f:((MX(f),0,zt(f)),(0,0,0)))
    # liquid: a fine square net clipped to the dish
    n=170; g=np.linspace(-1,1,n); A,Bm=np.meshgrid(g,g); u=A*np.sqrt(1-Bm*Bm/2)*(RD-.004); v=Bm*np.sqrt(1-A*A/2)*(RD-.004); u=u.ravel(); v=v.ravel(); F=[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(n-1) for i in range(n-1)]
    fr=[]
    for f in TT: z,x,y=surface(u,v,f); fr.append(np.stack([x,y,z+ZD],1))
    o=K.mesh('ferro',fr[0],F,fe); K.anim(o,fr)
def faces(G,shot): watch(G,REL+62,True)
if __name__=='__main__':
    X=np.linspace(-1.5,1.5,301); print([(f,round((.10/gap(f))**.75,2),round(float(surface(X,0*X,f)[0].max()),2)) for f in range(110,240,10)])
