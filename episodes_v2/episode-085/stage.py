"""Ep 85: a charged brass ball creeps up to a doorknob in the evening. When the voltage beats the air in the gap, a spark jumps. It charges up again, and jumps again; closer up the sparks are shorter and come sooner. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,json,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; N=300; ZK=2.45; RK,RB=.52,.33; XK=-.62; T0=30; RATE=.85; VMAX=46.; EB=3.0      # knob height, radii, knob's middle; start of charging; kV per frame; most the ball can hold; kV that one mm of air stands
gap=lambda f: .30+1.9*(1-sm(4,92,f))-.12*sm(188,226,f)      # units
def solve():
    v=0.; O=[]; H=[]
    for f in range(-39,N+6):
        if f>=T0: v+=RATE*(1-v/VMAX*.35)
        O.append(v)
        if v>=EB*gap(f)*40: H.append((f,round(v,1),round(gap(f)*40,1))); v=v*.06
    return O,H
VO,HITS=solve(); FR=[h[0] for h in HITS]
who=dict(Bob=('ep005:K',(-1.65,-1.75,0,-45),0),Luna=('ep009:U',(1.65,-1.8,0,-145),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.2),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def bolt(a,b,rn,rough=.22,lev=5):
    P=[np.array(a,float),np.array(b,float)]; L=np.linalg.norm(P[1]-P[0]); s=L*rough
    for _ in range(lev):
        Q=[P[0]]
        for p,q in zip(P,P[1:]): Q+=[(p+q)/2+rn.normal(0,s,3)*[.25,1,1],q]
        P=Q; s*=.52
    return np.array(P)
def set_(G):
    K=Kit(G); K.park(); bpy=K.bpy; TT=range(K.F0,K.F0+K.T); br=K.mat('brass',(.80,.56,.20),rough=.13,metal=1); dr=K.wood('door',(.20,.09,.035),(.40,.20,.09),axis=2,rough=.38); wx=K.wood('dstand',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); gl=K.mat('rod',(.95,.98,.97),rough=0,trans=1,ior=1.47); bk=K.mat('iron',(.03,.03,.033),rough=.4)
    # a piece of door with its knob
    K.box('door',(.34,2.3,4.6),(XK-1.15,.25,2.3),dr,.03); K.box('panel',(.06,1.5,1.35),(XK-.97,.25,3.72),dr,.05); K.box('panel2',(.06,1.5,1.35),(XK-.97,.25,1.0),dr,.05); K.box('dfoot',(1.3,2.0,.12),(XK-1.15,.25,.06),dr,.03); ry=(0,math.pi/2,0)
    K.lathe('rose',[(0,0),(.46,0),(.48,.03),(.42,.08),(.24,.12),(.17,.20),(.15,.34),(.20,.42)],br,(XK-.98,0,ZK),64,ry); K.lathe('knob',[(.18,-.55)]+[(RK*math.cos(t),RK*math.sin(t)*.92) for t in np.linspace(-1.15,1.45,40)]+[(0,RK*.92)],br,(XK,0,ZK),96,ry); xf=XK+RK*.92
    # charged ball on a glass rod on a slide
    mv=[(K.lathe('ball',[(0,-RB)]+[(RB*math.cos(t),RB*math.sin(t)) for t in np.linspace(-1.5,1.5,40)]+[(0,RB)],br,(0,0,0),80,ry),(0,0,ZK)),(K.cyl('grod',.07,ZK-RB-.25,(0,0,0),gl),(0,0,(ZK-RB+.25)/2+.03)),(K.cyl('cap',.10,.14,(0,0,0),br,bev=.02),(0,0,ZK-RB-.03)),(K.box('slide',(.62,.62,.24),(0,0,0),wx,.03),(0,0,.24))]; K.box('rail',(4.1,.30,.12),(1.25,0,.06),wx,.02)
    for f in TT:
        x=xf+gap(f)+RB
        for o,q in mv: o.location=(x+q[0],q[1],q[2]); o.keyframe_insert('location',frame=f)
    # sparks: each one is seen for two frames, the second fainter
    m=bpy.data.materials.new('spark'); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); e=t.nodes.new('ShaderNodeEmission'); ou=t.nodes.new('ShaderNodeOutputMaterial'); t.links.new(e.outputs[0],ou.inputs[0]); e.inputs[0].default_value=(.62,.60,1.,1); l=bpy.data.lights.new('sparklight','POINT'); l.color=(.60,.58,1.); l.shadow_soft_size=.05; lo=bpy.data.objects.new('sparklight',l); K.col.objects.link(lo); rn=np.random.default_rng(11); pp={h:[bolt((xf-.004,0,ZK),(xf+gap(h)+.004,0,ZK),rn,.16),bolt((xf-.02,.03,ZK+.06),(xf+gap(h)+.02,-.02,ZK+.05),rn,.22),bolt((xf-.02,-.04,ZK-.07),(xf+gap(h)+.015,.03,ZK-.04),rn,.24)] for h in FR}
    for i in range(3):
        fr=[]
        for f in TT: h=f if f in pp else f-1 if f-1 in pp else None; fr.append(pp[h][i] if h is not None and (i==0 or f==h) else pp[FR[0]][i]-[0,0,9.])
        o=K.tube(f'spark{i}',np.array(fr),.011 if i==0 else .005,m,6); o.visible_shadow=False; o.cycles.use_motion_blur=False
    for f in TT: q=1. if f in pp else .28 if f-1 in pp else 0.; g=gap(f); e.inputs[1].default_value=170.*max(q,.01); e.inputs[1].keyframe_insert('default_value',frame=f); l.energy=230.*q*min(1,g/.3); l.keyframe_insert('energy',frame=f); lo.location=(xf+g/2,-.12,ZK+.05); lo.keyframe_insert('location',frame=f)
def faces(G,shot): watch(G,FR[0]+2,True)
if __name__=='__main__':
    print('sparks (frame, kV, mm)',HITS,'closest in time',min(np.diff(FR))/30,'s'); json.dump(FR,open('episodes_v2/episode-085/times.json','w'))
