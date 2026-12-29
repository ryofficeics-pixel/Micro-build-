"""Ep 168: sixteen balls stuck at different heights on a turning table; under a lamp that blinks once per three places they seem to bounce. Units: 1 = 4 cm; z 0 = desk."""
import sys,os,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,lampstand
BOOKS=[]; DESK_Z=0.; TOP=0.; N=600; REL=292; OFF=373; ON2=502; NB=16; ST=3; RB,RS=.165,1.42; ZD=.46; HL,HH=.24,1.18; F0=-60
strobe=lambda f:REL<=f<OFF or f>=ON2
def speed(f):
    """degrees the table really turns per film frame (30 a second)"""
    if f<OFF: return 1.6+(ST*22.5/2-1.6)*sm(132,176,f)
    return 11*(1-sm(OFF,424,f)) if f<ON2 else ST*22.5/2
A_=np.cumsum([speed(f) for f in range(F0,N+80)])
def ang(f): return math.radians(ST*22.5*((f-REL)//2)) if strobe(f) else math.radians(float(A_[f-F0]))
INV=next(m for m in range(NB) if ST*m%NB==1)
def height(i): u=(i*INV%NB)/NB; return HL+(HH-HL)*4*u*(1-u)          # step of the bounce of ball i: three places on stands the next step
who=dict(Bob=('ep005:K',(-2.45,-1.75,0,-30),0),Luna=('ep009:U',(2.45,-1.65,0,-150),0)); bn=((-1.2,-6.4,5.2),(0,-.2,1.6),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); wd=K.wood('base',(.30,.16,.07),(.50,.31,.15),axis=0,rough=.45); wz=K.wood('postw',(.30,.16,.07),(.50,.31,.15),axis=2,rough=.45); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); bk=K.mat('dark',(.03,.03,.035),rough=.4,coat=.3); COL=(.85,.24,.02); STK=(.55,.52,.46)
    K.cyl('foot',1.15,.14,(0,0,.07),wd,None,.03,96); K.cyl('drive',.34,.24,(0,0,.24),bk,None,.03,48); K.cyl('table',1.72,.10,(0,0,ZD-.05),K.mat('tablem',(.05,.13,.20),rough=.45,coat=.3),None,.02,128); K.lathe('knob',[(0,.10),(.07,.09),(.10,.05),(.10,0),(0,0)],br,(0,0,ZD),40)
    th,ph=np.meshgrid(np.linspace(0,math.pi,17),np.linspace(0,2*math.pi,28,endpoint=False),indexing='ij'); D=np.stack([np.sin(th)*np.cos(ph),np.sin(th)*np.sin(ph),np.cos(th)],-1).reshape(-1,3); FS=[(i*28+j,(i+1)*28+j,(i+1)*28+(j+1)%28,i*28+(j+1)%28) for i in range(16) for j in range(28)]
    def balls(tag,m1,m2):
        V=[];F=[];MI=[]
        for i in range(NB):
            a=2*math.pi*i/NB; c=np.array([RS*math.sin(a),-RS*math.cos(a),height(i)]); q=1-.26*max(0,1-(height(i)-HL)/.16); o=len(V); V+=list(c+D*RB*np.array([1/math.sqrt(q),1/math.sqrt(q),q])-[0,0,RB*(1-q)]); F+=[tuple(o+x for x in f) for f in FS]; MI+=[0]*len(FS); o=len(V)
            for z in(0,c[2]-RB*.5): V+=[np.array([c[0]+.022*math.cos(b),c[1]+.022*math.sin(b),z]) for b in np.linspace(0,2*math.pi,12,endpoint=False)]
            F+=[(o+j,o+(j+1)%12,o+12+(j+1)%12,o+12+j) for j in range(12)]; MI+=[1]*12
        o=K.mesh('balls'+tag,V,F,m1,True,(0,0,ZD)); o.data.materials.append(m2); o.data.polygons.foreach_set('material_index',MI); K.key(o,lambda f:((0,0,ZD),(0,0,ang(f)))); return o
    gone=lambda f:1-sm(9,20,speed(f)) if f<OFF else 1.          # the eye loses the single balls as the table speeds up
    def fade(m,fn):
        t=m.node_tree; p=next(q for q in t.nodes if q.type=='BSDF_PRINCIPLED'); v=t.nodes.new('ShaderNodeValue')
        for f in TT: v.outputs[0].default_value=fn(f); v.outputs[0].keyframe_insert('default_value',frame=f)
        return t,p,v
    ms=[K.mat('ballA',COL,rough=.3,coat=.5),K.mat('stickA',STK,rough=.3,metal=1)]
    for m in ms: t,p,v=fade(m,gone); t.links.new(v.outputs[0],p.inputs['Alpha'])
    o1=balls('A',*ms); o2=balls('B',K.mat('ballB',COL,rough=.3,coat=.5),K.mat('stickB',STK,rough=.3,metal=1)); o2.cycles.use_motion_blur=False
    # the smear: at each height, the share of the time a ball (or a stick) is there
    zs=np.linspace(0,HH+RB,60); C=2*math.pi*RS; hs=np.array([height(i) for i in range(NB)]); bc=np.array([sum(2*math.sqrt(max(0,RB**2-(z-h)**2)) for h in hs)/C for z in zs]); sc=np.array([sum(.044 for h in hs if z<h-RB*.5)/C for z in zs]); g=.5*(bc[1:]+bc[:-1]); bc[1:-1]=.5*(g[1:]+g[:-1])
    a=np.linspace(0,2*math.pi,128,endpoint=False)
    for tag,al,c,rr in(('b',bc,COL,RS+.05),('s',sc,STK,RS)):
        m=K.mat('smear'+tag,c,rough=.6); t,p,v=fade(m,lambda f:1-gone(f)); at=t.nodes.new('ShaderNodeAttribute'); at.attribute_name='share'; u=t.nodes.new('ShaderNodeMath'); u.operation='MULTIPLY'; t.links.new(at.outputs['Fac'],u.inputs[0]); t.links.new(v.outputs[0],u.inputs[1]); t.links.new(u.outputs[0],p.inputs['Alpha'])
        o=K.mesh('smear'+tag,[(rr*math.cos(q),rr*math.sin(q),z) for z in zs for q in a],[(i*128+j,i*128+(j+1)%128,(i+1)*128+(j+1)%128,(i+1)*128+j) for i in range(59) for j in range(128)],m,True,(0,0,ZD)); at_=o.data.attributes.new('share','FLOAT','POINT'); at_.data.foreach_set('value',np.repeat(np.clip(al,0,1),128).astype(np.float32)); o.visible_shadow=False
        for f in TT: o.hide_render=strobe(f) or gone(f)>=1; o.keyframe_insert('hide_render',frame=f)
    for o,on in((o1,lambda f:not strobe(f)),(o2,strobe)):
        for f in TT: o.hide_render=not on(f); o.keyframe_insert('hide_render',frame=f)
    lampstand(K,(0,-1.15,3.75),(0,-.35,ZD+.5),lambda f:400.*(1. if strobe(f) else 0.),2.35,wz,wd,cone=78,col=(.94,.97,1.))
def faces(G,shot): watch(G,150,True)
if __name__=='__main__': print(INV,[round(height(i),2) for i in range(NB)],[round(height((ST*j)%NB),2) for j in range(NB)],[(f,round(speed(f),1)) for f in(1,150,176,300,380,400,424)])
