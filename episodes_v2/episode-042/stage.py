"""Ep 42: a pinhole camera cut open. Bob is really photographed from the pinhole, frame by frame (post.py); every point of the screen shows what a straight line through the hole meets. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch
BOOKS=[]; DESK_Z=0.; TOP=0.; HO=np.array([0.,0.,.86]); A=np.array([.8,-.6,0.]); W=np.array([.6,.8,0.]); UP=np.array([0,0,1.]); LB,HB,WB=2.15,1.62,1.60; DB=2.35; FOV=.95      # hole; direction hole -> Bob; sideways; box length, height, width; distance to Bob
PB=HO+A*DB
who=dict(Bob=('ep005:K',(PB[0],PB[1],0,108),0),Luna=('ep009:U',(-2.45,-.10,0,60),0)); bn=((-1.2,-6.4,4.2),(0,-.2,1.2),300)
SHOTS={s:dict(N=n,who=['Bob','Luna'],cast=who,bounce=bn) for s,n in(('H',130),('T',160))}
def dist(shot,f): return 1.35 if shot=='H' else .85+1.05*sm(34,128,f)      # hole to screen
def set_(G):
    K=Kit(G); shot=G['shot']; K.park(); bpy=K.bpy; TT=range(K.F0,K.F0+K.T); ins=K.mat('blackcard',(.022,.021,.020),rough=.9); br=K.mat('carton',(.40,.26,.15),rough=.85); yaw=math.atan2(-A[1],-A[0])
    def P(a,w,z): return HO*[1,1,0]-A*a+W*w+UP*z
    def slab(n,a0,a1,w0,w1,z0,z1,m): V=[P(a,w,z) for a in(a0,a1) for w in(w0,w1) for z in(z0,z1)]; return K.mesh(n,V,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m,False)
    h=WB/2; t=.035; slab('floorc',0,LB,-h,h,.004,t,ins); slab('roofc',0,LB,-h,h,HB-t,HB,ins); slab('roofo',-.001,LB+.001,-h-.001,h+.001,HB,HB+.012,br); slab('sidec',0,LB,h-t,h,t,HB-t,ins); slab('endc',LB-t,LB,-h,h,t,HB-t,ins)
    # front wall with the hole: four pieces around a square opening, covered by a small foil with a round hole
    q=.10; z=HO[2]
    for i,(w0,w1,z0,z1) in enumerate(((-h,-q,t,HB-t),(q,h,t,HB-t),(-q,q,t,z-q),(-q,q,z+q,HB-t))): slab(f'front{i}',0,t,w0,w1,z0,z1,ins); slab(f'fronto{i}',-.012,0,w0-(w0==-h)*.001,w1,z0-(z0==t)*t,z1+(z1==HB-t)*t,br)
    n=48; R=.014; V=[]; fo=K.mat('foil',(.70,.71,.73),rough=.28,metal=1)
    for r in(R,.13): V+=[P(-.016,r*math.cos(a)*(1 if r==R else 1/max(abs(math.cos(a)),abs(math.sin(a)))),z+r*math.sin(a)*(1 if r==R else 1/max(abs(math.cos(a)),abs(math.sin(a))))) for a in np.linspace(0,2*np.pi,n,endpoint=False)]
    K.mesh('foil',V,[(j,(j+1)%n,n+(j+1)%n,n+j) for j in range(n)],fo,False)
    # the screen: white paper in a frame, sliding in the box; its picture comes from the images made by post.py
    m,tr,p=K.nt('screen'); N=tr.nodes.new; k=tr.links.new; tr.nodes.remove(p); u=next(x for x in tr.nodes if x.type=='OUTPUT_MATERIAL'); ge=N('ShaderNodeNewGeometry')
    def vm(op,a,b):
        x=N('ShaderNodeVectorMath'); x.operation=op
        for i,y in enumerate((a,b)): k(y,x.inputs[i]) if hasattr(y,'links') else setattr(x.inputs[i],'default_value',tuple(y))
        return x.outputs['Value' if op=='DOT_PRODUCT' else 'Vector']
    def mt(op,a,b):
        x=N('ShaderNodeMath'); x.operation=op
        for i,y in enumerate((a,b)): k(y,x.inputs[i]) if hasattr(y,'links') else setattr(x.inputs[i],'default_value',y)
        return x.outputs[0]
    d=vm('SUBTRACT',tuple(HO),ge.outputs['Position']); da=vm('DOT_PRODUCT',d,A); cm=N('ShaderNodeCombineXYZ')
    for i,e in((0,-W),(1,UP)): k(mt('ADD',mt('DIVIDE',mt('DIVIDE',vm('DOT_PRODUCT',d,e),da),2*FOV),.5),cm.inputs[i])
    ti=N('ShaderNodeTexImage'); ti.name='pin'; ti.extension='EXTEND'; k(cm.outputs[0],ti.inputs[0]); em=N('ShaderNodeEmission'); k(ti.outputs[0],em.inputs[0]); k(mt('DIVIDE',1.9,mt('MULTIPLY',da,da)),em.inputs[1]); df=N('ShaderNodeBsdfDiffuse'); df.inputs[0].default_value=(.10,.10,.10,1); ad=N('ShaderNodeAddShader'); k(em.outputs[0],ad.inputs[0]); k(df.outputs[0],ad.inputs[1]); k(ad.outputs[0],u.inputs[0])
    g=h-t-.02; fw=K.wood('frame',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); pp=slab('paper',0,.012,-g+.04,g-.04,t+.05,HB-t-.06,m); L=[pp]+[slab(f'fr{i}',-.012,.04,*c,fw) for i,c in enumerate(((-g,-g+.05,t+.002,HB-t-.02),(g-.05,g,t+.002,HB-t-.02),(-g+.05,g-.05,t+.002,t+.052),(-g+.05,g-.05,HB-t-.07,HB-t-.02)))]
    for f in TT:
        for o in L: o.location=-A*dist(shot,f); o.keyframe_insert('location',frame=f)
    # two straight light paths: hat and boots, drawn as thin threads from frame 60
    if shot=='T':
        for i,(zb,c) in enumerate(((1.62,(1.,.42,.03)),(.06,(.05,.55,1.)))):
            mm,t2,p2=K.nt(f'ray{i}'); t2.nodes.remove(p2); e=t2.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(*c,1); e.inputs[1].default_value=2.2; t2.links.new(e.outputs[0],next(x for x in t2.nodes if x.type=='OUTPUT_MATERIAL').inputs[0]); s0=PB*[1,1,0]+UP*zb-A*.16; fr=[]
            for f in TT:
                v=HO-s0; v=v/np.linalg.norm(v); tot=np.linalg.norm(HO-s0)*(1+dist(shot,f)/(DB-.16)); g_=sm(4,30,f); b=s0+v*tot*g_ if g_>0 else s0-[0,0,9]; a=s0 if g_>0 else s0-[0,0,9]; e1=np.cross(v,UP); e1/=np.linalg.norm(e1); e2=np.cross(v,e1); fr.append(np.array([x+.0085*(math.cos(q)*e1+math.sin(q)*e2) for x in(a,b) for q in np.linspace(0,2*np.pi,8,endpoint=False)]))
            o=K.mesh(f'ray{i}',fr[0],[(j,(j+1)%8,8+(j+1)%8,8+j) for j in range(8)],mm); o.visible_shadow=False; o.visible_diffuse=False; K.anim(o,fr)
def faces(G,shot): watch(G,dict(H=60,T=50)[shot],shot=='T')
if __name__=='__main__': print('Bob',PB.round(2),'picture height at f 1,160:',[round(1.7*dist('T',f)/DB,2) for f in(1,160)])
