"""Ep 98: a puck of dry ice floats on its own gas across a slate disc dusted with flour and blows a line clean. First the disc stands still: the line is straight. Then the disc turns: the puck still goes straight across the room, but the line on the disc is a curve. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; N=340; SLOW=2.5; G=245.; ZD=.62; RD=2.35; RP,HP_=.23,.20      # disc height and radius; puck
R1,R2=30,196; V0=7.2; OM=2.05; SPIN=(112,176); XC=RD+.62      # releases; speed (units/s); turning (rad/s, counterclockwise from above); the disc gets going; felt fence
LC=1.10; H0=V0**2/2/G; END=.70      # chute; height above the disc that gives this speed without friction
def spin(f):
    a,b=SPIN; t=max(0.,f-a); T=b-a; return OM/30/SLOW*(t*t*t/T/T*(1-t/(2*T)) if t<T else T*.5+(t-T))
chute=lambda u:(-RD-.10-LC*(1-u),H0*(1-u)**2)      # 0..1; ends level just before the disc
def solve(rel):
    u=0.; v=0.; x=chute(0)[0]; z=H0; O=[]; sub=40; dt=1/30/SLOW/sub; on=True
    for f in range(-39,N+6):
        O.append((x,z,0. if on else 1.))
        if f<rel: continue
        for _ in range(sub):
            if on: v=math.sqrt(max(1e-3,2*G*(H0-z))); d=math.hypot(LC,2*H0*(1-u)); u+=v/d*dt; x,z=chute(u); on=u<1.; v=V0 if not on else v
            elif x<XC-RP-.02: x+=V0*dt      # a level lip carries it on to the fence
            else: x=XC-RP-.02
    return O
B1,B2=solve(R1),solve(R2); at=lambda B,f:B[min(max(0,f+39),len(B)-1)]
def mark(B,f): x,z,o=at(B,f); a=spin(f); return x*math.cos(a),-x*math.sin(a)      # the puck's place as seen from the disc (it always moves along y = 0)
def path(B,rel):      # line on the disc: frame and place, only inside the disc
    F=np.arange(rel,N,.25); P=np.array([(np.interp(f,np.arange(-39,N+6),[o[0] for o in B])) for f in F]); ok=np.abs(P)<RD-.06; F,P=F[ok],P[ok]; a=np.array([spin(f) for f in F]); return F,np.stack([P*np.cos(a),-P*np.sin(a)],1)
who=dict(Bob=('ep005:K',(-2.75,-2.5,0,-25),0),Luna=('ep009:U',(2.75,-2.5,0,-160),0)); bn=((-1.2,-6.4,4.2),(0,-.2,1.6),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G_):
    K=Kit(G_); K.park(); bpy=K.bpy; TT=range(K.F0,K.F0+K.T); wd=K.wood('postw',(.18,.09,.04),(.38,.21,.10),axis=0,rough=.45); st=K.mat('steel',(.70,.70,.72),rough=.12,metal=1); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); fe=K.mat('felt',(.045,.10,.075),rough=.95); sl=K.mat('slate',(.028,.032,.038),rough=.5); fl=K.mat('flourm',(.88,.86,.81),rough=.95); ice=K.mat('dryice',(.93,.95,.97),rough=.55,sss=.5,sssr=(.10,.10,.11)); rd=K.mat('redm',(.72,.03,.02),rough=.3,coat=.4)
    m,t,p=K.nt('flourdisc'); n=t.nodes.new; tc=n('ShaderNodeTexCoord'); a=n('ShaderNodeTexNoise'); a.inputs['Scale'].default_value=26.; a.inputs['Detail'].default_value=8.; a.inputs['Roughness'].default_value=.75; r=n('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.36; r.color_ramp.elements[0].color=(.16,.165,.17,1); r.color_ramp.elements[1].position=.50; r.color_ramp.elements[1].color=(.84,.82,.77,1); t.links.new(tc.outputs['Object'],a.inputs['Vector']); t.links.new(a.outputs[0],r.inputs[0]); t.links.new(r.outputs[0],p.inputs['Base Color']); p.inputs['Roughness'].default_value=.95; b=n('ShaderNodeBump'); b.inputs['Distance'].default_value=.02; b.inputs['Strength'].default_value=.5; t.links.new(a.outputs[0],b.inputs['Height']); t.links.new(b.outputs[0],p.inputs['Normal'])
    K.lathe('base',tight([(0,0),(1.5,0),(1.54,.03),(1.50,.20),(.60,.26),(.30,.32),(.28,ZD-.13),(0,ZD-.13)]),wd,(0,0,0),96); disc=[K.lathe('disc',tight([(0,-.13),(RD-.03,-.13),(RD,-.10),(RD,-.02),(RD-.02,0),(RD-.05,0),(RD-.05,-.001)]),sl,(0,0,ZD),160),K.cyl('flour',RD-.05,.008,(0,0,ZD-.001),m,n=160)]
    for i in range(12): a=2*math.pi*i/12; q=K.box(f'tick{i}',(.012,.10,.07),(0,0,ZD),rd if i==0 else br,.004); [setattr(v,'co',v.co+K.V((RD+.002,0,-.06))) for v in q.data.vertices]; q.data.transform(__import__('mathutils').Matrix.Rotation(a,4,'Z')); disc.append(q)
    for nm,B,rel in(('one',B1,R1),('two',B2,R2)):
        F,P=path(B,rel); d=np.gradient(P,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]; o=np.stack([-d[:,1],d[:,0]],1); k=len(F); w=.105; z=.0065; fr=[]; e1=[]; e2=[]
        for f in TT:
            i=np.minimum(np.arange(k),max(0,np.searchsorted(F,f)-1)); zz=z if f>=F[0] else -.05; A=P[i]; O_=o[i]; one=np.ones(k)*zz; fr.append(np.concatenate([np.c_[A-O_*w,one],np.c_[A+O_*w,one]])); e1.append(np.c_[A-O_*(w+.012),one-.002]); e2.append(np.c_[A+O_*(w+.012),one-.002])
        q=K.mesh('line'+nm,fr[0],[(i,i+1,k+i+1,k+i) for i in range(k-1)],sl,False); K.anim(q,fr); q.location=(0,0,ZD); disc.append(q)
        for j,e in enumerate((e1,e2)): q=K.tube(f'ridge{nm}{j}',np.array(e)[:,::2],.017,fl,6); q.location=(0,0,ZD); disc.append(q)
        pk=K.lathe('puck'+nm,tight([(0,0),(RP-.025,0),(RP,.025),(RP,HP_-.03),(RP-.03,HP_),(0,HP_)]),ice,(0,0,0),64); gx,gz=chute(0)[0]+RP+.03,H0
        if nm=='one': pi=K.cyl('gate',.018,.80,(0,0,0),st,(math.pi/2,0,0),.004); kn=K.cyl('gatek',.045,.09,(0,0,0),rd,(math.pi/2,0,0),.012); K.box('gatep',(.11,.11,ZD+gz+.17),(gx,.36,(ZD+gz+.17)/2),wd,.015)      # one pin holds both pucks; it slides in the top of its post
        for f in TT:
            x,z_,_=at(B,f); dead=nm=='one' and f>150      # taken away while the disc gets going
            up=2.2*sm(150,166,f)*(nm=='one')-0; wait=(nm=='two') and f<R2-22; pk.location=(x,0,ZD+.012+z_+6.*(sm(150,172,f) if nm=='one' else 1-sm(R2-22,R2-7,f))); pk.rotation_euler=(0,math.atan(2*H0*max(0,(-RD-.10-x)/LC)/LC) if x<-RD-.10 else 0,0); pk.keyframe_insert('location',frame=f); pk.keyframe_insert('rotation_euler',frame=f)
            if nm=='one':
                d=.60*(sm(R1-2,R1+1,f)*(1-sm(150,160,f))+sm(R2-2,R2+1,f))
                for o,y in((pi,.14),(kn,.56)): o.location=(gx,y+d,ZD+.10+gz); o.keyframe_insert('location',frame=f)
    # a wire takes the first puck up, and brings the second one down
    cy=K.cyl('wire',.012,8.,(0,0,0),st,bev=.002); cu=K.cyl('suck',.09,.10,(0,0,0),K.mat('rubber',(.02,.02,.022),rough=.5),bev=.03)
    for f in TT:
        if f<175: h=6.*(1-sm(128,148,f)) if f<150 else 6.*sm(150,172,f); x,zz=at(B1,f)[0],at(B1,f)[1]
        else: h=6.*(1-sm(R2-22,R2-7,f)) if f<R2-6 else 6.*sm(R2-6,R2+8,f); x,zz=chute(0)
        zt=ZD+.012+zz+HP_+h; cu.location=(x,0,zt+.05); cy.location=(x,0,zt+4.1); cu.keyframe_insert('location',frame=f); cy.keyframe_insert('location',frame=f)
    for f in TT:
        for q in disc: q.rotation_euler=(0,0,spin(f)); q.keyframe_insert('rotation_euler',frame=f)
    u=np.linspace(-.28,1,50); C=np.array([(-RD-.10-LC*(1-a),ZD+.004+H0*(1-a)**2) for a in u]); y=.29; V=[]
    for x,z in C: V+=[(x,-y,z),(x,y,z),(x,y,z-.05),(x,-y,z-.05)]
    K.mesh('chute',V,[(4*i+j,4*i+4+j,4*i+4+(j+1)%4,4*i+(j+1)%4) for i in range(49) for j in range(4)]+[(3,2,1,0),(196,197,198,199)],st,False); K.box('chutep',(.16,.40,ZD+H0*.55-.05),(-RD-.85,0,(ZD+H0*.55-.05)/2),wd,.02)
    K.box('lip',(.60,.9,.05),(RD+.34,0,ZD-.022),st,.008); K.box('lipp',(.16,.40,ZD-.05),(RD+.44,0,(ZD-.05)/2),wd,.02); K.box('fence',(.07,.86,.30),(XC+.035,0,ZD+.14),fe,.02)
def faces(G_,shot): watch(G_,R2+10,True)
if __name__=='__main__':
    print('puck 1',[(f,round(at(B1,f)[0],2)) for f in range(30,120,10)],'puck 2',[(f,round(at(B2,f)[0],2)) for f in range(196,290,10)],'chute height',round(H0,3)); F,P=path(B2,R2); d=np.diff(P,axis=0); a=np.unwrap(np.arctan2(d[:,1],d[:,0])); print('line on the disc turns by',round(math.degrees(a[-1]-a[0])),'deg;',P[::60].round(2).tolist())
