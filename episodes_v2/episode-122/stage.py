"""Ep 122: a tippe top. A ball with a low centre of mass and a stem: rubbing at the off-centre contact tips it over until it spins on its stem. Units: 1 = 4 cm; z 0 = desk."""
import sys,os,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,curve
BOOKS=[]; DESK_Z=0.; TOP=0.; N=490; REL=106; Z0=.16; R=.86; ST=1.45*R; RS=.22*R; A=.20*R      # board top, ball, stem tip (distance, radius), how far the centre of mass sits below the middle
# tilt: simulated with dry friction (45 turns a second, friction 0.6) up to the moment the stem touches; after that eased up to standing
TS=[0,16,34,52,70,88,106,124,142,160,178,196,214,232,252]; TH=[2,3,6,13,21,30,41,53,66,79,93,107,121.5,146,171]
TC=math.degrees(math.acos(-(R-RS)/ST))
def th(f):
    d=f-REL-14
    if d<=0: return math.radians(1.5+.5*math.sin(.12*f))
    if d>=252: return math.radians(171+6.5*(1-math.exp(-(d-252)/16)))
    i=max(j for j in range(len(TS)) if TS[j]<=d); i=min(i,len(TS)-2); m=[0]+[(TH[j+1]-TH[j-1])/(TS[j+1]-TS[j-1]) for j in range(1,len(TS)-1)]+[.40]; h=TS[i+1]-TS[i]; u=(d-TS[i])/h; return math.radians((2*u**3-3*u*u+1)*TH[i]+(u**3-2*u*u+u)*h*m[i]+(3*u*u-2*u**3)*TH[i+1]+(u**3-u*u)*h*m[i+1])
PH=[]; _p=0.
for _f in range(N+80):      # turning about the upright axis: whole top; it loses speed as it lifts itself
    PH.append(_p); _q=math.degrees(th(_f)); _p+=math.radians(35)*sm(REL,REL+14,_f)*(1-.24*(1-math.cos(th(_f)))/2)*(1-.12*sm(REL+20,N,_f))
def pose(f):
    f=int(f); t=th(f); p=PH[f]; n=np.array((math.sin(t)*math.cos(p),math.sin(t)*math.sin(p),math.cos(t))); z=max(R,RS-ST*n[2]); w=.16*sm(REL+20,REL+80,f); s=.0
    return n,np.array((A*n[0]+w*math.cos(.045*f),A*n[1]+w*math.sin(.045*f)*.8,Z0+z)),t,p
who=dict(Bob=('ep005:K',(-2.45,-1.75,0,-30),0),Luna=('ep009:U',(2.45,-1.75,0,-150),0)); bn=((-1.2,-6.4,5.2),(0,-.2,1.6),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G):
    K=Kit(G); K.park(); M=K.M; TT=range(K.F0,K.F0+K.T); wd=K.wood('base',(.36,.20,.09),(.58,.37,.19),axis=0,rough=.5); bl=K.mat('blue',(.03,.16,.62),rough=.18,coat=.8); re=K.mat('red',(.80,.05,.04),rough=.18,coat=.8); ye=K.mat('yellow',(.95,.62,.05),rough=.18,coat=.8); wh=K.mat('white',(.88,.86,.80),rough=.2,coat=.8); cr=K.mat('cream',(.86,.80,.66),rough=.6)
    K.lathe('board',[(0,0),(2.0,0),(2.08,.04),(2.08,.10),(2.02,Z0),(0,Z0)],wd,(0,0,0),128)
    # ball, cut open at the top like the real toy, with the stem in the middle; local z = axis, stem up
    zc=.52*R; rc=math.sqrt(R*R-zc*zc); P=[(R*math.sin(q),-R*math.cos(q)) for q in np.linspace(0,math.pi-math.asin(rc/R),64)]; P+=[(rc-.02,zc+.012),(rc-.06,zc-.01),(rc-.10,zc-.10),(rc*.60,zc-.26),(rc*.38,zc-.30),(.25,zc-.28),(.19,zc-.16)]
    ze=ST-.02; P+=[(.150,zc+.02),(.140,ze-.30),(.150,ze-.14)]+[(RS*math.cos(q),ST+RS*math.sin(q)) for q in np.linspace(-.65,math.pi/2,16)]
    P[0]=(0,-R); P[-1]=(0,ST+RS); o=K.lathe('top',P,bl,(0,0,0),144)
    for m in(re,ye,wh): o.data.materials.append(m)
    for p in o.data.polygons:
        x,y,z=p.center; a=math.atan2(y,x); r=math.hypot(x,y); k=int(((a/(2*math.pi))%1)*6)
        p.material_index=0 if z<-.10*R else 3 if z<-.02*R else (1 if k%2 else 2) if (z<zc-.02 and r>rc*.75) else 3 if z<zc and r>.2 else 1
        if z<-.40*R and k%2==0: p.material_index=3 if -.80*R<z else 0
        if z<-.93*R: p.material_index=2
    def fn(f):
        n,c,t,p=pose(f); q=(M.Rotation(p,4,'Z')@M.Rotation(t,4,'Y')@M.Rotation(-.10*p*0,4,'Z')).to_euler(); return (tuple(c),tuple(q))
    K.key(o,fn,near=True)
    # the starting string: wound on the stem, then pulled away to the right
    hd=K.cyl('handle',.07,.62,(0,0,0),wd,None,.02,32); X0=3.05
    hx=lambda f:X0+7.*sm(REL-4,REL+22,f)**1.6; zs=Z0+R+ST-.24
    K.key(hd,lambda f:((hx(f),-.30,zs-.12 if f<REL-14 else zs-.12+.12*sm(REL-14,REL-5,f)),(0,0,0)))
    K.cyl('hstand',.06,zs-.43,(X0,-.30,(zs-.43)/2),wd,None,.01,24); K.cyl('hfoot',.34,.09,(X0,-.30,.045),wd,None,.02,40)
    nw=70; kk=6; V=[]
    for f in TT:
        n,c,t,p=pose(f); g=sm(REL-4,REL+15,f); w=5*(1-g); s=.05*(1-sm(REL-14,REL-5,f)); vs=[]; c0=c+n*(ST-.24); far=f>REL+14
        for i in range(nw):
            u=i/(nw-1)
            if u<.6: a=-math.pi/2-w*2*math.pi*(1-u/.6); q=np.array((c0[0]+.175*math.cos(a),c0[1]+.175*math.sin(a),c0[2]+.05-.10*u/.6))
            else: v=(u-.6)/.4; q0=np.array((c0[0],c0[1]-.175,c0[2]-.05)); q1=np.array((hx(f)-.07,-.30,zs-.10+.12*sm(REL-14,REL-5,f)*0)); q=q0*(1-v)+q1*v; q[2]-=s*4*v*(1-v)*2
            if far: q=q+np.array((30.,0,0))
            for j in range(kk): b=2*math.pi*j/kk; vs.append(q+.014*np.array((0,math.cos(b),math.sin(b))))
        V.append(vs)
    o=K.mesh('string',V[0],[(i*kk+j,i*kk+(j+1)%kk,(i+1)*kk+(j+1)%kk,(i+1)*kk+j) for i in range(nw-1) for j in range(kk)],cr); K.anim(o,V)
def faces(G,shot): watch(G,REL+150,True)
if __name__=='__main__': print('stem touches at',round(TC,1),'deg'); print([(f,round(math.degrees(th(f)))) for f in range(100,460,15)]); print('step deg',[round(math.degrees(PH[f+1]-PH[f])) for f in (130,250,400)])
