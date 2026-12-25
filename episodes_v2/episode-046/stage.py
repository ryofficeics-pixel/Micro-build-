"""Ep 46: a struck spoon hangs on a string from a clear cup; the ringing climbs the string and throws the foam beads in that cup. Beads in the cup beside it, reached only through the air, stay put. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; SLOW=4.; ZP=5.15; XC=[-.62,.95]; RC0,RC1,HC=.46,.62,1.25; LS=.75; LSP=3.05; HIT=[36,126]; G_=9.81/.04/(30*SLOW)**2; TAU=26.; V0=.55/.04/30/SLOW      # plate height, cups, string, spoon; strikes; fall per frame^2; ringing dies away; first throw
who=dict(Bob=('ep005:K',(-2.15,-1.15,0,-50),0),Luna=('ep009:U',(2.35,-1.10,0,-140),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.6),300)
SHOTS=dict(T=dict(N=220,who=['Bob','Luna'],cast=who,bounce=bn))
ring=lambda f:sum(math.exp(-(f-h)/TAU) for h in HIT if f>=h+2)      # strength of the ringing at the cup
def beads(n=30,seed=5):
    """foam beads on the cup floor: thrown by the floor with the speed it has at that moment, then gravity, soft landings, walls"""
    rn=np.random.default_rng(seed); r=.045; P=[]
    while len(P)<n:
        q=rn.uniform(-.36,.36,2)
        if np.hypot(*q)<.36 and all(np.hypot(*(q-p[:2]))>2*r*.96 for p in P): P.append(np.array([*q,r]))
        elif rn.uniform()<.0002: break
    P=np.array(P); V=np.zeros_like(P); O=[]; m=6
    for f in range(-39,240):
        O.append(P.copy())
        for _ in range(m):
            V[:,2]-=G_/m; P+=V/m; A=V0*ring(f)*1.; low=P[:,2]<r
            for i in np.where(low)[0]:
                P[i,2]=r; up=max(0,-V[i,2])*.35+A*rn.uniform(.15,1.)*(rn.uniform()<.35); V[i]=[V[i,0]*.6+rn.normal(0,.12)*up,V[i,1]*.6+rn.normal(0,.12)*up,up if up>.004 else 0]
            R=RC0-.05-r+(RC1-RC0)*P[:,2]/HC; d=np.hypot(P[:,0],P[:,1]); o=d>R
            if o.any(): n_=P[o,:2]/d[o,None]; P[o,:2]=n_*R[o,None]; vn=(V[o,:2]*n_).sum(1); V[o,:2]-=1.5*n_*np.maximum(vn,0)[:,None]
            for i in range(len(P)):
                e=P-P[i]; d2=np.sqrt((e**2).sum(1)); c=(d2<2*r*.97)&(d2>1e-6)
                for j in np.where(c)[0]:
                    if j>i: k=e[j]/d2[j]*(2*r*.97-d2[j])*.5; P[j]+=k; P[i]-=k
    return np.array(O),r
BD,RBD=beads(); STILL,_=beads(seed=5)
def spoon(K,m,n=70,k=17):
    """a teaspoon hanging by its handle: end of the handle at (0,0,0), bowl down"""
    V=[]; L=LSP
    for i in range(n):
        s=i/(n-1); z=-L*s; hb=.60; w=.115-.055*sm(.03,.55,s)+(.0 if s<hb else 0); 
        if s>hb: u=(s-hb)/(1-hb); w=max(.045*(1-u)**6+.36*math.sin(math.pi*min(1,u)**.82)**.75,.002)
        w*=1 if s>.02 else .75+12*s; dp=0 if s<hb else .17*math.sin(math.pi*((s-hb)/(1-hb))**.9); y0=.12*math.sin(math.pi*s*1.0)*.6-(.10*sm(.45,.62,s))
        for j in range(k): t=j/(k-1)*2-1; V.append((w*t,y0+dp*(1-t*t)+(.02*(t*t) if s<hb else 0),z))
    o=K.mesh('spoon',V,[(i*k+j,i*k+j+1,(i+1)*k+j+1,(i+1)*k+j) for i in range(n-1) for j in range(k-1)],m); md=o.modifiers.new('t','SOLIDIFY'); md.thickness=.032; md.offset=0; b=o.modifiers.new('b','BEVEL'); b.width=.008; b.segments=2; b.limit_method='ANGLE'; return o
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); wd=K.wood('stand',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); cp=K.mat('cup',(.97,.98,.98),rough=.02,trans=1,ior=1.12); wm=K.mat('foam',(.93,.35,.10),rough=.7); st=K.mat('steel',(.72,.72,.73),rough=.16,metal=1); th=K.mat('string',(.80,.74,.62),rough=.9)
    # plate with a hole, two posts, a foot
    a=np.linspace(0,2*np.pi,48,endpoint=False); x0=XC[0]; K.box('plateA',(1.02,1.3,.12),(-1.79+.51-.30,0,ZP-.06),wd,.012); K.box('plateB',(2.35,1.3,.12),(1.30,0,ZP-.06),wd,.012); K.box('plateC',(1.12,.40,.12),(-.42-.12,.45,ZP-.06),wd,.012); K.box('plateD',(1.12,.40,.12),(-.42-.12,-.45,ZP-.06),wd,.012)
    for s,x in((-1,-1.95),(1,2.35)): K.box(f'post{s}',(.22,.30,ZP-.12+.10),(x,.35,(ZP-.12)/2+.05),wd,.02)
    K.box('footb',(4.8,1.1,.12),(.20,.40,.06),wd,.02)
    P=tight([(0,0),(RC0-.03,0),(RC0,.03),(RC1,HC),(RC1+.035,HC+.01),(RC1+.035,HC+.04),(RC1,HC+.05),(RC1-.03,HC+.03),(RC0-.03,.05),(RC0-.06,.03),(0,.03)])
    for i,x in enumerate(XC): c=K.lathe(f'cup{i}',P,cp,(x,0,ZP+.002)); c.visible_shadow=False
    q=K.lathe('b',[(0,-1),(.5,-.866),(.866,-.5),(1,0),(.866,.5),(.5,.866),(0,1)],wm,(0,0,-9),12); U0=np.array([v.co[:] for v in q.data.vertices]); F0=[tuple(p.vertices) for p in q.data.polygons]; K.bpy.data.objects.remove(q); nv=len(U0)
    for i,(D,x) in enumerate(((BD,XC[0]),(STILL[:1].repeat(len(BD),0),XC[1]))):
        fr=[np.concatenate([U0*RBD+p+[x,0,ZP+.035] for p in D[f+39]]) for f in TT]; o=K.mesh(f'bead{i}',fr[0],[tuple(v+nv*j for v in F) for j in range(D.shape[1]) for F in F0],wm); K.anim(o,fr)
    # string and spoon: struck at the bowl, it swings a little and turns
    sp=spoon(K,st); sg=K.tube('string',[(0,0,0),(0,0,-.5),(0,0,-1)],.016,th,10); kn=K.lathe('knot',[(0,-.05),(.04,-.03),(.05,0),(.04,.03),(0,.05)],th,(x0,0,ZP+.05),16); w=math.sqrt(9.81/((LS+LSP*.7)*.04))/30/SLOW
    for f in TT:
        th_=sum(.085*math.sin(w*(f-h))*math.exp(-(f-h)/240) for h in HIT if f>=h); tz=.35+sum(.5*math.sin(.018*(f-h)) for h in HIT if f>=h); c=np.array([-math.sin(th_),0,-math.cos(th_)]); top=np.array([x0,0,ZP+.02]); e=top+c*(LS+.12)
        sg.location=top; sg.rotation_euler=(0,th_,0); sg.scale=(1,1,LS+.12); sp.location=e+[0,0,.06]; sp.rotation_mode='XYZ'; sp.rotation_euler=(0,th_,tz)
        for o,c_ in((sg,('location','rotation_euler','scale')),(sp,('location','rotation_euler'))): [o.keyframe_insert(z,frame=f) for z in c_]
    # pencil: comes from the right, taps, goes back
    zb=ZP-LS-LSP*.80; ps=[K.lathe('pencilE',[(0,0),(.07,0),(.105,.03),(.11,.07),(.11,.22)],K.mat('rubber',(.62,.17,.16),rough=.8),(0,0,0),40),K.lathe('pencilF',[(.115,.20),(.12,.21),(.12,.27),(.112,.29),(.12,.31),(.12,.40),(.115,.41)],K.mat('ferrule',(.70,.66,.50),rough=.25,metal=1),(0,0,0),40),K.lathe('pencilB',[(.118,.40),(.118,14.)],K.mat('pencilbody',(.90,.50,.02),rough=.35,coat=.5),(0,0,0),6)]
    for f in TT:
        d=min(((f-h)/26. if f>h else (h-f)/16.) for h in HIT); g=1.5*sm(0,1,d) if d<1 else 1.5; far=4.*(1-sm(-6,HIT[0]-14,f)) if f<HIT[0] else 0
        for o in ps: o.rotation_euler=(.42,1.25,0); o.location=(x0+.30+g+far,-.10-.25*g,zb+.25*g); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
def faces(G,shot): watch(G,HIT[0]+3,True)
if __name__=='__main__': print('beads',BD.shape,'highest cm',round(float(BD[:,:,2].max()*4),2),[(f,round(float(BD[f+39,:,2].max()),2)) for f in(30,45,60,90,120,140,200)])
