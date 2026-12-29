"""Ep 169: two equal glow sticks, one in hot water, one in ice water: the hot one shines brighter and is used up sooner. Units: 1 = 4 cm; z 0 = desk."""
import sys,os,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,glassware,liquid
BOOKS=[]; DESK_Z=0.; TOP=0.; N=610; REL=130; LATER=372; R,H,LV=.72,1.86,1.42; XH,XC=-.98,.98; ZC=.09; LS=1.50; ZB=4.75      # glass; places of hot and cold; coaster; length of a stick; beam
def zs(f): return ZC+.16+LS/2+.02+(2.15)*(1-sm(REL,REL+34,f))+.010*math.sin(.09*f)*(1-sm(REL,REL+34,f))          # middle of the sticks
def glow(f,hot):
    """brightness: 1 = in the air; follows the stick's temperature, and runs down as its fuel goes"""
    a=sm(REL+30,REL+100,f); b=1+a*(2.1 if hot else -.70)
    if f>=LATER: b=(.10-.03*sm(LATER,N,f)) if hot else .62
    return b
who=dict(Bob=('ep005:K',(-2.45,-1.55,0,-30),0),Luna=('ep009:U',(2.45,-1.55,0,-150),0)); bn=((-1.2,-6.4,5.2),(0,-.2,1.6),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G):
    K=Kit(G); K.park(); bpy=K.bpy; TT=range(K.F0,K.F0+K.T); wd=K.wood('base',(.30,.16,.07),(.50,.31,.15),axis=0,rough=.45); wz=K.wood('postw',(.30,.16,.07),(.50,.31,.15),axis=2,rough=.45); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); wa=K.mat('water',(.97,.99,1.),rough=0,trans=1,ior=1.33); co=K.mat('cord',(.70,.66,.58),rough=.9); cap=K.mat('capm',(.04,.04,.05),rough=.4,coat=.3); rg=np.random.default_rng(3)
    for nm,x,c in(('h',XH,(.60,.05,.03)),('c',XC,(.05,.22,.58))):
        m=K.mat('coaster'+nm,c,rough=.7); K.lathe('co'+nm,[(0,0),(.92,0),(.95,.02),(.95,.06),(.92,.085),(0,.085)],m,(x,0,0),72); glassware(K,'glass'+nm,(x,0,ZC),R,H); up=lambda f:.13*sm(REL+14,REL+34,f)
        amp=.007 if nm=='h' else .003; liquid(K,'liq'+nm,(x,0,ZC),R,H,lambda f:LV+up(f),wa,wave=lambda f,r,a,amp=amp:amp*math.sin(7*r-.17*f+a)*math.cos(5*r+.12*f)+.02*math.exp(-3*r)*math.sin(9*r-.7*f)*sm(REL+12,REL+18,f)*(1-sm(REL+30,REL+62,f)))
        # glow stick: clear tube, bright liquid, black cap with an eye, on a cord
        g=K.mat('glow'+nm,(.10,.55,.08),rough=.4,emit=((.16,1.,.07),1.)); e=next(q for q in g.node_tree.nodes if q.type=='BSDF_PRINCIPLED').inputs['Emission Strength']; hot=nm=='h'; r=.105
        P=[(0,-LS/2)]+[(r*math.sin(a),-LS/2+r-r*math.cos(a)) for a in np.linspace(.2,math.pi/2,7)]+[(r,LS/2-.20),(0,LS/2-.20)]; s=K.lathe('stick'+nm,P,g,(0,0,0),40); q=K.lathe('cap'+nm,[(0,LS/2-.22),(r+.02,LS/2-.22),(r+.02,LS/2-.02),(r-.03,LS/2+.02),(.035,LS/2+.03),(.035,LS/2+.10),(0,LS/2+.11)],cap,(0,0,0),40)
        for o in(s,q): K.key(o,lambda f,x=x:((x,0,zs(f)),(0,0,0)))
        K.tube('cord'+nm,np.array([np.linspace((x,0,zs(f)+LS/2+.10),(x,0,ZB),8) for f in TT]),.013,co)
        L=bpy.data.lights.new('lg'+nm,'POINT'); L.color=(.22,1.,.12); L.shadow_soft_size=.4; lo=bpy.data.objects.new('lg'+nm,L); K.col.objects.link(lo); lo.visible_camera=False; lo.visible_transmission=False; lo.visible_glossy=False
        for f in TT:
            b=glow(f,hot); e.default_value=.95*b; e.keyframe_insert('default_value',frame=f); L.energy=26*b; L.keyframe_insert('energy',frame=f); lo.location=(x,-.35,zs(f)); lo.keyframe_insert('location',frame=f)
        # thermometer, standing at the back of the glass
        zt=ZC+.16; K.cyl('tm'+nm,.048,2.35,(x+.40,.30,zt+1.175),K.mat('tmw'+nm,(.86,.86,.82),rough=.3,coat=.6),None,.02,24); hh=1.86 if hot else .42; K.box('tr'+nm,(.030,.012,hh),(x+.40,.249,zt+.14+hh/2),K.mat('tmr'+nm,(.75,.02,.02),rough=.4,emit=((.9,.03,.02),.25)),0)
        for i in range(9): K.box(f'tk{nm}{i}',(.055,.008,.010),(x+.40,.2515,zt+.30+.22*i),cap,0)
    # ice: clear cubes floating round the cold stick; gone in the last part (melted)
    ice=K.mat('ice',(.93,.98,1.),rough=.10,trans=1,ior=1.31,bump=(7,.35))
    for i in range(6):
        a=2*math.pi*i/6+.3; d=.40; z0=ZC+LV-(.03 if i%2 else .27); w=.27+.03*rg.uniform(-1,1); o=K.box(f'ice{i}',(w,w,w),(0,0,0),ice,.05,seg=3); ro=rg.uniform(-.4,.4,3)
        def fi(f,a=a,d=d,z0=z0,ro=ro,i=i):
            b=a+.0012*f; k=sm(REL+12,REL+34,f); return (XC+d*math.cos(b),d*math.sin(b),z0+.13*k+.012*math.sin(.10*f+i)+.03*math.sin(.5*f+i)*sm(REL+12,REL+18,f)*(1-sm(REL+26,REL+56,f))),(ro[0]+.05*math.sin(.07*f+i),ro[1],ro[2]+.004*f)
        K.key(o,fi)
        for f in TT: o.hide_render=LATER<=f<504; o.keyframe_insert('hide_render',frame=f)
    for s in(-1,1): K.box(f'post{s}',(.17,.17,ZB),(s*2.15,.75,ZB/2+.08),wz,.02); K.box(f'pf{s}',(.62,1.1,.10),(s*2.15,.55,.05),wd,.02); K.box(f'arm{s}',(.13,.92,.13),(s*2.15,.37,ZB+.02),wz,.02)
    K.box('beam',(4.55,.15,.15),(0,0,ZB+.055),wd,.02)
def faces(G,shot): watch(G,REL+50,True)
if __name__=='__main__': print([(f,round(zs(f),2),round(glow(f,1),2),round(glow(f,0),2)) for f in(1,140,164,200,262,300,366,380,508)])
