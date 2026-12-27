"""Ep 82: a battery, a lamp and a gap. A pencil draws a thick line across the gap and the lamp glows: graphite carries electricity. Then a probe slides along the line; the shorter the path through graphite, the brighter the lamp. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; N=324; XA,XB=-1.62,1.62; WL=.17; DR=(16,120); ZP=.075; UB,UL,RS=9.,1.75,330.; RHO=850./.01      # ends of the line, its width; frames of drawing; paper top; volts of battery and lamp, ohms in the lamp's foot; ohms per meter of line
tipx=lambda f: XA+(XB-XA)*min(1,max(0,(f-DR[0])/(DR[1]-DR[0])))
slide=lambda f: XB-2.55*sm(140,205,f)+2.25*sm(246,298,f)
def amps(f): return 0. if f<DR[1] else (UB-UL)/(RS+RHO*(slide(f)-XA)*.04)
IMX=(UB-UL)/(RS+RHO*(slide(212)-XA)*.04)
LX,LY,LZ=.55,1.25,1.05; BX,BY=-1.05,1.30
who=dict(Bob=('ep005:K',(-2.35,-1.35,0,-45),0),Luna=('ep009:U',(2.40,-1.35,0,-150),0)); bn=((-1.2,-6.4,4.2),(0,-.2,1.2),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G):
    K=Kit(G); K.park(); bpy=K.bpy; TT=range(K.F0,K.F0+K.T); wx=K.wood('dstand',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); wd=K.wood('post',(.45,.27,.13),(.70,.48,.27),axis=2,rough=.5); pa=K.mat('paper',(.88,.87,.83),rough=.8); gr=K.mat('graphite',(.085,.085,.095),rough=.42,metal=.55); st=K.mat('steel',(.7,.7,.72),rough=.22,metal=1); br=K.mat('brass',(.80,.56,.20),rough=.24,metal=1); rw=K.mat('wred',(.75,.04,.03),rough=.4); bw=K.mat('wblk',(.02,.02,.022),rough=.4)
    K.box('board',(4.1,1.75,ZP-.006),(0,.05,(ZP-.006)/2),wx,.02); K.box('sheet',(3.9,1.45,.006),(0,-.02,ZP-.003),pa,.001)
    # the line: many close strokes, so its edges are uneven
    rn=np.random.default_rng(3); n=260; xs=np.linspace(XA-.05,XB+.03,n); k=np.hanning(5); e=[np.convolve(rn.normal(0,.013,n+4),k/k.sum(),'valid') for _ in(0,1)]; z=ZP+.0022
    fr=[]
    for f in TT: t=tipx(f) if f>=DR[0] else XA-.05; x=np.minimum(xs,t+.02); fr.append(np.concatenate([np.stack([x,-WL/2+e[0],np.full(n,z)],1),np.stack([x,WL/2+e[1],np.full(n,z)],1)]) if f>=DR[0] else np.concatenate([np.stack([xs*0+XA,xs*0,xs*0-1],1)]*2))
    o=K.mesh('pline',fr[-1],[(i,i+1,n+i+1,n+i) for i in range(n-1)],gr,False); K.anim(o,fr)
    # pencil: six-sided, sharpened
    ye=K.mat('pyellow',(.90,.52,.03),rough=.28,coat=.6); wo=K.mat('pwood',(.80,.58,.36),rough=.7); er=K.mat('peraser',(.80,.30,.30),rough=.7); ld=K.mat('plead',(.06,.06,.07),rough=.35,metal=.4); PB=[K.lathe('plead',[(0,0),(.018,.02),(.032,.11)],ld,(0,0,0),24),K.lathe('pcone',[(.032,.11),(.095,.40)],wo,(0,0,0),6),K.lathe('pbody',[(.095,.40),(.100,.42),(.100,3.75)],ye,(0,0,0),6),K.lathe('pferr',[(.100,3.75),(.106,3.76),(.106,4.02),(.10,4.03)],br,(0,0,0),32),K.lathe('perase',[(.10,4.03),(.10,4.22),(.08,4.27),(0,4.28)],er,(0,0,0),32)]
    ax=K.V((.42,.34,1.)).normalized(); Q=ax.to_track_quat('Z','Y')
    for f in TT:
        up=2.6*(1-sm(-24,6,f))+3.4*sm(DR[1]+6,DR[1]+40,f); wob=.055*math.sin(f*1.15) if DR[0]<=f<=DR[1] else 0.; P=K.V((tipx(f),wob,ZP+.003))+ax*up
        for o in PB: o.rotation_mode='QUATERNION'; o.rotation_quaternion=Q; o.location=P; o.keyframe_insert('location',frame=f)
        for o in PB: o.hide_render=False
    bez=lambda A,B,C_,D,n=26: np.array([(1-t)**3*np.array(A)+3*(1-t)**2*t*np.array(B)+3*(1-t)*t*t*np.array(C_)+t**3*np.array(D) for t in np.linspace(0,1,n)])
    # battery (9 volts), fixed contact on the left
    K.box('cell',(.66,.42,1.12),(BX,BY,.56),K.mat('cellblack',(.025,.025,.03),rough=.35,coat=.4),.04); K.box('cellband',(.668,.428,.34),(BX,BY,.86),K.mat('cellgold',(.80,.52,.16),rough=.25,metal=1),.04); [K.cyl(f'snap{s}',.085,.07,(BX+s*.16,BY,1.15),st) for s in(-1,1)]
    K.box('pad',(.24,.40,.07),(XA-.13,0,ZP+.035),br,.015); K.cyl('padscrew',.06,.09,(XA-.15,0,ZP+.10),st)
    K.tube('w1',bez((BX-.16,BY,1.20),(BX-.5,BY-.1,1.55),(XA-.75,.4,.75),(XA-.15,0,ZP+.13)),.022,rw,8); K.tube('w2',bez((BX+.16,BY,1.20),(BX+.45,BY,1.55),(LX-.75,LY,.85),(LX-.22,LY,LZ-.10)),.022,bw,8)
    # lamp
    K.box('lpost',(.20,.20,LZ-.12),(LX,LY,(LZ-.12)/2),wd,.02); K.box('lfoot',(.62,.62,.09),(LX,LY,.045),wx,.02); K.box('lhead',(.44,.24,.12),(LX,LY,LZ-.10),wx,.015); [K.cyl(f'pin{s}',.018,.22,(LX+s*.07,LY,LZ+.04),st) for s in(-1,1)]; K.box('ledin',(.13,.03,.10),(LX,LY,LZ+.25),st,.004)
    lens=K.mat('lens',(.10,.95,.20),rough=.05,trans=.75,ior=1.5,emit=((.06,1.,.12),1.)); K.lathe('led',[(0,.12),(.185,.12),(.19,.14),(.19,.17),(.155,.18),(.155,.42),(.145,.48),(.115,.535),(.06,.565),(0,.572)],lens,(LX,LY,LZ),48).visible_shadow=False
    es=next(q for q in lens.node_tree.nodes if q.type=='BSDF_PRINCIPLED').inputs['Emission Strength']; l=bpy.data.lights.new('ledlight','POINT'); l.color=(.08,1.,.15); l.shadow_soft_size=.12; lo=bpy.data.objects.new('ledlight',l); K.col.objects.link(lo); lo.location=(LX,LY,LZ+.34)
    for f in TT: q=amps(f)/IMX; es.default_value=4.*q**1.3; es.keyframe_insert('default_value',frame=f); l.energy=45.*q**1.3; l.keyframe_insert('energy',frame=f)
    # sliding probe
    yr=.70; K.box('rail',(4.3,.09,.12),(0,yr,2.75),wx,.02); [K.box(f'railp{s}',(.14,.14,2.75),(s*2.12,yr,1.375),wd,.02) for s in(-1,1)]; mv=[(K.cyl('ptip',.05,.22,(0,0,0),br,bev=.02),(.06,0,ZP+.11)),(K.cyl('phold',.085,.55,(0,0,0),bw,bev=.02),(.06,0,ZP+.48)),(K.cyl('prod',.028,2.2,(0,0,0),st),(.06,0,ZP+1.8)),(K.box('car',(.24,.95,.20),(0,0,0),wd,.02),(.06,.33,2.75))]
    for f in TT:
        for o,q in mv: o.location=(slide(f)+q[0],q[1],q[2]); o.keyframe_insert('location',frame=f)
    K.tube('w3',np.array([bez((slide(f)+.06,.09,ZP+.66),(slide(f)+.2,.75,1.25),(LX+.75,LY,.95),(LX+.22,LY,LZ-.10)) for f in TT]),.022,rw,8)
def faces(G,shot): watch(G,DR[1]+4,True)
if __name__=='__main__': print([(f,round(slide(f),2),'%.2f mA'%(amps(f)*1000),round(amps(f)/IMX,2)) for f in(90,100,140,160,180,205,222,250,280)])
