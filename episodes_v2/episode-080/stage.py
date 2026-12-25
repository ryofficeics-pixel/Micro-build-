"""Ep 80: four lemons in a row, each with a strip of copper and a strip of zinc, wired one to the next. A probe hops along: one lemon, two, three, four. The little lamp (an LED) needs about 1.7 volts, so one lemon is not enough. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; N=290; XL=[-1.74,-.58,.58,1.74]; RL,HL_=.47,.70; ZT=1.34; C=[(28,72),(94,134),(154,196),(216,400)]; VC,RI=.92,900.; LX,LY,LZ=0.,-1.45,1.22      # lemons, their half thickness and half length; top of the strips; contact times; volts and ohms of one lemon; lamp
def led(n):      # current of n lemons in a row through a red LED (A)
    if n==0: return 0.
    a,b=0.,.01
    for _ in range(60): i=(a+b)/2; a,b=(i,b) if n*VC-i*n*RI>1.55+.052*math.log(1+i/2e-6) else (a,i)
    return a
def on(f):
    for n,(a,b) in enumerate(C):
        if a<=f<b: return led(n+1)
    return 0.
def probe(f):      # lower end of the probe
    P=[(x+.17,0,ZT) for x in XL]
    if f<C[0][0]: q=sm(C[0][0]-18,C[0][0],f); return (P[0][0],0,ZT+.75*(1-q))
    for n in range(4):
        if f<C[n][1]: return P[n]
        if n<3 and f<C[n+1][0]: q=sm(C[n][1],C[n+1][0],f); return (P[n][0]+(P[n+1][0]-P[n][0])*q,0,ZT+.42*math.sin(math.pi*q)**.8)
who=dict(Bob=('ep005:K',(-1.35,-2.15,0,-50),0),Luna=('ep009:U',(1.35,-2.2,0,-145),0)); bn=((-1.2,-6.4,4.2),(0,-.2,1.2),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G):
    K=Kit(G); K.park(); bpy=K.bpy; TT=range(K.F0,K.F0+K.T); wx=K.wood('dstand',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); wd=K.wood('post',(.45,.27,.13),(.70,.48,.27),axis=2,rough=.5); ye=K.mat('lemon',(.90,.62,.03),rough=.38,coat=.25,sss=.15,sssr=(.12,.08,.02),bump=(26.,.35)); cu=K.mat('copper',(.86,.38,.20),rough=.2,metal=1); zn=K.mat('zinc',(.62,.65,.68),rough=.38,metal=1); st=K.mat('steel',(.7,.7,.72),rough=.22,metal=1); rw=K.mat('wred',(.75,.04,.03),rough=.4); bw=K.mat('wblk',(.02,.02,.022),rough=.4); gr=K.mat('wgrn',(.03,.36,.12),rough=.4); br=K.mat('brass',(.80,.56,.20),rough=.24,metal=1)
    K.box('board',(5.2,1.75,.10),(0,0,.05),wx,.03); zc=.10+.05+RL
    t=np.linspace(0,1,40); pr=[(0,-HL_-.10),(.05,-HL_-.095),(.085,-HL_-.05)]+[(RL*max(0,1-abs(u)**2.35)**.5+.0,u*HL_) for u in np.linspace(-.985,.985,44)]+[(.07,HL_+.03),(.05,HL_+.05),(0,HL_+.055)]
    for i,x in enumerate(XL):
        K.lathe(f'lemon{i}',tight(pr),ye,(x,0,zc),72,(math.pi/2,0,.10*(-1)**i)); K.box(f'chock{i}',(.62,.9,.09),(x,0,.135),wx,.03)
        for s,m,nm in((-1,cu,'cu'),(1,zn,'zn')): K.box(f'{nm}{i}',(.045,.30,ZT-.62),(x+s*.17,0,(ZT+.62)/2),m,.006)
    bez=lambda A,B,C_,D,n=26: np.array([(1-t)**3*np.array(A)+3*(1-t)**2*t*np.array(B)+3*(1-t)*t*t*np.array(C_)+t**3*np.array(D) for t in np.linspace(0,1,n)])
    clip=lambda nm,x,y,z,m: (K.box(nm+'a',(.10,.13,.20),(x,y,z),m,.02),K.box(nm+'b',(.075,.06,.10),(x,y,z-.10),st,.006))
    for i in range(3):
        a,b=XL[i]+.17,XL[i+1]-.17; clip(f'cz{i}',a,.11,ZT+.0,gr); clip(f'cc{i}',b,.11,ZT+.0,gr); K.tube(f'link{i}',bez((a,.11,ZT+.10),(a+.05,.11,ZT+.42),(b-.05,.11,ZT+.42),(b,.11,ZT+.10)),.022,gr,8)
    # lamp on a small post
    K.box('lpost',(.20,.20,LZ-.12),(LX,LY,(LZ-.12)/2),wd,.02); K.box('lfoot',(.62,.62,.09),(LX,LY,.045),wx,.02); K.box('lhead',(.44,.24,.12),(LX,LY,LZ-.10),wx,.015); [K.cyl(f'pin{s}',.018,.22,(LX+s*.07,LY,LZ+.04),st) for s in(-1,1)]; K.box('ledin',(.13,.03,.10),(LX,LY,LZ+.25),st,.004)
    lens=K.mat('lens',(.95,.10,.06),rough=.05,trans=.75,ior=1.5,emit=((1.,.05,.02),1.)); K.lathe('led',[(0,.12),(.185,.12),(.19,.14),(.19,.17),(.155,.18),(.155,.42),(.145,.48),(.115,.535),(.06,.565),(0,.572)],lens,(LX,LY,LZ),48).visible_shadow=False
    es=next(n for n in lens.node_tree.nodes if n.type=='BSDF_PRINCIPLED').inputs['Emission Strength']; l=bpy.data.lights.new('ledlight','POINT'); l.color=(1.,.07,.03); l.shadow_soft_size=.12; lo=bpy.data.objects.new('ledlight',l); K.col.objects.link(lo); lo.location=(LX,LY,LZ+.34)
    for f in TT: q=on(f)/led(4); es.default_value=.0+26.*q; es.keyframe_insert('default_value',frame=f); l.energy=85.*q; l.keyframe_insert('energy',frame=f)
    clip('c0',XL[0]-.17,-.11,ZT,rw); K.tube('plus',bez((XL[0]-.17,-.11,ZT+.10),(XL[0]-.3,-.9,ZT+.5),(-1.0,LY,.55),(LX-.22,LY,LZ-.10)),.022,rw,8)
    # probe on a sliding rod
    K.box('rail',(4.6,.09,.12),(0,.62,3.05),wx,.02); [K.box(f'railp{s}',(.14,.14,3.0),(s*2.2,.62,1.55),wd,.02) for s in(-1,1)]; mv=[(K.cyl('ptip',.028,.26,(0,0,0),br,bev=.012),(0,-.06,.13)),(K.cyl('pbody',.07,.62,(0,0,0),bw,bev=.02),(0,-.06,.55)),(K.cyl('prod',.026,1.9,(0,0,0),st),(0,-.06,1.75))]; car=K.box('car',(.24,.80,.20),(0,0,0),wd,.02)
    for f in TT:
        x,y,z=probe(f)
        for o,q in mv: o.location=(x+q[0],y+q[1],z+q[2]); o.keyframe_insert('location',frame=f)
        car.location=(x,.28,3.05); car.keyframe_insert('location',frame=f)
    K.tube('minus',np.array([bez((probe(f)[0],-.10,probe(f)[2]+.86),(probe(f)[0]*.9+.25,-1.0,probe(f)[2]+.95),(.95,LY+.1,.75),(LX+.22,LY,LZ-.10)) for f in TT]),.022,bw,8)
def faces(G,shot): watch(G,C[1][0]+4,True)
if __name__=='__main__': print('mA',[round(led(n)*1000,3) for n in range(1,5)],'share',[round(led(n)/led(4),3) for n in range(1,5)])
