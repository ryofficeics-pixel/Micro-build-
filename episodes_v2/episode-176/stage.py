"""Ep 176: small puffs of air, one per swing and always as the ball moves away, set a heavy iron ball swinging. Units: 1 = 4 cm; z 0 = desk."""
import sys,os,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch
BOOKS=[]; DESK_Z=0.; TOP=0.; N=600; REL=136; F0=-60; G_=245/900.; L=3.6; W0=math.sqrt(G_/L); PER=2*math.pi/W0; RB=.74; ZT=4.80; ZB=ZT-L; STEP=math.radians(.8); XN=-2.32
TH=np.zeros(N+200); PF=[]          # swing angle per frame, puff times (frame at which the ball passes the lowest point, moving away)
def run(a,b,amp,t0,puffs):
    """swing from frame a to b: amplitude amp at the first pass through the lowest point (frame t0); each puff adds one step"""
    th,v=0.,amp*W0; n=20; S={}
    f=float(t0); 
    # backwards (no puffs), then forwards with a puff spread round every pass
    for i in range(int(t0-a)*n+n):
        if i%n==0: S[round(t0-i/n)]=th
        v+=-W0*W0*math.sin(th)/n*-1; th-=v/n
    th,v=0.,amp*W0
    for i in range(int(b-t0)*n+n):
        if i%n==0: S[round(t0+i/n)]=th
        u=(i/n)/PER; ph=u-round(u)
        if puffs and abs(ph)<.14: v+=STEP*W0/(.28*PER*n)*(1 if (round(u)>0 or i>0) else .5)
        v+=-W0*W0*math.sin(th)/n; th+=v/n
    for f_ in range(a,b): TH[f_-F0]=S.get(f_,0.)
    if puffs: PF.extend(t0+PER*k for k in range(-2,int((b-t0)/PER)+1) if a<=t0+PER*k<b)
