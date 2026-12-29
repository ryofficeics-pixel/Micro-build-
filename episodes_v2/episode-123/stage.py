"""Ep 123: a rattleback. Tapped one way it spins; tapped the other way it rattles, stops and turns back. Spin and rocking follow the simple energy-swapping model (spin feeds the rocking, the rocking pushes the spin back). Units: 1 = 4 cm; z 0 = desk."""
import sys,os,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch
BOOKS=[]; DESK_Z=0.; TOP=0.; N=536; Z0=.16; T1,CUT,T2=9,108,122; LA,LB,LC=1.50,.42,.34; S0=.25; PT=8.4; PR=11.     # board top; first tap, new start, second tap; half length, width, depth; rocking periods (frames)
def run():
    a=[]; p=[]; r=[]; ang=0.; s=0.; P=.0; Q=0.
    for f in range(N+40):
        if f==CUT: ang=0.; s=0.; P=0.; Q=0.
        for _ in range(20):
            h=.05; t=f+_*h
            if T1<=t<T1+3: s-=S0/3*h
            if T2<=t<T2+3: s+=S0/3*h; P=max(P,.23)
            if T1<=t<T1+3: Q=max(Q,.5)
            s+=(-.00020*P*P-.0022*s)*h; P+=(.215*s*P-.004*P)*h; Q+=(-.02*Q)*h; ang+=s*h
        a.append(ang); p.append(P); r.append(Q)
    return np.array(a),np.array(p),np.array(r)
AN,PI,RO=run()
def pose(f):
    f=min(max(int(f),0),N+39); a=AN[f]; tp=math.radians(PI[f])*math.sin(2*math.pi*f/PT); tr=math.radians(.55*PI[f]+RO[f])*math.sin(2*math.pi*f/PR+.7); return a,tp,tr
who=dict(Bob=('ep005:K',(-2.45,-1.75,0,-30),0),Luna=('ep009:U',(2.45,-1.75,0,-150),0)); bn=((-1.2,-6.4,5.2),(0,-.2,1.4),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G):
    K=Kit(G); K.park(); M,Ve=K.M,K.V; TT=range(K.F0,K.F0+K.T); wd=K.wood('base',(.36,.20,.09),(.58,.37,.19),axis=0,rough=.45); wz=K.wood('postw',(.36,.20,.09),(.58,.37,.19),axis=2,rough=.5); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); re=K.mat('red',(.78,.04,.03),rough=.12,coat=.9); wh=K.mat('white',(.90,.88,.82),rough=.15,coat=.9); bl=K.mat('blue',(.03,.16,.62),rough=.2,coat=.7); sl=K.mat('slate',(.10,.16,.20),rough=.35,coat=.3)
    K.lathe('board',[(0,0),(2.05,0),(2.13,.04),(2.13,.10),(2.07,Z0),(0,Z0)],sl,(0,0,0),128)
    # the boat: lower half of a stretched ball, gently domed deck with a white stripe and arrow heads at both ends
    nu,nv=110,26; V=[]; F=[]
    for j in range(nv+1):
        q=math.pi/2*j/nv
        for i in range(nu): t=2*math.pi*i/nu; V.append((LA*math.cos(t)*math.cos(q),LB*math.sin(t)*math.cos(q),-LC*math.sin(q)))
    for j in range(nv): F+=[(j*nu+i,j*nu+(i+1)%nu,(j+1)*nu+(i+1)%nu,(j+1)*nu+i) for i in range(nu)]
    b=len(V)
    for j in range(1,nv+1):
        k=1-j/nv
        for i in range(nu): t=2*math.pi*i/nu; V.append((LA*math.cos(t)*k,LB*math.sin(t)*k,.075*(1-k**4)+.0))
    for j in range(nv): F+=[((b+(j-1)*nu if j else 0)+i,b+j*nu+i,b+j*nu+(i+1)%nu,(b+(j-1)*nu if j else 0)+(i+1)%nu) for i in range(nu)]
    o=K.mesh('boat',V,F,re); o.data.materials.append(wh)
    for p in o.data.polygons:
        x,y,z=p.center
        if z>.004 and (abs(x)>.95 or (abs(y)<.075 and False)): p.material_index=1
    def fn(f):
        a,tp,tr=pose(f); m=M.Rotation(a,4,'Z')@M.Rotation(tp,4,'Y')@M.Rotation(tr,4,'X'); d=m.to_3x3().transposed()@Ve((0,0,1)); h=math.sqrt((LA*d.x)**2+(LB*d.y)**2+(LC*d.z)**2); return ((0,0,Z0+h),tuple(m.to_euler()))
    K.key(o,fn,near=True)
    # two brass bead weights show the hidden lopsidedness: set at opposite corners of the deck
    for i,s in enumerate((-1,1)):
        w=K.lathe(f'wt{i}',[(0,-.02),(.10,-.02),(.10,.045),(.085,.065),(0,.07)],br,(0,0,0),40)
        def fw(f,s=s):
            a,tp,tr=pose(f); m=M.Rotation(a,4,'Z')@M.Rotation(tp,4,'Y')@M.Rotation(tr,4,'X'); d=m.to_3x3().transposed()@Ve((0,0,1)); h=math.sqrt((LA*d.x)**2+(LB*d.y)**2+(LC*d.z)**2); v=m@Ve((s*.72,s*.20,.060)); return ((v.x,v.y,v.z+Z0+h),tuple(m.to_euler()))
        K.key(w,fw,near=True)
    # two tappers: a wooden finger on a post, one for each way
    for i,(s,tt,m) in enumerate(((1,T1,bl),(-1,T2,re))):
        px,py=2.02,s*1.10; K.cyl(f'tp{i}',.075,.95,(px,py,.475),wz,None,.015,32); K.cyl(f'tf{i}',.30,.09,(px,py,.045),wz,None,.02,48); K.cyl(f'tk{i}',.10,.10,(px,py,.98),m,None,.02,32)
        rest=math.atan2(-s*.35,-1.0) if s>0 else math.atan2(.35,-1.0); hit=math.atan2(-s*1.02,-.60); g=K.box(f'fing{i}',(1.16,.09,.13),(0,0,0),wz,.025); tip=K.lathe(f'ftip{i}',[(.10*math.sin(math.pi*q/14),-.10*math.cos(math.pi*q/14)) for q in range(15)],m,(0,0,0),32)
        away=rest-s*math.radians(-62)*1.
        def ang(f,tt=tt,rest=rest,hit=hit,away=away): u=sm(tt-5,tt+1.5,f); q=away+(hit-away)*u*u; return q+(away-hit)*sm(tt+2.5,tt+10,f)
        def d_(q0,q1): return q0+((q1-q0+math.pi)%(2*math.pi)-math.pi)
        away=d_(hit,away)
        ang_=lambda f,A=ang,aw=away,tt=tt,hit=hit:(lambda u:aw+(hit-aw)*u*u if f<tt+2 else hit+(aw-hit)*sm(tt+2.5,tt+10,f))(sm(tt-6,tt+1.5,f))
        zz=.60
        K.key(g,lambda f,A=ang_,px=px,py=py:((px+.50*math.cos(A(f)),py+.50*math.sin(A(f)),zz),(0,0,A(f)))); K.key(tip,lambda f,A=ang_,px=px,py=py:((px+1.12*math.cos(A(f)),py+1.12*math.sin(A(f)),zz-.05),(0,0,0)))
def faces(G,shot): watch(G,T2+95,True)
if __name__=='__main__': print([(f,round(math.degrees(AN[f+1]-AN[f]),1),round(PI[f],1)) for f in list(range(6,108,20))+list(range(120,530,15))])
