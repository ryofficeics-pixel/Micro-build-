"""Ep 69: two thermometers in the same cool wind, both with a cloth round the bulb. One cloth is dry, one is wet. Only the wet one gets colder. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,watch,dryer,gantry,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; N=290; ON=46; LAPSE=15.; TA,RH=22.,45.; BZ=1.95; XD,XW=-.80,.80; Z5=2.62; PER=.108      # room 22 C at 45 % humidity; bulb height; height of the 5-degree mark; units per degree
TW=TA*math.atan(.151977*(RH+8.313659)**.5)+math.atan(TA+RH)-math.atan(RH-1.676331)+.00391838*RH**1.5*math.atan(.023101*RH)-4.686035      # Stull 2011
who=dict(Bob=('ep005:K',(-1.75,-2.05,0,-50),0),Luna=('ep009:U',(1.85,-2.05,0,-145),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def solve():      # still air already cools a wet cloth a little; wind makes both exchanges faster
    a=b=TA; O=[]
    for f in range(-39,N+6):
        O.append((a,b)); w=min(1,max(0,(f-ON)/10)); tau=300-262*w; goal=TW+ (1-w)*(TA-2.0-TW); b+=(goal-b)*(1-math.exp(-LAPSE/30/tau)); a+=(TA-a)*(1-math.exp(-LAPSE/30/tau))
    return O
SO=solve(); zt=lambda T:Z5+(T-5)*PER
def set_(G):
    K=Kit(G); K.park(); bpy=K.bpy; TT=range(K.F0,K.F0+K.T); s=lambda f:SO[min(max(0,f+39),len(SO)-1)]; gantry(K,-1.7,1.9,5.75,1.6,.12)
    wx=K.wood('dstand',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); K.box('dblock',(2.4,1.5,BZ-.98),(-4.6,0,(BZ-.98)/2),wx,.04); dryer(K,[(0,0,1,-6.05),(1,0,0,0),(0,1,0,BZ),(0,0,0,1)],[(ON,N+5)])
    card=K.mat('card',(.90,.88,.82),rough=.7); ik=K.mat('ink',(.03,.03,.04),rough=.7); gl=K.mat('tglass',(.97,.99,.985),rough=0,trans=1,ior=1.47); red=K.mat('spirit',(.80,.02,.02),rough=.3,coat=.5); st=K.mat('steel',(.72,.72,.74),rough=.25,metal=1); cd=K.mat('clothdry',(.86,.84,.78),rough=.95); cw=K.mat('clothwet',(.36,.47,.56),rough=.28,coat=.5); wt=K.mat('drip',(.85,.95,.99),rough=0,trans=1,ior=1.333)
    for i,(x,nm) in enumerate(((XD,'dry'),(XW,'wet'))):
        K.box(nm+'card',(1.12,.05,3.05),(x,.13,3.98),card,.02); K.cyl(nm+'pin',.03,.30,(x,.13,5.55),st); K.lathe(nm+'tube',tight([(0,BZ-.17),(.11,BZ-.13),(.17,BZ),(.12,BZ+.13),(.085,BZ+.24),(.085,5.30),(.06,5.36),(0,5.38)]),gl,(x,0,0),32); K.lathe(nm+'bulb',[(0,BZ-.14),(.09,BZ-.11),(.14,BZ),(.09,BZ+.12),(.05,BZ+.24),(0,BZ+.25)],red,(x,0,0),32)
        c=K.lathe(nm+'column',[(0,0),(.048,0),(.048,1),(0,1.)],red,(x,0,BZ+.20),24)
        for f in TT: c.scale=(1,1,zt(s(f)[i])-BZ-.20); c.keyframe_insert('scale',frame=f)
        for T in range(6,31):
            big=T%5==0; K.box(f'{nm}t{T}',(.22 if big else .12,.012,.022 if big else .012),(x+.13+(.11 if big else .06),.10,zt(T)),ik,.001)
            if big: cu=bpy.data.curves.new(f'{nm}n{T}','FONT'); cu.body=str(T); cu.size=.27; cu.extrude=.002; cu.align_y='CENTER'; o=bpy.data.objects.new(f'{nm}n{T}',cu); bpy.context.scene.collection.objects.link(o); o.location=(x+.14+.12,.10,zt(T)); o.location.x=x-.44; o.rotation_euler=(math.pi/2,0,0); cu.materials.append(ik)
        # cloth: a sleeve round the bulb, tied with thread, and a tail that the wind lifts
        m=cw if i else cd; a=np.linspace(0,2*math.pi,49)[:-1]; pr=[(.10,.27),(.125,.22),(.16,.13),(.195,.02),(.185,-.08),(.14,-.17),(.06,-.215),(.004,-.22)]; V=[]
        for j,(r,z) in enumerate(pr): q=r*(1+.05*np.sin(9*a+j*.5)*(j<6))+.004; V.append(np.c_[x+q*np.cos(a),q*np.sin(a),np.full(48,BZ+z)])
        K.mesh(nm+'sleeve',np.concatenate(V).tolist(),[(j*48+k,j*48+(k+1)%48,(j+1)*48+(k+1)%48,(j+1)*48+k) for j in range(len(pr)-1) for k in range(48)],m); K.tube(nm+'thread',np.array([(x+.118*math.cos(t),.118*math.sin(t),BZ+.22) for t in np.linspace(0,2*math.pi,33)]),.012,K.mat('thread',(.7,.1,.08),rough=.8),8)
        n,w=22,7; L=.95; fr=[]
        for f in TT:
            wi=min(1,max(0,(f-ON)/12)); base=math.radians(-88+(52 if i else 66)*wi); p=np.array([.02,-.20]); X=[]; u=np.linspace(0,1,n)
            for k in u:
                th=base+wi*(.30 if i else .50)*k**.8*math.sin(9*k-f*(.55 if i else .75)+i)+wi*.10*math.sin(f*.21+i); X.append(p.copy()); p=p+L/(n-1)*np.array([math.cos(th),math.sin(th)])
            X=np.array(X); y=np.linspace(-.15,.15,w); fr.append(np.stack([np.stack([x+X[:,0]+.02*np.sin(6*u+q*9),np.full(n,q)*(.45+.55*np.minimum(1,u*4)),BZ+X[:,1]+.015*np.sin(q*20)],1) for q in y],1).reshape(-1,3))
        o=K.mesh(nm+'tail',fr[0],[(j*w+k,j*w+k+1,(j+1)*w+k+1,(j+1)*w+k) for j in range(n-1) for k in range(w-1)],m); K.anim(o,fr)
def faces(G,shot): watch(G,150,True)
if __name__=='__main__':
    print('wet-bulb %.1f C'%TW,'top of scale',round(zt(30),2),'bottom',round(zt(6),2))
    for f in range(0,290,30): print(f,'dry %.1f wet %.1f'%SO[f+39])
