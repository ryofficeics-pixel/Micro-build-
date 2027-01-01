"""Ep 108: Bob stands on deep, soft snow in his boots. The crust breaks: down to his shins, down to his knees, up to his hips. Luna, on snowshoes, hardly leaves a mark, and gives him a hand.
Scene S. Units: 1 = 4 cm; z 0 = desk."""
import sys,os,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; UP=np.array([0,0,1.]); N=320; NS=dict(S=N); ZS=.92; HX,HY=1.02,.50; XB,XL,Y0=-.34,.47,.02; SA,SB=.32,.100      # top of the snow; box; Bob, Luna; snowshoe half length and width
BREAK=[(64,.27),(100,.25),(136,.26)]; G=9.8; SLOW=1.5      # frames at which the snow gives way, how much deeper he goes; time slowed
DL=.035
def solve():      # each time the snow gives way he falls, and is stopped by snow packed harder and harder
    d=.03; v=0.; O=[]; sub=60; dt=1/30/SLOW/sub; lim=.03
    for f in range(-39,N+6):
        O.append(d)
        for a,h in BREAK:
            if f==a: lim+=h
        for _ in range(sub):
            r=lim-d; a=G*min(1.,r/.10)-(30.*v if r<.10 else 3.*v); v=max(0.,v+a*dt); d+=v*dt
    return O
SO=solve(); dep=lambda f:SO[int(min(max(0,f+39),len(SO)-1))]
wob=lambda f:sum(math.exp(-max(0,f-a)/14.)*math.sin((f-a)*.55)*(f>=a) for a,_ in BREAK)
def carry(nm):
    def c(f): M=np.eye(4); M[2,3]=ZS-(dep(f) if nm=='Bob' else DL*sm(-20,0,f)); return M
    return c
MEET=np.array([.055,-.16,ZS+.90]); T1,T2=196,222      # where their hands meet
def sink(f,Sm):      # arms out for balance, then one hand for Luna
    w=sm(56,70,f); u=sm(T1,T2,f); q=wob(f); flat=ZS-(ZS-dep(f)); o={}
    o['r']=(Sm+np.array([-.36,-.14,-.05+.14*sm(64,76,f)+.07*q]),(-.75,-.45,.25),(0,-.1,-1.),w)
    a=Sm+np.array([.34,-.18,-.05+.14*sm(64,76,f)-.07*q]); b=MEET+[-.030,0,-.02-ZS+dep(f)]
    o['l']=(a*(1-u)+b*u,tuple(np.array([.75,-.45,.25])*(1-u)+np.array([.75,-.10,.60])*u),tuple(np.array([0,-.1,-1.])*(1-u)+np.array([.25,-.9,-.2])*u),w); return o
def help_(f,Sm): u=sm(T1-22,T2-6,f); b=MEET+[.030,0,.02-ZS+DL]; return {'r':(b+np.array([.10,0,.10])*(1-u),(-.75,-.15,-.60),(-.25,.9,.2),u)}
f0=lambda f,x,y:(0.,UP)
yw=lambda K_,a:(lambda f:(K_(f)[0]+a,)+tuple(K_(f)[1:]))      # the clips look 35 degrees aside: turn the head back
TAKES=dict(S=dict(N=N,cast=dict(
 Bob=dict(clip='shrug2',start=lambda i:12+max(0,i)*.22,floor=f0,neck=.4,curl=(10,14,10),x=XB,y=Y0,stand=(XB,Y0),aim=-82,hold=sink,carry=carry('Bob'),lift=lambda f:-2-4*sm(64,80,f)+2*sm(150,176,f),keys=lambda f:(4+34*sm(160,184,f),-6-4*sm(62,74,f)+4*sm(60,100,f)+24*sm(160,186,f),0)),
 Luna=dict(clip='scare2',start=lambda i:150+max(0,i)*.21,floor=f0,neck=.4,curl=(10,14,10),x=XL,y=Y0,stand=(XL,Y0),aim=-98,hold=help_,carry=carry('Luna'),lift=lambda f:-3-9*sm(T1-16,T2,f),keys=lambda f:(60*sm(85,145,f)-32*sm(56,72,f)-22*sm(104,136,f),-4-18*sm(64,150,f),0)))))
