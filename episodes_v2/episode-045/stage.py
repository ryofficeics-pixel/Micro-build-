"""Ep 45: two bottles blown across the mouth. The plug of air in each neck bounces on the air below it (Helmholtz); foam beads and mist make it visible, SLOW times slower. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; SLOW=150.; RB,HB,RN,LN=.86,2.9,.30,1.25; HS=.75; TOPZ=HB+HS+LN; XB=[-1.2,1.2]; HW=[0.,1.95]; U_=15./.04/30/SLOW; XA=.10      # body radius, height, neck radius, length, shoulder; water depth; mist speed; swing of the plug
who=dict(Bob=('ep005:K',(-2.55,-1.0,0,-55),0),Luna=('ep009:U',(2.55,-1.0,0,-140),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.2),300)
SHOTS=dict(H=dict(N=230,who=['Bob','Luna'],cast=who,bounce=bn))
VOL=lambda i:(math.pi*(RB-.06)**2*(HB-HW[i])+math.pi*HS*((RB-.06)**2+(RB-.06)*RN+RN**2)/3)*.04**3
FR=[343/(2*math.pi)*math.sqrt(math.pi*(RN*.04)**2/(VOL(i)*(LN+1.5*RN)*.04)) for i in(0,1)]; OM=[2*math.pi*f/30/SLOW for f in FR]
disp=lambda i,f:XA*math.sin(OM[i]*f+i)
def prof(z):
    """how much of the plug's swing the air at height z has: all of it in the neck, fading above the mouth and in the wide body"""
    return 1/(1+((z-TOPZ)/(.7*RN))**2) if z>TOPZ else 1. if z>TOPZ-LN else (RN/max(RN,min(RB,RN+(TOPZ-LN-z)*(RB-RN)/HS)))**2
def set_(G):
    K=Kit(G); shot=G['shot']; K.park(); TT=range(K.F0,K.F0+K.T); gm=K.mat('bottle',(.94,.985,.965),rough=0,trans=1,ior=1.47); wt=K.mat('water',(.55,.80,.95),rough=0,trans=1,ior=1.333); rb=K.mat('hose',(.03,.03,.033),rough=.45); wm=K.mat('foam',(.95,.95,.93),rough=.6,emit=((1,.98,.95),.25)); mm=K.mat('mist',(.97,.98,1.),rough=.5,emit=((.95,.97,1.),.55)); Ri=RB-.06; Ni=RN; No=RN+.05; k=6
    U0=np.array([(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)],float); F0=[(0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5)]
    for i,x in enumerate(XB):
        s=1 if i==0 else -1; zs=[(RN+(RB-RN)*.5*(1+math.cos(math.pi*u)),HB+HS*u) for u in np.linspace(0,1,14)]
        out=[(0,0),(RB-.08,0),(RB-.02,.02),(RB,.09)]+[(r+.02*(j/13),z) for j,(r,z) in enumerate(zs)][0:13]+[(No,HB+HS+.02),(No,TOPZ-.22),(No+.05,TOPZ-.20),(No+.05,TOPZ-.02),(No+.02,TOPZ)]; inn=[(Ni+.005,TOPZ-.005),(Ni,TOPZ-.05),(Ni,HB+HS)]+[(r-.05*(1-j/13),z-.01) for j,(r,z) in list(enumerate(zs))[::-1][1:]]+[(Ri,.16),(Ri-.06,.09),(0,.08)]
        o=K.lathe(f'bottle{i}',tight(out+inn),gm,(x,0,0)); o.visible_shadow=False
        if HW[i]>0: w=K.lathe(f'waterb{i}',tight([(0,.075),(Ri-.058,.085),(Ri+.004,.158),(Ri+.004,HW[i]),(Ri-.04,HW[i]-.02),(0,HW[i]-.02)]),wt,(x,0,0)); w.visible_shadow=False
        zj=TOPZ+.075; K.tube(f'hose{i}',[(x-s*(RN+.30+.02*0+u),0,zj+.02+.10*u*u) for u in np.linspace(0,6,40)],.12,rb,20); nz=K.lathe(f'nozzle{i}',[(.05,-.30),(.13,-.28),(.13,-.05),(.075,.12),(.05,.12)],K.mat('steel',(.7,.7,.72),rough=.25,metal=1),(x-s*(RN+.24),0,zj+.01),32); nz.rotation_euler=(0,s*math.pi/2,0)
        # foam beads carried by the air
        rn=np.random.default_rng(3+i); B=[]
        while len(B)<30:
            z=rn.uniform(TOPZ-LN-.1,TOPZ+.02) if len(B)<20 else rn.uniform(HW[i]+.3,HB+.1); r=(RN-.05 if z>TOPZ-LN else RB-.25)*math.sqrt(rn.uniform(0,1)); q=rn.uniform(0,2*np.pi); B.append((r*math.cos(q),r*math.sin(q),z,rn.uniform(.018,.028)))
        fr=[np.concatenate([U0*R+[x+a+.01*math.sin(f*.03+j),b,z+disp(i,f)*prof(z)] for j,(a,b,z,R) in enumerate(B)]) for f in TT]; o=K.mesh(f'bead{i}',fr[0],[tuple(v+6*j for v in F) for j in range(len(B)) for F in F0],wm); K.anim(o,fr)
        # mist: blown across, pushed in and out by the plug
        n=170; T0=[K.F0-60+j*(K.T+60)/ (n*1.0) for j in range(n)]; life=54; tr=[]
        for t0 in T0:
            a=np.array([-(RN+.12),rn.normal(0,.045),zj+rn.normal(0,.020)]); P={}; g=int(math.ceil(t0)); ex=rn.normal(0,.004,2)
            for h in range(life):
                P[g+h]=a.copy(); c=math.exp(-(a[0]/RN)**4)*prof(max(a[2],TOPZ-.4)); w=XA*OM[i]*math.cos(OM[i]*(g+h)+i)*c*1.5; a=a+[U_*(1-.55*min(1,h/life)),ex[0],w+ex[1]]
                if a[2]<TOPZ and abs(a[0])>RN-.03: a[0]=math.copysign(RN-.03,a[0])      # the wall of the neck
            tr.append((P,rn.uniform(.010,.018),g))
        fr=[]
        for f in TT:
            V=[]
            for P,R,g in tr: h=f-g; V.append(U0*R*min(1,h/3+.3)*(1-h/life)+[x+s*P[f][0],P[f][1],P[f][2]] if f in P else U0*0+[0,0,-5])
            fr.append(np.concatenate(V))
        o=K.mesh(f'mist{i}',fr[0],[tuple(v+6*j for v in F) for j in range(n) for F in F0],mm); K.anim(o,fr); o.visible_shadow=False
def faces(G,shot): watch(G,40,True)
if __name__=='__main__': print('notes',[round(f) for f in FR],'Hz; frames per swing',[round(2*math.pi/o,1) for o in OM],'air ml',[round(VOL(i)*1e6) for i in(0,1)],'speed in neck m/s',[round(XA*.04*2*math.pi*f,1) for f in FR])
