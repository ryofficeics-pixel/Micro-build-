"""Ep 73: a strip of two metals, brass below, invar on top, over a small flame. Brass grows more, so the strip curls up, touches a contact, and a lamp lights. Flame out: it cools, straightens, and the lamp goes off. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; N=300; X0,LS,ZS=-1.95,2.9,2.30; TK=.0006; HC=1.15; XF=-.75; FL=.62; GAP=.44; LAPSE=6.; LIT,OUTF=30,172      # clamp, free length, height of the strip; thickness in m; candle; gap to the contact; flame burns between these frames
DA=(19.-1.5)*1e-6; RCP=.5*(8500*380+8100*515); KM=.5*(115+11); HL=34.; Q=62e3; TA=22.; M=59
def solve():
    dx=LS*.04/(M-1); x=np.linspace(0,LS*.04,M); T=np.full(M,TA); O=[]; sub=300; dt=LAPSE/30/sub; q=Q*np.exp(-((x-(XF-X0)*.04)/.0075)**2)
    for f in range(-39,N+6):
        k=1.5*DA*(T-TA)/TK; th=np.concatenate([[0],np.cumsum(.5*(k[1:]+k[:-1])*dx)]); s=x/(LS*.04); z=np.concatenate([[0],np.cumsum(.5*(np.sin(th)[1:]+np.sin(th)[:-1])*dx)])/.04; r=np.concatenate([[0],np.cumsum(.5*(np.cos(th)[1:]+np.cos(th)[:-1])*dx)])/.04; on=z[-1]>=GAP
        if on: z=z-(z[-1]-GAP)*(3*s**2-s**3)/2      # the contact holds the tip back
        O.append((X0+r,ZS+z,on,T.copy())); lit=LIT<=f<OUTF
        for _ in range(sub):
            L=np.zeros(M); L[1:-1]=T[2:]-2*T[1:-1]+T[:-2]; L[0]=0; L[-1]=2*(T[-2]-T[-1]); T=T+dt*(KM/RCP*L/dx**2+(lit*q-HL*(T-TA))/(RCP*TK)); T[0]=TA+.6*(T[1]-TA)
    return O
SO=solve(); ON=next((f for f in range(N) if SO[f+39][2]),None); OFF=next((f for f in range(ON or 0,N) if ON and f>ON and not SO[f+39][2]),None)
who=dict(Bob=('ep005:K',(-2.15,-1.85,0,-50),0),Luna=('ep009:U',(2.35,-1.85,0,-145),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def flame_mat(K):
    m,t,p=K.nt('flame'); n=t.nodes.new; L=t.links.new; o=next(q for q in t.nodes if q.type=='OUTPUT_MATERIAL'); tc=n('ShaderNodeTexCoord'); sx=n('ShaderNodeSeparateXYZ'); L(tc.outputs['Object'],sx.inputs[0]); mr=n('ShaderNodeMapRange'); mr.inputs[1].default_value=0; mr.inputs[2].default_value=FL; L(sx.outputs[2],mr.inputs[0]); r=n('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=0; e[0].color=(.02,.06,.45,1); e[1].position=1; e[1].color=(1.,.30,.03,1)
    for x,c in((.16,(.20,.10,.10,1)),(.30,(1.,.55,.13,1)),(.62,(1.,.66,.25,1))): q=e.new(x); q.color=c
    L(mr.outputs[0],r.inputs[0]); em=n('ShaderNodeEmission'); em.inputs[1].default_value=9.; L(r.outputs[0],em.inputs[0]); tr=n('ShaderNodeBsdfTransparent'); lw=n('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.35; mx=n('ShaderNodeMixShader'); L(lw.outputs['Facing'],mx.inputs[0]); L(em.outputs[0],mx.inputs[1]); L(tr.outputs[0],mx.inputs[2]); L(mx.outputs[0],o.inputs[0]); return m
def set_(G):
    K=Kit(G); K.park(); bpy=K.bpy; TT=range(K.F0,K.F0+K.T); s=lambda f:SO[min(max(0,f+39),len(SO)-1)]; wd=K.wood('stand',(.45,.27,.13),(.70,.48,.27),axis=2,rough=.5); wx=K.wood('base',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); st=K.mat('steel',(.72,.72,.74),rough=.25,metal=1); br=K.mat('brass',(.83,.56,.17),rough=.22,metal=1); iv=K.mat('invar',(.70,.71,.73),rough=.28,metal=1); bk=K.mat('blackp',(.03,.03,.035),rough=.4)
    K.box('board',(5.2,1.5,.14),(0,.0,.07),wx,.03); K.box('postL',(.36,.36,ZS+.30),(X0-.16,0,.14+(ZS+.30)/2-.05),wd,.02); K.box('clampT',(.42,.50,.12),(X0-.10,0,ZS+.10),st,.02); K.box('clampB',(.42,.50,.12),(X0-.10,0,ZS-.10),st,.02); K.cyl('clampscrew',.07,.34,(X0-.10,0,ZS+.28),br)
    w,h=.21,.036; sec=lambda x,z,n,a,b:np.concatenate([np.stack([x+n[:,0]*c,np.full(len(x),y),z+n[:,1]*c],1)[:,None] for y,c in((-w,a),(w,a),(w,b),(-w,b))],1).reshape(-1,3); FA=[(4*i+j,4*i+(j+1)%4,4*i+4+(j+1)%4,4*i+4+j) for i in range(M-1) for j in range(4)]+[(0,1,2,3),(4*M-1,4*M-2,4*M-3,4*M-4)]      # drawn twice as thick as it is
    for nm,a,b,m in(('brassstrip',-h,0,br),('invarstrip',0,h,iv)):
        fr=[]
        for f in TT: x,z,_,_=s(f); d=np.stack([np.gradient(x),np.gradient(z)],1); d/=np.linalg.norm(d,axis=1)[:,None]; fr.append(sec(x,z,np.stack([-d[:,1],d[:,0]],1),a,b))
        o=K.mesh(nm,fr[0],FA,m,False); K.anim(o,fr)
    xt=s(ON or 0)[0][-1]; zc=ZS+GAP+h; K.box('postR',(.30,.30,zc+.62),(xt+.62,0,.14+(zc+.62)/2-.05),wd,.02); K.box('arm',(.90,.24,.14),(xt+.26,0,zc+.42),br,.02); K.cyl('contact',.075,.50,(xt-.06,0,zc+.30),br); K.lathe('contacttip',[(0,0),(.05,.02),(.07,.07),(0,.08)],st,(xt-.06,0,zc-.005),24); K.cyl('contactnut',.12,.09,(xt-.06,0,zc+.535),br,n=6)
    # lamp on the right, battery behind, wires
    lx=2.05; K.cyl('lampbase',.34,.22,(lx,0,.25),bk); K.cyl('lampsocket',.19,.34,(lx,0,.50),br); K.lathe('bulb',tight([(0,.60),(.15,.62),(.19,.80),(.36,1.08),(.42,1.32),(.36,1.58),(.20,1.74),(0,1.79)]),K.mat('bulbg',(.98,.99,.99),rough=0,trans=1,ior=1.08),(lx,0,0),56).visible_shadow=False
    m,t,p=K.nt('fil'); t.nodes.remove(p); e=t.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(1,.62,.26,1); t.links.new(e.outputs[0],next(q for q in t.nodes if q.type=='OUTPUT_MATERIAL').inputs[0]); th=np.linspace(0,1,120); K.tube('filament',np.stack([lx-.15+.30*th,.03*np.cos(th*70),1.30+.03*np.sin(th*70)+.05*np.sin(np.pi*th)],1),.010,m,6)
    for d in(-1,1): K.tube(f'lead{d}',np.array([(lx+d*.05,0,.62),(lx+d*.06,0,1.0),(lx+d*.15,0,1.30)]),.012,st,6)
    l=bpy.data.lights.new('lamp','POINT'); l.color=(1.,.74,.42); l.shadow_soft_size=.10; lo=bpy.data.objects.new('lamp',l); K.col.objects.link(lo); lo.location=(lx,0,1.32); v=0.
    for f in TT: v+=((1. if s(f)[2] else 0.)-v)*.55; l.energy=70*v; l.keyframe_insert('energy',frame=f); e.inputs[1].default_value=.02+45*v; e.inputs[1].keyframe_insert('default_value',frame=f)
    K.cyl('battery',.36,1.5,(.35,.62,.50),K.mat('batt',(.06,.10,.30),rough=.35,coat=.4),(0,math.pi/2,0)); K.cyl('battcap',.36,.30,(1.02,.62,.50),K.mat('battc',(.70,.42,.12),rough=.3,metal=1),(0,math.pi/2,0)); K.cyl('battnub',.13,.09,(1.20,.62,.50),st,(0,math.pi/2,0)); rw=K.mat('wirered',(.65,.03,.02),rough=.4); bw=K.mat('wireblack',(.02,.02,.025),rough=.4)
    from scipy.interpolate import CubicSpline
    for nm,P,m in(('wire1',[(X0-.16,.20,ZS-.10),(X0-.05,.55,1.2),(-1.2,.70,.30),(-.7,.64,.42),(-.42,.62,.50)],bw),('wire2',[(1.24,.62,.50),(1.55,.64,.42),(1.80,.45,.24),(lx-.1,.25,.24)],rw),('wire3',[(xt+.68,.02,zc+.42),(xt+.95,.12,zc+.10),(2.25,.42,1.3),(2.45,.30,.40),(lx+.25,.12,.26)],rw)): P=np.array(P); u=np.linspace(0,1,len(P)); K.tube(nm,CubicSpline(u,P)(np.linspace(0,1,60)),.035,m,8)
    # candle
    R=.27; K.lathe('wax',[(0,.14),(R+.02,.14),(R,.19),(R,HC-.05),(R-.03,HC),(R-.07,HC-.01),(R*.5,HC-.05),(0,HC-.06)],K.mat('waxm',(.90,.84,.70),rough=.35,sss=.5,sssr=(.5,.28,.14),coat=.2),(XF,0,0),64); K.tube('wick',[(XF,0,HC-.08),(XF,0,HC+.02),(XF+.012,0,HC+.07),(XF+.03,0,HC+.10)],.013,bk,8); u=np.linspace(0,1,34); a=np.linspace(0,2*np.pi,28,endpoint=False); fr=[]; fl=bpy.data.lights.new('candle','POINT'); fl.color=(1,.52,.18); fl.shadow_soft_size=.12; fo=bpy.data.objects.new('candle',fl); K.col.objects.link(fo); fo.location=(XF+.02,0,HC+.33)
    for f in TT:
        k=sm(LIT-6,LIT+4,f)*(1-sm(OUTF-3,OUTF+1,f)); g=(1+.07*math.sin(f*.9)+.05*math.sin(f*2.1+1))*max(k,1e-3); r=.105*np.sin(np.pi*u**.62)**.9*(1-.25*u)*(.96+.05*math.sin(f*1.3))*max(k,1e-3)**.6; z=u*FL*g; ln=(.035*math.sin(f*.5)+.02*math.sin(f*1.7))*u**2; fr.append(np.stack([np.outer(r,np.cos(a))+ln[:,None]+.025,np.outer(r,np.sin(a)),np.repeat(z[:,None],28,1)],-1).reshape(-1,3)); fl.energy=40*g if k>.01 else 0; fl.keyframe_insert('energy',frame=f)
    o=K.mesh('flame',fr[0],[(i*28+j,i*28+(j+1)%28,(i+1)*28+(j+1)%28,(i+1)*28+j) for i in range(33) for j in range(28)],flame_mat(K)); K.anim(o,fr); o.location=(XF,0,HC+.045); o.visible_shadow=False
    z=np.linspace(0,1,60); P=[]
    for f in TT: q=max(.001,min(4.,(f-OUTF)*.075)); P.append(np.stack([XF+.05+.20*z**1.3*np.sin(z*7-f*.13)*min(1,q/3),-.30*z-.0+.14*z**1.3*np.cos(z*6-f*.11)*min(1,q/3),HC+.10+q*z],1))
    K.tube('smoke',np.array(P),.02,K.mat('smokem',(.75,.75,.78),rough=1,alpha=.14),8)
def faces(G,shot): watch(G,ON+2,True)
if __name__=='__main__':
    print('lamp on',ON,'off',OFF,'flame seconds',round((ON-LIT)/30*LAPSE,1) if ON else None)
    for f in range(20,300,20): x,z,o,T=SO[f+39]; print(f,'tip rise %.2f'%(z[-1]-ZS),'hottest %.0f C'%T.max(),'strip over flame %.2f'%np.interp(XF,x,z),o)
