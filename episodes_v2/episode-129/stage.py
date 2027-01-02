"""Ep 129: two double pendulums hang side by side and are let go at the same moment. One starts half a millimeter higher. Pens at the tips draw the two paths. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch
BOOKS=[]; DESK_Z=0.; TOP=0.; N=450; REL=142; SLOW=3.; G_=245.; L1,L2=.62,.56; A0=math.radians(118); EPS=.5/40/(L1+L2); PX,PZ=1.33,2.15; DRAG=.12; SUB=4      # arm lengths, start angle from straight down, start difference (0.5 mm at the tip), pivots, light joint drag; positions per frame
def rhs(y):
    a,b,wa,wb=y; d=a-b; D=3-math.cos(2*d)
    return np.array([wa,wb,(-3*G_*math.sin(a)-G_*math.sin(a-2*b)-2*math.sin(d)*(wb*wb*L2+wa*wa*L1*math.cos(d)))/(L1*D)-DRAG*wa,2*math.sin(d)*(2*wa*wa*L1+2*G_*math.cos(a)+wb*wb*L2*math.cos(d))/(L2*D)-DRAG*wb])
def solve(e):
    y=np.array([A0+e,A0+e,0,0.]); n=60; h=1/30/SLOW/SUB/n; O=[y.copy()]
    for _ in range((N+6-REL)*SUB):
        for _ in range(n): k1=rhs(y); k2=rhs(y+h/2*k1); k3=rhs(y+h/2*k2); k4=rhs(y+h*k3); y=y+h/6*(k1+2*k2+2*k3+k4)
        O.append(y.copy())
    return np.array(O)
SO=[solve(EPS),solve(0.)]; s=lambda i,f:SO[i][min(max(0,(f-REL)*SUB),len(SO[i])-1)]; tip=lambda i,f:(L1*math.sin(s(i,f)[0])+L2*math.sin(s(i,f)[1]),-L1*math.cos(s(i,f)[0])-L2*math.cos(s(i,f)[1]))
who=dict(Bob=('ep005:K',(-3.15,-.95,0,-50),0),Luna=('ep009:U',(3.20,-.95,0,-145),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G):
    from mathutils import Matrix as M
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); wd=K.wood('stand',(.40,.22,.10),(.62,.40,.21),axis=0,rough=.5); wa=K.wood('arm',(.55,.34,.17),(.78,.56,.32),axis=2,rough=.45); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); pa=K.mat('paper',(.90,.88,.82),rough=.8); C=[K.mat('red',(.78,.06,.03),rough=.25,coat=.6),K.mat('blue',(.03,.20,.66),rough=.25,coat=.6)]; ink=[K.mat('inkr',(.72,.03,.02),rough=.7),K.mat('inkb',(.02,.10,.55),rough=.7)]
    K.box('board',(5.45,.12,3.35),(0,.11,.12+3.35/2),wd,.03); K.box('foot',(5.45,1.0,.12),(0,.11,.06),wd,.03); q=(math.pi/2,0,0)
    for i,x in((0,-PX),(1,PX)):
        K.box(f'sheet{i}',(2.52,.012,2.62),(x,.044,PZ-.02),pa,.004); [K.cyl(f'tack{i}{a}{b}',.045,.03,(x+a*1.18,.030,PZ-.02+b*1.23),br,q,.008,24) for a in(-1,1) for b in(-1,1)]
        K.cyl(f'pivot{i}',.075,.34,(x,-.12,PZ),br,q,.015,40); O={}
        def arm(nm,L,y):
            o=K.box(nm,(.115,.05,L+.115),(0,0,0),wa,.022); o.data.transform(M.Translation((0,0,-L/2))); O[nm]=(o,y); return o
        arm(f'arma{i}',L1,-.17); arm(f'armb{i}',L2,-.24)
        j=K.cyl(f'joint{i}',.095,.17,(0,0,0),br,q,.015,40); w=K.cyl(f'bob{i}',.15,.16,(0,0,0),C[i],q,.03,56); p=K.cyl(f'pen{i}',.022,.20,(0,0,0),C[i],q,.006,20); h=K.box(f'hold{i}',(.10,.62,.05),(0,0,0),br,.01)
        for f in TT:
            a,b=s(i,f)[:2]; J=(x+L1*math.sin(a),PZ-L1*math.cos(a)); t=tip(i,f); R=(x+t[0],PZ+t[1])
            for o,loc,an in((O[f'arma{i}'][0],(x,-.17,PZ),a),(O[f'armb{i}'][0],(J[0],-.24,J[1]),b)): o.location=loc; o.rotation_euler=(0,-an,0); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
            for o,c,y in((j,J,-.21),(w,R,-.24),(p,R,-.07)): o.location=(c[0],y,c[1]); o.keyframe_insert('location',frame=f)
            t0=tip(i,0); h.location=(x+t0[0],-.16+.62*sm(REL-4,REL+1,f),PZ+t0[1]-.15-.030); h.keyframe_insert('location',frame=f)
        # the line the pen leaves on the paper
        Q=SO[i]; P=np.c_[x+L1*np.sin(Q[:,0])+L2*np.sin(Q[:,1]),np.full(len(Q),.034),PZ-L1*np.cos(Q[:,0])-L2*np.cos(Q[:,1])]; m=(N-REL)*SUB; P=P[:m]+np.c_[np.zeros(m),-np.arange(m)*4e-6,np.arange(m)*1e-6]
        K.tube(f'trail{i}',np.array([P[np.minimum(np.arange(m),max(1,(f-REL)*SUB))]+np.c_[np.zeros((m,2)),np.maximum(0,np.arange(m)-max(1,(f-REL)*SUB))*1e-6] for f in TT],np.float32),.0125,ink[i],5)
def faces(G,shot): watch(G,REL+60,True)
if __name__=='__main__':
    d=[40*math.dist(tip(0,f),tip(1,f)) for f in range(REL,N)]; print('start apart',round(d[0],2),'mm'); print([(REL+k,round(v,1)) for k,v in enumerate(d) if k%10==0]); print('widest in the first second',round(max(d[:91]),1),'mm at frame',REL+int(np.argmax(d[:91])))
