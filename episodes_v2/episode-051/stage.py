"""Ep 51: a ball rides on a jet of air. Knocked sideways it swings back by itself: the jet bends round the near side and pulls it in. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch
BOOKS=[]; DESK_Z=0.; TOP=0.; SLOW=3.; XF=.25; ZN=3.0; RB=.50; N=250; RHO=1.2; M=.0027; U0,RN=11.,.010; KIN=.062      # nozzle x, height; 4 cm ping-pong ball 2.7 g; jet speed at the mouth (m/s), mouth radius (m)
KN=[(96,(.28,0)),(176,(-.28,.06))]      # taps: frame, sideways speed in m/s
who=dict(Bob=('ep005:K',(-2.05,-1.15,0,-45),0),Luna=('ep009:U',(2.75,-1.0,0,-145),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def jet(r,z):
    """round free jet (metres from the mouth): speed on the axis falls as it widens"""
    b=RN+.085*z; uc=U0*min(1.,6.2*2*RN/max(z,1e-6)) if z>0 else U0; b=max(b,.107*z*1.0+RN*.55); return uc*math.exp(-(r/b)**2),b
def solve(n=N+45,sub=40):
    R=RB*.04; A=math.pi*R*R; dt=1/30/SLOW/sub; p=np.array([0.,0.,.16]); v=np.zeros(3); O=[]
    def acc(p,v):
        r=math.hypot(p[0],p[1]); u,b=jet(r,p[2]); du=np.array([0,0,u])-v; F=.5*RHO*A*.47*np.linalg.norm(du)*du; F[2]-=M*9.81
        if r>1e-6: F[:2]-=.5*RHO*A*.80*u*u*(r/b)*np.array([p[0],p[1]])/r*1.0      # the side pull: the jet is turned outward by the ball, the ball inward (lift number fitted to give a stable ball)
        F[:2]-=.0045*v[:2]; return F/M
    for _ in range(40000): v+=acc(p,v)*.0005; p=p+v*.0005; v*=.999
    p[:2]=[.0004,0]; v[:]=0; z0=p[2]
    for f in range(-39,n-39):
        O.append(p.copy())
        for g,(a,b_) in KN:
            if f==g: v[0]+=a; v[1]+=b_
        for _ in range(sub): v=v+acc(p,v)*dt; p=p+v*dt
    return np.array(O)/.04,z0/.04
SO,ZH=solve()
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); bd=K.mat('dryer',(.03,.28,.30),rough=.28,coat=.6); dk=K.mat('dryerdark',(.03,.03,.033),rough=.5); st=K.mat('steel',(.7,.7,.72),rough=.22,metal=1); wh=K.mat('ball',(.93,.55,.10),rough=.42); rb=K.mat('ribbon',(.80,.05,.09),rough=.6)
    # hair dryer standing on its back, mouth up
    K.lathe('dryer',[(0,.10),(.80,.10),(.94,.14),(1.0,.26),(1.02,.55),(1.0,1.15),(.88,1.75),(.66,2.10),(.60,2.16),(0,2.16)],bd,(XF,0,0),96); K.lathe('dryerfoot',[(0,0),(.88,0),(.92,.03),(.92,.10),(.80,.12)],dk,(XF,0,0),96); K.lathe('dryerring',[(.60,2.14),(.64,2.15),(.64,2.24),(.58,2.26)],st,(XF,0,0),96)
    K.lathe('nozzle',[(.57,2.24),(.52,2.45),(.36,2.72),(.29,2.90),(.285,ZN),(.25,ZN),(.25,2.85),(.30,2.6),(0,2.5)],dk,(XF,0,0),96)
    h=K.box('handle',(.62,2.5,.62),(XF,1.75,.95),bd,.22,(.10,0,0),6); K.box('switch',(.22,.34,.10),(XF,1.55,1.29),dk,.03,(.10,0,0)); [K.box(f'vent{i}',(.9,.05,.02),(XF,-1.015+.0,.42+.12*i),dk,.008,(math.pi/2,0,0)) for i in range(5)]
    ball=K.lathe('ball',[(0,-RB)]+[(RB*math.cos(t),RB*math.sin(t)) for t in np.linspace(-math.pi/2,math.pi/2,41)[1:-1]]+[(0,RB)],wh,(0,0,0),72); sm_=K.lathe('ballmark',[(RB*1.002*math.sin(u),RB*1.002*math.cos(u)) for u in(.0001,.07,.14,.20)],dk,(0,0,0),32)
    for f in TT:
        p=SO[min(f+39,len(SO)-1)]
        for o in(ball,sm_): o.location=(XF+p[0],p[1],ZN+p[2]); o.rotation_euler=(1.2+.021*f,0,.013*f); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
    # two light ribbons tied to the mouth stream up in the air
    for j,(sx,L) in enumerate(((-1,1.75),(1,1.45))):
        s_=np.linspace(0,1,34); fr=[]
        for f in TT:
            ph=f*.55+j*1.9; x=XF+sx*(.27+.20*s_)+.10*s_**1.3*np.sin(7*s_-ph); y=-.10+.07*s_**1.3*np.sin(5.3*s_-ph*1.17+1); z=ZN-.03+L*s_-.03*s_*np.sin(9*s_-2*ph); a=1.2*s_*np.sin(4*s_-ph*.6); w=.045; fr.append(np.concatenate([np.stack([x+q*w*np.cos(a),y+q*w*np.sin(a),z],1) for q in(-1,1)]))
        n=len(s_); o=K.mesh(f'ribbon{j}',fr[0],[(i,i+1,n+i+1,n+i) for i in range(n-1)],rb); K.anim(o,fr)
    # two pencils tap the ball
    for j,(g,(a,b_)) in enumerate(KN):
        d=1 if a>0 else -1; c=SO[g+39]; z=ZN+c[2]; x0=XF+c[0]-d*RB; col=[(.90,.50,.02),(.62,.05,.06)][j]
        ps=[K.lathe(f'pencil{j}E',[(0,0),(.07,0),(.105,.03),(.11,.07),(.11,.22)],K.mat(f'rubber{j}',(.62,.17,.16),rough=.8),(0,0,0),40),K.lathe(f'pencil{j}F',[(.115,.20),(.12,.21),(.12,.27),(.112,.29),(.12,.31),(.12,.40),(.115,.41)],st,(0,0,0),40),K.lathe(f'pencil{j}B',[(.118,.40),(.118,14.)],K.mat(f'pencilbody{j}',col,rough=.35,coat=.5),(0,0,0),6)]
        for f in TT:
            q=(f-g)/24. if f>g else (g-f)/14.; e=1.3*sm(0,1,q)+7*sm(1.0,3.2,q)
            for o in ps: o.rotation_euler=(0,-d*1.45,0); o.location=(x0-d*e,c[1],z+.15*e*0); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
def faces(G,shot): watch(G,KN[0][0]+4,True)
if __name__=='__main__':
    print('floats',round(ZH*4,1),'cm above the mouth')
    for f in range(88,250,8): print(f,SO[f+39].round(2))
