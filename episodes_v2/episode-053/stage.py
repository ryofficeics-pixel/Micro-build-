"""Ep 53: two equal pieces of paper are let go together. The folded one dives, catches the air and swoops over Bob and Luna; the flat one rocks to and fro and drops. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,runpy,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch
BOOKS=[]; DESK_Z=0.; TOP=0.; _H=os.path.dirname(os.path.abspath(__file__)); _S=runpy.run_path(_H+'/solve.py'); REL=30; Z0=7.75; PD=(-3.3,-.55); PS=(-2.15,1.0); N=220
who=dict(Bob=('ep005:K',(.45,-1.55,0,150),0),Luna=('ep009:U',(2.35,-1.45,0,-140),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); A=_S['sheet'](N); B=_S['dart'](N); pa=K.mat('paper',(.90,.52,.06),rough=.85); pb=K.mat('paperb',(.03,.33,.42),rough=.85); wd=K.wood('stand',(.45,.27,.13),(.70,.48,.27),axis=2,rough=.5); wx=K.wood('arm',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); st=K.mat('steel',(.7,.7,.72),rough=.25,metal=1)
    # flat sheet, 6 x 8 cm, with a faint curl; comes to rest on the desk
    n=13; u=np.linspace(-.5,.5,n)*1.5; fr=[]; hold=None
    for f in TT:
        k=max(0,min(f-REL,N-1)); x,z,th=A[k]*[25,25,1]; c,s=math.cos(th),math.sin(th); h=.035*(1-(u/.75)**2); X=PS[0]+x+u*c-h*s; Z=Z0+z+u*s+h*c
        lo=Z.min()
        if lo<.012: Z=np.maximum(Z,.012)
        fr.append(np.concatenate([np.stack([X,np.full(n,PS[1]+q),Z],1) for q in np.linspace(-1,1,7)]))
    o=K.mesh('sheet',fr[0],[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(6) for i in range(n-1)],pb); K.anim(o,fr); md=o.modifiers.new('t','SOLIDIFY'); md.thickness=.006
    # folded dart, 8 cm: keel, two wings, and the folded-over layers that make the nose heavy
    V=[(1.1,0,0),(-.9,.012,0),(-.9,.60,.11),(-.9,-.012,0),(-.9,-.60,.11),(-.9,.006,-.34),(-.9,-.006,-.34),(.75,.010,-.13),(.75,-.010,-.13)]; F=[(0,1,2),(0,4,3),(0,7,5,1),(0,3,6,8)]
    a=K.mesh('dart',V,F,pa,False); V2=[(1.08,.004,.008),(-.35,.020,.010),(-.55,.33,.075),(1.08,-.004,.008),(-.35,-.020,.010),(-.55,-.33,.075)]; b=K.mesh('dartfold',V2,[(0,1,2),(3,5,4)],pa,False)
    for o in(a,b): md=o.modifiers.new('t','SOLIDIFY'); md.thickness=.008
    for f in TT:
        k=max(0,min(f-REL,N-1)); x,z,th=B[k]*[25,25,1]
        for o in(a,b): o.location=(PD[0]+x,PD[1],Z0+z); o.rotation_euler=(.035*math.sin(k*.05),-th,0); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
    # stand with an arm and two little clips that open together
    K.box('foot',(2.2,2.6,.16),(-4.35,.6,.08),wx,.03); K.box('post',(.30,.30,Z0+1.0),(-4.55,1.7,(Z0+1.0)/2+.1),wd,.02); K.box('arma',(3.2,.24,.24),(-3.15,1.7,Z0+.95),wx,.02); K.box('armb',(.22,2.7,.22),(PD[0]-.55,.45,Z0+.95),wd,.02)
    J=[]
    for nme,x,y,z,top in(('d',PD[0]-.62,PD[1],Z0+.26,Z0+.9),('s',PS[0],PS[1]+.55,Z0+.03,Z0+.9)):
        K.cyl('rod'+nme,.03,top-z-.18,(x,y,(top+z+.18)/2),st); K.box('rodtop'+nme,(.14,.14,.14),(x,y,top-.02),st,.02)
        if nme=='s': K.box('rodarm',(.12,1.0,.10),(x,y+.35,Z0+.92),st,.02)
        for d in(-1,1): g=K.box(f'jaw{nme}{d}',(.10,.05,.40),(0,0,0),st,.012); [setattr(v,'co',v.co+K.V((0,0,-.17))) for v in g.data.vertices]; J.append((g,x,y,z+.30,d))
    for f in TT:
        op=sm(REL-2,REL+1,f)*.45
        for g,x,y,z,d in J: g.location=(x,y+d*.03,z); g.rotation_euler=(d*(op+.05),0,0); g.keyframe_insert('rotation_euler',frame=f); g.keyframe_insert('location',frame=f)
def faces(G,shot): watch(G,REL+8,True)
