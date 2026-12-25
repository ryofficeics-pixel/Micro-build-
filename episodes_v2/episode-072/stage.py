"""Ep 72: two balloons come down onto candle flames. The one full of air pops at once; the one with water in it does not. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,gantry
BOOKS=[]; DESK_Z=0.; TOP=0.; N=270; GX=1.18; HC=1.05; RB=.84; Z1,Z0=2.75,1.50; FL=.62; TIP=HC+.045+FL; G_=245/900      # candle height, balloon size, height of its lowest point: start, end; flame length
bot=lambda f:Z1+(Z0-Z1)*sm(24,82,f)
TOUCH=next(f for f in range(24,N) if bot(f)<TIP)
# heat: flame gives ~50 kW/m2; rubber stretched to 0.04 mm
Q=50e3; TH=.04e-3; TR=.15; CAP=920*TH*1900; HW=800.
def heat():
    a=22.; t=0
    while a<150: a+=Q/CAP*1e-3; t+=1e-3
    return t,22+Q/HW+Q*TH/TR
TPOP,TWET=heat(); POP=TOUCH+max(2,round(TPOP*30))
who=dict(Bob=('ep005:K',(-2.45,-1.75,0,-50),0),Luna=('ep009:U',(2.45,-1.75,0,-145),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def skin(r,sag,m=46):
    """profile of a hanging balloon, lowest point at 0: radius, height"""
    t=np.linspace(0,1,m); z=r*1.08*(1-np.cos(np.pi*t)); q=r*np.sin(np.pi*t)**.95*(1+sag*np.cos(np.pi*t)); w=sm(.88,.985,t); q=q*(1-w)+np.maximum(q,.065)*w; z=z+w*.20*((t-.88)/.12).clip(0,1); q[0]=1e-3; return q,z
PR={'air':skin(RB,0.),'wet':skin(RB*.97,.09)}; HT=PR['air'][1][-1]; LV=1.02      # water stands this high in the wet one
def lathe_np(q,z,n=64): a=np.linspace(0,2*np.pi,n,endpoint=False); return np.stack([np.outer(q,np.cos(a)),np.outer(q,np.sin(a)),np.repeat(z[:,None],n,1)],-1).reshape(-1,3)
quad=lambda m,n:[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(m-1) for j in range(n)]
def candle(K,nm,x,m,gap):
    bpy=K.bpy; R=.30; wax=K.mat('wax',(.90,.84,.70),rough=.35,sss=.5,sssr=(.5,.28,.14),coat=.2); K.lathe(nm+'wax',[(0,0),(R+.02,0),(R,.05),(R,HC-.05),(R-.03,HC),(R-.07,HC-.01),(R*.5,HC-.05),(0,HC-.06)],wax,(x,0,0),64); K.lathe(nm+'melt',[(0,HC-.045),(R*.52,HC-.045),(R*.56,HC-.05)],K.mat('pool',(.92,.84,.62),rough=.03,trans=.6,ior=1.43),(x,0,0),48); K.tube(nm+'wick',[(x,0,HC-.08),(x,0,HC+.02),(x+.012,0,HC+.07),(x+.03,0,HC+.10)],.013,K.mat('wick',(.03,.025,.02),rough=.95),8); K.lathe(nm+'dish',[(0,0),(.46,0),(.50,.05),(.52,.10),(.49,.10),(.46,.04),(0,.03)],K.mat('dish',(.62,.47,.20),rough=.3,metal=1),(x,0,0),64)
    u=np.linspace(0,1,34); a=np.linspace(0,2*np.pi,28,endpoint=False); fr=[]; pw=[]
    for f in range(K.F0,K.F0+K.T):
        k=1-.75*math.exp(-max(0,f-POP)/5)*(f>=POP)*(1 if nm=='air' else .35); fl=(1+.07*math.sin(f*.9)+.05*math.sin(f*2.1+1))*k; r=.105*np.sin(np.pi*u**.62)**.9*(1-.25*u)*(.96+.05*math.sin(f*1.3)); z=u*FL*fl; cap=max(.12,gap(f)-HC-.045-.012); over=np.maximum(0,z-cap*.8); z2=np.minimum(z,cap*.8+cap*.2*(1-np.exp(-over/(cap*.2)))); r=r+(over>0)*np.minimum(.75*over,.30)*np.sqrt(np.clip(1-u,0,1))**.5; z2=z2+.5*r**2/RB*(over>0); lean=(.035*math.sin(f*.5+x)+.02*math.sin(f*1.7)+(.25*math.exp(-max(0,f-POP)/4) if f>=POP else 0)*(1 if x>0 else 0))*u**2
        fr.append(np.stack([np.outer(r,np.cos(a))+lean[:,None]+.025,np.outer(r,np.sin(a)),np.repeat(z2[:,None],28,1)],-1).reshape(-1,3)); pw.append(fl)
    o=K.mesh(nm+'flame',fr[0],quad(34,28),m,False); K.anim(o,fr); o.location=(x,0,HC+.045); o.visible_shadow=False; o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons))
    l=bpy.data.lights.new(nm+'l','POINT'); l.color=(1,.52,.18); l.shadow_soft_size=.12; lo=bpy.data.objects.new(nm+'l',l); K.col.objects.link(lo)
    for i,q in enumerate(pw): f=K.F0+i; l.energy=45*q; l.keyframe_insert('energy',frame=f); lo.location=(x+.02,0,min(HC+.33,gap(f)-.10)); lo.keyframe_insert('location',frame=f)
def flame_mat(K):
    m,t,p=K.nt('flame'); n=t.nodes.new; L=t.links.new; o=next(q for q in t.nodes if q.type=='OUTPUT_MATERIAL'); tc=n('ShaderNodeTexCoord'); sx=n('ShaderNodeSeparateXYZ'); L(tc.outputs['Object'],sx.inputs[0]); mr=n('ShaderNodeMapRange'); mr.inputs[1].default_value=0; mr.inputs[2].default_value=FL; L(sx.outputs[2],mr.inputs[0]); r=n('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=0; e[0].color=(.02,.06,.45,1); e[1].position=1; e[1].color=(1.,.30,.03,1)
    for x,c in((.16,(.20,.10,.10,1)),(.30,(1.,.55,.13,1)),(.62,(1.,.66,.25,1))): q=e.new(x); q.color=c
    L(mr.outputs[0],r.inputs[0]); em=n('ShaderNodeEmission'); em.inputs[1].default_value=9.; L(r.outputs[0],em.inputs[0]); tr=n('ShaderNodeBsdfTransparent'); lw=n('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.35; mx=n('ShaderNodeMixShader'); L(lw.outputs['Facing'],mx.inputs[0]); L(em.outputs[0],mx.inputs[1]); L(tr.outputs[0],mx.inputs[2]); L(mx.outputs[0],o.inputs[0]); return m
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); m=flame_mat(K); gantry(K,-1.9,1.9,5.85,0.,.0); red=K.mat('rubberred',(.86,.05,.035),rough=.14,coat=.6,sss=.15,sssr=(.3,.05,.03),alpha=.86); blu=K.mat('rubberblue',(.05,.34,.80),rough=.12,coat=.7,alpha=.42); solid=K.mat('rubberscrap',(.70,.03,.02),rough=.35,coat=.3); wt=K.mat('water',(.80,.92,.98),rough=0,trans=1,ior=1.333); tw=K.mat('twine',(.80,.76,.66),rough=.9); st=K.mat('steel',(.72,.72,.74),rough=.25,metal=1)
    candle(K,'air',-GX,m,lambda f:bot(f) if f<POP else 9.); candle(K,'wet',GX,m,bot)
    sway=lambda f,x:.03*math.sin(f*.11+x)*math.exp(-max(0,f-20)/90)
    for nm,x,mt in(('air',-GX,red),('wet',GX,blu)):
        q,z=PR[nm]; V=lathe_np(q,z); fr=[]
        for f in TT:
            W=V.copy()
            if nm=='wet': zz=W[:,2]; W[:,:2]*=(1+.012*np.sin(f*.5+3*zz)*math.exp(-abs(f-82)/25))[:,None]      # it wobbles when it stops
            if nm=='air' and f>=POP: W=W*.001; W[:,2]-=6
            W[:,0]+=x+sway(f,x); W[:,2]+=bot(f); fr.append(W)
        o=K.mesh(nm+'balloon',fr[0],quad(len(q),64),mt); K.anim(o,fr)
        if nm=='wet':
            i=z<=LV; qi=np.r_[q[i]-.006,np.interp(LV,z,q)-.006,.6*np.interp(LV,z,q),1e-3]; qi[0]=1e-3; zi=np.r_[z[i]+.006,LV,LV,LV]; Vw=lathe_np(qi,zi); fw=[]
            for f in TT: W=Vw.copy(); W[:,:2]*=(1+.012*np.sin(f*.5+3*W[:,2])*math.exp(-abs(f-82)/25))[:,None]; W[:,2]+=(W[:,2]>LV-.01)*.02*W[:,0]*math.sin(f*.45)*math.exp(-abs(f-82)/25); W[:,0]+=x+sway(f,x); W[:,2]+=bot(f); fw.append(W)
            w=K.mesh('balloonwater',fw[0],quad(len(qi),64),wt); K.anim(w,fw)
        top=z[-1]; kn=K.lathe(nm+'knot',[(0,-.10),(.07,-.09),(.05,-.03),(.09,.02),(.10,.07),(.05,.10),(0,.09)],solid if nm=='air' else K.mat('knotblue',(.02,.16,.42),rough=.3,coat=.4),(0,0,0),32); P=[]; K.cyl(nm+'eye',.05,.12,(x,0,5.68),st)
        for f in TT:
            b=bot(f)+top; up=0 if nm=='wet' or f<POP else .10*math.exp(-(f-POP)/12)*abs(math.sin((f-POP)*.7)); kn.location=(x+sway(f,x),0,b+.05+up); kn.keyframe_insert('location',frame=f); P.append([(x+sway(f,x)*(1-t),0,(b+.12+up)*(1-t)+5.66*t) for t in np.linspace(0,1,12)])
        K.tube(nm+'string',np.array(P),.014,tw,6)
    # scraps: rubber springs back to its small size and flies; air slows it quickly, then it falls
    g=np.random.default_rng(3); cz=bot(POP)+RB
    for i in range(9):
        a=i*2.4+g.normal(0,.2); el=g.uniform(-.7,.9); d=np.array([math.cos(a)*math.cos(el),math.sin(a)*math.cos(el),math.sin(el)]); p=np.array([-GX,0,cz])+d*.45; v=d*g.uniform(.45,.8); L,w=g.uniform(.22,.42),g.uniform(.08,.17); ax=g.normal(size=3); ax/=np.linalg.norm(ax); u=np.linspace(-1,1,14); c=np.linspace(-1,1,5); cu=g.uniform(1.2,2.6); B=np.stack([np.repeat((L*np.sin(cu*u)/cu)[:,None],5,1),np.outer(1-.75*np.abs(u)**1.5+.18*np.sin(5*u+i),c)*w,np.repeat((L*(1-np.cos(cu*u))/cu)[:,None],5,1)+.02*c**2],-1).reshape(-1,3); fr=[]; th=g.uniform(0,6); spin=g.uniform(.3,.7); fl=0.
        for f in TT:
            if f<POP: fr.append(B*.001+[-GX,0,-5]); continue
            c_,s_=math.cos(th),math.sin(th); K_=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]); R=np.eye(3)+s_*K_+(1-c_)*K_@K_; W=B@R.T; W[:,2]*=1-fl*.72; W+=p; lo=W[:,2].min()
            if lo<.012: W[:,2]+=.012-lo; p[2]+=.012-lo; v[:]=v*[.3,.3,0]; spin*=.2; fl=min(1,fl+.4)
            fr.append(W.copy()); v[2]-=G_; sp=np.linalg.norm(v); v*=1/(1+.62*sp); p=p+v; th+=spin
        o=K.mesh(f'scrap{i}',fr[0],[(j*5+k,j*5+k+1,(j+1)*5+k+1,(j+1)*5+k) for j in range(13) for k in range(4)],solid); K.anim(o,fr)
    # soot on the wet balloon
    q,z=PR['wet']; i=z<.10; so=K.mesh('soot',lathe_np(np.r_[q[i]+.004],z[i]-.004),quad(int(i.sum()),64),K.mat('sootm',(.012,.010,.010),rough=.95,alpha=.55))
    for f in TT: k=sm(TOUCH+6,TOUCH+130,f); so.scale=(max(k,.01)*.9,max(k,.01)*.9,1.); so.location=(GX+sway(f,GX),0,bot(f)-.003); so.keyframe_insert('scale',frame=f); so.keyframe_insert('location',frame=f)
def faces(G,shot): watch(G,POP+2,True)
if __name__=='__main__': print('touch',TOUCH,'pop',POP,'air: 150 C after %.2f s, wet rubber stays at %.0f C'%(TPOP,TWET),'balloon top',round(Z1+HT,2),'end bottom',Z0,'flame tip',round(TIP,2))
