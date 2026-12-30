"""Ep 188: a magnet pinned above a cold superconductor: it floats, spins, and hangs on when everything is turned over. Units: 1 = 4 cm; z 0 = desk."""
import sys,os,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,ride,rot,puffmat
BOOKS=[]; DESK_Z=0.; TOP=0.; N=600; P0,P1=142,196; WD=256; T0,T1=374,438; U0,U1=508,568; ZA=2.10; HP=.40; GAP=.34; RM,HM=.40,.20        # pour from-to; wood away; turn over; turn back; axle; top of the disc over the axle; gap; magnet
def turn(f): return math.pi*(sm(T0,T1,f)-sm(U0,U1,f))
def lvl(f): return .06+.26*sm(P0+8,P1+4,f)-.27*sm(P1+30,T0-6,f)          # nitrogen, over the axle
def cold(f): return float(sm(P0+4,P0+40,f))
who=dict(Bob=('ep005:K',(-2.55,-1.70,0,-35),0),Luna=('ep009:U',(2.55,-1.70,0,-150),0)); bn=((-1.2,-6.4,5.2),(0,-.2,1.6),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def wood_at(f):
    """the paddle glides out to the front, then up and away"""
    u=sm(WD,WD+22,f); v=sm(WD+16,WD+48,f); return np.array([2.2*v,-1.75*u-1.2*v,4.4*v**1.5])
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); wd=K.wood('base',axis=0); wz=K.wood('postw',axis=2); wy=K.wood('padw',axis=1); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); st=K.mat('steel',(.55,.55,.58),rough=.25,metal=1); foam=K.mat('foam',(.86,.87,.88),rough=.75,bump=(26,.12)); O=np.array([0,0,ZA])
    T=lambda f: rot(O,(1,0,0),turn(f))
    # tray: floor and four walls of foam, disc of black ceramic in it, two clips
    hx,hy,w=.86,.72,.14; S=[K.box('floor',(2*hx+2*w-.004,2*hy+2*w-.004,.20),(0,0,ZA-.03),foam,.03)]
    for s in(-1,1): S+=[K.box(f'wx{s}',(w,2*hy+2*w,.46),(s*(hx+w/2),0,ZA+.11),foam,.03),K.box(f'wy{s}',(2*hx+.02,w-.01,.45),(0,s*(hy+w/2),ZA+.11),foam,.03)]
    puck=K.lathe('puck',[(0,0),(.50,0),(.53,.03),(.53,HP-.10),(.50,HP-.07),(0,HP-.07)],K.mat('ceram',(.030,.030,.036),rough=.62,bump=(18,.15)),(0,0,ZA+.07),72); S.append(puck)
    for s in(-1,1): S+=[K.box(f'clip{s}',(.16,.10,.035),(s*.56,0,ZA+HP+.012),br,.012),K.box(f'cleg{s}',(.035,.094,.34),(s*.60,0,ZA+HP-.155),br,.01)]
    for s in(-1,1): S+=[K.cyl(f'axle{s}',.07,1.02,(s*(hx+w+.48),0,ZA),br,(0,math.pi/2,0),.01,32),K.cyl(f'hub{s}',.19,.07,(s*(hx+w+.035),0,ZA),br,(0,math.pi/2,0),.02,40)]
    S+=[K.cyl('wheel',.34,.10,(1.98,0,ZA),wd,(0,math.pi/2,0),.03,56),K.cyl('crank',.045,.30,(2.14,0,ZA+.24),br,(0,math.pi/2,0),.015,24)]
    ride(K,S,T)
    for s in(-1,1): K.box(f'post{s}',(.22,.34,ZA+.22),(s*1.62,0,(ZA+.22)/2+.10),wz,.03); K.box(f'pf{s}',(.62,1.5,.12),(s*1.62,0,.06),wd,.02)
    K.box('stretch',(2.62,.24,.11),(0,.45,.055),wd,.02)
    # nitrogen: clear surface in the tray, only while the tray is level
    ln=K.box('lnit',(2*hx+.03,2*hy+.03,.02),(0,0,0),K.mat('nitro',(.86,.94,1.),rough=.02,trans=1,ior=1.2),0); ln.visible_shadow=False; K.key(ln,lambda f:((0,0,ZA+lvl(f)),(0,0,0)))
    for f in TT: ln.hide_render=not(P0+6<f<T0-10); ln.keyframe_insert('hide_render',frame=f)
    # pipe that pours it
    zp=lambda f: ZA+1.35+4.2*(1-sm(P0-34,P0-6,f)+sm(P1+8,P1+34,f)); pp=K.lathe('pipe',[(.055,0),(.085,0),(.085,6),(.055,6),(.055,0)],st,(0,0,0),32); K.key(pp,lambda f:((-.70,0,zp(f)),(0,0,0))); fr=[]
    for f in TT:
        a=ZA+1.36; lo=a-(a-ZA-lvl(f))*min(1,max(0,(f-P0)/5)); hi=a-(a-ZA-lvl(f))*min(1,max(0,(f-P1)/6)); r=.042 if P0<f<P1+6 else .0005; fr.append([(-.70+r*(1-.25*q)*math.cos(t),r*(1-.25*q)*math.sin(t),hi+(lo-hi)*q-.004*(r<.01)) for q in np.linspace(0,1,14) for t in np.linspace(0,2*math.pi,20,endpoint=False)])
    o=K.mesh('stream',fr[0],[(i*20+j,i*20+(j+1)%20,(i+1)*20+(j+1)%20,(i+1)*20+j) for i in range(13) for j in range(20)],K.mat('nitros',(.90,.96,1.),rough=.03,trans=1,ior=1.2)); K.anim(o,fr); o.visible_shadow=False
    # magnet: silver disc with a red dot; pinned at its height, free to spin
    zm=ZA+HP+GAP; mg=[K.lathe('mag',[(0,0),(RM-.03,0),(RM,.03),(RM,HM-.03),(RM-.03,HM),(0,HM)],K.mat('magm',(.72,.72,.75),rough=.16,metal=1),(0,0,0),80),K.lathe('dot',[(0,HM-.01),(.075,HM-.01),(.075,HM+.006),(0,HM+.008)],K.mat('red',(.70,.03,.02),rough=.35,coat=.3),(.24,0,0),32),K.box('stripe',(.03,.12,HM-.03),(RM-.008,0,HM/2),K.mat('red2',(.70,.03,.02),rough=.35,coat=.3),.005)]
    def M(f):
        a=.055*max(0,f-WD-26)**1.0*sm(WD+26,WD+60,f); d=-.035*sm(WD+8,WD+20,f)+.006*math.sin(.35*f)*sm(WD+10,WD+20,f)*math.exp(-max(0,f-WD-20)/40); m=rot((0,0,0),(0,0,1),a); m[2,3]=zm+d; return T(f)@m
    ride(K,mg,M)
    # wooden paddle that held it, on two threads
    co=K.mat('cord',(.62,.52,.36),rough=.9); pd=[K.box('pad',(.50,.62,GAP-.05),(0,0,ZA+HP+(GAP+.05)/2-.004),wy,.02),K.box('handle',(.15,1.5,.12),(0,-1.0,ZA+HP+GAP/2+.03),wy,.03)]
    def Pm(f): m=np.eye(4); m[:3,3]=wood_at(f); return m
    ride(K,pd,Pm)
    for j,y in enumerate((-.56,-1.6)): K.tube(f'thr{j}',np.array([np.linspace((0,y,ZA+HP+GAP/2+.08)+wood_at(f),(0,y,ZA+9.)+wood_at(f),5) for f in TT]),.011,co)
    # cold mist rolling over the rim and down
    pm=puffmat(K,e=.55); sph=[(max(1e-4,math.sin(a)),-math.cos(a)) for a in np.linspace(0,math.pi,20)]; rg=np.random.default_rng(4); n=72; LF=66.
    for j in range(n):
        o=K.lathe(f'mist{j}',sph,pm,(0,0,0),24); o.visible_shadow=False; off=j*LF/n
        for f in TT:
            c=math.floor((f+off)/LF); e=(f+off)-c*LF; b=f-e; g=np.random.default_rng(int(1000*j+c+50)); an=g.uniform(0,2*math.pi); ux,uy=math.cos(an),math.sin(an); q=1/max(abs(ux)/(hx+w),abs(uy)/(hy+w)); am=cold(b)*(1-.75*sm(300,372,b))*(1-sm(T0-30,T0+20,b))+.55*sm(T0-10,T0+20,b)*(1-sm(U0-60,U0,b))
            u=e/LF; dn=turn(f)>1.2
            if dn: x,y,z=ux*(.75+.5*u),uy*(.65+.5*u),ZA-.42-1.55*u**1.3
            else: out=.72+.55*sm(0,.35,u)+.50*u; x,y=ux*q*out,uy*q*out; z=ZA+.36-.02*u-(ZA+.22)*sm(.20,1.,u)**1.2
            r=.22+.34*u; a=.10*am*math.sin(math.pi*min(1,u*1.0))**.8; o.location=(x,y,max(z,.12)); o.scale=(r*1.5,r*1.5,r*.7); o.color=(1,1,1,a)
            for k in('location','scale','color'): o.keyframe_insert(k,frame=f)
def faces(G,shot): watch(G,150,True)
if __name__=='__main__': print([(f,round(math.degrees(turn(f))),round(lvl(f),2),wood_at(f).round(2).tolist()) for f in(1,150,200,256,270,285,300,372,400,440,500,540,590)])