for T_ in TAKES.values():
    for c in T_['cast'].values(): c['keys']=yw(c['keys'],33)
def feet(nm):      # middle of each boot and the way it points, in the first second (before the carrying)
    p=os.path.join(os.environ.get('MB_V2_WORK','/tmp'),'v4/ep108/perf_S.npz')
    if not os.path.exists(p): x=XB if nm=='Bob' else XL; return [((x+k*.10,Y0),-math.pi/2) for k in(1,-1)]
    q=np.load(p,allow_pickle=True); n=list(q[nm+'_names']); P=q[nm+'_pose'][int(q['PRE']):int(q['PRE'])+40]; o=[]
    for s in 'lr': a=P[:,n.index('foot_'+s),:2,3].mean(0); b=P[:,n.index('ball_'+s),:2,3].mean(0); d=b-a; o.append((tuple(a+.45*d),math.atan2(d[1],d[0])))
    return o
bn=((-1.2,-6.4,4.2),(0,-.2,2.0),300)
SHOTS=dict(S=dict(N=N,who=['Bob','Luna'],bounce=bn))
def set_(G_):
    K=Kit(G_); K.park(); TT=range(K.F0,K.F0+K.T); wx=K.wood('crate',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.55); wy=K.wood('cratey',(.45,.27,.13),(.70,.48,.27),axis=1,rough=.55); wz=K.wood('cratez',(.40,.24,.11),(.64,.43,.24),axis=2,rough=.55); wb=K.wood('bent',(.50,.28,.12),(.72,.45,.22),axis=1,rough=.4); lea=K.mat('lace',(.42,.24,.11),rough=.6)
    m,t,p=K.nt('snow'); I=p.inputs; I['Base Color'].default_value=(.93,.95,.98,1); I['Roughness'].default_value=.55; I['Subsurface Weight'].default_value=.6; I['Subsurface Radius'].default_value=(.04,.05,.065); I['Subsurface Scale'].default_value=1.; n=t.nodes.new; tc=n('ShaderNodeTexCoord'); a_=n('ShaderNodeTexNoise'); a_.inputs['Scale'].default_value=130.; a_.inputs['Detail'].default_value=6.; a_.inputs['Roughness'].default_value=.8; bm=n('ShaderNodeBump'); bm.inputs['Distance'].default_value=.008; bm.inputs['Strength'].default_value=.55; t.links.new(tc.outputs['Object'],a_.inputs['Vector']); t.links.new(a_.outputs[0],bm.inputs['Height']); t.links.new(bm.outputs[0],p.inputs['Normal'])
    # crate: boards round the snow, posts at the corners
    for i in range(4):
        z=.115+.22*i
        for s in(-1,1): K.box(f'bd{i}{s}',(2*HX+.10,.035,.205),(0,s*(HY+.0175),z),wx,.006); K.box(f'be{i}{s}',(.035,2*HY,.205),(s*(HX+.0175),0,z),wy,.006)
    for s in(-1,1):
        for q in(-1,1): K.box(f'po{s}{q}',(.07,.07,ZS-.02),(s*(HX+.03),q*(HY+.06),(ZS-.02)/2),wz,.008)
        K.box(f'mid{s}',(.06,.03,ZS-.04),(s*.34,-HY-.05,(ZS-.04)/2),wz,.006)
    nx,ny=256,126; X,Y=np.meshgrid(np.linspace(-HX,HX,nx),np.linspace(-HY,HY,ny),indexing='ij'); g=np.random.default_rng(4); W=np.zeros_like(X)
    for _ in range(26): k=g.normal(0,5.,2); W+=.0035*np.sin(k[0]*X+k[1]*Y+g.uniform(0,6.28))
    for _ in range(70): cx,cy,r=g.uniform(-HX,HX),g.uniform(-HY,HY),g.uniform(.012,.030); W+=r*.35*np.exp(-((X-cx)**2+(Y-cy)**2)/r**2)
    W-=.05*sm(0,1,0)+.035*(np.clip((np.abs(X)-HX+.10)/.10,0,1)**2+np.clip((np.abs(Y)-HY+.10)/.10,0,1)**2)
    st=lambda q,w:1/(1+np.exp(np.clip(q/w,-40,40)))      # 1 inside, 0 outside
    def oval(c,a,la,lb,off=0.): dx,dy=X-c[0],Y-c[1]; u=dx*math.cos(a)+dy*math.sin(a)-off; v=-dx*math.sin(a)+dy*math.cos(a); return (np.sqrt((u/la)**2+(v/lb)**2)-1)*lb
    BF,LF=feet('Bob'),feet('Luna'); boot=[oval(c,a,.165,.085,.01) for c,a in BF]; leg=[oval(c,a,.135,.120,-.05) for c,a in BF]; mid=np.mean([c for c,_ in BF],0); hip=oval(mid,BF[0][1]*.5+BF[1][1]*.5,.17,.235,-.05); sh=[oval(c,a,SA,SB,.03) for c,a in LF]; rough=1+.18*np.sin(70*X+15*Y)*np.sin(57*Y-9*X); fr=[]
    for f in TT:
        d=max(0,dep(f)); H=ZS+W
        i1=np.maximum(st(boot[0]-.006,.004),st(boot[1]-.006,.004)); i2=np.maximum(st(leg[0]-.012*rough,.005),st(leg[1]-.012*rough,.005))*min(1,max(0,(d-.16)/.10)); i3=st(hip-.008*rough,.006)*min(1,max(0,(d-.66)/.08))      # boots, legs above them, then his hips widen the hole
        H=np.minimum(H,H*(1-i1)+(ZS-d)*i1); H=np.minimum(H,H*(1-i2)+(ZS-d+.16)*i2); H=np.minimum(H,H*(1-i3)+(ZS-d+.60)*i3)
        q=np.minimum(np.minimum(leg[0],leg[1]),hip+.02) if d>.1 else np.minimum(boot[0],boot[1]); H+=.030*min(1,d/.3)*np.exp(-((q-.045)/.028)**2)*rough*(q>0)
        ir=np.maximum(st(sh[0]-.006,.003),st(sh[1]-.006,.003)); H=np.minimum(H,H*(1-ir)+(ZS-DL-.004+.002*np.sin(180*(X+Y))*np.sin(180*(X-Y)))*ir); H+=.008*np.maximum(np.exp(-((sh[0]-.022)/.011)**2),np.exp(-((sh[1]-.022)/.011)**2))*(ir<.3)
        fr.append(np.stack([X,Y,np.maximum(H,.05)],-1).reshape(-1,3))
    F_=[(i*ny+j,(i+1)*ny+j,(i+1)*ny+j+1,i*ny+j+1) for i in range(nx-1) for j in range(ny-1)]; o=K.mesh('snow',fr[0],F_,m); K.anim(o,fr)
    # bits of crust that fly up each time it gives way
    U=[]; a=np.linspace(0,np.pi,6); b=np.linspace(0,2*np.pi,9,endpoint=False); U=np.array([(math.sin(i)*math.cos(j),math.sin(i)*math.sin(j),math.cos(i)) for i in a for j in b]); D=72; tb=np.array([BREAK[i%3][0] for i in range(D)]); ang=g.uniform(0,2*np.pi,D); sp=g.uniform(.25,.9,D); vz=g.uniform(.7,1.9,D); rs=g.uniform(.007,.019,D); ax=g.uniform(.6,1.4,(D,3)); fr=[]
    for f in TT:
        V=[]
        for k in range(D):
            ta=(f-tb[k])/30/SLOW; te=2*vz[k]/G; u=min(max(ta,0),te); r=.13+sp[k]*u; V.append(U*ax[k]*(rs[k] if ta>0 else .0005)+[mid[0]+r*1.3*math.cos(ang[k]),mid[1]+r*math.sin(ang[k]),(ZS+rs[k]*.3+vz[k]*u-.5*G*u*u) if ta>0 else .3])
        fr.append(np.concatenate(V))
    K.anim(K.mesh('bits',fr[0],[(k*54+i*9+j,k*54+(i+1)*9+j,k*54+(i+1)*9+(j+1)%9,k*54+i*9+(j+1)%9) for k in range(D) for i in range(5) for j in range(9)],m),fr)
    # snowshoes: bent wood, laced, a strap over the boot
    for i,(c,a) in enumerate(LF):
        z=ZS-DL+.012; c_=np.array([c[0]+.03*math.cos(a),c[1]+.03*math.sin(a)]); e1=np.array([math.cos(a),math.sin(a)]); e2=np.array([-e1[1],e1[0]]); at=lambda u,v,h=0.:(*(c_+e1*u+e2*v),z+h)
        q=np.linspace(0,2*np.pi,61); K.tube(f'shoe{i}',[at((SA-.01)*math.cos(w),(SB-.01)*math.sin(w)*(1-.12*math.cos(w)),.035*max(0,math.cos(w)-.5)) for w in q],.010,wb,10)
        for j,u in enumerate(np.linspace(-.27,.27,13)):
            w0=(SB-.014)*math.sqrt(max(0,1-(u/(SA-.01))**2))
            for s in(-1,1): u2=min(.28,max(-.28,u+s*.06)); w1=(SB-.014)*math.sqrt(max(0,1-(u2/(SA-.01))**2)); K.tube(f'lc{i}{j}{s}',[at(u,-w0),at(u2,w1)],.0028,lea,6)
        for j,u in enumerate((-.06,.10)): K.box(f'bar{i}{j}',(.022,2*SB*.93,.012),at(u,0,.0),wb,.003,(0,0,a))
        K.tube(f'strap{i}',[at(.07,.062*math.cos(w),-.002+.088*math.sin(w)) for w in np.linspace(0,np.pi,20)],.006,lea,8)
