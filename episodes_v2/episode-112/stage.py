"""Ep 112: two full bottles stand upside down on corks. Luna gives hers a swirl, then both are lifted off. Bob's goes glug, glug: water and air take turns. In Luna's a whirlpool opens a tunnel for the air, and it is empty in half the time.
Scene S. Bottles and water are worked out at 1 = 4 cm times 1.9 and shrunk by Q. Units: people 1.7 tall; z 0 = floor."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,tight,tank,pool
BOOKS=[]; DESK_Z=0.; TOP=0.; UP=np.array([0,0,1.]); N=285; NS=dict(S=N); Q=.13; REL=72; RB,RNK=.66,.165; HB=2.75; L0=2.35; WT=.25; TR,TL=4.7,9.6; TZ=.72; ZN=TZ+.100; XB=dict(L=-.33,R=.33)      # size factor; corks out; bottle, neck; length; water over the mouth; water in the tray; seconds to empty; table; mouth over the floor; Bob's, Luna's bottle
def wall(z):      # inside radius at height z over the mouth
    z=np.asarray(z,float); u=np.clip((z-.42)/.62,0,1); return RNK+(RB-RNK)*(u*u*(3-2*u))
zz=np.linspace(0,HB,600); VV=np.r_[0,np.cumsum(np.pi*wall((zz[1:]+zz[:-1])/2)**2*np.diff(zz))]; V0=float(np.interp(L0,zz,VV)); lvl=lambda v:float(np.interp(v,VV,zz))
GL=11.      # frames between two glugs
def level(nm,f):
    t=max(0,f-REL)/30
    if nm=='R': v=V0*max(0,1-t/TR); return lvl(v)
    n=max(0,f-REL)/GL; k=math.floor(n); u=n-k; w=k+min(1,u/.55)**1.3; return lvl(V0*max(0,1-w*GL/30/TL))
def core(f): return sm(6,REL+22,f)      # how far the whirlpool reaches down, 0..1
OM=.55      # swirl: turn of its ripples per frame
EMP=REL+int(TR*30)      # Luna's is empty
def frame(nm,f):      # 4x4 of a bottle: origin at its mouth
    u=sm(REL-4,REL+12,f); v=sm(REL+2,REL+20,f); p=np.array([XB[nm],-.075*v,ZN+.085*u]); k=.075*sm(8,20,f)*(1-.75*sm(REL-4,REL+14,f)) if nm=='R' else 0.; a=f*.42; tx,ty=k*math.cos(a),k*math.sin(a)
    if nm=='R': w=sm(EMP+6,EMP+26,f); p+=[.02*w,0,.13*w]; ty+=.10*w; k=k*(1-w); tx*=(1-w)
    else: w=sm(EMP+10,EMP+22,f); p[2]+=.014*w*math.sin(f*1.1)
    n=np.array([tx,ty,1.]); n/=np.linalg.norm(n); x=np.cross([0,1.,0],n); x/=np.linalg.norm(x); M=np.eye(4); M[:3,0]=x; M[:3,1]=np.cross(n,x); M[:3,2]=n; M[:3,3]=p; return M
def grip(nm):
    def h(f,Sm): M=frame(nm,f); R=(RB+.045)*Q+.006; return {s:(M[:3,3]+M[:3,:3]@np.array([k*R*.96,R*.28,1.62*Q]),tuple(M[:3,:3]@np.array([-k*.22,-.97,.05])),tuple(M[:3,:3]@np.array([-k*.96,-.28,0])),1.) for s,k in(('l',1),('r',-1))}
    return h
f0=lambda f,x,y:(0.,UP)
yw=lambda K_,a:(lambda f:(K_(f)[0]+a,)+tuple(K_(f)[1:]))      # the clips look 35 degrees aside: turn the head back
TAKES=dict(S=dict(N=N,cast=dict(
 Bob=dict(clip='shrug2',start=lambda i:12+max(0,i)*.26,floor=f0,neck=.4,curl=(18,24,18),x=-.35,y=.34,stand=(-.35,.34),aim=-86,hold=grip('L'),lift=lambda f:-5,keys=lambda f:(4+30*sm(118,136,f)*(1-sm(166,182,f))+34*sm(EMP-4,EMP+12,f)*(1-sm(EMP+40,EMP+54,f)),-12+4*sm(60,100,f)+8*sm(66,86,f)*(1-sm(118,136,f))+6*sm(118,136,f)*(1-sm(166,182,f))+12*sm(EMP-4,EMP+12,f)*(1-sm(EMP+40,EMP+54,f)),0)),
 Luna=dict(clip='scare2',start=lambda i:150+max(0,i)*.23,floor=f0,neck=.4,curl=(18,24,18),x=.35,y=.34,stand=(.35,.34),aim=-94,hold=grip('R'),lift=lambda f:-4,keys=lambda f:(60*sm(85,145,f)-26*sm(30,46,f)*(1-sm(86,104,f))-30*sm(EMP+12,EMP+30,f),-8+5*sm(EMP+4,EMP+24,f),0)))))
for T_ in TAKES.values():
    for c in T_['cast'].values(): c['keys']=yw(c['keys'],33)
bn=((-1.2,-6.4,4.2),(0,-.2,1.5),300)
SHOTS=dict(S=dict(N=N,who=['Bob','Luna'],bounce=bn))
def set_(G_):
    K=Kit(G_); K.park(); from mathutils import Matrix as M_; TT=range(K.F0,K.F0+K.T); G=75.
    wa=K.mat('water',(.66,.88,.97),rough=0,trans=1,ior=1.333); bu=K.mat('bubble',(.97,.99,1.),rough=0,trans=1,ior=.76); co=K.mat('corkm',(.66,.44,.25),rough=.85,bump=(60.,.3)); tp=K.wood('tablew',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); tl=K.wood('tablel',(.45,.27,.13),(.70,.48,.27),axis=2,rough=.5)
    def group(name):
        r=K.bpy.data.objects.new(name,None); K.col.objects.link(r); r.scale=(Q,Q,Q); had=set(K.bpy.data.objects)
        def close():
            for o in set(K.bpy.data.objects)-had:
                if o.parent is None: o.parent=r
        return r,close
    HX,HY=4.75,1.55; r,close=group('troot'); r.location=(0,-.02,TZ+.0005); tank(K,'tray',HX,HY,.80,wall=.05,floor=.08)
    vol=lambda nm,f:float(np.interp(level(nm,f),zz,VV)); hits=lambda f:[(XB['L']/Q,min(1,max(0,(f-REL-9)/6))),(XB['R']/Q,min(1,max(0,(f-REL-9)/6))*(level('R',f)>.02))]
    surf=lambda f:WT+(2*V0-vol('L',f)-vol('R',f))/(4*HX*HY)
    pool(K,'trayw',HX,HY,surf,wa,floor=.08,rings=30,wave=lambda f,x,y:sum(.022*k*math.sin(10*math.hypot(x-c,y+.42)-1.2*f)*math.exp(-1.3*math.hypot(x-c,y+.42)) for c,k in hits(f)))
    for nm in 'LR': K.lathe('cork'+nm,tight([(0,0),(.30,0),(.30,.10),(.13,.16),(.13,.56),(.20,.58),(.185,.74),(.150,.98),(.13,1.0),(0,1.0)]),co,(XB[nm]/Q,.02/Q,.08),48)
    close()
    zg=np.r_[0,np.linspace(.03,HB-.30,60)]; o_=[(float(wall(z))+.045+.03*(z<.10)*(z>0),z) for z in zg]; q=np.linspace(0,math.pi/2,16)[1:]; o_+=[((RB+.045-.28)+.28*math.cos(a) if a<1.57 else RB-.24,HB-.30+.30*math.sin(a)) for a in q]+[(0,HB)]; i_=[(0,HB-.05)]+[(RB-.26+.26*math.cos(a) if a<1.57 else RB-.26,HB-.31+.26*math.sin(a)) for a in q[::-1]]+[(float(wall(z)),z) for z in zg[::-1]]
    na,n1,n2=96,46,46; an=np.linspace(0,2*np.pi,na,endpoint=False); ca,sa=np.cos(an),np.sin(an); Fq=[(i*na+j,i*na+(j+1)%na,(i+1)*na+(j+1)%na,(i+1)*na+j) for i in range(n1+n2-1) for j in range(na)]+[tuple(range(na))[::-1]]
    def body(nm,f):
        L=level(nm,f); 
        if L<.02: return np.c_[np.tile(ca*.001,n1+n2),np.tile(sa*.001,n1+n2),np.full(na*(n1+n2),-1.5)]
        V=[]; z1=np.linspace(0,1,n1)**.8*L
        for z in z1: r=float(wall(z))+.003; V.append(np.c_[r*ca,r*sa,np.full(na,z)])
        R=float(wall(L))+.003; c=core(f) if nm=='R' else 0.; D=c*L if nm=='R' else 0.; s=np.linspace(0,1,n2+1)[1:]
        for q_ in s:
            if nm=='R' and D>.02:
                z=L-D*q_**2.2; aa=D/123.; r=1/math.sqrt(max(1e-9,(L-z)/aa+1/R**2)); r=min(r,.74*float(wall(z)))*(1 if c>.995 else (1-q_**5)**.5+.002); rp=r*(1+.07*min(1,q_*4)*np.sin(3*an+7*z-OM*3*f*.5)+.04*np.sin(2*an-5*z-OM*2*f*.5)); V.append(np.c_[rp*ca,rp*sa,np.full(na,z)])
            else:
                r=R*(1-q_)+1e-3; u=max(0,f-REL)/GL; k=max(0.,1-(u%1)*1.1)*(f>REL)*.055; z=L+k*np.sin(5.5*r*ca/R+f*.7)*(r/R)+k*.6*np.sin(4*r*sa/R-f*.5)*(r/R); V.append(np.c_[r*ca,r*sa,np.full(na,1.)*z])
        return np.concatenate(V)
    for nm in 'LR':
        r,close=group('bottle_root'+nm); r.rotation_mode='QUATERNION'
        for f in TT: m=frame(nm,f); r.location=tuple(m[:3,3]); r.rotation_quaternion=M_(m[:3,:3].tolist()).to_quaternion(); r.keyframe_insert('location',frame=f); r.keyframe_insert('rotation_quaternion',frame=f)
        g=K.lathe('bottle'+nm,tight(o_+i_+[o_[0]]),K.mat('bglass',(.985,.99,.985),rough=0,trans=1,ior=1.46),(0,0,0),96); g.visible_shadow=False
        fr=[body(nm,f) for f in TT]; fr=[np.where(np.abs(v[:,2:3]+1.5)<1e-6,[[0,0,.6]],v) for v in fr]; o=K.mesh('wat'+nm,fr[0],Fq,wa); K.anim(o,fr); o.visible_shadow=False
        if nm=='L':
            th=np.linspace(0,np.pi,20); be=np.linspace(0,2*np.pi,32,endpoint=False); U=np.array([(math.sin(a)*math.cos(b),math.sin(a)*math.sin(b),math.cos(a)) for a in th for b in be]); Fb=[(i*32+j,(i+1)*32+j,(i+1)*32+(j+1)%32,i*32+(j+1)%32) for i in range(19) for j in range(32)]
            for m in range(3):
                fr=[]
                for f in TT:
                    n=(f-REL)/GL; k=math.floor(n) if n>=0 else -1; k-=(k-m)%3; u=(n-k)*GL if k>=0 else -1; L=level('L',f); z=.10+.028*max(0,u)+.0034*max(0,u)**2; vis=k>=0 and z<L-.02 and u>=0
                    if not vis: fr.append(U*.0004+[0,0,.6]); continue
                    r=min(.125+.012*u,.30,float(wall(z))*.86); g=np.random.default_rng(k); sq=1+.18*math.sin(u*1.3+k); fl=.62+.5*max(0,1-u/5); V=U*[r*sq,r/sq**.5,r*fl]; V[:,2]=np.where(U[:,2]<0,V[:,2]*.55,V[:,2]); V[:,2]=np.minimum(V[:,2],L-z-.01); w=.16*min(1,z/1.1); fr.append(V+[w*math.sin(u*.45+g.uniform(0,6)),w*math.cos(u*.45+g.uniform(0,6))*.7,z])
                o=K.mesh(f'glug{m}',fr[0],Fb,bu); K.anim(o,fr); o.visible_shadow=False
        # what runs out, down to the water in the tray
        k=48; m=70; b_=np.linspace(0,2*np.pi,k,endpoint=False); fr=[]
        for f in TT:
            H=(frame(nm,f)[2,3]-TZ)/Q-surf(f)+.03; s=np.linspace(0,1,m); L=level(nm,f); fall=min(1.,(max(0,f-REL)/30)**2*.5*G/H+.02*(f>REL)); on=f>REL and L>.02; V=[]
            for q_ in s:
                d=H*q_*fall; v=math.sqrt(1+d*2*G/45**2*6)
                if nm=='L': pu=.5+.5*math.cos(2*math.pi*((f-REL)/GL-.30-q_*.22)); r_=RNK*(.42+.52*pu)/v**.5*np.ones(k)*(1+.10*np.sin(2*b_+9*q_-f*.9)+.07*np.sin(3*b_-14*q_+f*1.3))
                else: r_=RNK*(.97+.18*q_)/v**.35*(1+(.10+.10*q_)*np.sin(3*b_+11*q_-f*OM*1.5)+.05*np.sin(5*b_+15*q_-f*1.1))
                V.append(np.c_[r_*np.cos(b_),r_*np.sin(b_),np.full(k,.02-d)] if on else np.c_[.0004*np.cos(b_),.0004*np.sin(b_),np.full(k,.6)])
            fr.append(np.concatenate(V))
        o=K.mesh('run'+nm,fr[0],[(i*k+j,(i+1)*k+j,(i+1)*k+(j+1)%k,i*k+(j+1)%k) for i in range(m-1) for j in range(k)]+[tuple(range(k)),tuple((m-1)*k+j for j in range(k))[::-1]],wa); K.anim(o,fr); o.visible_shadow=False; close()
    K.box('tab',(1.40,.50,.045),(0,0,TZ-.0225),tp,.006); K.box('apron',(1.30,.025,.07),(0,-.21,TZ-.08),tp,.004); [K.box(f'leg{sx}{sy}',(.05,.05,TZ-.045),(sx*.64,sy*.20,(TZ-.045)/2),tl,.006) for sx in(-1,1) for sy in(-1,1)]
def faces(G_,shot):
    face,b=G_['face'],G_['blink']; w=lambda *a:list(a)
    face('Bob',dict(mouthSmile=w((1,.6),(REL,.6),(REL+30,.4),(130,.1),(EMP,.0),(EMP+40,.1),(N,.35)),eyeWide=w((REL,.0),(REL+10,.5),(REL+34,.1),(118,.1),(134,.8),(170,.3),(EMP,.3),(EMP+12,1.),(N,.4)),jawOpen=w((118,.0),(134,.4),(166,.1),(EMP,.1),(EMP+12,.7),(EMP+44,.2),(N,.15)),browInnerUp=w((60,.1),(130,.8),(EMP+10,1.),(N,.8)),mouthFrown=w((EMP+14,.0),(EMP+36,.5),(N,.2)),eyeBlink=b([20,50,REL+4,116,168,EMP-5,EMP+42])))
    face('Luna',dict(mouthSmile=w((1,.3),(30,.7),(REL,.6),(EMP,.7),(EMP+20,1.),(N,1.)),browInnerUp=w((20,.2),(44,.6),(EMP,.3),(EMP+20,.8)),eyeWide=w((REL,.0),(REL+10,.4),(EMP,.1),(EMP+14,.5),(N,.2)),jawOpen=w((EMP+4,.0),(EMP+18,.5),(EMP+48,.2),(N,.15)),eyeBlink=b([14,44,84,122,156,196,EMP+10,EMP+46])))
if __name__=='__main__': print('empty at',EMP,[(f,round(level('L',f),2),round(level('R',f),2)) for f in(1,72,100,130,160,190,EMP,240,285)]); print('hands',[np.round(grip('R')(f,None)['l'][0],2).tolist() for f in(1,40,100,EMP+30)])
