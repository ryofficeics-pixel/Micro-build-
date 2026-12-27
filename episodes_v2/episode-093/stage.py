"""Ep 93: two equal wooden dolls stand on steel wires, both leaning by 2 degrees. The upper one holds a long pole with brass balls at its ends. Both are let go at the same moment: the lower one is down long before the upper one has really begun to tip. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; N=274; SLOW=8.; G=245.; H=1.25; ZA,ZB=1.55,3.45; REL=114; A0=math.radians(2.); RW=.035; ZP=.70; LP=2.05      # doll height, heights of the two wires, release, lean at the start, wire; pole height on the doll and half length
MD,MP,MBL=7.,2.,6.      # grams: doll, pole, each ball
def body(pole):      # moment of inertia about the feet, weight moment, mass, height of the middle of mass
    I=MD*H*H/3; T=MD*H*.48; M=MD
    if pole: I+=MP*(LP*LP/3+ZP**2)+2*MBL*(LP**2+ZP**2); T+=(MP+2*MBL)*ZP; M+=MP+2*MBL
    return I,T,M,T/M
def solve(pole,z0):
    I,T,M,h=body(pole); Ic=I-M*h*h; a,w=A0,0.; x=z=vx=vz=0.; free=False; O=[]; sub=60; dt=1/30/SLOW/sub
    pts=[(.0,0.),(.13,.0),(-.13,0),(.20,.35),(-.20,.35),(.15,.8),(-.15,.8),(.17,1.08),(-.17,1.08),(0,H)]
    for f in range(-39,N+6):
        O.append((h*math.sin(a) if not free else x,z0+h*math.cos(a) if not free else z,a))
        if f<REL: continue
        for _ in range(sub):
            if not free:
                w+=G*T*math.sin(a)/I*dt; a+=w*dt; 
                if h*w*w>G*math.cos(a) or a>math.radians(72): free=True; x,z=h*math.sin(a),z0+h*math.cos(a); vx,vz=h*w*math.cos(a),-h*w*math.sin(a)
            else:
                fx,fz,t=0.,-G*M,0.; k,c=2.5e4*M,50.*M
                for px,pz in pts:
                    q=pz-h; rx,rz=px*math.cos(a)+q*math.sin(a),-px*math.sin(a)+q*math.cos(a); d=.14-(z+rz)
                    if d>0: ux,uz=vx+w*rz,vz-w*rx; n=max(0.,k*d-c*uz); s=-max(-.4*n,min(.4*n,c*ux)); fx+=s; fz+=n; t+=rz*s-rx*n
                vx+=fx/M*dt; vz+=fz/M*dt; w+=t/Ic*dt; x+=vx*dt; z+=vz*dt; a+=w*dt
    return O,h
SA,HA=solve(False,ZA+RW); SB,HB_=solve(True,ZB+RW)
def pose(S_,h,f):      # place of the feet and lean
    x,z,a=S_[min(max(0,f+39),len(S_)-1)]; return x-h*math.sin(a),z-h*math.cos(a),a
low=lambda f:pose(SA,HA,f); up=lambda f:pose(SB,HB_,f)
who=dict(Bob=('ep005:K',(-1.65,-1.75,0,-50),0),Luna=('ep009:U',(1.70,-2.0,0,-145),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.4),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G_):
    K=Kit(G_); K.park(); TT=range(K.F0,K.F0+K.T); wl=K.wood('dollw',(.66,.45,.25),(.88,.68,.44),axis=2,rough=.42); wd=K.wood('postw',(.18,.09,.04),(.38,.21,.10),axis=2,rough=.45); st=K.mat('steel',(.66,.67,.70),rough=.18,metal=1); br=K.mat('brass',(.80,.56,.20),rough=.16,metal=1); re=K.mat('redp',(.62,.04,.03),rough=.35,coat=.4); bl=K.mat('bluep',(.03,.16,.42),rough=.35,coat=.4)
    K.box('foot',(3.7,2.7,.14),(0,.55,.07),wd,.03); K.box('postb',(.24,.24,ZB+.95),(0,1.45,(ZB+.95)/2+.12),wd,.03); K.box('postf',(.14,.10,ZA+.02),(0,-.72,(ZA+.02)/2+.12),wd,.02)
    K.cyl('wireA',RW,2.3,(0,.36,ZA),st,(math.pi/2,0,0),.004); K.cyl('wireB',RW,1.85,(0,.55,ZB),st,(math.pi/2,0,0),.004); K.tube('stay',[(0,1.40,ZB-.75),(0,.35,ZB-.03)],.022,st,10)
    P=[(0,0),(.10,0),(.13,.02),(.20,.30),(.205,.45),(.19,.62),(.13,.84),(.085,.90),(.10,.93),(.155,1.0),(.175,1.08),(.155,1.17),(.10,1.23),(0,1.25)]
    from scipy.interpolate import CubicSpline
    Q=np.array(P[1:]); u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))]; Q=CubicSpline(u,Q)(np.linspace(0,u[-1],70)); Q[-1]=(0.001,1.25)
    for nm,fn,m in(('A',low,bl),('B',up,re)):
        o=[K.lathe('doll'+nm,[(0,0)]+[tuple(q) for q in Q],wl,(0,0,0),64),K.lathe('belt'+nm,[(.150,.10),(.172,.12)]+[(float(np.interp(z,Q[:55,1],Q[:55,0]))+.006,z) for z in np.linspace(.14,.60,24)]+[(.150,.62)],m,(0,0,0),64)]
        if nm=='B':
            p=K.cyl('pole',.030,2*LP,(0,0,0),st,(0,math.pi/2,0),.006); p.data.transform(__import__('mathutils').Matrix.Rotation(math.pi/2,4,'Y')); [setattr(v,'co',v.co+K.V((0,-.225,ZP))) for v in p.data.vertices]; o.append(p)
            for s in(-1,1):
                b=K.lathe(f'pb{s}',[(0,-.15)]+[(.15*math.cos(t),.15*math.sin(t)) for t in np.linspace(-1.45,1.45,28)]+[(0,.15)],br,(0,0,0),48); [setattr(v,'co',v.co+K.V((s*LP,-.225,ZP))) for v in b.data.vertices]; o.append(b); h=K.cyl(f'hand{s}',.055,.12,(0,0,0),wl,bev=.02); h.data.transform(__import__('mathutils').Matrix.Rotation(math.pi/2,4,'X')); [setattr(v,'co',v.co+K.V((s*.12,-.20,ZP))) for v in h.data.vertices]; o.append(h)
        for f in TT:
            x,z,a=fn(f)
            for q in o: q.location=(x,0,z); q.rotation_euler=(0,a,0); q.keyframe_insert('location',frame=f); q.keyframe_insert('rotation_euler',frame=f)
        # holder: a fork behind the head, drawn back at the release
        z0=(ZA if nm=='A' else ZB)+RW+1.08; hx=1.08*math.sin(A0); fk=[K.box(f'fk{nm}{s}',(.035,.46,.05),(0,0,0),st,.008) for s in(-1,1)]+[K.box('fkb'+nm,(.45,.04,.05),(0,0,0),st,.008),K.cyl('fkr'+nm,.025,.95,(0,0,0),st,(math.pi/2,0,0),.004)]; of=[(-.20,.02),(.20,.02),(0,.26),(0,.75)]
        for f in TT:
            y=.62*sm(REL-1,REL+5,f)
            for q,(dx,dy) in zip(fk,of): q.location=(hx+dx,dy+y,z0); q.keyframe_insert('location',frame=f)
def faces(G_,shot): watch(G_,REL+25,True)
if __name__=='__main__':
    print('rates 1/s',[round(math.sqrt(G*body(p)[1]/body(p)[0]),1) for p in(0,1)]); print([(f,'low %.2f %.2f %d'%(low(f)[0],low(f)[1],math.degrees(low(f)[2])),'up %.2f %d'%(up(f)[0],math.degrees(up(f)[2]))) for f in range(40,200,12)])