def faces(G_,shot):
    face,b=G_['face'],G_['blink']; w=lambda *a:list(a); a1,a2,a3=[q[0] for q in BREAK]
    face('Bob',dict(mouthSmile=w((1,.5),(a1,.5),(a1+6,.0),(T2-6,.0),(T2+20,.7),(N,.9)),eyeWide=w((a1,.0),(a1+6,1.),(a1+24,.4),(a2,.4),(a2+6,1.),(a2+24,.4),(a3,.4),(a3+6,1.),(a3+50,.2)),jawOpen=w((a1,.0),(a1+6,.6),(a1+22,.1),(a2+6,.7),(a2+22,.15),(a3+6,.9),(a3+40,.2),(N,.15)),browInnerUp=w((a1,.1),(a1+6,1.),(N,.8)),mouthFrown=w((a3+10,.0),(a3+34,.6),(T2-6,.4),(T2+14,.0)),eyeBlink=b([20,48,a1+18,a2+18,a3+26,T1,T2+16,270,304])))
    face('Luna',dict(mouthSmile=w((1,.4),(a1,.4),(a2+10,.7),(a3+4,.5),(a3+30,1.),(N,1.)),browInnerUp=w((a1,.1),(a1+10,.7),(N,.5)),eyeWide=w((a1,.0),(a1+8,.6),(a3+30,.1)),jawOpen=w((a3,.0),(a3+14,.45),(a3+50,.15),(N,.15)),eyeBlink=b([30,86,126,170,210,250,290])))
if __name__=='__main__': print([(f,round(dep(f),2)) for f in range(56,200,8)]); print('Bob',[(np.round(c,2).tolist(),round(math.degrees(a))) for c,a in feet('Bob')],'Luna',[(np.round(c,2).tolist(),round(math.degrees(a))) for c,a in feet('Luna')],'shoe / boot area',round(math.pi*SA*SB/(.27*.09),1))
