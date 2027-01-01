"""Ep 69: Bob wants to fan a thermometer colder. He waves like mad: not one degree. Luna pours a little water on the cloth round the bulb. Bob fans again, and the red column falls seven degrees.
Scenes: F (fanning it dry), P (Luna pours), G (fanning it wet; the column in time lapse, two minutes). Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; UP=np.array([0,0,1.]); NS=dict(F=150,P=135,G=235); G_=245/900; HBL=.50; BZ=.98; Z5,PER=1.34,.052; TA,RH=22.,45.      # room 22 C at 45 % humidity; block, bulb, height of the 5-degree mark, units per degree
TW=TA*math.atan(.151977*(RH+8.313659)**.5)+math.atan(TA+RH)-math.atan(RH-1.676331)+.00391838*RH**1.5*math.atan(.023101*RH)-4.686035      # wet-bulb temperature, Stull 2011
XB,XL=-1.58,1.00; zt=lambda T:Z5+(T-5)*PER; P0,P1=34,84      # when the water runs
temp=lambda shot,f:TA if shot!='G' else TW+(TA-TW)*math.exp(-max(0,f-14)/34.)
RUN=dict(F=(8,108),P=(900,901),G=(6,138)); W_=2*math.pi/15
def theta(shot,f):      # the fan: lean towards the thermometer, and its speed
    a,b=RUN[shot]; e=sm(a,a+8,f)*(1-sm(b-8,b,f)); rest=.22 if shot!='G' else .22-.30*sm(146,166,f); return rest+e*(.17-.60*math.cos(W_*(f-a)))
gust=lambda shot,f:max(0,(theta(shot,f)-theta(shot,f-2))/2)/.27
def hand(shot,f):
    t=theta(shot,f); d=0 if shot=='P' else 1-sm(RUN[shot][1]-4,RUN[shot][1]+16,f); return np.array([XB+.42+.09*t,-.02,1.03+.13*d])      # he lowers it when he rests
def fan(shot):
    def g(f,Sm):
        t=theta(shot,f); c=hand(shot,f); h=np.array([math.sin(t),0,math.cos(t)]); p=np.array([math.cos(t),0,-math.sin(t)]); return {s:(c+h*o+np.array([0,k*.028,0])-p*.01,p+np.array([0,-k*.25,0]),(0,-k,0)) for s,k,o in(('l',1,.055),('r',-1,-.055))}
    return g
RC,HC=.145,.30
def cup(f): q=-1.95*sm(P0-16,P0+10,f)*(1-sm(P1+2,P1+22,f)); e=sm(P1+10,P1+34,f); return np.array([.40+.10*e,-.17,1.50-.22*e]),q
def lip(f): c,q=cup(f); return c+np.array([-RC*math.cos(q)+HC/2*math.sin(q),0,RC*math.sin(q)+HC/2*math.cos(q)])
def hold_cup(f,Sm):
    c,q=cup(f); w=1-sm(P1+30,P1+50,f)*0; return {s:(c+np.array([0,k*(RC+.012),-.01]),(-math.cos(q*.35),0,-math.sin(q*.35)+.2),(0,-k,0),w) for s,k in(('l',-1),('r',1))}
CL=(100,214)
def clap(f,Sm):
    w=sm(CL[0],CL[0]+16,f)*(1-sm(CL[1]-14,CL[1],f)); g=.008+.11*(.5+.5*math.cos((f-CL[0])*.62)); return {s:(Sm+np.array([-.36,-k*g,.02]),(-.55,k*.1,.85),(0,k,0),w) for s,k in(('l',1),('r',-1))}
f0=lambda f,x,y:(0.,UP)
yw=lambda K_,a:(lambda f:(K_(f)[0]+a,)+tuple(K_(f)[1:]))      # the clips look 35 degrees aside: turn the head back
def bob(shot,**q):
    a,b=RUN[shot]; return dict(dict(clip='shrug2',start=lambda i:12+max(0,i)*.3,x=XB,y=0,stand=(XB,0),aim=0,floor=f0,neck=.4,curl=(56,70,40),hold=fan(shot),lift=lambda f:-3-3.5*math.sin(W_*(f-a)-1.2)*sm(a,a+8,f)*(1-sm(b-8,b,f))),**q)
luna=lambda **q:dict(dict(clip='scare2',start=lambda i:150+max(0,i)*.3,x=XL,y=.05,stand=(XL,.05),aim=180,floor=f0,neck=.4),**q)
TAKES=dict(
 F=dict(N=NS['F'],cast=dict(Bob=bob('F',keys=lambda f:(-46*sm(122,138,f),10-6*sm(122,138,f),0)),Luna=luna(x=XL+.15,stand=(XL+.15,.05),keys=lambda f:(56*sm(70,125,f),-9+10*sm(116,136,f),0)))),
 P=dict(N=NS['P'],cast=dict(Bob=bob('P',keys=lambda f:(0,2-4*sm(30,50,f),0)),Luna=luna(y=-.14,stand=(XL-.08,-.14),x=XL-.08,curl=(24,30,18),hold=hold_cup,lift=-9,keys=lambda f:(56*sm(70,125,f),-10+10*sm(P1+6,P1+24,f),0)))),
 G=dict(N=NS['G'],cast=dict(Bob=bob('G',keys=lambda f:(-48*sm(196,214,f),10+4*sm(60,120,f)-4*sm(150,170,f),0)),Luna=luna(x=XL+.15,stand=(XL+.15,.05),start=lambda i:150+max(0,i)*.25,hold=clap,keys=lambda f:(60*sm(85,145,f),-8+8*sm(CL[1]-20,CL[1],f),0)))))
TAKES['G']['cast']['Bob']['lift']=(lambda l:lambda f:l(f)-9*sm(146,166,f)*(1-sm(190,208,f)))(TAKES['G']['cast']['Bob']['lift'])
for T_ in TAKES.values():
    for c in T_['cast'].values(): c['keys']=yw(c['keys'],33)
bn=((-1.2,-6.4,4.2),(0,-.2,1.6),300)
SHOTS={s:dict(N=NS[s],who=['Bob','Luna'],bounce=bn) for s in TAKES}
def rev(P,ax,n=72):      # turned profile (radius, along) about x or z
    V=[]; 
    for r,z in P:
        for a in np.linspace(0,2*np.pi,n,endpoint=False): u=(max(r,1e-4)*math.cos(a),max(r,1e-4)*math.sin(a)); V.append((z,u[0],u[1]) if ax==0 else (u[0],u[1],z))
    return np.array(V),[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(P)-1) for j in range(n)]
def set_(G):
    K=Kit(G); shot=G['shot']; K.park(); bpy=K.bpy; TT=range(K.F0,K.F0+K.T); wd=K.wood('stand',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); wz=K.wood('post',(.45,.27,.13),(.70,.48,.27),axis=2,rough=.5)
    K.box('block',(.92,.74,HBL),(0,.06,HBL/2),wd,.03); K.box('mast',(.16,.06,2.36),(0,.19,HBL+1.18),wz,.015)
    card=K.mat('card',(.90,.88,.82),rough=.7); ik=K.mat('ink',(.03,.03,.04),rough=.7); gl=K.mat('tglass',(.97,.99,.985),rough=0,trans=1,ior=1.47); red=K.mat('spirit',(.80,.02,.02),rough=.3,coat=.5); cl=K.mat('cloth',(.86,.84,.78),rough=.95); wt=K.mat('water',(.90,.97,.99),rough=0,trans=1,ior=1.333); z30=zt(30)
    K.box('card',(.62,.03,z30-zt(5)+.22),(0,.125,(z30+zt(5))/2+.01),card,.012); K.lathe('tube',tight([(0,BZ-.095),(.06,BZ-.07),(.092,BZ),(.066,BZ+.07),(.046,BZ+.13),(.046,z30+.10),(.034,z30+.13),(0,z30+.14)]),gl,(0,0,0),40)
    K.lathe('bulb',[(0,BZ-.078),(.05,BZ-.06),(.076,BZ),(.05,BZ+.06),(.028,BZ+.12),(0,BZ+.13)],red,(0,0,0),32); c=K.lathe('column',[(0,0),(.027,0),(.027,1),(0,1.)],red,(0,0,BZ+.10),28)
    for f in TT: c.scale=(1,1,zt(temp(shot,f))-BZ-.10); c.keyframe_insert('scale',frame=f)
    for T in range(5,31):
        big=T%5==0; K.box(f't{T}',(.12 if big else .065,.008,.012 if big else .007),(.07+(.06 if big else .0325),.108,zt(T)),ik,.001)
        if big: cu=bpy.data.curves.new(f'n{T}','FONT'); cu.body=str(T); cu.size=.15; cu.extrude=.001; cu.align_y='CENTER'; cu.align_x='RIGHT'; o=bpy.data.objects.new(f'n{T}',cu); K.col.objects.link(o); o.location=(-.085,.108,zt(T)); o.rotation_euler=(math.pi/2,0,0); cu.materials.append(ik)
    # the cloth: a sleeve round the bulb, tied with thread, and a tail that the gusts lift; it gets dark and shiny where the water has run
    wetf=(lambda f:0.) if shot=='F' else (lambda f:1.) if shot=='G' else (lambda f:sm(P0+9,P0+40,f)); I=cl.node_tree.nodes['Principled BSDF'].inputs if 'Principled BSDF' in cl.node_tree.nodes else next(n for n in cl.node_tree.nodes if n.type=='BSDF_PRINCIPLED').inputs
    for f in TT:
        w=wetf(f); I['Base Color'].default_value=(*[a+(b-a)*w for a,b in zip((.86,.84,.78),(.36,.47,.56))],1); I['Roughness'].default_value=.95-.67*w; I['Coat Weight'].default_value=.5*w
        for k in('Base Color','Roughness','Coat Weight'): I[k].keyframe_insert('default_value',frame=f)
        if shot!='P': break
    a=np.linspace(0,2*math.pi,49)[:-1]; pr=[(.054,.145),(.068,.118),(.087,.07),(.106,.01),(.100,-.043),(.076,-.092),(.033,-.116),(.003,-.119)]; V=[]
    for j,(r,z) in enumerate(pr): q=r*(1+.05*np.sin(9*a+j*.5)*(j<6))+.002; V.append(np.c_[q*np.cos(a),q*np.sin(a),np.full(48,BZ+z)])
    K.mesh('sleeve',np.concatenate(V).tolist(),[(j*48+k,j*48+(k+1)%48,(j+1)*48+(k+1)%48,(j+1)*48+k) for j in range(len(pr)-1) for k in range(48)],cl); K.tube('thread',np.array([(.064*math.cos(t),.064*math.sin(t),BZ+.118) for t in np.linspace(0,2*math.pi,33)]),.007,K.mat('thread',(.7,.1,.08),rough=.8),8)
    n,w=18,7; L=.30; X=np.stack([np.zeros(n),-np.linspace(0,L,n)],1)+[0,-.10]; Xo=X.copy(); fr=[]; h=L/(n-1); damp,acc=(.90,.030) if shot!='F' else (.86,.048)      # a chain of points: gravity, gusts, damping
    for f in range(K.F0-20,K.F0+K.T):
        for sub in range(4):
            g=gust(shot,f+sub/4); D_=np.gradient(X,axis=0); D_/=np.linalg.norm(D_,axis=1)[:,None]+1e-9; nn=np.stack([-D_[:,1],D_[:,0]],1); push=g*acc*nn*np.abs(nn[:,:1])*np.sign(nn[:,:1]+1e-9)*(1+.35*np.sin(f*1.7+np.arange(n)*.7))[:,None]; Xn=X+(X-Xo)*damp+push/4+np.array([0,-.030/4]); Xo=X; X=Xn; X[0]=(0,-.10); X[1]=(.002,-.10-h)
            for _ in range(14):
                d=X[1:]-X[:-1]; l=np.linalg.norm(d,axis=1)[:,None]+1e-9; c_=d*(1-h/l)*.5; X[:-1]+=c_; X[1:]-=c_; X[0]=(0,-.10); X[1]=(.002,-.10-h)
        if f>=K.F0: y=np.linspace(-.085,.085,w); u=np.linspace(0,1,n); fr.append(np.stack([np.stack([X[:,0]+.008*np.sin(6*u+q*16),np.full(n,q)*(.45+.55*np.minimum(1,u*4)),BZ+X[:,1]],1) for q in y],1).reshape(-1,3))
    o=K.mesh('tail',fr[0],[(j*w+k,j*w+k+1,(j+1)*w+k+1,(j+1)*w+k) for j in range(n-1) for k in range(w-1)],cl); K.anim(o,fr)
    # Bob's fan: a round lacquered blade on a bamboo handle
    rf=.33; lac=K.mat('lacquer',(.72,.05,.03),rough=.28,coat=.6); bam=K.mat('bamboo',(.74,.56,.30),rough=.45,coat=.2); V,F_=rev([(0,-.006),(rf-.02,-.006),(rf-.005,-.009),(rf,0),(rf-.005,.009),(rf-.02,.006),(0,.006)],0); V[:,2]+=.15+rf; O=[K.mesh('blade',V.tolist(),F_,lac)]; V,F_=rev([(0,-.19),(.02,-.19),(.027,-.18),(.027,.17),(.014,.22),(.012,.68),(0,.69)],2,32); O.append(K.mesh('fanstick',V.tolist(),F_,bam))
    for s in(-2,-1,1,2): t=s*.34; O.append(K.tube(f'rib{s}',np.array([(0,0,.19),(0,math.sin(t)*.30,.19+math.cos(t)*.30),(0,math.sin(t)*.52*.9,.19+math.cos(t)*.44)]),.008,bam,8))
    for o in O:
        for f in TT: o.location=hand(shot,f); o.rotation_euler=(0,theta(shot,f),0); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
    if shot!='P': return
    tin=K.mat('cup',(.03,.28,.55),rough=.3,coat=.5); p=K.lathe('cup_',[(0,-HC/2),(RC-.03,-HC/2),(RC-.02,-HC/2+.01),(RC,HC/2-.012),(RC+.010,HC/2-.005),(RC+.005,HC/2),(RC-.010,HC/2-.005),(RC-.034,-HC/2+.02),(0,-HC/2+.02)],tin,(0,0,0),64)
    for f in TT: c_,t=cup(f); p.location=c_; p.rotation_euler=(0,t,0); p.keyframe_insert('location',frame=f); p.keyframe_insert('rotation_euler',frame=f)
    n,m=22,12; F_=[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(n-1) for j in range(m)]+[tuple(range(m))[::-1],tuple(range((n-1)*m,n*m))]; fr=[]; A,Z=P0,P1; g2=.030; TG=np.array([.045,-.085,BZ+.10])      # the stream lands on the cloth (slowed a little so that it can be seen)
    for f in TT:
        l=lip(f)+np.array([0,0,-.012]); H=max(.03,l[2]-TG[2]); tf=math.sqrt(2*H/g2); v=(TG-l)[:2]/tf; a_=max(0,f-Z); b=min(tf,f-A); ok=b>a_+.3; t=np.linspace(a_,b,n) if ok else np.linspace(0,.01,n); V=[]
        for u in t: r=.024*(1-.5*sm(Z-18,Z+2,f))*(1+.25*u)**-.5*(1+.08*math.sin(u*2.3-f*1.9)); r=r if ok else .001; c_=l+np.array([v[0]*u,v[1]*u,-.5*g2*u*u]) if ok else np.array([0,0,-3.]); q=np.linspace(0,2*np.pi,m,endpoint=False); V.append(c_+np.c_[r*np.cos(q),r*np.sin(q),0*q])
        fr.append(np.concatenate(V))
    o=K.mesh('stream',fr[0],F_,wt); K.anim(o,fr); o.visible_shadow=False
    rn=np.random.default_rng(3); z0=BZ-.40; nx=A+22      # drops fall off the tail into a small puddle on the block
    for i in range(7):
        t0=nx+i*9+int(rn.integers(0,4)); d=K.lathe(f'drip{i}',[(0,-.020)]+[(.020*math.cos(t),.020*math.sin(t)) for t in np.linspace(-1.3,1.2,8)]+[(0,.030)],wt,(0,0,0),16); tf=math.sqrt(2*(z0-HBL)/G_)
        for f in TT: s=1e-3 if f<t0-7 or f>t0+tf else min(1,(f-t0+7)/7); z=z0-.015*s-.5*G_*max(0,f-t0)**2; d.location=(.004,rn.uniform(-.001,.001),max(z,HBL+.01)); d.scale=(s,)*3; d.keyframe_insert('location',frame=f); d.keyframe_insert('scale',frame=f)
    pd=K.lathe('puddle',[(0,0),(1,0),(1.03,.004),(1.0,.010),(.9,.014),(0,.016)],wt,(.0,0,HBL+.001),64)
    for f in TT: s=max(.002,.19*sm(nx+4,nx+62,f)**.6); pd.scale=(s*1.25,s,1 if s>.01 else .01); pd.keyframe_insert('scale',frame=f)
def faces(G,shot):
    face,b=G['face'],G['blink']; w=lambda *a:list(a); N=NS[shot]
    if shot=='F':
        face('Bob',dict(mouthPress=w((6,.2),(20,.9),(98,1.),(108,.1)),browDown=w((6,.2),(24,.8),(104,.9),(116,.2)),eyeSquint=w((10,.1),(30,.5),(104,.5),(116,.0)),cheekPuff=w((60,.0),(84,.7),(102,.7),(110,.0)),jawOpen=w((104,.0),(114,.45),(126,.25),(136,.45),(N,.3)),browInnerUp=w((110,.1),(128,1.),(N,1.)),eyeBlink=b([30,74,112,140]))); face('Luna',dict(mouthSmile=w((1,.3),(80,.8),(N,.9)),browInnerUp=w((40,.2),(90,.7)),eyeBlink=b([22,70,118])))
    elif shot=='P':
        face('Luna',dict(mouthPress=w((1,.2),(40,.5),(P1,.1)),mouthSmile=w((1,.3),(P1,.4),(P1+24,1.),(N,1.)),eyeBlink=b([20,62,108]))); face('Bob',dict(jawOpen=w((1,.4),(12,.2),(24,.4),(38,.2),(60,.25),(N,.15)),browInnerUp=w((1,.4),(44,1.),(N,.8)),eyeWide=w((30,.0),(50,.6),(N,.4)),eyeBlink=b([16,58,98,126])))
    else:
        face('Bob',dict(mouthPress=w((4,.2),(20,.8),(70,.3)),browDown=w((4,.2),(20,.7),(70,.1)),browInnerUp=w((60,.1),(90,1.),(N,.9)),eyeWide=w((60,.0),(92,.8),(140,.5),(164,1.),(N,.5)),jawOpen=w((70,.0),(96,.4),(140,.25),(166,.6),(200,.3),(N,.3)),mouthSmile=w((90,.0),(150,.4),(206,1.),(N,1.)),eyeBlink=b([26,82,130,158,188,218]))); face('Luna',dict(mouthSmile=w((1,.5),(80,.8),(110,1.),(N,1.)),browInnerUp=w((60,.2),(100,.8)),jawOpen=w((90,.0),(112,.3),(180,.1)),eyeBlink=b([40,94,146,200])))
if __name__=='__main__': print('wet-bulb %.1f'%TW,'ends at %.1f'%temp('G',230),'scale',round(zt(22),2),round(zt(15),2),round(zt(30),2),'lip',lip(50).round(2),'fan tip',round(hand('F',15)[0]+.81*math.sin(max(theta('F',f) for f in range(150))),2))
