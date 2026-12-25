"""Ep 118: honey runs from a wooden dipper onto a stack of pancakes. Where the thread lands it can't pile up straight, so it bends and lays itself down in rings, like a rope. Then the dipper is pulled higher: the thread gets thinner, the rings smaller and faster. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,tight,gantry
BOOKS=[]; DESK_Z=0.; TOP=0.; N=310; ZP=.76; ZB=4.62; T0,T1=12,40; U0,U1=158,196      # top of the pancakes; beam; honey starts, lands; dipper pulled up
up=lambda f:sm(U0,U1,f)
zd=lambda f:2.10+.95*up(f)      # tip of the dipper
OM=lambda f:2.5+2.0*up(f)      # rings per second
RC=lambda f:.140-.050*up(f)      # radius of the rings
AT=lambda f:.036-.007*up(f)      # radius of the thread where it lands
HS=.20      # height of the coil over the puddle
SUB=16; _t=np.arange((N+3-T1)*SUB+1)/SUB+T1; PH=np.r_[0,np.cumsum([2*math.pi*OM(q)/30/SUB for q in _t[:-1]])]; Q=np.array([math.pi*AT(q)**2*2*math.pi*RC(q)*OM(q) for q in _t]); VOL=np.r_[0,np.cumsum(Q[:-1]/30/SUB)]
H0=.085; RP0=.42      # puddle: height in the middle, radius at the start
def puddle(f): v=2/3*math.pi*RP0**2*H0+float(np.interp(f,_t,VOL)); return math.sqrt(v/(2/3*math.pi*H0))
def rope(f):
    """middle line from the oldest ring up to the dipper, and its radius"""
    P=[]; A=[]
    if f>T1:
        n1=(f-T1)*SUB; i1=int(n1); ph=float(np.interp(f,_t,PH)); k=np.arange(max(0,i1-SUB*110),i1+1,3); k=np.r_[k,n1] if k[-1]<n1 else k; p=np.interp(k,np.arange(len(PH)),PH); n=(ph-p)/(2*math.pi); m=n<8.5; k,p,n=k[m],p[m],n[m]; tt=T1+k/SUB; R=np.array([RC(q) for q in tt])*(1+.42*(1-np.exp(-n/2.6))); z=ZP+H0+HS*np.exp(-n/2.8)*sm(T1,T1+45,f)+.02-.075*np.clip((n-4)/4,0,1)
        P=list(np.c_[R*np.cos(p),R*np.sin(p),z]); A=[AT(q) for q in tt]; phc,Rc,zc=ph,RC(f),z[-1]
    else: phc,Rc,zc=0.,0.,ZP+H0
    top=zd(f)+.02; a1=AT(f)
    if f<=T1: u=max(0,(f-T0)/(T1-T0)); zc=top-(top-zc)*(.08*u+.92*u**2.2)
    L=max(top-zc,.012); h=np.linspace(0,1,70)[1:]**1.7*L; off=Rc*np.exp(-(h/.24)**1.25); lead=2*math.pi*.13*(1-np.exp(-h/.075)); w=.006*np.sin(5*h-f*.35)*min(1,L)
    P+=list(np.c_[off*np.cos(phc+lead)+w*(h/L)*(1-h/L)*4,off*np.sin(phc+lead),zc+h]); A+=list(a1*(1+1.9*np.exp(-(L-h)/.16)+.35*(h/L)))
    P=np.array(P); A=np.array(A)
    if f<=T1: d=np.linalg.norm(P-P[0],axis=1); A=A*np.sqrt(np.clip((d+.004)/.05,.05,1))*(1+.9*np.exp(-((d-.06)/.06)**2))      # a drop leads the way
    m=560; s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; q=np.linspace(0,s[-1],m); return np.stack([np.interp(q,s,P[:,i]) for i in range(3)],1),np.interp(q,s,A)
def skin(P,A,k=20):      # round tube without twist
    T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]+1e-12; u=np.cross(T[0],[.3,1,.1]); u/=np.linalg.norm(u); E=np.empty_like(P)
    for i,t in enumerate(T): u=u-t*(u@t); u=u/math.sqrt(u@u); E[i]=u
    w=np.cross(T,E); a=np.linspace(0,2*np.pi,k,endpoint=False); return (P[:,None]+A[:,None,None]*(np.cos(a)[None,:,None]*E[:,None]+np.sin(a)[None,:,None]*w[:,None])).reshape(-1,3)
who=dict(Bob=('ep005:K',(-1.85,-1.75,0,-38),0),Luna=('ep009:U',(1.75,-1.95,0,-152),0)); bn=((-1.2,-6.4,4.2),(0,-.2,1.6),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G_):
    K=Kit(G_); K.park(); TT=range(K.F0,K.F0+K.T); ho=K.mat('honey',(.96,.50,.055),rough=0,trans=1,ior=1.49); wl=K.wood('dip',(.50,.30,.14),(.74,.50,.27),axis=2,rough=.42); ch=K.mat('china',(.88,.88,.86),rough=.1,coat=.7); co=K.mat('cordm',(.80,.74,.60),rough=.8); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1)
    K.lathe('platep',tight([(0,.05),(1.10,.05),(1.35,.10),(1.62,.17),(1.66,.19),(1.65,.215),(1.60,.20),(1.32,.13),(1.08,.085),(0,.085)]),ch,n=160); gantry(K,-1.0,.75,ZB,-.80,back=1.75)
    # three pancakes, browned on the flat sides, pale round the edge
    m,tr,pr=K.nt('pan'); n=tr.nodes.new; Lk=tr.links.new; tc=n('ShaderNodeTexCoord'); q=n('ShaderNodeTexNoise'); q.inputs['Scale'].default_value=3.2; q.inputs['Detail'].default_value=9; Lk(tc.outputs['Object'],q.inputs['Vector']); r=n('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.32; e[0].color=(.30,.105,.025,1); e[1].position=.66; e[1].color=(.60,.27,.075,1); Lk(q.outputs[0],r.inputs[0]); Lk(r.outputs[0],pr.inputs['Base Color']); pr.inputs['Roughness'].default_value=.62; bu=n('ShaderNodeBump'); bu.inputs['Strength'].default_value=.35; bu.inputs['Distance'].default_value=.015; q2=n('ShaderNodeTexNoise'); q2.inputs['Scale'].default_value=34; Lk(tc.outputs['Object'],q2.inputs['Vector']); Lk(q2.outputs[0],bu.inputs['Height']); Lk(bu.outputs[0],pr.inputs['Normal']); pale=K.mat('pale',(.80,.54,.24),rough=.75,bump=(26.,.5),sss=.15,sssr=(.08,.04,.02)); g=np.random.default_rng(5); al=np.linspace(0,2*np.pi,128,endpoint=False)
    for i in range(3):
        z0=.088+i*.224; R=1.20-.035*i; ph=g.uniform(0,6.28,5); e=1+.018*np.sin(2*al+ph[0])+.012*np.sin(3*al+ph[1])+.007*np.sin(5*al+ph[2]); ox,oy=(0,0) if i==2 else g.uniform(-.05,.05,2)
        top=[(u,.224-.0) for u in np.linspace(0.002,.90,16)]; side=[(.955,.214),(.985,.185),(1.,.145),(1.,.08),(.985,.04),(.955,.012),(.90,.0)]; bot=[(.002,0)]
        V=[np.c_[ox+R*u*e*np.cos(al),oy+R*u*e*np.sin(al),np.full(128,z0+z)] for u,z in top+side+bot]; o=K.mesh(f'pancake{i}',np.concatenate(V),[(p*128+j,(p+1)*128+j,(p+1)*128+(j+1)%128,p*128+(j+1)%128) for p in range(len(V)-1) for j in range(128)]+[tuple(range(128)),tuple((len(V)-1)*128+j for j in range(128))[::-1]],m); o.data.materials.append(pale)
        for f in o.data.polygons:
            if 16*128<=f.index<21*128: f.material_index=1
    # puddle
    na,nr=128,26; al=np.linspace(0,2*np.pi,na,endpoint=False); u=np.r_[0.002,np.linspace(.05,.93,nr-9),1-np.linspace(.23,0,8)**2]; edge=1+.05*np.sin(2*al+1)+.035*np.sin(3*al+2)+.02*np.sin(5*al); fr=[]
    for f in TT:
        R=puddle(f); h=(H0-.004)*np.sqrt(np.clip(1-u**2.6,0,1)); V=[]
        for x,y in zip(u,h): rr=x*R*edge; w=.004*np.sin(16*rr-f*.5)*np.exp(-3*rr)*(f>T1); V.append(np.c_[rr*np.cos(al),rr*np.sin(al),ZP-.001+y+w*(x<.9)])
        fr.append(np.concatenate(V))
    F=[(p*na+j,(p+1)*na+j,(p+1)*na+(j+1)%na,p*na+(j+1)%na) for p in range(len(u)-1) for j in range(na)]+[tuple(range(na)),tuple((len(u)-1)*na+j for j in range(na))[::-1]]; o=K.mesh('puddle',fr[0],F,ho); K.anim(o,fr); o.visible_shadow=False
    # the thread with its rings
    fr=[]; k=20; mm=560
    for f in TT: P,A=rope(f); fr.append(skin(P,A,k))
    o=K.mesh('thread',fr[0],[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(mm-1) for j in range(k)]+[tuple(range(k))[::-1],tuple((mm-1)*k+j for j in range(k))],ho); K.anim(o,fr); o.visible_shadow=False
    # dipper: grooved head, handle, a coat of honey that slowly gets thinner
    pr_=[(0,.10),(.10,.105)]; 
    for i in range(6): z=.13+i*.085; R=.20+.085*math.sin(math.pi*(i+.8)/6.6); pr_+=[(R-.05,z),(R,z+.012),(R+.004,z+.030),(R,z+.048),(R-.05,z+.060),(.13,z+.0725)]
    pr_+=[(.08,.66),(.062,.72),(.060,1.10),(.075,1.18),(.060,1.25),(0,1.27)]; D=K.lathe('dipper',tight(pr_),wl,n=96); eye=K.lathe('eye',[(.045+.012*math.cos(q),.012*math.sin(q)) for q in np.linspace(0,2*math.pi,13)],br,n=32); eye.rotation_euler=(math.pi/2,0,0)
    z_=np.linspace(0,1,60); an=np.linspace(0,2*np.pi,72,endpoint=False); fr=[]
    for f in TT:
        c=.050-.022*sm(T0,N,f); a0=AT(f)*2.9*(1 if f>T0 else .6); V=[]
        for s in z_:
            z=.70*s; body=np.interp(z,[.10,.16,.30,.42,.56,.64,.70],[.13,.255,.315,.315,.255,.13,.075])+c*math.sin(math.pi*min(1,max(0,(z-.04)/.66)))**.5; q=sm(0,.20,z); rr=(a0*.92*(1-q)+body*q)*(1+.010*np.sin(2*an+6*z+1)); V.append(np.c_[rr*np.cos(an),rr*np.sin(an),np.full(72,zd(f)+z)])
        fr.append(np.concatenate(V))
    o=K.mesh('coat',fr[0],[(i*72+j,i*72+(j+1)%72,(i+1)*72+(j+1)%72,(i+1)*72+j) for i in range(59) for j in range(72)]+[tuple(range(72))[::-1],tuple(59*72+j for j in range(72))],ho); K.anim(o,fr); o.visible_shadow=False
    for f in TT: D.location=(0,0,zd(f)); eye.location=(0,0,zd(f)+1.305); [x.keyframe_insert('location',frame=f) for x in(D,eye)]
    K.tube('cord',np.array([[(0,0,zd(f)+1.34+(ZB-.20-zd(f)-1.34)*u) for u in np.linspace(0,1,6)] for f in TT]),.014,co,8); w=K.cyl('drum',.10,.34,(0,0,0),br,bev=.02); from mathutils import Matrix as M; w.data.transform(M.Rotation(math.pi/2,4,'X'))
    for f in TT: w.location=(-.10,0,ZB-.23); w.rotation_euler=(0,zd(f)/.10,0); w.keyframe_insert('location',frame=f); w.keyframe_insert('rotation_euler',frame=f)
def faces(G_,shot): watch(G_,70,True)
if __name__=='__main__':
    for f in(5,20,39,41,80,150,180,220,309): P,A=rope(f); d=np.linalg.norm(np.diff(P,axis=0),axis=1); print(f,'length',round(d.sum(),2),'step',d.max().round(3),'low/high',P[:,2].min().round(2),P[:,2].max().round(2),'puddle',round(puddle(f),2),'speed cm/s',round(2*math.pi*RC(f)*OM(f)*4,1),'ml/s',round(math.pi*AT(f)**2*2*math.pi*RC(f)*OM(f)*64,2))
