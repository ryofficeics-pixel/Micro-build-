"""Ep 162: a red, a green and a blue lamp shine on one ball in front of a white wall. All three together make white; where the ball blocks one of them, the other two are left: three colored shadows. When the lamps slide together, the shadows overlap and the middle goes black. Real lamps, nothing painted. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch
BOOKS=[]; DESK_Z=0.; TOP=0.; N=340; YL,ZL,XL=-2.6,.45,2.1; YW=1.2; RB,ZB=.33,1.70; ON=dict(red=20,green=74,blue=140); PUSH=(256,316); LX=dict(red=-XL,green=0.,blue=XL)      # lamps; wall; ball; the frame each lamp is switched on; the outer lamps slide together
lx=lambda c,f:LX[c]*(1-.74*sm(*PUSH,f))
def shadow(c,f):
    """middle and radius of the shadow that lamp c makes on the wall"""
    t=(YW-YL)/(0-YL); return lx(c,f)*(1-t),ZL+(ZB-ZL)*t,RB*t
who=dict(Bob=('ep005:K',(-1.05,-3.85,0,-15),0),Luna=('ep009:U',(1.08,-3.85,0,-178),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.2),120)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G):
    K=Kit(G); K.park(); bpy=K.bpy; wh=K.mat('screenwhite',(.86,.86,.85),rough=.85); wd=K.wood('scfoot',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); gy=K.mat('ballgrey',(.62,.62,.62),rough=.45); st=K.mat('steel',(.72,.72,.74),rough=.25,metal=1); bl=K.mat('lampblack',(.03,.03,.035),rough=.4,coat=.3); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1)
    K.box('screen',(4.7,.10,3.55),(0,YW+.05,1.90),wh,.02); K.box('screenfoot',(4.9,.62,.13),(0,YW+.05,.065),wd,.03)
    for d in(-1,1): K.box(f'screenrib{d}',(.13,.16,3.4),(d*2.2,YW+.19,1.8),wd,.02)
    # the ball on its slide
    K.box('slidebar',(4.9,.24,.05),(0,YL-.06,.025),wd,.015); K.box('slideslot',(4.7,.05,.014),(0,YL-.06,.051),br,.004)
    ba=K.lathe('ball',[(RB*math.sin(t),-RB*math.cos(t)) for t in np.linspace(0,math.pi,48)],gy,(0,0,0),96); ro=K.cyl('ballrod',.022,ZB-RB-.05+.02,(0,0,0),st,None,.004,20); fo=K.cyl('ballfoot',.15,.07,(0,0,0),br,None,.012,48)
    ba.location=(0,0,ZB); ro.location=(0,0,.05+(ZB-RB-.05)/2); fo.location=(0,0,.035)
    # three lamps
    C=dict(red=(1.,.012,.008),green=(.008,1.,.02),blue=(.01,.03,1.)); P=dict(red=430.,green=330.,blue=345.); aim=(0,YW,2.0)
    for c,x in LX.items():
        en=K.mat('lampcol_'+c,tuple(.75*v+.02 for v in C[c]),rough=.3,coat=.5)
        o=K.lathe('lamp_'+c,[(0,-.52),(.09,-.52),(.14,-.46),(.17,-.30),(.21,-.10),(.21,.05),(.195,.06),(.185,.04),(.17,-.06),(0,-.10)],bl,(0,0,0),64); r=K.lathe('lampring_'+c,[(.212,-.09),(.225,-.08),(.225,.045),(.212,.055)],en,(0,0,0),64)
        m,t,p=K.nt('lampglow_'+c); t.nodes.remove(p); e=t.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(*C[c],1); t.links.new(e.outputs[0],next(n for n in t.nodes if n.type=='OUTPUT_MATERIAL').inputs[0]); d=K.lathe('lampdisc_'+c,[(0,0),(.178,0),(.178,-.01)],m,(0,0,0),48)
        l=bpy.data.lights.new('spot_'+c,'SPOT'); l.shadow_soft_size=.022; l.spot_size=math.radians(92); l.spot_blend=.25; l.color=C[c]; lo=bpy.data.objects.new('spot_'+c,l); K.col.objects.link(lo); 
        for z in(o,r,d,lo): z.rotation_mode='QUATERNION'; z.visible_shadow=False
        ba_=K.box('lampbase_'+c,(.34,.30,.06),(0,0,0),wd,.015); po=K.cyl('lamppost_'+c,.03,ZL-.20,(0,0,0),br,None,.004,20)
        for f in range(K.F0,K.F0+K.T):
            X=lx(c,f); at=K.V((X,YL,ZL)); q=(K.V(aim)-at).normalized(); a=q.to_track_quat('Z','Y'); b=q.to_track_quat('-Z','Y')
            for z,L,Q in((o,at,a),(r,at,a),(d,at,a),(lo,at+q*.09,b)): z.location=L; z.rotation_quaternion=Q; z.keyframe_insert('location',frame=f); z.keyframe_insert('rotation_quaternion',frame=f)
            ba_.location=(X,YL-.06,.08); po.location=(X,YL-.12,.10+(ZL-.20)/2); ba_.keyframe_insert('location',frame=f); po.keyframe_insert('location',frame=f)
            v=sm(ON[c],ON[c]+4,f); l.energy=P[c]*v; l.keyframe_insert('energy',frame=f); e.inputs[1].default_value=.04+9*v; e.inputs[1].keyframe_insert('default_value',frame=f)
def faces(G,shot): watch(G,ON['blue']+6,True)
if __name__=='__main__':
    for f in(200,340): print(f,{c:tuple(round(v,2) for v in shadow(c,f)) for c in LX})