PUFF1=REL
for f in range(REL,238): TH[f-F0]=STEP*1.5*math.sin(W0*(f-REL-2))*sm(REL,REL+5,f)          # after one puff
PF.append(REL+1)
run(238,371,math.radians(4.),252,True); run(371,N+80,math.radians(13),386,True)
who=dict(Bob=('ep005:K',(2.10,-1.95,0,-160),0),Luna=('ep009:U',(3.0,-1.5,0,-150),0)); bn=((-1.2,-6.4,5.2),(0,-.2,1.6),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def sq(f):
    """how far the rubber bulb is pressed"""
    return max([sm(p-7,p-2,f)*(1-sm(p+3,p+13,f)) for p in PF if abs(f-p)<20] or [0.])
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); wd=K.wood('base',axis=0); wz=K.wood('postw',axis=2); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); iron=K.mat('iron',(.10,.10,.11),rough=.42,metal=.9,bump=(5,.10)); co=K.mat('cord',(.62,.52,.36),rough=.9); rub=K.mat('rubber',(.62,.05,.03),rough=.45,coat=.2)
    th=lambda f:float(TH[f-F0])
    def pos(f,d): a=th(f); return (d*math.sin(a),0,ZT-d*math.cos(a)),(0,-a,0)
    ball=K.lathe('ball',[(max(1e-4,RB*math.sin(a)),-RB*math.cos(a)) for a in np.linspace(0,math.pi,60)],iron,(0,0,0),96); K.key(ball,lambda f:pos(f,L))
    band=K.lathe('band',[(RB+.002,-.05),(RB+.016,-.04),(RB+.016,.04),(RB+.002,.05)],br,(0,0,0),96); K.key(band,lambda f:pos(f,L)); ey=K.lathe('eye',[(0,RB-.02),(.15,RB-.03),(.15,RB+.05),(.06,RB+.08),(.05,RB+.20),(0,RB+.21)],br,(0,0,0),32); K.key(ey,lambda f:pos(f,L))
    K.tube('cord',np.array([np.linspace((0,0,ZT),pos(f,L-RB-.18)[0],6) for f in TT]),.028,co)
    for s in(-1,1): K.box(f'post{s}',(.20,.20,ZT+.05),(s*2.45,.95,(ZT+.05)/2+.10),wz,.02); K.box(f'pf{s}',(.70,.90,.12),(s*2.45,1.0,.06),wd,.02); K.box(f'arm{s}',(.16,1.09,.16),(s*2.45,.485,ZT+.08),wz,.02)
    K.box('beam',(5.2,.20,.18),(0,0,ZT+.10),wd,.02); K.cyl('hook',.09,.10,(0,0,ZT-.02),br,None,.02,32)
    # rubber bulb with a brass nozzle on a stand, blowing to the right
    zc=ZB; P=[(0,-.62),(.12,-.61),(.24,-.54),(.31,-.42),(.33,-.28),(.30,-.13),(.21,-.02),(.11,.04),(.09,.10),(0,.10)]; q0=K.lathe('bulb',P,rub,(0,0,0),64); Vb=np.array([v.co[:] for v in q0.data.vertices]); fr=[]
    for f in TT:
        s=sq(f); V=Vb.copy(); w=np.exp(-((V[:,2]+.28)/.20)**2); V[:,0]*=1-.55*s*w; V[:,1]*=1+.12*s*w; x=V.copy(); fr.append(np.stack([x[:,2],x[:,1],-x[:,0]],1))
    q0.data.vertices.foreach_set('co',fr[0].astype(np.float32).ravel()); K.anim(q0,fr); q0.location=(XN-.42,0,zc)
    K.lathe('nozzle',[(.0,.0),(.10,0),(.10,.12),(.05,.20),(.045,.42),(.035,.42),(.035,.1),(0,.1)],br,(XN-.40,0,zc),32,(0,math.pi/2,0)); K.lathe('ringn',[(.12,-.03),(.15,-.03),(.15,.03),(.12,.03),(.12,-.03)],br,(XN-.30,0,zc),32,(0,math.pi/2,0)); K.cyl('nst',.045,zc-.18,(XN-.30,0,(zc-.18)/2+.08),br,None,.01,24); K.cyl('nft',.34,.10,(XN-.30,0,.05),wd,None,.02,48); K.cyl('nfk',.07,.14,(XN-.30,0,zc-.16),br,None,.02,24)
    # each puff: a few soft wisps that fly to the ball, spread and fade
    rg=np.random.default_rng(2); pm=K.nt('puffm')[0]; t=pm.node_tree; p=next(n for n in t.nodes if n.type=='BSDF_PRINCIPLED'); t.nodes.remove(p); n=t.nodes.new; out=next(x for x in t.nodes if x.type=='OUTPUT_MATERIAL'); lw=n('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.5; iv=n('ShaderNodeMath'); iv.operation='SUBTRACT'; iv.inputs[0].default_value=1.; t.links.new(lw.outputs['Facing'],iv.inputs[1]); pw=n('ShaderNodeMath'); pw.operation='POWER'; pw.inputs[1].default_value=3.; t.links.new(iv.outputs[0],pw.inputs[0]); oi=n('ShaderNodeObjectInfo'); mu=n('ShaderNodeMath'); mu.operation='MULTIPLY'; t.links.new(pw.outputs[0],mu.inputs[0]); t.links.new(oi.outputs['Alpha'],mu.inputs[1]); tr=n('ShaderNodeBsdfTransparent'); em=n('ShaderNodeEmission'); em.inputs[0].default_value=(.92,.95,1.,1); em.inputs[1].default_value=.75; mx=n('ShaderNodeMixShader'); t.links.new(mu.outputs[0],mx.inputs[0]); t.links.new(tr.outputs[0],mx.inputs[1]); t.links.new(em.outputs[0],mx.inputs[2]); t.links.new(mx.outputs[0],out.inputs[0])
    sph=[(max(1e-4,math.sin(a)),-math.cos(a)) for a in np.linspace(0,math.pi,20)]
    for j in range(7):
        o=K.lathe(f'wisp{j}',sph,pm,(0,0,0),28); o.visible_shadow=False; dl=j*.8; yy,zz=rg.uniform(-1,1,2)
        for f in TT:
            ps=[p_ for p_ in PF if p_-5<=f<p_+18]; a=0.; x=XN+.1; r=.05
            if ps:
                e=f-(ps[-1]-5)-dl
                if e>0: x=XN+.06+1.80*(1-math.exp(-e/6.)); r=.05+.030*e; a=.42*math.exp(-e/6.5)
            x=min(x,math.sin(th(f))*L-RB*.8); o.location=(x,yy*r*.7,zc+zz*r*.7+.01*(r>.1)); o.scale=(r*1.35,r,r); o.color=(1,1,1,a); o.keyframe_insert('location',frame=f); o.keyframe_insert('scale',frame=f); o.keyframe_insert('color',frame=f)
def faces(G,shot): watch(G,150,False)
if __name__=='__main__': print(round(PER,2),[round(p,1) for p in PF][:14],[(f,round(math.degrees(TH[f-F0]),1)) for f in(100,143,200,240,258,300,340,366,375,380,392,430,500,590)],round(math.degrees(TH.max()),1))
