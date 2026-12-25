"""Ep 48: three metronomes on a board that can roll on two cans. Nobody sets them; each one's swing pushes the board, the board pushes the others. Solved after Pantaleone (2002). Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch
BOOKS=[]; DESK_Z=0.; TOP=0.; RC=.66; ZB=2*RC; TB=.14; XM=[-1.42,0.,1.42]; NF=330
who=dict(Bob=('ep005:K',(-2.25,-1.75,0,-60),0),Luna=('ep009:U',(2.30,-1.70,0,-130),0)); bn=((-1.2,-6.4,4.2),(0,-.2,1.8),300)
SHOTS=dict(T=dict(N=NF,who=['Bob','Luna'],cast=who,bounce=bn))
OM=2*math.pi*200/60/2      # 200 ticks a minute
DEL=np.array([.004,0.,-.004]); MU=.10; T0=math.radians(22.5); BE=.045; AMP=.95      # small differences between them; the clockwork; how much one swing moves the board (light board); board travel in units per radian
def solve():
    th=np.radians([31.,-24.,8.]); w=np.array([0.,.0,.55]); dt=1/30/60*OM; O=[]
    def acc(th,w):
        # th'' + (1+d) sin th + mu((th/T0)^2-1) th' - be cos th (sum sin th)'' = 0, linear in th''
        s,c=np.sin(th),np.cos(th); F=-(1+DEL)*s-MU*((th/T0)**2-1)*w; A=np.eye(3)-BE*np.outer(c,c); return np.linalg.solve(A,F-BE*c*(s*w*w).sum())
    for f in range(-39,NF+2):
        O.append(np.r_[th,-AMP*BE*3*np.sin(th).sum()])
        for _ in range(60): w=w+acc(th,w)*dt; th=th+w*dt
    return np.array(O)
SO=solve()
def ticks(a,b):
    """(frame, which) of every tick between frames a and b: each time a pendulum passes the middle"""
    o=[]
    for f in range(a,b):
        for i in range(3):
            p,q=SO[f+39,i],SO[f+40,i]
            if p*q<=0 and p!=q: o.append((f+p/(p-q),i))
    return o
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); wd=K.wood('board',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); al=K.mat('can',(.72,.73,.75),rough=.25,metal=1); cc=[K.mat('canred',(.55,.03,.03),rough=.3,metal=.6),K.mat('cangreen',(.03,.30,.16),rough=.3,metal=.6)]; st=K.mat('steel',(.75,.75,.76),rough=.2,metal=1); dk=K.mat('dark',(.03,.028,.026),rough=.7); cr=K.mat('cream',(.86,.80,.66),rough=.6); mv=[]; cans=[]
    b=K.box('board',(4.75,1.35,TB),(0,0,0),wd,.03); mv.append((b,np.array([0,0,ZB+TB/2])))
    for j,x in enumerate((-1.35,1.35)):
        r=RC; o=K.lathe(f'can{j}',[(0,-1.12),(r-.10,-1.12),(r-.08,-1.17),(r-.05,-1.17),(r-.01,-1.08),(r,-1.0),(r,1.0),(r-.01,1.08),(r-.05,1.17),(r-.08,1.17),(r-.10,1.12),(0,1.12)],cc[j],(0,0,0),72); e=K.lathe(f'canend{j}',[(0,-1.125),(r-.10,-1.125),(r-.08,-1.175),(r-.05,-1.175),(r-.035,-1.15)],al,(0,0,0),72); tb=K.box(f'cantab{j}',(.34,.16,.02),(0,0,0),al,.008); s_=[K.box(f'canstripe{j}{q}',(.02,2.0,.10),(0,0,0),cr,.004) for q in range(3)]; cans.append((x,o,e,tb,s_))
    col=[(.62,.05,.04),(.86,.58,.06),(.03,.33,.36)]; H=2.05; w0,w1,d0,d1=.58,.24,.50,.24; rods=[]
    for i,x in enumerate(XM):
        m=K.mat(f'met{i}',col[i],rough=.3,coat=.6); V=[(s*w,t*d,z) for w,d,z in((w0,d0,.06),(w1,d1,H)) for s,t in((-1,-1),(1,-1),(1,1),(-1,1))]; o=K.mesh(f'met{i}',V,[(3,2,1,0),(4,5,6,7)]+[(j,(j+1)%4,4+(j+1)%4,4+j) for j in range(4)],m,False); md=o.modifiers.new('b','BEVEL'); md.width=.05; md.segments=4; mv.append((o,np.array([x,0,ZB+TB])))
        fy=lambda z:-(d0+(d1-d0)*(z-.06)/(H-.06)); wx=lambda z:w0+(w1-w0)*(z-.06)/(H-.06); z0,z1=.42,H-.14; p=K.mesh(f'metface{i}',[(-wx(z0)+.10,fy(z0)-.006,z0),(wx(z0)-.10,fy(z0)-.006,z0),(wx(z1)-.07,fy(z1)-.006,z1),(-wx(z1)+.07,fy(z1)-.006,z1)],[(0,1,2,3)],dk,False); mv.append((p,np.array([x,0,ZB+TB])))
        for q in range(7): z=.72+q*.16; g=K.box(f'metline{i}{q}',(.16 if q%2 else .24,.006,.018),(0,fy(z)-.010,z),cr,0); mv.append((g,np.array([x,fy(z)-.010,ZB+TB+z])))
        for s,t in((-1,-1),(1,-1),(1,1),(-1,1)): g=K.cyl(f'metfoot{i}{s}{t}',.07,.07,(0,0,0),dk); mv.append((g,np.array([x+s*(w0-.12),t*(d0-.10),ZB+TB+.035])))
        rd=K.box(f'rod{i}',(.034,.014,1.62),(0,0,0),st,.003); [setattr(v,'co',v.co+K.V((0,0,.81))) for v in rd.data.vertices]; wg=K.mesh(f'weight{i}',[(sx*(.13 if zz else .09),y,zz*.20+1.02) for zz in(0,1) for sx,y in((-1,-.045),(1,-.045),(1,.03),(-1,.03))],[(3,2,1,0),(4,5,6,7)]+[(j,(j+1)%4,4+(j+1)%4,4+j) for j in range(4)],K.mat('brassw',(.86,.60,.20),rough=.3,metal=.6),False); md=wg.modifiers.new('b','BEVEL'); md.width=.015; md.segments=2; pv=K.cyl(f'pivot{i}',.05,.06,(0,0,0),st,rot=(math.pi/2,0,0)); mv.append((pv,np.array([x,-d0-.03,ZB+TB+.46]))); rods.append((x,rd,wg,np.array([x,-d0-.05,ZB+TB+.46])))
    for f in TT:
        s=SO[min(f+39,len(SO)-1)]; dx=s[3]
        for o,p in mv: o.location=p+[dx,0,0]; o.keyframe_insert('location',frame=f)
        for x,o,e,tb,s_ in cans:
            a=dx/2/RC
            for q in(o,e): q.rotation_mode='XYZ'; q.rotation_euler=(math.pi/2,a,0); q.location=(x+dx/2,0,RC); q.keyframe_insert('location',frame=f); q.keyframe_insert('rotation_euler',frame=f)
            tb.rotation_euler=(math.pi/2,a+.4,0); tb.location=(x+dx/2,-1.14,RC); tb.keyframe_insert('location',frame=f); tb.keyframe_insert('rotation_euler',frame=f)
            for j,q in enumerate(s_): u=a+.5+j*2.1; q.rotation_euler=(0,u+math.pi/2,0); q.location=(x+dx/2+RC*math.sin(u),0,RC+RC*math.cos(u)); q.rotation_euler=(0,u-math.pi/2,0); q.keyframe_insert('location',frame=f); q.keyframe_insert('rotation_euler',frame=f)
        for i,(x,rd,wg,p) in enumerate(rods):
            for o in(rd,wg): o.location=p+[dx,0,0]; o.rotation_euler=(.12,s[i],0); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
def faces(G,shot): watch(G,205,True)
if __name__=='__main__':
    th=SO[:,:3]; v=np.gradient(th,axis=0)*30/OM; ph=np.unwrap(np.arctan2(-v,th),axis=0)
    for f in range(1,NF,28): print(f,'behind the middle one by',[round(float(np.degrees((ph[f+39,i]-ph[f+39,1]+np.pi)%(2*np.pi)-np.pi))) for i in(0,2)],'deg; swing',np.degrees(np.abs(th[f+20:f+39+1]).max(0)).round(),'board mm',round(float(np.abs(SO[f+15:f+39,3]).max()*40),1))
