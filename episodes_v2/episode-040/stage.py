"""Ep 40: laser light stays inside a falling stream of water. The stream follows Torricelli's law and gravity; 9 thin rays are traced inside it, bouncing wherever they hit the surface past the critical angle. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,glassware,liquid,watch
BOOKS=[]; DESK_Z=0.; TOP=0.; SLOW=3.; G_=9.81/.04; XJ,RJ,HJ=-1.25,.62,3.35; ZH=2.0; X0=XJ+RJ+.02; RH=.085; XB,RB,HB=1.27,.86,.62; ZW=.42; HEAD=1.15; TON=34; NR=9
who=dict(Bob=('ep005:K',(.05,-.95,0,-35),0),Luna=('ep009:U',(-2.35,-1.15,0,20),0)); bn=((-1.2,-6.4,4.2),(0,-.2,1.6),300)
SHOTS={s:dict(N=n,who=['Bob','Luna'],cast=who,bounce=bn) for s,n in(('H',130),('T',160))}
def heads(n=210):
    h=HEAD; o=[]; ra=(RH/(RJ-.045))**2
    for f in range(n):
        o.append(h)
        for _ in range(8): h=max(0,h-ra*math.sqrt(2*G_*h)/30/SLOW/8)
    return np.array(o)
HD=heads()
head=lambda shot,f:HD[min(len(HD)-1,max(0,f+39))]
def centre(shot,f,n=240):
    """centre line of the stream (x,z), its radius, from the hole to the water in the bowl"""
    v=math.sqrt(2*G_*head(shot,f)); T=math.sqrt(2*(ZH-ZW+.03)/G_); t=np.linspace(0,T,n); x=X0+v*t; z=ZH-.5*G_*t*t; w=np.sqrt(v*v+(G_*t)**2); s=np.r_[0,np.cumsum(np.hypot(np.diff(x),np.diff(z)))]; tr=(f/30/SLOW)
    r=RH*np.sqrt(v/w)*(1+.035*np.sin(9*(s-v*tr*.35))*np.clip(s/.6,0,1)+.02*np.sin(23*(s-v*tr*.4)+1)*np.clip(s/.6,0,1)); return x,z,r,s
def ray(C,dy,ang):
    """one thin ray: straight steps; at the surface it bounces if past the critical angle, otherwise it leaves"""
    x,z,r,s=C; p=np.array([X0-.02,ZH+dy]); d=np.array([math.cos(ang),math.sin(ang)]); P=[p.copy()]; st=.012; out=False
    for _ in range(900):
        q=p+d*st; i=int(np.argmin((x-q[0])**2+(z-q[1])**2)); c=np.array([x[i],z[i]]); m=q-c; h=math.hypot(*m)
        if q[1]<ZW: P.append(q); break
        if h>r[i]*.93 and i>2:
            n=m/h
            if d@n>0:
                P.append(p.copy())
                if math.degrees(math.acos(min(1,d@n)))<48.6: out=True; break
                d=d-2*(d@n)*n; d/=math.hypot(*d); continue
        p=q
    else: P.append(p)
    return np.array(P),out
def resample(P,n): d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; u=np.linspace(0,d[-1],n); return np.stack([np.interp(u,d,P[:,0]),np.interp(u,d,P[:,1])],1)
on=lambda shot,f:1. if shot=='H' or f>=TON else 0.
def set_(G):
    K=Kit(G); shot=G['shot']; K.park(); wt=K.mat('water',(.86,.95,.98),rough=0,trans=1,ior=1.333); glassware(K,'jar',(XJ,0,0),RJ,HJ); glassware(K,'bowl',(XB,0,0),RB,HB); TT=range(K.F0,K.F0+K.T)
    liquid(K,'waterJ',(XJ,0,0),RJ,HJ,lambda f:ZH-.14+head(shot,f),wt); xl=lambda f:centre(shot,f,40)[0][-1]
    def rip(f,r,q): d=math.hypot(XB+r*math.cos(q)-xl(f),r*math.sin(q)); return .018*math.exp(-1.8*d)*math.sin(16*d-1.3*f)
    liquid(K,'waterB',(XB,0,0),RB,HB,lambda f:ZW-.14,wt,wave=rip,rings=22); hl=K.mat('collar',(.05,.05,.055),rough=.4); cl=K.lathe('collar',[(RH,-.05),(RH+.05,-.05),(RH+.05,.03),(RH,.05)],hl,(X0-.01,0,ZH),40); cl.rotation_euler=(0,math.pi/2,0)
    # the stream
    k=24; fr=[]
    for f in TT:
        x,z,r,s=centre(shot,f,90); tx,tz=np.gradient(x),np.gradient(z); L=np.hypot(tx,tz); nx,nz=-tz/L,tx/L; fr.append(np.array([(x[i]+nx[i]*r[i]*math.cos(a),r[i]*math.sin(a),z[i]+nz[i]*r[i]*math.cos(a)) for i in range(90) for a in np.linspace(0,2*np.pi,k,endpoint=False)]))
    o=K.mesh('stream',fr[0],[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(89) for j in range(k)]+[tuple(range(k))[::-1],tuple(89*k+j for j in range(k))],wt); K.anim(o,fr); o.visible_shadow=False
    # laser pointer on a block, its beam
    wd=K.wood('blockw',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); K.box('block',(1.0,.7,ZH-.13),(-2.75,0,(ZH-.13)/2),wd,.03); al=K.mat('alu',(.10,.10,.11),rough=.3,metal=1); pt=K.lathe('pointer',[(0,-.5),(.10,-.5),(.12,-.47),(.12,.40),(.10,.44),(.085,.50),(.03,.50),(.03,.46),(0,.46)],al,(-2.70,0,ZH),48); pt.rotation_euler=(0,math.pi/2,0)
    def glow(n,st):
        m,t,p=K.nt(n); t.nodes.remove(p); u=next(q for q in t.nodes if q.type=='OUTPUT_MATERIAL'); e=t.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(.02,1.,.10,1); e.inputs[1].default_value=st; t.links.new(e.outputs[0],u.inputs[0]); return m
    def pipe(name,PP,r,m,n,k=6):
        fr=[]
        for f,P in zip(TT,PP):
            if P is None: fr.append(np.full((n*k,3),-9.)); continue
            t=np.gradient(P,axis=0); t/=np.maximum(np.linalg.norm(t,axis=1,keepdims=True),1e-9); e=np.cross(t,[0,1.,0]); e/=np.maximum(np.linalg.norm(e,axis=1,keepdims=True),1e-9); b=np.cross(t,e); fr.append(np.concatenate([P[i]+r*(math.cos(a)*e[i]+math.sin(a)*b[i]) for i in range(n) for a in np.linspace(0,2*np.pi,k,endpoint=False)]).reshape(-1,3))
        o=K.mesh(name,fr[0],[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(n-1) for j in range(k)],m); K.anim(o,fr); o.visible_shadow=False; return o
    pipe('beam',[np.stack([np.linspace(XJ-RJ+.05,X0,12),np.zeros(12),np.full(12,ZH)],1) if on(shot,f) else None for f in TT],.022,glow('beamM',5.),12); pipe('beamair',[np.stack([np.linspace(-2.2,XJ-RJ-.0,12),np.zeros(12),np.full(12,ZH)],1) if on(shot,f) else None for f in TT],.010,glow('beamA',1.6),12)
    n=260; R=[[] for _ in range(NR)]
    for f in TT:
        C=centre(shot,f)
        for i in range(NR): u=i/(NR-1)*2-1; P,_=ray(C,.030*u,math.radians(1.5*u-.6)); P=resample(P,n); R[i].append(np.stack([P[:,0],np.full(n,.030*math.sin(i*2.4)),P[:,1]],1) if on(shot,f) else None)
    for i in range(NR): pipe(f'ray{i}',R[i],.0075,glow(f'rayM{i}',3.2),n,5)
    sp=K.lathe('spot',[(0,0),(.10,0),(.125,-.02)],glow('spotM',1.1),(0,0,0),40)
    for f in TT: sp.location=(xl(f)+.06,0,.155 if on(shot,f) else -5); sp.keyframe_insert('location',frame=f)
def faces(G,shot): watch(G,dict(H=60,T=TON+4)[shot],shot=='T')
if __name__=='__main__':
    for f in(-39,1,60,120,160): C=centre('T',f); q=[ray(C,.03*u,math.radians(1.5*u-.6)) for u in(-1,-.5,0,.5,1)]; print(f,'head',round(HD[f+39],2),'lands',round(C[0][-1],2),'leaks',[b for _,b in q],'bounces',[len(P)-2 for P,_ in q])
