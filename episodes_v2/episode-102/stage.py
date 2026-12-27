"""Ep 102: two eggs fall from the same height: one onto a stone block, one into a loose sheet held at its corners by four springy rods. The stone breaks its egg; the sheet gives way, stops the other egg gently and rocks it. Units: 1 = 4 cm; z 0 = desk."""
import sys,os,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; N=338; SLOW=5.; G=245.; REL=72; EA,EB=.70,.545; XE,XC=-1.55,1.55; D0=1.04; HP=2.95      # egg half length, half width; places; half distance of the rods; their height
NG=33; SIDE=2.75; MC=6.; ME=57.; KP=16000.; WP=300.      # sheet: points a side, length, grams (a little heavy, for the sums); egg grams; rod stiffness (g/s2) and way it is damped
CACHE=os.path.join(os.environ.get('MB_V2_WORK','/tmp'),'v4/ep102/sheet_v3.npz')
def rq(q): w,x,y,z=q; return np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])
def solve(zs=None):
    n=NG; h=SIDE/(n-1); g=np.linspace(-1,1,n); X,Y=np.meshgrid(g,g,indexing='ij'); P=np.stack([X*D0,Y*D0,HP-.75*(1-X**2)*(1-Y**2)],-1).reshape(-1,3); id_=np.arange(n*n).reshape(n,n); m=MC/n**2
    C=[]
    for a,b,L in((id_[:-1],id_[1:],h),(id_[:,:-1],id_[:,1:],h)):
        ax=0 if a.shape[0]<n else 1
        for k in(0,1): sl=(slice(k,None,2),slice(None)) if ax==0 else (slice(None),slice(k,None,2)); C.append((a[sl].ravel(),b[sl].ravel(),L,1.))
    for a,b in((id_[:-1,:-1],id_[1:,1:]),(id_[1:,:-1],id_[:-1,1:])):
        for k in(0,1): C.append((a[k::2].ravel(),b[k::2].ravel(),h*2**.5,.25))
    cor=id_[[0,0,-1,-1],[0,-1,0,-1]]; w=np.ones(n*n); V=np.zeros_like(P); sig=np.array([[-1,-1],[-1,1],[1,-1],[1,1]])*D0; t=np.zeros((4,2)); tv=np.zeros((4,2)); w[cor]=0
    sub=60; dt=1/30/SLOW/sub; c=np.array([0,0,9.]); v=np.zeros(3); q=np.array([math.cos(.05),math.sin(.05),0,0]); om=np.zeros(3); ab=np.array([EB,EB,EA])+.012; Ib=ME*np.array([EA**2+EB**2,EA**2+EB**2,2*EB**2])/5; out=[]; peak=0.
    def step(egg):
        nonlocal P,V,t,tv,c,v,q,om,peak
        V[:,2]-=G*dt; V*=1-2.5*dt; Q=P+V*dt*w[:,None]; f=np.zeros((4,2)); z=HP-.6*(t**2).sum(1)/HP; Q[cor]=np.c_[sig+t,z]; pull=np.zeros((n*n,3))
        for a,b,L,s in C:
            d=Q[b]-Q[a]; l=np.linalg.norm(d,axis=1); e=(l-L)*s*(l>L if s<1 else 1)/(l+1e-9)/np.maximum(w[a]+w[b],1e-9); k=(d*e[:,None])*(w[a]+w[b]>0)[:,None]; Q[a]+=k*w[a][:,None]; Q[b]-=k*w[b][:,None]; pull[a]+=k; pull[b]-=k
        f=pull[cor][:,:2]*m/dt**2; F=np.zeros(3)
        if egg:
            R=rq(q); u=(Q-c)@R; k=np.linalg.norm(u/ab,axis=1); i=np.where(k<1)[0]
            if len(i):
                x=u[i]; nn=x/ab**2; nl=np.linalg.norm(nn,axis=1); nn/=nl[:,None]; dep=(1-k[i])*np.maximum(k[i],.05)/nl; dq=(nn*dep[:,None])@R.T; pt=(c+(x+nn*dep[:,None])@R.T); vs=(pt-P[i])/dt; ve=v+np.cross(om,pt-c); rel=vs-ve; nw=nn@R.T; rt=rel-(rel*nw).sum(1)[:,None]*nw; fr=-np.minimum(1,.45*np.linalg.norm(dq,axis=1)/(np.linalg.norm(rt,axis=1)*dt+1e-9))[:,None]*rt*dt; dq=dq+fr; Q[i]+=dq*w[i][:,None]; fo=-dq*m/dt**2; F=fo.sum(0); T=np.cross(pt-c,fo).sum(0)
                v=v+F/ME*dt; om=om+R@((R.T@T)/Ib)*dt; om*=1-1.2*dt; peak=max(peak,np.linalg.norm(F)/ME/G)
            v=v+np.array([0,0,-G])*dt; c=c+v*dt; dq_=.5*dt*np.array([-(om@q[1:]),*(q[0]*om+np.cross(om,q[1:]))]); q=q+dq_; q=q/np.linalg.norm(q)
        V=(Q-P)/dt*w[:,None]; P=Q; tv+=(f-KP*t)/18.*dt; tv*=1-60*dt; t=t+tv*dt
    for _ in range(9000): step(False); V*=.999
    zc=P[id_[n//2,n//2],2]; c=np.array([.03,.02,zs or 0.]); v[:]=0
    for fr in range(-39,N+6):
        out.append((P.copy(),c.copy(),q.copy(),t.copy()))
        if fr<REL: v[:]=0
        for _ in range(sub):
            hold=fr<REL; c0=c.copy(); step(not hold)
    return out,zc,peak
def get():
    if os.path.exists(CACHE): d=np.load(CACHE); return [d[k] for k in('P','c','q','t')]+[float(d['zc']),float(d['pk']),float(d['zs'])]
    zc=1.95; zs=zc+EA+2.45; o,zc,pk=solve(zs); a=[np.array([x[i] for x in o]) for i in range(4)]; os.makedirs(os.path.dirname(CACHE),exist_ok=True); np.savez(CACHE,P=a[0],c=a[1],q=a[2],t=a[3],zc=zc,pk=pk,zs=zs); return a+[zc,pk,zs]
who=dict(Bob=('ep005:K',(-2.25,-2.7,0,-20),0),Luna=('ep009:U',(2.30,-2.75,0,-165),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.4),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def outline(k=61):      # egg, thin end down
    s=np.linspace(-1,1,k); return s*EA,EB*np.sqrt(np.clip(1-s**2,0,1))*(1+.10*s)
def shards(top):      # broken shell: every bit moves on its own; f -> points
    g=np.random.default_rng(5); z,r=outline(41); z=-EA*np.cos(np.linspace(0,np.pi,41)); r=EB*np.sqrt(np.clip(1-(z/EA)**2,0,1))*(1+.10*z/EA); na=72; an=np.linspace(0,2*np.pi,na,endpoint=False); V=np.stack([np.outer(r,np.cos(an)),np.outer(r,np.sin(an)),np.outer(z,np.ones(na))],-1).reshape(-1,3)
    Fq=np.array([(i*na+j,i*na+(j+1)%na,(i+1)*na+(j+1)%na,(i+1)*na+j) for i in range(40) for j in range(na)]); ce=V[Fq].mean(1); m=150; hs=EA*2*g.uniform(0,1,m)**1.5-EA; ah=g.uniform(0,2*np.pi,m); rr=EB*np.sqrt(np.clip(1-(hs/EA)**2,0,1)); sd=np.c_[rr*np.cos(ah),rr*np.sin(ah),hs]; own=np.linalg.norm(ce[:,None]-sd[None],axis=2).argmin(1); own[ce[:,2]>.42*EA]=m      # the top stays one piece
    fv=[]; F=[]; so=[]
    for s in range(m+1):
        q=Fq[own==s]
        if len(q)==0: continue
        u,inv=np.unique(q,return_inverse=True); F+=(inv.reshape(-1,4)+len(fv)).tolist(); fv+=V[u].tolist(); so+=[s]*len(u)
    fv=np.array(fv); so=np.array(so); ids=np.unique(so); info={}
    for s in ids:
        c=fv[so==s].mean(0); h=c[2]+EA; a=math.atan2(c[1],c[0]); front=c[1]<-.18 and .30<h<1.02 and s<m; info[s]=(c,h,a,front and g.uniform()<.85,g.uniform(-1,1,4))
    def place(tau):      # tau: frames since the hit
        out=fv.copy(); sk=.40*(1-math.exp(-max(0,tau)/2.2)); th=.30*sm(3,18,tau); ct,st=math.cos(th),math.sin(th)
        for s in ids:
            i=so==s; c,h,a,fall,rn=info[s]; L=fv[i]-c; k=1-math.exp(-max(0,tau)/2.6); rad=np.array([math.cos(a),math.sin(a),0]); tn=np.array([-math.sin(a),math.cos(a),0])
            def turn(L,ax,an): ax=ax/np.linalg.norm(ax); return L*math.cos(an)+np.cross(ax,L)*math.sin(an)+np.outer(L@ax,ax)*(1-math.cos(an))
            up=np.array([0,EA*0+0,0]); cap=lambda P:np.stack([P[:,0],.12+(P[:,1]-.12)*ct+(P[:,2]+EA-.30)*st*.9,(P[:,2]+EA-sk-.12)*ct-(P[:,1]-.12)*st*-.55+.12],1)      # the upper shell sinks and leans back
            if tau<=0: P=fv[i]+[0,0,EA]
            elif s==ids[-1]: P=cap(fv[i])
            elif fall:      # drops off the front and lies on the stone
                q=min(1,tau/(7+3*rn[0])); tg=np.array([c[0]*1.5+.22*rn[1],-1.02-.20*rn[2],.05]); p0=c+[0,0,EA-.3*q]; pc=p0*(1-q)+tg*q; pc[2]=max(.05,(h-.25*q)*(1-q*q)+.05); P=turn(L*.97,tn+.3*rn[3],-(1.2+.7*rn[1])*q)+pc
            elif h<.50: b=(.50-h)/.50; pc=np.array([c[0],c[1],0])+rad*(.10+.42*b*(h>.05)+.10*rn[0])*k; pc[2]=max(.03,h-sk*.95+.02*rn[1]); P=turn(L*.97,tn,(1-b)*-.35*k-b*.2*k*rn[2])+pc
            else: P=cap(c[None]+turn(L*(1-.03*k),tn,.05*k*rn[0]))+rad*.012*k*rn[1]
            P[:,2]=np.maximum(P[:,2],.008); out[i]=P
        out[:,2]+=top; return out
    return F,place
def set_(G_):
    K=Kit(G_); K.park(); bpy=K.bpy; TT=range(K.F0,K.F0+K.T); P,c,q,t,zc,pk,zs=get(); HIT=REL+math.sqrt(2*(zs-EA-zc)/G)*30*SLOW; st=K.mat('steel',(.72,.72,.74),rough=.16,metal=1); rd=K.mat('redm',(.72,.03,.02),rough=.3,coat=.4); ru=K.mat('rubber',(.02,.02,.022),rough=.5); wd=K.wood('postw',(.18,.09,.04),(.38,.21,.10),axis=0,rough=.45); sh=K.mat('shell',(.80,.53,.36),rough=.42,sss=.25,sssr=(.2,.12,.08),bump=(60.,.12)); cl=K.mat('cloth',(.74,.80,.88),rough=.9,sss=.2,sssr=(.05,.05,.05),bump=(130.,.25)); gr=K.mat('granite',(.30,.30,.31),rough=.40,noise=(38.,(.62,.60,.58),6.),coat=.2)
    K.box('stone',(2.50,2.70,zc),(XE,-.12,zc/2),gr,.05); K.box('plate',(2.75,2.75,.14),(XC,0,.07),wd,.03)
    cl_=P+[XC,0,0]; n=NG; o=K.mesh('sheet',cl_[0],[(i*n+j,(i+1)*n+j,(i+1)*n+j+1,i*n+j+1) for i in range(n-1) for j in range(n-1)],cl); K.anim(o,[cl_[min(f+39,len(P)-1)] for f in TT]); md=o.modifiers.new('s','SUBSURF'); md.levels=md.render_levels=2; md=o.modifiers.new('t','SOLIDIFY'); md.thickness=.014
    cor=[0,n-1,n*(n-1),n*n-1]
    for k,i in enumerate(cor):
        s_=np.linspace(0,1,24); sx,sy=[(-1,-1),(-1,1),(1,-1),(1,1)][k]; B=np.array([XC+sx*D0,sy*D0,.12]); tp=np.array([cl_[min(f+39,len(P)-1),i] for f in TT]); bend=(3*s_**2-s_**3)/2; C=np.stack([np.stack([B[0]+(e[0]-B[0])*bend,B[1]+(e[1]-B[1])*bend,B[2]+(e[2]-B[2])*s_],1) for e in tp]); K.tube(f'rod{k}',C,.030,st,12); b=K.lathe(f'peg{k}',[(0,-.085)]+[(.085*math.cos(a),.085*math.sin(a)) for a in np.linspace(-1.4,1.4,20)]+[(0,.085)],rd,(0,0,0),32)
        for f,e in zip(TT,tp): b.location=e; b.keyframe_insert('location',frame=f)
    z,r=outline(); egg=K.lathe('eggb',list(zip(r,z)),sh,(0,0,0),96); egg.rotation_mode='QUATERNION'
    for f in TT: i=min(f+39,len(P)-1); egg.location=c[i]+[XC,0,0]; egg.rotation_quaternion=q[i]; egg.keyframe_insert('location',frame=f); egg.keyframe_insert('rotation_quaternion',frame=f)
    F,place=shards(0.); fr=[]
    for f in TT:
        V=place(f-HIT); V[:,2]+=zc; fr.append(V+[XE,0,0])
    o=K.mesh('egga',fr[0],F,sh,True); K.anim(o,fr); md=o.modifiers.new('t','SOLIDIFY'); md.thickness=.018
    # until the hit a whole, smooth egg stands in for the bits (their joints would show as cracks); the one not in use waits inside the stone
    wh=K.lathe('eggw',list(zip(r,z)),sh,(0,0,0),96)
    for f in TT: wh.location=(XE,0,zs-(.5*G*((max(0,min(f,HIT)-REL))/30/SLOW)**2)); wh.keyframe_insert('location',frame=f)
    for ob,early in((wh,0.),(o,-2*EA-.1)):
        for f,v in((K.F0-50,early),(math.floor(HIT)+.5,-2*EA-.1-early)): ob.delta_location=(0,0,v); ob.keyframe_insert('delta_location',frame=f)
        for fc in ob.animation_data.action.layers[0].strips[0].channelbags[0].fcurves:
            if fc.data_path=='delta_location':
                for q_ in fc.keyframe_points: q_.interpolation='CONSTANT'
    # white and yolk
    ww=K.mat('eggwhite',(.96,.93,.78),rough=.04,trans=.88,ior=1.36); yo=K.mat('yolk',(.93,.36,.012),rough=.12,sss=.35,sssr=(.4,.2,.03),coat=.6); na,nr=96,16; an=np.linspace(0,2*np.pi,na,endpoint=False); R0=1.06*(1+.09*np.sin(2*an+.6)+.06*np.sin(3*an+2)+.035*np.sin(7*an)); rr=np.linspace(0,1,nr)[1:]; fr=[]; yk=[]
    dome=[(0.,-.02)]+[(.36*math.cos(a)**.8,.27*math.sin(a)) for a in np.linspace(0,math.pi/2-.05,18)]+[(0,.27)]; y_=K.lathe('yolk',dome,yo,(0,0,0),64)
    for f in TT:
        ta=f-HIT; k=max(0.,1-math.exp(-max(0,ta)/10)); on=ta>0; yx,yy=XE+.10*sm(3,24,ta),-.74*sm(3,24,ta)-.05; V=[(XE,-.14*k,zc+(.085 if on else -.2))]
        for e in rr: X=XE+R0*k*e*np.cos(an); Y=-.14*k+R0*k*e*np.sin(an); h=.085*np.sqrt(np.maximum(0,1-e**2.6)) if on else 0.; V+=np.c_[X,Y,np.full(na,zc+.002+h)].tolist() if on else np.c_[XE+.01*e*np.cos(an),.01*e*np.sin(an),np.full(na,zc-.2)].tolist()
        fr.append(np.array(V)); w=1+.05*math.sin(ta*.55)*math.exp(-max(0,ta-10)/14) if on else 1; y_.scale=(1/w**.5,1/w**.5,w); y_.location=(yx,yy,zc+.006 if on else zc-.6); y_.keyframe_insert('location',frame=f); y_.keyframe_insert('scale',frame=f)
    o=K.mesh('white',fr[0],[(0,1+j,1+(j+1)%na) for j in range(na)]+[(1+i*na+j,1+(i+1)*na+j,1+(i+1)*na+(j+1)%na,1+i*na+(j+1)%na) for i in range(nr-2) for j in range(na)],ww); K.anim(o,fr); o.visible_shadow=False
    g=np.random.default_rng(3); a=np.linspace(0,np.pi,7); b=np.linspace(0,2*np.pi,10,endpoint=False); U=np.array([(math.sin(i)*math.cos(j),math.sin(i)*math.sin(j),math.cos(i)) for i in a for j in b]); D=26; an2=g.uniform(0,2*np.pi,D); sp=g.uniform(5,15,D); vz=g.uniform(5,17,D); rs=g.uniform(.018,.045,D); fr=[]
    for f in TT:
        ta=(f-HIT)/30/SLOW; V=[]
        for k in range(D):
            te=2*vz[k]/G+.005; u=min(max(ta,0),te); d=.30+sp[k]*u; x,y=XE+d*math.cos(an2[k]),d*math.sin(an2[k]); h=.04+vz[k]*u-.5*G*u*u; down=ta>=te; V.append(U*rs[k]*([1.5,1.5,.35] if down else [1,1,1])+[x,y,zc+(rs[k]*.2 if down else max(h,rs[k]))] if ta>0 else U*.001+[XE,0,zc-.3])
        fr.append(np.concatenate(V))
    o=K.mesh('drops',fr[0],[(k*70+i*10+j,k*70+(i+1)*10+j,k*70+(i+1)*10+(j+1)%10,k*70+i*10+(j+1)%10) for k in range(D) for i in range(6) for j in range(10)],ww); K.anim(o,fr); o.visible_shadow=False
    for x in(XE,XC):      # suction holders let go together
        a_=K.lathe(f'suck{x}',tight([(0,0),(.05,.01),(.16,-.035),(.17,-.02),(.08,.09),(.07,.18),(0,.18)]),ru,(0,0,0),48); w_=K.cyl(f'wire{x}',.022,5.,(0,0,0),st,bev=.004); zt=zs+EA
        for f in TT: h=.02+5.*sm(REL,REL+26,f)**1.5; a_.location=(x,0,zt+h); w_.location=(x,0,zt+h+2.65); a_.keyframe_insert('location',frame=f); w_.keyframe_insert('location',frame=f)
def faces(G_,shot): watch(G_,58,True)
if __name__=='__main__':
    P,c,q,t,zc,pk,zs=get(); print('sheet middle at rest',round(zc,2),'egg start',zs,'fall',round(zs-EA-zc,2),'strongest push / g',round(pk,1)); print([(f,round(float(c[f+39,2]),2),round(math.degrees(math.acos(max(-1,min(1,rq(q[f+39])[2,2]))))),round(float(np.abs(t[f+39]).max()),2)) for f in list(range(34,80,4))+list(range(80,300,20))])
    d=np.linalg.norm(np.diff(P.reshape(len(P),NG,NG,3),axis=1),axis=-1)/(SIDE/(NG-1)); print('sheet stretch, most',round(float(d.max()),2),'drift',c[-1].round(2))
