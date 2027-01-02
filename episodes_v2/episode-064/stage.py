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
    # frost: fern-shaped crystals on the wall. The mesh stands still; every point knows the frame in which the solved layer has grown up to it, and stays invisible until then
    LL=np.array([s(f)[1] for f in range(1,N+1)]); Le=np.maximum(LL[-1],1e-12); wall=lambda z:R+np.where((z>.5)&(z<2.6),.012*np.cos((z-.5)/.115*math.pi),0.)
    def born(z,q):      # frame in which the layer at height z reaches the share q of its last thickness
        c=np.clip(np.interp(z,hz,np.arange(NZ)).round().astype(int),0,NZ-1); g=np.maximum.accumulate(LL[:,c]/Le[c],0); return np.where(Le[c]<2e-5,999.,(g<np.clip(q,.004,1.)).sum(0)+1.)
    def show(m_,grain):      # material that appears when the frame number passes the attribute "born" (plus a fine random delay)
        nt_=m_.node_tree; nn=nt_.nodes; ou=next(x for x in nn if x.type=='OUTPUT_MATERIAL'); src=ou.inputs[0].links[0].from_socket; at_=nn.new('ShaderNodeAttribute'); at_.attribute_name='born'; v=nn.new('ShaderNodeValue'); tr=nn.new('ShaderNodeBsdfTransparent'); mx=nn.new('ShaderNodeMixShader'); add=nn.new('ShaderNodeMath'); add.operation='ADD'; cmp_=nn.new('ShaderNodeMath'); cmp_.operation='GREATER_THAN'
        if grain: tc=nn.new('ShaderNodeTexCoord'); no=nn.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=34.; no.inputs['Detail'].default_value=6.; no.inputs['Roughness'].default_value=.72; mr=nn.new('ShaderNodeMapRange'); mr.inputs[1].default_value=.36; mr.inputs[2].default_value=.60; mr.inputs[3].default_value=0.; mr.inputs[4].default_value=grain; mr.clamp=False; nt_.links.new(tc.outputs['Object'],no.inputs['Vector']); nt_.links.new(no.outputs[0],mr.inputs[0]); nt_.links.new(mr.outputs[0],add.inputs[1])
        else: add.inputs[1].default_value=0.
        nt_.links.new(at_.outputs['Fac'],add.inputs[0]); nt_.links.new(v.outputs[0],cmp_.inputs[0]); nt_.links.new(add.outputs[0],cmp_.inputs[1]); nt_.links.new(cmp_.outputs[0],mx.inputs[0]); nt_.links.new(tr.outputs[0],mx.inputs[1]); nt_.links.new(src,mx.inputs[2]); nt_.links.new(mx.outputs[0],ou.inputs[0])
        for f in(K.F0,N+5): v.outputs[0].default_value=f; v.outputs[0].keyframe_insert('default_value',frame=f)
        for fc in nt_.animation_data.action.layers[0].strips[0].channelbags[0].fcurves:
            for kp in fc.keyframe_points: kp.interpolation='LINEAR'
    def attr(o,b): a_=o.data.attributes.new('born','FLOAT','POINT'); a_.data.foreach_set('value',np.asarray(b,np.float32))
    fm=K.mat('frost',(.93,.96,1.),rough=.42,sss=.35,sssr=(.03,.035,.04),coat=.25); show(fm,0.)
    m=26000; z=.10+rn.uniform(0,1,m)*(H-.22); a=rn.uniform(-math.pi*1.12,math.pi*.12,m); lk=np.clip(rn.lognormal(-.15,.42,m),.3,2.2); ln=np.interp(z,hz,LL[-1])/.04*2.6*lk; ok=ln>.012; z,a,lk,ln=z[ok],a[ok],lk[ok],np.minimum(ln[ok],.15); m=len(z)
    er=np.stack([np.cos(a),np.sin(a),0*a],1); et=np.stack([-np.sin(a),np.cos(a),0*a],1); ez=np.array([0,0,1.]); dr=rn.uniform(0,6.283,m); lean=np.radians(rn.uniform(18,62,m))[:,None]; flat=et*np.cos(dr)[:,None]+ez*np.sin(dr)[:,None]; d=flat*np.cos(lean)+er*np.sin(lean); sd=np.cross(d,er); sd/=np.linalg.norm(sd,axis=1)[:,None]; b0=er*(wall(z)-.003)[:,None]+ez*z[:,None]
    V=[];B=[]; nb=6; sh=[(0,0,.0),(0,1,0)]      # stem: a thin kite; then six pairs of side needles, longest in the middle
    def tri(p0,p1,w0,q0,q1):      # needle from p0 to p1 (each: share along the stem, share sideways), as a thin quad
        P0=b0+d*(ln*p0[0])[:,None]+sd*(ln*p0[1])[:,None]; P1=b0+d*(ln*p1[0])[:,None]+sd*(ln*p1[1])[:,None]; e=P1-P0; e/=np.linalg.norm(e,axis=1)[:,None]+1e-9; nn_=np.cross(d,sd); u=np.cross(e,nn_)*(ln*w0)[:,None]; V.append(np.stack([P0-u,P0+u,P1+u*.25,P1-u*.25],1)); B.append(np.stack([born(z,q0*np.ones(m))]*2+[born(z,q1*np.ones(m))]*2,1))
    tri((0,0),(1,0),.030,.0,1.)
    for i in range(nb):
        q=.12+.75*i/(nb-1); L_=.40*math.sin(math.pi*(.18+.72*(1-q)))*(1-q*.45)
        for sg in(-1,1): tri((q,0),(q+L_*.62,sg*L_*.78),.026,q,min(1,q+.22))
    V=np.stack(V,1).reshape(-1,3); B=np.stack(B,1).reshape(-1); o=K.mesh('frost',V,[(4*i,4*i+1,4*i+2,4*i+3) for i in range(len(V)//4)],fm,False); attr(o,B); o.visible_shadow=False
    # the first thin coat: fine white grains that follow the ribs and close up
    f2=K.mat('rimem',(.90,.93,.97),rough=.7,sss=.2,sssr=(.03,.03,.03),bump=(70.,.5)); show(f2,70.); na=200; an=np.linspace(0,2*np.pi,na,endpoint=False); zz=np.linspace(.09,H-.14,260); rr=wall(zz)+.0035; o=K.mesh('rime',np.stack([rr[:,None]*np.cos(an),rr[:,None]*np.sin(an),np.repeat(zz[:,None],na,1)],2).reshape(-1,3),[(i*na+j,i*na+(j+1)%na,(i+1)*na+(j+1)%na,(i+1)*na+j) for i in range(259) for j in range(na)],f2); attr(o,np.repeat(born(zz,.05*np.ones(260)),na)); o.visible_shadow=False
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
