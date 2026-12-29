"""Ep 166: a white board with thin black lines and a clear sheet with lines a little further apart: together they make broad dark bands that run 10 times as far as the sheet moves. Units: 1 = 4 cm; z 0 = desk."""
import sys,os,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch
BOOKS=[]; DESK_Z=0.; TOP=0.; N=600; REL=128; P1,P2=.10,.11; W,H=2.9,2.1; ZB=1.46; YS=-.075; UP=2.35
def pose(f):
    """middle of the clear sheet (x, z) and its tilt"""
    x=.115*math.sin(2*math.pi*(f-236)/84)*sm(200,236,f); z=ZB+UP*(1-sm(REL,REL+44,f))+.008*math.sin(.11*f); t=math.radians(14)*sm(374,402,f)*(1-sm(470,488,f))*(1+.12*math.sin(.09*(f-402))*sm(402,420,f)); return x,z,t
who=dict(Bob=('ep005:K',(-2.35,-1.65,0,-30),0),Luna=('ep009:U',(2.35,-1.65,0,-150),0)); bn=((-1.2,-6.4,5.2),(0,-.2,1.6),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); wd=K.wood('base',axis=0); wz=K.wood('postw',axis=2); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); wh=K.mat('white',(.86,.85,.80),rough=.7); ink=K.mat('ink',(.012,.012,.015),rough=.6); red=K.mat('redbar',(.62,.05,.03),rough=.35,coat=.4); co=K.mat('cord',(.75,.70,.60),rough=.9); cl=K.mat('clear',(.9,.97,1.),rough=.05,alpha=.06)
    def lines(name,p,w,h,y):
        n=int((w-.10)/2/p); V=[];F=[]
        for i in range(-n,n+1):
            b=len(V); s=p*.27; V+=[(i*p-s,y,-h/2+.05),(i*p+s,y,-h/2+.05),(i*p+s,y,h/2-.05),(i*p-s,y,h/2-.05)]; F.append((b,b+1,b+2,b+3))
        return K.mesh(name,V,F,ink,False)
    K.box('board',(W,.08,H),(0,0,ZB),wh,.01); a=lines('linesA',P1,W,H,-.044); a.location=(0,0,ZB)
    for s in(-1,1): K.box(f'side{s}',(.14,.22,H+.62),(s*(W/2+.07),.03,(H+.62)/2+.10),wz,.02)
    K.box('foot',(W+.9,1.1,.12),(0,.1,.06),wd,.03); K.box('ledge',(W-.02,.16,.10),(0,0,ZB-H/2-.05),wd,.02)
    h2=H-.12; w2=W-.22; o=[K.box('sheet',(w2,.012,h2),(0,YS,ZB),cl,0),lines('linesB',P2,w2,h2,-.008),K.box('bar',(w2+.06,.05,.09),(0,YS,ZB),red,.015)]; o[0].visible_shadow=False
    def place(f,dx,dz): x,z,t=pose(f); return (x+dx*math.cos(t)+dz*math.sin(t),YS,z-dx*math.sin(t)+dz*math.cos(t)),(0,t,0)
    K.key(o[0],lambda f:place(f,0,0)); K.key(o[1],lambda f:place(f,0,0)); K.key(o[2],lambda f:place(f,0,h2/2+.02))
    ztop=7.4
    for s in(-1,1):
        P=np.array([np.linspace(place(f,s*1.15,h2/2+.06)[0],(s*1.15,YS,ztop),12) for f in TT]); K.tube(f'cord{s}',P,.014,co); e=K.cyl(f'eye{s}',.035,.05,(0,0,0),br,None,.01,24); K.key(e,lambda f,s=s:(place(f,s*1.15,h2/2+.08)[0],(0,0,0)))
    K.box('beam',(4.4,.16,.18),(0,YS,ztop),wd,.02)
def faces(G,shot): watch(G,REL+16,True)
if __name__=='__main__': print([(f,[round(v,3) for v in pose(f)]) for f in(1,150,180,257,300,390,410,470,500)],'bands move',round(P1/(P2-P1),2),'x')
