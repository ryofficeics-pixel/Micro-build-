"""Ep 119: a light panel, a rubber duck, and two polarizing sheets in front of it. The front one turns a quarter: the light goes out. Then a third sheet, held slantwise, is slid in between, and the duck is back. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; N=310; ZC=1.85; RB=.95; HA=1.16; YP,YD,YA,Y3,YB=1.35,.72,.18,.03,-.12; H3=.58      # centre height; front film; half size of the back film; depths of panel, duck, films; half size of the third sheet
turn=lambda f:math.pi/2*(.5-.5*math.cos(math.pi*min(1,max(0,(f-34)/70))))      # of the front film
x3=lambda f:2.42*(1-sm(166,206,f))      # the third sheet slides in
LEAK=.0025      # what a good crossed pair still lets through
two=lambda f:LEAK+(1-LEAK)*math.cos(turn(f))**2      # Malus: part of the light left after the front film
three=lambda f:LEAK+(1-LEAK)*(math.cos(math.pi/4)**2*math.cos(turn(f)-math.pi/4)**2)      # the same with a sheet at 45 degrees between
who=dict(Bob=('ep005:K',(-1.40,-2.05,0,-28),0),Luna=('ep009:U',(-2.45,-1.45,0,-215),0)); bn=((-1.2,-6.4,4.2),(0,-.2,1.6),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def film(K,name,col,s3=None):
    """clear sheet: lets light straight through, tinted, with a faint shine. s3 = sheet in between: the share that gets through is keyed on two numbers, with it and without it"""
    m,t,p=K.nt(name); n=t.nodes.new; L=t.links.new; out=next(q for q in t.nodes if q.type=='OUTPUT_MATERIAL'); tr=n('ShaderNodeBsdfTransparent'); tr.inputs[0].default_value=(*col,1); gl=n('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value=.04; fr=n('ShaderNodeFresnel'); fr.inputs[0].default_value=1.35; mx=n('ShaderNodeMixShader'); L(fr.outputs[0],mx.inputs[0]); L(tr.outputs[0],mx.inputs[1]); L(gl.outputs[0],mx.inputs[2]); L(mx.outputs[0],out.inputs['Surface'])
    if s3 is None: return m
    tc=n('ShaderNodeTexCoord'); tc.object=s3; sx=n('ShaderNodeSeparateXYZ'); L(tc.outputs['Object'],sx.inputs[0]); I=[]
    for k in(0,2): q=n('ShaderNodeMath'); q.operation='ABSOLUTE'; L(sx.outputs[k],q.inputs[0]); c=n('ShaderNodeMath'); c.operation='LESS_THAN'; L(q.outputs[0],c.inputs[0]); c.inputs[1].default_value=H3; I.append(c)
    an=n('ShaderNodeMath'); an.operation='MULTIPLY'; L(I[0].outputs[0],an.inputs[0]); L(I[1].outputs[0],an.inputs[1]); mi=n('ShaderNodeMix'); mi.data_type='FLOAT'; L(an.outputs[0],mi.inputs[0]); A_,B_=mi.inputs[2],mi.inputs[3]
    for f in range(K.F0,K.F0+K.T):
        for s,v in((A_,two(f)),(B_,three(f))): s.default_value=v; s.keyframe_insert('default_value',frame=f)
    vm=n('ShaderNodeVectorMath'); vm.operation='SCALE'; vm.inputs[0].default_value=col; sc=next(i for i in vm.inputs if i.name=='Scale'); L(mi.outputs[0],sc); L(vm.outputs[0],tr.inputs[0]); return m
def set_(G_):
    K=Kit(G_); K.park(); from mathutils import Matrix as M; TT=range(K.F0,K.F0+K.T); wx=K.wood('basew',(.18,.09,.04),(.38,.21,.10),axis=0,rough=.42); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); st=K.mat('steel',(.74,.74,.76),rough=.18,metal=1); bk=K.mat('blackm',(.02,.02,.022),rough=.4,coat=.2); rd=K.mat('redm',(.72,.03,.02),rough=.28,coat=.4); wh=K.mat('whitem',(.85,.85,.83),rough=.35); ye=K.mat('duck',(.95,.62,.03),rough=.3,coat=.4,sss=.2,sssr=(.10,.06,.02)); og=K.mat('beak',(.90,.22,.02),rough=.35,coat=.3); em=K.mat('panel',(.9,.9,.9),rough=.6,emit=((1.,.97,.92),2.3))
    K.box('base',(3.5,2.3,.16),(0,.55,.08),wx,.03); K.box('box',(2.95,.30,2.75),(0,YP+.17,.16+1.375),bk,.05); K.box('panel',(2.60,.02,2.42),(0,YP+.012,ZC-.03),em,.005)
    # duck on a shelf
    K.cyl('stand',.05,.86,(0,YD,.16+.43),st,bev=.01); K.cyl('shelf',.42,.06,(0,YD,1.05),wh,bev=.02)
    th=np.linspace(0,np.pi,40); be=np.linspace(0,2*np.pi,64,endpoint=False); ct,s_=np.cos(th)[:,None],np.sin(th)[:,None]; F=[(i*64+j,(i+1)*64+j,(i+1)*64+(j+1)%64,i*64+(j+1)%64) for i in range(39) for j in range(64)]
    x=.50*ct*np.ones(64); y=.33*s_*np.cos(be); z=.30*s_*np.sin(be); z=np.where(z<0,z*.86,z); z=z+.42*np.clip((-x-.18)/.32,0,1)**2*.62; V=np.stack([-x*1.0,y*(1-.35*np.clip((-x-.1)/.4,0,1)),z],-1).reshape(-1,3); V[:,0]*=-1; K.mesh('dbody',V,F,ye,True,(0.02,YD,1.05+.03+.262)); sp=lambda r:[(r*math.sin(q),-r*math.cos(q)) for q in np.linspace(0,math.pi,40)]
    HX,HZ=.24,1.80; K.lathe('dhead',sp(.265),ye,(HX,YD,HZ),64); K.lathe('dneck',tight([(.235,-.02),(.205,.10),(.215,.22)]),ye,(HX-.02,YD,1.46),64)
    for s in(-1,1): K.lathe(f'deye{s}',sp(.036),bk,(HX+.135,YD+s*.205,HZ+.075),24)
    for k,(dz,sc) in enumerate(((.012,1.),(-.052,.82))): o=K.lathe(f'beak{k}',sp(.12),og,(0,0,0),40); o.scale=(1.15*sc,.95*sc,.30); o.location=(HX+.285,YD,HZ-.03+dz)
    w=K.lathe('wing',sp(.22),ye,(0,0,0),48); w.scale=(1.15,.28,.62); w.location=(-.10,YD-.315,1.36); w.rotation_euler=(0,-.25,0)
    def frame(nm,h,t,d,m): return [K.box(f'{nm}{i}',s,(0,0,0),m,.008,) for i,s in enumerate(((2*h+2*t,d,t),(2*h+2*t,d,t),(t,d,2*h),(t,d,2*h)))],[(0,0,h+t/2),(0,0,-h-t/2),(h+t/2,0,0),(-h-t/2,0,0)]
    sheet=lambda nm,h,m:K.mesh(nm,[(-h,0,-h),(h,0,-h),(h,0,h),(-h,0,h)],[(0,1,2,3)],m,False)
    a=sheet('filmA',HA,film(K,'filmA',(.74,.76,.72))); a.location=(0,YA,ZC); O,P=frame('fa',HA,.07,.045,wh)
    for o,q in zip(O,P): o.location=(q[0],YA,ZC+q[2])
    for s in(-1,1): K.box(f'fpa{s}',(.10,.06,.62),(s*.95,YA,.16+.26),st,.01); [K.box(f'mk{s}{i}',(.022,.052,.052),(-HA+.29*i+.0,YA-.004,ZC+s*(HA+.035)),bk,.002) for i in range(9)]
    # third sheet: a slanted square on a slide
    s3=sheet('film3',H3,film(K,'film3',(.86,.88,.84))); O3,P3=frame('fc',H3,.05,.035,rd); rail=K.box('rail',(2.0,.10,.05),(2.0,Y3,.14),st,.01); foot=K.box('foot3',(.42,.085,.07),(0,0,0),br,.01); post=K.box('post3',(.055,.035,ZC-.18-(H3+.05)*2**.5+.04),(0,0,0),st,.005); bz=.20+(ZC-.18-(H3+.05)*2**.5)/2
    R=M.Rotation(math.pi/4,4,'Y')
    for o,q in zip(O3,P3): o.data.transform(M.Translation(q))
    for f in TT:
        x=x3(f)
        for o in [s3]+O3: o.location=(x,Y3,ZC); o.rotation_euler=(0,math.pi/4,0); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
        foot.location=(x,Y3,.20); post.location=(x,Y3,bz); foot.keyframe_insert('location',frame=f); post.keyframe_insert('location',frame=f)
    # front sheet in a turning ring
    n=128; al=np.linspace(0,2*np.pi,n,endpoint=False); fb=K.mesh('filmB',[(RB*math.cos(q),0,RB*math.sin(q)) for q in al],[tuple(range(n))],film(K,'filmB',(.82,.84,.80),s3),False); fb.location=(0,YB,ZC); ring=lambda nm,r0,r1,h,m:K.lathe(nm,tight([(r0,-h),(r1,-h),(r1,h),(r0,h),(r0,-h)]),m,(0,YB,ZC),160,(math.pi/2,0,0)); ring('hold',RB+.085,RB+.15,.05,br); T=[]
    r_=K.lathe('ringt',tight([(RB-.005,-.03),(RB+.078,-.03),(RB+.078,.03),(RB-.005,.03),(RB-.005,-.03)]),wh,(0,0,0),160); r_.data.transform(M.Rotation(math.pi/2,4,'X')); T.append(r_)
    for i in range(-4,5):      # marks along the grain of the sheet: they turn with it
        x=.21*i; z=math.sqrt((RB+.036)**2-x*x)
        for s in(-1,1): o=K.box(f'mb{i}{s}',(.022,.07,.055),(0,0,0),bk,.002); o.data.transform(M.Translation((x,0,s*z))); T.append(o)
    h=K.cyl('lever',.022,.34,(0,0,0),st,bev=.005); h.data.transform(M.Translation((0,-.06,RB+.20))); T.append(h); kb=K.lathe('knob',sp(.075),rd,(0,0,0),40); kb.data.transform(M.Translation((0,-.06,RB+.40))); T.append(kb)
    for f in TT:
        for o in T: o.location=(0,YB,ZC); o.rotation_euler=(0,turn(f),0); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
    for s in(-1,1): K.box(f'fpb{s}',(.10,.07,ZC-.16+.05),(s*(RB+.19),YB,.16+(ZC-.11)/2),br,.01)
def faces(G_,shot): watch(G_,90,True)
if __name__=='__main__': print([(f,round(math.degrees(turn(f))),round(two(f),3),round(three(f),3),round(x3(f),2)) for f in(0,34,50,69,90,104,160,190,206)])
