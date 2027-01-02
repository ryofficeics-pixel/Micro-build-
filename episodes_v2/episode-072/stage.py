"""Ep 72: Bob lowers a balloon full of air onto a candle from a stick: bang, and he jumps. Luna lowers one with water in it onto the same flame. Bob covers his ears and looks away .. and nothing happens. It just sits in the fire.
Scenes: A (Bob's balloon pops), W (Luna's balloon in the flame). Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,idle,smooth as sm
BOOKS=[]; DESK_Z=0.; TOP=0.; UP=np.array([0,0,1.]); NS=dict(A=150,W=250); HC=.28; RB=.34; FL=.46; S_=FL/.62; TIP=HC+.045+FL; G_=245/900; BEND=.60; LR=.86; XB,XL=-1.19,1.19; DN=dict(A=(14,64),W=(14,68))      # candle height, balloon radius, flame length; lowest point of the balloon at the end; stick length in front of the hands; when it comes down
# heat: flame gives ~50 kW/m2; rubber stretched to 0.04 mm
Q=50e3; TH=.04e-3; TR=.15; CAP=920*TH*1900; HW=800.
def heat():
    a=22.; t=0
    while a<150: a+=Q/CAP*1e-3; t+=1e-3
    return t,22+Q/HW+Q*TH/TR
TPOP,TWET=heat()
def skin(r,sag,m=46):
    """profile of a hanging balloon, lowest point at 0: radius, height"""
    t=np.linspace(0,1,m); z=r*1.08*(1-np.cos(np.pi*t)); q=r*np.sin(np.pi*t)**.95*(1+sag*np.cos(np.pi*t)); w=sm(.88,.985,t); q=q*(1-w)+np.maximum(q,.065)*w; z=z+w*.20*((t-.88)/.12).clip(0,1); q[0]=1e-3; return q,z
PR={'air':skin(RB,0.),'wet':skin(RB*.97,.09)}; HT=PR['air'][1][-1]; LV=.46; STR=.15      # water stands this high in the wet one; string between stick and knot
def rod(shot,f):      # hands, direction of the stick
    sd=-1 if shot=='A' else 1; a=sm(*DN[shot],f); j=sm(POP,POP+4,f)*(1-sm(POP+34,POP+60,f)) if shot=='A' else 0.; sh=j*math.exp(-max(0,f-POP)/12)*math.sin((f-POP)*1.1) if shot=='A' else 0.
    el=math.radians(60-24*a+30*j+9*sh+(8*sm(POP+30,POP+60,f) if shot=='A' else 0)); z=1.385-.065*a+.14*j+.04*sh; x=.70+.0*a+.05*j+.004*math.sin(f*.21)
    return np.array([sd*x,0,z]),np.array([-sd*math.cos(el),0,math.sin(el)])
POP=10**6
def tip(shot,f): h,d=rod(shot,f); return h+d*LR
def hang(shot,n=None):      # the balloon swings a little under the moving tip: pendulum with air drag
    n=(n or NS[shot])+10; L=.55; T=np.array([tip(shot,f) for f in range(-39,n)]); x,v=T[0,0],0.; O=[]
    for i in range(len(T)):
        for _ in range(8): a=-G_*.35*(x-T[i,0])/L-.16*v; v+=a/8; x+=v/8
        O.append((T[i,0],T[i,2],math.asin(max(-.5,min(.5,(x-T[i,0])/L)))))
    return O
def at(shot,f): return HG[shot][min(max(0,f+39),len(HG[shot])-1)]      # tip x, tip z, swing angle
HG={'A':hang('A',90)}; low=lambda shot,f:at(shot,f)[1]-(STR+.10+HT)*math.cos(at(shot,f)[2]); lowx=lambda shot,f:at(shot,f)[0]+(STR+.10+HT)*math.sin(at(shot,f)[2])
TOUCH=dict(A=next(f for f in range(1,100) if low('A',f)<TIP and abs(lowx('A',f))<.16)); POP=TOUCH['A']+max(2,round(TPOP*30)); HG=dict(A=hang('A'),W=hang('W')); TOUCH['W']=next(f for f in range(1,200) if low('W',f)<TIP and abs(lowx('W',f))<.16)
def grip(shot):
    sd=-1 if shot=='A' else 1
    def g(f,Sm): h,d=rod(shot,f); return {s:(h+d*o+UP*.026,(-sd*.55,sd*k*.75,.35),(-sd*.15,sd*k*.45,-.88)) for s,k,o in(('l',1,0.),('r',-1,-.30 if shot=='A' else -.20))}
    return g
def ears(sd,a,b,c,e):      # both palms on the ears; sd = where the person stands
    def g(f,Sm): w=sm(a,b,f)*(1-sm(c,e,f)); return {s:(Sm+np.array([-sd*.02,-sd*k*.150,.262]),(sd*.45,sd*k*.05,.88),(0,sd*k,0),w) for s,k in(('l',1),('r',-1))}
    return g
f0=lambda f,x,y:(0.,UP); E0,E1=TOUCH['W']-22,TOUCH['W']+52
yw=lambda K_,a:(lambda f:(K_(f)[0]+a,)+tuple(K_(f)[1:]))      # the clips look 35 degrees aside: turn the head back
TAKES=dict(
 A=dict(N=NS['A'],cast=dict(Bob=dict(clip='shrug2',start=lambda i:12+max(0,i)*.3,x=XB,y=0,stand=(XB,0),aim=0,floor=f0,neck=.4,curl=(56,70,40),hold=grip('A'),lift=lambda f:-5*sm(*DN['A'],f)+19*sm(POP,POP+5,f)*(1-sm(POP+30,POP+56,f)),keys=lambda f:(-50*sm(POP+30,POP+48,f),2+6*sm(POP,POP+6,f),0)),
                            Luna=dict(clip='scare2',start=idle(.3),x=XL,y=.05,stand=(XL,.05),aim=180,floor=f0,neck=.4,hold=ears(1,16,34,POP+26,POP+46),keys=lambda f:(56*sm(70,125,f),-8+6*sm(POP+20,POP+40,f),0)))),
 W=dict(N=NS['W'],cast=dict(Luna=dict(clip='scare2',start=idle(.25),x=XL+.05,y=0,stand=(XL+.05,0),aim=180,square=170,floor=f0,neck=.4,curl=(56,70,40),hold=grip('W'),lift=lambda f:-3-5*sm(*DN['W'],f),keys=lambda f:(60*sm(85,145,f)+40*sm(205,222,f),-12+12*sm(205,222,f),0)),
                            Bob=dict(clip='shrug2',start=lambda i:12+max(0,i)*.25,x=XB,y=.05,stand=(XB,.05),aim=0,floor=f0,neck=.4,hold=ears(-1,E0,E0+16,E1,E1+20),lift=lambda f:7*sm(E0,E0+18,f)*(1-sm(E1-16,E1+4,f))-17*sm(E1+10,E1+36,f)*(1-sm(200,220,f)),keys=lambda f:(-20*sm(E0+8,E0+22,f)*(1-sm(E1-18,E1,f))-48*sm(206,224,f),4-4*sm(E1+10,E1+34,f),0)))))
for T_ in TAKES.values():
    for c in T_['cast'].values(): c['keys']=yw(c['keys'],33)
bn=((-1.2,-6.4,4.2),(0,-.2,1.5),300)
SHOTS={s:dict(N=NS[s],who=['Bob','Luna'],bounce=bn) for s in TAKES}
def lathe_np(q,z,n=64): a=np.linspace(0,2*np.pi,n,endpoint=False); return np.stack([np.outer(q,np.cos(a)),np.outer(q,np.sin(a)),np.repeat(z[:,None],n,1)],-1).reshape(-1,3)
quad=lambda m,n:[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(m-1) for j in range(n)]
def candle(K,shot,m):
    bpy=K.bpy; R=.20; wax=K.mat('wax',(.90,.84,.70),rough=.35,sss=.5,sssr=(.4,.22,.11),coat=.2); K.lathe('wax_',[(0,.02),(R+.01,.02),(R,.04),(R,HC-.03),(R-.02,HC),(R-.05,HC-.007),(R*.5,HC-.035),(0,HC-.042)],wax,(0,0,0),64); K.lathe('melt',[(0,HC-.032),(R*.52,HC-.032),(R*.56,HC-.035)],K.mat('pool',(.92,.84,.62),rough=.03,trans=.6,ior=1.43),(0,0,0),48); K.tube('wick_',[(0,0,HC-.06),(0,0,HC+.015),(.009,0,HC+.05),(.022,0,HC+.074)],.010,K.mat('wick',(.03,.025,.02),rough=.95),8); K.lathe('dish',[(0,0),(.31,0),(.34,.035),(.35,.07),(.33,.07),(.31,.03),(0,.022)],K.mat('dish',(.62,.47,.20),rough=.3,metal=1),(0,0,0),64)
    pop=POP if shot=='A' else 10**6; gap=lambda f:low(shot,f)+1.6*lowx(shot,f)**2 if f<pop else 9.; u=np.linspace(0,1,34); a=np.linspace(0,2*np.pi,28,endpoint=False); fr=[]; pw=[]
    for f in range(K.F0,K.F0+K.T):
        k=1-.75*math.exp(-max(0,f-pop)/5)*(f>=pop); fl=(1+.07*math.sin(f*.9)+.05*math.sin(f*2.1+1))*k; r=S_*.105*np.sin(np.pi*u**.62)**.9*(1-.25*u)*(.96+.05*math.sin(f*1.3)); z=u*FL*fl; cap=max(.09,gap(f)-HC-.045-.009); over=np.maximum(0,z-cap*.8); z2=np.minimum(z,cap*.8+cap*.2*(1-np.exp(-over/(cap*.2)))); r=r+(over>0)*np.minimum(.75*over,.16)*np.sqrt(np.clip(1-u,0,1))**.5; z2=z2+.5*r**2/RB*(over>0); lean=(.026*math.sin(f*.5)+.015*math.sin(f*1.7)+(.18*math.exp(-max(0,f-pop)/4) if f>=pop else 0))*u**2
        fr.append(np.stack([np.outer(r,np.cos(a))+lean[:,None]+.018,np.outer(r,np.sin(a)),np.repeat(z2[:,None],28,1)],-1).reshape(-1,3)); pw.append(fl)
    o=K.mesh('flame',fr[0],quad(34,28),m,False); K.anim(o,fr); o.location=(0,0,HC+.045); o.visible_shadow=False; o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons))
    l=bpy.data.lights.new('candlel','POINT'); l.color=(1,.52,.18); l.shadow_soft_size=.09; lo=bpy.data.objects.new('candlel',l); K.col.objects.link(lo)
    for i,q in enumerate(pw): f=K.F0+i; l.energy=26*q; l.keyframe_insert('energy',frame=f); lo.location=(.015,0,min(HC+.25,gap(f)-.07)); lo.keyframe_insert('location',frame=f)
def flame_mat(K):
    m,t,p=K.nt('flame'); n=t.nodes.new; L=t.links.new; o=next(q for q in t.nodes if q.type=='OUTPUT_MATERIAL'); tc=n('ShaderNodeTexCoord'); sx=n('ShaderNodeSeparateXYZ'); L(tc.outputs['Object'],sx.inputs[0]); mr=n('ShaderNodeMapRange'); mr.inputs[1].default_value=0; mr.inputs[2].default_value=FL; L(sx.outputs[2],mr.inputs[0]); r=n('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=0; e[0].color=(.02,.06,.45,1); e[1].position=1; e[1].color=(1.,.30,.03,1)
    for x,c in((.16,(.20,.10,.10,1)),(.30,(1.,.55,.13,1)),(.62,(1.,.66,.25,1))): q=e.new(x); q.color=c
    L(mr.outputs[0],r.inputs[0]); em=n('ShaderNodeEmission'); em.inputs[1].default_value=9.; L(r.outputs[0],em.inputs[0]); tr=n('ShaderNodeBsdfTransparent'); lw=n('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.35; mx=n('ShaderNodeMixShader'); L(lw.outputs['Facing'],mx.inputs[0]); L(em.outputs[0],mx.inputs[1]); L(tr.outputs[0],mx.inputs[2]); L(mx.outputs[0],o.inputs[0]); return m
def set_(G):
    K=Kit(G); shot=G['shot']; K.park(); TT=range(K.F0,K.F0+K.T); candle(K,shot,flame_mat(K)); wet=shot=='W'; nm='wet' if wet else 'air'; pop=10**6 if wet else POP; sd=-1 if shot=='A' else 1
    red=K.mat('rubberred',(.86,.05,.035),rough=.14,coat=.6,sss=.15,sssr=(.12,.02,.012),alpha=.86); blu=K.mat('rubberblue',(.05,.34,.80),rough=.12,coat=.7,alpha=.42); solid=K.mat('rubberscrap',(.70,.03,.02),rough=.35,coat=.3); wt=K.mat('water',(.80,.92,.98),rough=0,trans=1,ior=1.333); tw=K.mat('twine',(.80,.76,.66),rough=.9); wd=K.wood('stick',(.50,.31,.15),(.74,.53,.30),axis=0,rough=.5)
    q,z=PR[nm]; off=STR+.10+HT
    def put(V,f):      # balloon frame (lowest point 0) -> world, hanging from the tip
        x,zt,a=at(shot,f); c,s=math.cos(a),math.sin(a); W=V.copy(); W[:,2]-=off; X=W[:,0].copy(); W[:,0]=x+X*c-W[:,2]*s; W[:,2]=zt+X*s+W[:,2]*c; return W
    wob=lambda f,zz:(1+.012*np.sin(f*.5+7*zz)*math.exp(-abs(f-DN['W'][1]+10)/25))[:,None]
    V=lathe_np(q,z); fr=[]
    for f in TT:
        W=V.copy()
        if wet: W[:,:2]*=wob(f,W[:,2])
        if f>=pop: W=W*.001; W[:,2]-=6; fr.append(W); continue
        fr.append(put(W,f))
    o=K.mesh('balloon',fr[0],quad(len(q),64),blu if wet else red); K.anim(o,fr)
    if wet:
        i=z<=LV; qi=np.r_[q[i]-.004,np.interp(LV,z,q)-.004,.6*np.interp(LV,z,q),1e-3]; qi[0]=1e-3; zi=np.r_[z[i]+.004,LV,LV,LV]; Vw=lathe_np(qi,zi); fw=[]
        for f in TT: a=at(shot,f)[2]; W=Vw.copy(); W[:,:2]*=wob(f,W[:,2]); W[:,2]-=(W[:,2]>LV-.005)*W[:,0]*(math.tan(a)-.05*math.sin(f*.45)*math.exp(-abs(f-DN['W'][1]+4)/25)); fw.append(put(W,f))
        K.anim(K.mesh('balloonwater',fw[0],quad(len(qi),64),wt),fw)
        i=z<.045; so=lathe_np(np.r_[q[i]+.002],z[i]-.002); K.anim(K.mesh('soot',put(so,1),quad(int(i.sum()),64),K.mat('sootm',(.012,.010,.010),rough=.95,alpha=.55)),[put(so*[max(k,.01),max(k,.01),1.],f) for f in TT for k in[sm(TOUCH['W']+6,TOUCH['W']+130,f)]])
    kn=K.lathe('knot',[(0,-.045),(.030,-.04),(.022,-.013),(.040,.008),(.044,.03),(.022,.045),(0,.04)],K.mat('knotblue',(.02,.16,.42),rough=.3,coat=.4) if wet else solid,(0,0,0),32); P=[]; W_=[]; Y_=[]
    for f in TT:
        x,zt,a=at(shot,f); up=0 if f<pop else .07*math.exp(-(f-pop)/12)*abs(math.sin((f-pop)*.7)); L=STR+.075-up; kn.location=(x+math.sin(a)*L,0,zt-math.cos(a)*L); kn.rotation_euler=(0,-a,0); kn.keyframe_insert('location',frame=f); kn.keyframe_insert('rotation_euler',frame=f); P.append([(x+math.sin(a)*L*t,0,zt-math.cos(a)*(L-.03)*t) for t in np.linspace(0,1,10)])
        h,d=rod(shot,f); W_.append([h+d*u for u in np.linspace(-.44,LR+.02,10)]); Y_.append([h+d*u for u in np.linspace(-.42,.10,6)])
    K.tube('string',np.array(P),.007,tw,6); K.tube('rod',np.array(W_),.022,wd,12); K.tube('grip',np.array(Y_),.032,K.mat('tape',(.05,.05,.055),rough=.7),14)
    if wet: return
    # scraps: rubber springs back to its small size and flies; air slows it quickly, then it falls
    g=np.random.default_rng(3); c0=put(np.array([[0,0,RB]]),POP)[0]
    for i in range(10):
        a=i*2.4+g.normal(0,.2); el=g.uniform(-.6,.9); d=np.array([math.cos(a)*math.cos(el),math.sin(a)*math.cos(el),math.sin(el)]); p=c0+d*.18; v=d*g.uniform(.20,.36); L,w=g.uniform(.10,.19),g.uniform(.035,.075); ax=g.normal(size=3); ax/=np.linalg.norm(ax); u=np.linspace(-1,1,14); c=np.linspace(-1,1,5); cu=g.uniform(1.2,2.6); B=np.stack([np.repeat((L*np.sin(cu*u)/cu)[:,None],5,1),np.outer(1-.75*np.abs(u)**1.5+.18*np.sin(5*u+i),c)*w,np.repeat((L*(1-np.cos(cu*u))/cu)[:,None],5,1)+.01*c**2],-1).reshape(-1,3); fr=[]; th=g.uniform(0,6); spin=g.uniform(.3,.7); fl=0.
        for f in TT:
            if f<POP: fr.append(B*.001+[0,0,-5]); continue
            c_,s_=math.cos(th),math.sin(th); K_=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]); R=np.eye(3)+s_*K_+(1-c_)*K_@K_; W=B@R.T; W[:,2]*=1-fl*.72; W+=p; lo=W[:,2].min()
            if lo<.006: W[:,2]+=.006-lo; p[2]+=.006-lo; v[:]=v*[.3,.3,0]; spin*=.2; fl=min(1,fl+.4)
            fr.append(W.copy()); v[2]-=G_*.25; sp=np.linalg.norm(v); v*=1/(1+1.1*sp); p=p+v; th+=spin
        K.anim(K.mesh(f'scrap{i}',fr[0],[(j*5+k,j*5+k+1,(j+1)*5+k+1,(j+1)*5+k) for j in range(13) for k in range(4)],solid),fr)
def faces(G,shot):
    face,b=G['face'],G['blink']; w=lambda *a:list(a); N=NS[shot]
    if shot=='A':
        face('Bob',dict(mouthPress=w((1,.2),(40,.6),(POP-1,.4),(POP+2,.0)),mouthSmile=w((1,.5),(POP-1,.4),(POP+2,.0)),jawOpen=w((POP-1,.0),(POP+3,.95),(POP+20,.5),(POP+50,.3),(N,.2)),eyeWide=w((POP-1,.1),(POP+2,1.),(POP+40,.7),(N,.5)),browInnerUp=w((POP-1,.2),(POP+3,1.),(N,1.)),eyeBlink=b([22,POP+30,POP+62]))); face('Luna',dict(eyeSquint=w((16,.0),(34,.8),(POP+10,.9),(POP+30,.1)),eyeBlink=b([10,POP,POP+34,POP+66]),mouthPress=w((20,.1),(36,.8),(POP+16,.5),(POP+34,.0)),mouthSmile=w((POP+20,.1),(POP+44,.9),(N,1.)),browInnerUp=w((16,.1),(36,.8),(N,.4))))
    else:
        face('Luna',dict(mouthSmile=w((1,.4),(70,.6),(130,1.),(N,1.)),browInnerUp=w((70,.1),(120,.7)),eyeBlink=b([26,88,142,196,228]))); face('Bob',dict(eyeSquint=w((E0,.0),(E0+14,1.),(E1-16,.9),(E1-2,.0)),mouthPress=w((E0,.1),(E0+14,1.),(E1-14,.6),(E1,.0)),browInnerUp=w((E0,.2),(E0+14,.9),(E1+10,1.),(N,1.)),jawOpen=w((E1-4,.0),(E1+18,.5),(190,.3),(N,.35)),eyeWide=w((E1-4,.0),(E1+16,1.),(N,.6)),mouthSmile=w((196,.0),(222,.9),(N,1.)),eyeBlink=b([14,E1-10,E1+40,186,226])))
if __name__=='__main__': print('touch',TOUCH,'pop',POP,'air: 150 C after %.2f s, wet rubber stays at %.0f C'%(TPOP,TWET),'flame tip',round(TIP,2),'low',{s:[round(low(s,f),2) for f in(1,30,50,70,100,140)] for s in 'AW'},'x',{s:[round(lowx(s,f),2) for f in(1,30,50,70,100,140)] for s in 'AW'},'ears',E0,E1)
