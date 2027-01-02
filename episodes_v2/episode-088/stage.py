"""Ep 88: a big gear with 40 teeth turns a small one with 10. Teeth pass one for one, so the small one goes round four times for each turn of the big one. Involute teeth, so they roll on each other without gaps. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; N=401; M=.09; N1,N2=40,10; R1,R2=M*N1/2,M*N2/2; AL=math.radians(28); C1=(-.55,2.22); C2=(C1[0]+R1+R2,C1[1]); T0,PER=141,120      # tooth size (module), teeth, rolling radii, pressure angle, gear centers (x,z); start, frames per turn of the big gear
big=lambda f: 2*math.pi/PER*(max(0,f-T0)-12*(1-math.exp(-max(0,f-T0)/12)))
small=lambda f: -big(f)*N1/N2
inv=lambda a: math.tan(a)-a
def outline(n,play=.012):      # one gear's outline: involute flanks above the base circle, radial below
    rp=M*n/2; rb=rp*math.cos(AL); ra=rp+M; rf=rp-1.25*M; hp=math.pi/(2*n)-play*M/rp*5; P=[]
    half=lambda r: hp+inv(AL)-(inv(math.acos(rb/r)) if r>rb else 0)
    rr=[max(rb,rf)+(ra-max(rb,rf))*t for t in np.linspace(0,1,9)]
    for i in range(n):
        c=2*math.pi*i/n; L=[(rf,-half(rb)*1.05)] if rf<rb else [(rf,-half(rf)*1.08)]
        L+=[(r,-half(r)) for r in rr]; L+=[(ra,0.)]; L+=[(r,half(r)) for r in rr[::-1]]; L+=[(rf,-L[0][1])]; P+=[(r,c+a) for r,a in L]+[(rf,c+math.pi/n)]
    return P
def overlap(f):      # do the solid parts of the two gears ever cut into each other? largest depth
    def pts(n,c,a0): return np.array([(c[0]+r*math.cos(a+a0),c[1]+r*math.sin(a+a0)) for r,a in outline(n)])
    def inside(P,Q):
        a,b=P,np.roll(P,-1,0); x,y=Q[:,0][:,None],Q[:,1][:,None]; c=((a[:,1]>y)!=(b[:,1]>y))&(x<(b[:,0]-a[:,0])*(y-a[:,1])/(b[:,1]-a[:,1]+1e-15)+a[:,0]); return (c.sum(1)%2==1).sum()
    A=pts(N1,C1,-big(f)); B=pts(N2,C2,math.pi/N2-small(f)); return int(inside(A,B)+inside(B,A))
who=dict(Bob=('ep005:K',(-1.95,-1.9,0,-50),0),Luna=('ep009:U',(2.05,-1.9,0,-145),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.2),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); st=K.mat('steel',(.66,.67,.70),rough=.2,metal=1); wx=K.wood('dstand',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); wd=K.wood('post',(.20,.10,.045),(.40,.22,.10),axis=2,rough=.45); rd=K.mat('red',(.75,.03,.02),rough=.25,coat=.5)
    K.box('foot',(4.6,1.2,.16),(.35,.45,.08),wx,.03); y0,y1=-.13,.13
    for n,x,w in(('p1',C1[0],.42),('p2',C2[0],.34)): K.box(n,(w,.22,C1[1]+.05),(x,.52,(C1[1]+.05)/2+.14),wd,.03)
    ry=(math.pi/2,0,0); gears=[]
    for n,nm,m,c,off,ri in((N1,'big',br,C1,0.,R1-.36),(N2,'small',st,C2,math.pi/N2,.12)):
        P=outline(n); k=len(P); V=[]; b=.014
        for y,s in((y0,1),(y0+b,0),(y1-b,0),(y1,1)): V+=[((r-b*s)*math.cos(a+off),y,(r-b*s)*math.sin(a+off)) for r,a in P]
        for y in(y0,y1): V+=[(ri*math.cos(a+off),y,ri*math.sin(a+off)) for r,a in P]
        q=lambda a,b_,s: [((a*k+i,a*k+(i+1)%k,b_*k+(i+1)%k,b_*k+i) if s else (b_*k+i,b_*k+(i+1)%k,a*k+(i+1)%k,a*k+i)) for i in range(k)]
        o=K.mesh('gear'+nm,V,q(0,1,0)+q(1,2,0)+q(2,3,0)+q(4,0,0)+q(3,5,0)+q(5,4,0),m,False); gears.append((o,c,nm)); hb=K.cyl('hub'+nm,.26 if n==N1 else .125,.40 if n==N1 else .5,(0,0,0),m if n==N1 else br,ry,.02); gears.append((hb,c,nm)); ax=K.cyl('axle'+nm,.07,1.15,(c[0],.12,c[1]),st,ry,.015)
    for i in range(5):
        a=math.pi*2*i/5; o=K.box(f'spoke{i}',(R1-.36-.2+.06,.14,.20),(0,0,0),br,.03); [setattr(v,'co',v.co+K.V(((R1-.36+.2)/2,0,0))) for v in o.data.vertices]; gears.append((o,C1,('big',-a)))
    for nm,c,L in(('big',C1,1.38),('small',C2,.62)):      # a red ball on an arm in front of each gear, to count the turns
        a=K.box('arm'+nm,(L,.05,.085),(0,0,0),st,.012); [setattr(v,'co',v.co+K.V((L/2,-.30,0))) for v in a.data.vertices]; b=K.lathe('ball'+nm,[(0,-.115)]+[(.115*math.cos(t),.115*math.sin(t)) for t in np.linspace(-1.4,1.4,20)]+[(0,.115)],rd,(0,0,0),40); [setattr(v,'co',v.co+K.V((L,-.32,0))) for v in b.data.vertices]; gears+=[(a,c,(nm,-math.pi/2)),(b,c,(nm,-math.pi/2))]
    for o,c,nm in gears:
        off=0.
        if isinstance(nm,tuple): nm,off=nm
        base=o.rotation_euler.copy(); hub=o.name.startswith('hub'); o.location=(c[0],0,c[1])
        for f in TT:
            t=big(f) if nm=='big' else small(f)
            if hub: continue
            o.rotation_euler=(0,t+off,0); o.keyframe_insert('rotation_euler',frame=f)
def faces(G,shot): watch(G,T0+4,True)
if __name__=='__main__': print('points inside the other gear over one tooth:',[overlap(f) for f in range(101,301,7)],'turns',round(big(401)/6.283,2),round(small(401)/6.283,2))
