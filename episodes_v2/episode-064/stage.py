"""Ep 64: a tin can with crushed ice and salt. Its wall gets far colder than freezing, and water vapour from the air settles on it straight as ice: frost. Above the ice line there is only dew. Units: 1 = 4 cm; z 0 = desk. LAPSE: one second on screen is four minutes of life, until frame REAL; after that real time."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,watch
BOOKS=[]; DESK_Z=0.; TOP=0.; N=300; R,H=1.05,3.1; ZI=2.15; LAPSE=240.; REAL=176; NZ=62
who=dict(Bob=('ep005:K',(-1.95,-1.40,0,-50),0),Luna=('ep009:U',(2.05,-1.40,0,-145),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def solve():
    """wall temperature by height (steel 0.2 mm; ice and salt inside up to ZI) and the thickness of frost or dew that the damp room air (22 C, 60 %) leaves on it"""
    z=(np.arange(NZ)+.5)/NZ*H*.04; dz=z[1]-z[0]; T=np.full(NZ,22.); L=np.zeros(NZ); W=np.zeros(NZ); rc=7800*460*2e-4; dt=.02; O=[]; ins=z<ZI*.04; ei=lambda T:611.2*np.exp(np.where(T<0,22.46*T/(272.6+T),17.62*T/(243.1+T))); ea=.6*float(ei(np.array(22.)))
    for f in range(-39,N+6):
        O.append((T.copy(),L.copy(),W.copy()))
        if f<2: continue
        for _ in range(max(2,int((LAPSE/30 if f<REAL else 1/30)/dt))):
            Tb=-15+9*math.exp(-(f-2)/12); q=np.zeros(NZ); q[1:]+=50*2e-4*(T[:-1]-T[1:])/dz**2; q[:-1]+=50*2e-4*(T[1:]-T[:-1])/dz**2
            Rf=L/.12; Ts=(T/np.maximum(Rf,1e-6)+9*22)/(1/np.maximum(Rf,1e-6)+9); m=.0068*(ea-ei(Ts))/(461*295)*1.; m=np.maximum(m,np.where(W+L>1e-9,-1,0)*1e-7)      # kg per m2 per s
            q+=9*(22-Ts)+m*2.8e6+np.where(ins,180*(Tb-T),0); T=T+q/rc*dt; cold=Ts<-.5; L=np.maximum(L+np.where(cold,m,0)*dt/90.,0); W=np.maximum(W+np.where(cold,0,m)*dt/1000.,0)      # young frost: 90 kg per m3
    return O
SO=solve()
def set_(G):
    K=Kit(G); K.park(); bpy=K.bpy; TT=range(K.F0,K.F0+K.T); s=lambda f:SO[min(max(0,f+39),len(SO)-1)]; rn=np.random.default_rng(6); hz=(np.arange(NZ)+.5)/NZ*H
    tin=K.mat('tin',(.66,.67,.69),rough=.27,metal=1); P=[(0,.05),(R-.12,.05),(R-.03,.0),(R+.02,.02),(R+.02,.07),(R,.10)]+[(R+.012*math.cos((z-.5)/.115*math.pi) if .5<z<2.6 else R,z) for z in np.linspace(.16,H-.12,150)]+[(R+.02,H-.06),(R+.03,H-.02),(R+.01,H),(R-.02,H-.02),(R-.03,H-.08),(R-.03,.10),(0,.10)]; K.lathe('can',P,tin,(0,0,0),144)
    # crushed ice inside
    ic=K.mat('crushed',(.93,.97,1.),rough=.12,trans=.8,ior=1.31); V=[];F=[]
    for i in range(210):
        r=.86*math.sqrt(rn.uniform()); a=rn.uniform(0,6.283); q=rn.normal(size=(8,3)); q/=np.linalg.norm(q,axis=1)[:,None]; q*=rn.uniform(.08,.16); n=len(V); V+=[tuple(p) for p in q+[r*math.cos(a),r*math.sin(a),ZI+.10+rn.uniform(-.12,.16)*(1-r*.5)]]; 
        from mathutils.geometry import convex_hull_2d
        import bmesh; bm=bmesh.new(); vs=[bm.verts.new(p) for p in q]; bmesh.ops.convex_hull(bm,input=vs); bm.verts.index_update(); F+=[tuple(n+v.index for v in fc.verts) for fc in bm.faces]; bm.free()
    K.mesh('crushedice',V,F,ic,False)
    # frost: feathers of ice that stand on the wall, each as long as the solved layer times its own luck
    fm=K.mat('frost',(.95,.97,1.),rough=.5,sss=.5,sssr=(.10,.10,.10),coat=.3); m=15000; u=rn.uniform(0,1,m); z=.09+u*(H-.2); a=rn.uniform(0,2*math.pi,m); lk=np.clip(rn.lognormal(-.10,.45,m),.25,2.6); t1=rn.normal(size=(m,2))*.42; w=rn.uniform(.007,.015,m); er=np.stack([np.cos(a),np.sin(a),0*a],1); et=np.stack([-np.sin(a),np.cos(a),0*a],1); ez=np.array([0,0,1.]); d=er+et*t1[:,:1]+ez*t1[:,1:]; d/=np.linalg.norm(d,axis=1)[:,None]; sd=np.cross(d,rn.normal(size=(m,3))); sd/=np.linalg.norm(sd,axis=1)[:,None]; b0=er*(R-.012)+ez*z[:,None]; fr=[]
    for f in TT:
        T,L,W=s(f); l=np.interp(z,hz,L)/.04*lk*np.clip((np.interp(z,hz,L)/2.5e-5-rn.uniform(0,.0))*1.,0,1); k=np.minimum(1,l/.02)[:,None]; w_=(w*np.minimum(1,.35+l/.05))[:,None]*k; e=(l[:,None]*1.35+.012*k); fr.append(np.stack([b0-sd*w_*.6,b0+sd*w_*.6,b0+d*e*.55+sd*w_*1.25,b0+d*e,b0+d*e*.55-sd*w_*1.25],1).reshape(-1,3)-np.where(k<.02,.06,0).repeat(5,0)*np.repeat(er,5,0))
    o=K.mesh('frost',fr[0],[(5*i,5*i+1,5*i+2,5*i+3,5*i+4) for i in range(m)],fm,False); K.anim(o,fr); o.visible_shadow=False
    # the skin of ice under the feathers: a white coat that thickens
    na=144; an=np.linspace(0,2*np.pi,na,endpoint=False); zz=np.linspace(.09,H-.14,90); nz=rn.normal(size=(90,na)); nz=(nz+np.roll(nz,1,1)+np.roll(nz,-1,1)+np.roll(nz,1,0)+np.roll(nz,-1,0))/2.2; fr=[]
    for f in TT: T,L,W=s(f); l=np.interp(zz,hz,L)[:,None]/.04; r=R-.030+np.minimum(1,l/.012)*.024+l*.34*(1+.35*nz)+.010*nz*np.minimum(1,l/.02); fr.append(np.stack([r*np.cos(an),r*np.sin(an),np.repeat(zz[:,None],na,1)],2).reshape(-1,3))
    o=K.mesh('rime',fr[0],[(i*na+j,i*na+(j+1)%na,(i+1)*na+(j+1)%na,(i+1)*na+j) for i in range(89) for j in range(na)],fm); K.anim(o,fr); o.visible_shadow=False
    # dew above
    q=K.lathe('b',[(0,-1)]+[(math.cos(t),math.sin(t)) for t in np.linspace(-1.3,1.3,7)]+[(0,1)],None,(0,0,-9),12); U=np.array([v.co[:] for v in q.data.vertices]); F0=[tuple(p.vertices) for p in q.data.polygons]; bpy.data.objects.remove(q); n=1500; zd=rn.uniform(1.6,H-.12,n); ad=rn.uniform(0,6.283,n); rd=np.clip(rn.lognormal(-3.75,.38,n),.010,.055); fr=[]
    for f in TT:
        T,L,W=s(f); g=np.clip(np.interp(zd,hz,W)/3.0e-5,0,1)**.33*np.clip(1-np.interp(zd,hz,L)/2e-5,0,1); c=np.stack([(R-.004)*np.cos(ad),(R-.004)*np.sin(ad),zd],1)-np.stack([np.cos(ad),np.sin(ad),0*ad],1)*np.where(g<.03,.05,0)[:,None]; fr.append((U[None]*(rd*np.maximum(g,.02))[:,None,None]*[.9,.9,1.05]+c[:,None]).reshape(-1,3))
    o=K.mesh('dew',fr[0],[tuple(v+len(U)*j for v in p) for j in range(n) for p in F0],K.mat('dewm',(.95,.98,1.),rough=0,trans=1,ior=1.333)); K.anim(o,fr); o.visible_shadow=False
    # a heap of salt and a spoon-sized scoop beside the can
    sa=K.mat('salt',(.94,.94,.94),rough=.6); K.lathe('saltheap',[(.46,0)]+[(x,.26*math.exp(-(x/.22)**2)) for x in np.linspace(.44,.001,24)],sa,(1.55,-2.05,0),64); C=np.array([(x,y,w) for x in(-1,1) for y in(-1,1) for w in(-1,1)])*.011; FB=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]; V=[]; n=900; r=.62*np.sqrt(rn.uniform(0,1,n)); a=rn.uniform(0,6.283,n)
    for i in range(n): t=rn.uniform(0,3); c,s_=math.cos(t),math.sin(t); V.append(np.c_[C[:,0]*c-C[:,1]*s_,C[:,0]*s_+C[:,1]*c,C[:,2]]+[1.55+r[i]*math.cos(a[i]),-2.05+r[i]*math.sin(a[i]),.26*math.exp(-(r[i]/.22)**2)+.008])
    K.mesh('saltgrains',np.concatenate(V),[tuple(v+8*i for v in f) for i in range(n) for f in FB],sa,False)
def faces(G,shot): watch(G,190,True)
if __name__=='__main__':
    for f in(0,10,30,60,100,150,220,299): T,L,W=SO[f+39]; print(f,'wall C',T[[5,25,40,46,55]].round(1),'frost mm',(L[[5,25,40,46,55]]*1e3).round(2),'dew um',(W[[5,40,46,55]]*1e6).round(0))
