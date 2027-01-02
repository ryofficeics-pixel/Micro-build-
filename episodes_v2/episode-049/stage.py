"""Ep 49: a hanging spring toy is let go. Its bottom waits in the air until the collapse from above arrives; a ball let go at the same moment is long gone. 36 turns solved as weights on springs that clap together. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch
BOOKS=[]; DESK_Z=0.; TOP=0.; SLOW=20.; NT=36; PIT=.036; RS,RW=.52,.0165; ZT=7.35; EXT=5.0; MASS=.055; REL=46; XS,XB=-.45,1.05; RBL=.30; G_=9.81/.04      # pitch when closed, coil, wire, top, stretch while hanging
who=dict(Bob=('ep005:K',(-2.10,-1.0,0,-50),0),Luna=('ep009:U',(2.35,-.95,0,-140),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.6),300)
SHOTS=dict(T=dict(N=210,who=['Bob','Luna'],cast=who,bounce=bn))
def solve(n=260,sub=60):
    """heights of the turns (0 = top) and of the ball, frame by frame"""
    m=1/NT; k=NT*G_/2/EXT*NT*(1-1/NT)*1.0/NT*1.0      # spring per turn (mass 1): sum of weights below stretches the whole by EXT
    k=G_*(NT-1)*NT/2*m/EXT; z=np.zeros(NT); z[0]=ZT
    for i in range(1,NT): z[i]=z[i-1]-PIT-(NT-i)*m*G_/k
    v=np.zeros(NT); zb0=z[-1]; b,vb=zb0,0.; dt=1/30/SLOW/sub; O=[]; rest=RW
    for f in range(-39,n-39):
        O.append(np.r_[z,b])
        if f<REL: continue
        for _ in range(sub):
            e=z[:-1]-z[1:]-PIT; F=np.where(e>0,k*e,0.); a=np.full(NT,-G_); a[:-1]-=F/m; a[1:]+=F/m; v+=a*dt; z=z+v*dt; vb-=G_*dt; b+=vb*dt
            for _ in range(6):      # closed turns move on together
                g=z[:-1]-z[1:]<PIT
                for i in np.where(g)[0]:
                    d=PIT-(z[i]-z[i+1]); z[i]+=d/2; z[i+1]-=d/2
                    if v[i]<v[i+1]: q=(v[i]+v[i+1])/2; v[i]=v[i+1]=q
            if z[-1]<rest:
                z=z+(rest-z[-1])*np.exp(-np.arange(NT)[::-1]*.5); v[-1]=max(v[-1],0.); 
                for i in range(NT-2,-1,-1):
                    if z[i]<z[i+1]+PIT: z[i]=z[i+1]+PIT; v[i]=max(v[i],v[i+1])
            if b<RBL: b=RBL; vb=-.72*vb if abs(vb)>4 else 0.
    return np.array(O)
SO=solve()
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); mt=K.mat('spring',(.80,.80,.82),rough=.18,metal=1); wd=K.wood('arm',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); st=K.mat('steel',(.6,.6,.62),rough=.25,metal=1); bl=K.mat('ball',(.80,.10,.04),rough=.35,coat=.5); th=K.mat('thread',(.85,.82,.75),rough=.9)
    q=26; n=(NT-1)*q+1; u=np.arange(n)/q; a=2*np.pi*u; k=6; F=[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(n-1) for j in range(k)]; fr=[]
    for f in TT:
        z=np.interp(u,np.arange(NT),SO[min(f+39,len(SO)-1),:NT]); c,s=np.cos(a),np.sin(a); fr.append(np.stack([np.stack([XS+(RS+RW*math.cos(t))*c,(RS+RW*math.cos(t))*s,z+RW*math.sin(t)],1) for t in np.linspace(0,2*np.pi,k,endpoint=False)],1).reshape(-1,3))
    o=K.mesh('spring',fr[0],F,mt); K.anim(o,fr)
    # the arm with two small jaws that open
    K.box('arm',(9.,.34,.26),(3.6,0,ZT+.62),wd,.03); J=[]
    for nme,x in(('s',XS),('b',XB)):
        K.cyl('armpin'+nme,.05,.42,(x,0,ZT+.35),st)
        for d in(-1,1):
            w=(RS+.02 if nme=='s' else .05); g=K.box(f'jaw{nme}{d}',(.10,.16,.34),(0,0,0),st,.02); h=K.box(f'jawbar{nme}{d}',(w,.12,.06),(0,0,0),st,.015); J.append((g,h,x,d,w))
    for f in TT:
        op=sm(REL-1,REL+2,f)*.13
        for g,h,x,d,w in J:
            g.location=(x+d*(w+.02+op),0,ZT+.06); h.location=(x+d*(w/2+.02+op),0,ZT+.20); g.keyframe_insert('location',frame=f); h.keyframe_insert('location',frame=f)
    ball=K.lathe('ball',[(0,-RBL)]+[(RBL*math.cos(t),RBL*math.sin(t)) for t in np.linspace(-math.pi/2,math.pi/2,33)[1:-1]]+[(0,RBL)],bl,(0,0,0),56); L0=ZT-SO[0,NT]-RBL; ns=40; fr=[]
    for f in TT:
        b=SO[min(f+39,len(SO)-1),NT]; ball.location=(XB,0,b); ball.keyframe_insert('location',frame=f); fall=SO[0,NT]-b if f>=REL else 0.; h=f-REL; full=ZT-.5*G_*(max(0,h)/30/SLOW)**2; V=[]
        for i in range(ns):
            u_=i/(ns-1); z=b+RBL+L0*u_; z=min(z,max(full,b+RBL)); slack=max(0,(b+RBL+L0*u_)-z); V.append((XB+.0+.35*min(1,slack)*math.sin(u_*9),.25*min(1,slack)*math.cos(u_*11)-.25*min(1,slack),max(z,.02)))
        V=np.array(V); t=np.gradient(V,axis=0); t/=np.maximum(np.linalg.norm(t,axis=1,keepdims=True),1e-6); e=np.cross(t,[0.,1.,.01]); e/=np.maximum(np.linalg.norm(e,axis=1,keepdims=True),1e-6); g=np.cross(t,e); fr.append(np.concatenate([V+.009*(math.cos(p)*e+math.sin(p)*g) for p in np.linspace(0,2*np.pi,5,endpoint=False)]))
    o=K.mesh('thread',fr[0],[(j*ns+i,((j+1)%5)*ns+i,((j+1)%5)*ns+i+1,j*ns+i+1) for j in range(5) for i in range(ns-1)],th); K.anim(o,fr)
def faces(G,shot): watch(G,REL+24,True)
if __name__=='__main__':
    print('bottom hangs at',round(SO[0,NT-1],2)); c=SO[:,:NT].mean(1)
    for f in range(REL,REL+110,8): s=SO[f+39]; print(f,'top',round(s[0],2),'bottom',round(s[NT-1],3),'ball',round(s[NT],2),'middle fell',round(c[0]-c[f+39],3),'free fall',round(.5*G_*((f-REL)/30/SLOW)**2,3))
    print('ball lands',np.argmax(SO[:,NT]<=RBL+.02)-39,'bottom starts',np.argmax(SO[:,NT-1]<SO[0,NT-1]-.05)-39,'bottom lands',np.argmax(SO[:,NT-1]<RW+.02)-39)
