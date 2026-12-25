"""Ep 62: a hot can full of steam is put upside down into cold water. The steam turns back to water, almost nothing is left inside to push back, and the air outside crushes the can. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); sys.path.insert(0,'episodes_v2/episode-062'); from props import Kit,watch,glassware,liquid; import crush
BOOKS=[]; DESK_Z=0.; TOP=0.; N=240; FLR=.14; RG,HG=1.95,.95; LW=.50; Z0=FLR+.02; F1,F2,FC=30,42,62      # touches the floor of the dish, holder opens, crush begins
who=dict(Bob=('ep005:K',(-2.85,-1.35,0,-50),0),Luna=('ep009:U',(2.95,-1.35,0,-145),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn)); e_=lambda u:(lambda u:u*u*(3-2*u))(min(1,max(0,u)))
left=lambda f:1-.58*e_((f-FC)/20)      # share of the can the steam still fills: it condenses in about a tenth of a second (shown slowly)
def sim():
    p=os.environ.get('MB_V2_WORK','/tmp')+'/v4/ep062/can.npy'
    if not os.path.exists(p): np.save(p,crush.run(range(FC-4,FC+46),left).astype(np.float32))
    return np.load(p)
drop=lambda f:2.6*(1-e_((f+6)/(F1+6)))
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); S=sim(); NA,NZ=crush.NA,crush.NZ
    rip=lambda f,r,q:sum(a*math.exp(-max(0,f-t)/22)*math.sin(6*r-.5*(f-t))*min(1,(f-t)/4) for t,a in((F1-6,.016),(FC+4,.030)) if f>t)
    glassware(K,'dish',(0,0,0),RG,HG); liquid(K,'water',(0,0,0),RG,HG,lambda f:LW-.05*e_((f-FC)/24)+.03*e_((f-F1+14)/14),K.mat('water',(.72,.90,.97),rough=0,trans=1,ior=1.333),wave=rip)
    al=K.mat('alu',(.80,.80,.82),rough=.24,metal=1); pt=K.mat('paint',(.04,.22,.62),rough=.22,metal=.75,coat=.6); fr=[]
    def full(X):      # the end that is now on top, with its hollow
        r=X[-1]; c=r.mean(0); n=np.cross(r[NA//4]-c,r[NA//2]-c); n/=np.linalg.norm(n); n*=np.sign(n[2]) or 1; L=[X.reshape(-1,3)]
        for s,d in((.93,.035),(.86,.0),(.80,-.07),(.55,-.17),(.25,-.215),(.01,-.225)): L.append(c+(r-c)*s+n*d)
        return np.concatenate(L)
    for f in TT: X=S[min(max(0,f-(FC-4)),len(S)-1)].astype(float)+[0,0,Z0+drop(f)]; fr.append(full(X))
    R_=NZ+6; F=[(i*NA+j,i*NA+(j+1)%NA,(i+1)*NA+(j+1)%NA,(i+1)*NA+j) for i in range(R_-1) for j in range(NA)]; o=K.mesh('can',fr[0],F,al); o.data.materials.append(pt); idx=[1 if 3<=i<NZ-4 else 0 for i in range(R_-1) for j in range(NA)]; o.data.polygons.foreach_set('material_index',idx); K.anim(o,fr); m=o.modifiers.new('ss','SUBSURF'); m.levels=0; m.render_levels=1
    # holder: two pads on a fork that slides down a beam
    st=K.mat('steel',(.72,.72,.74),rough=.22,metal=1); rb=K.mat('pad',(.10,.10,.11),rough=.7); zt=lambda f:Z0+drop(f)+3.4*e_((f-F2-2)/22); op=lambda f:.34*e_((f-F2+8)/9); parts=[]
    for s in(-1,1): parts+=[(K.box('pad%d'%(s>0),(.10,.55,.34),(0,0,0),rb,.03),s*.87,2.35,s),(K.box('arm%d'%(s>0),(.07,.24,1.55),(0,0,0),st,.02),s*.955,3.10,s)]
    parts+=[(K.box('fork',(2.75,.26,.10),(0,0,0),st,.02),0,3.86,0),(K.cyl('rod',.07,4.6,(0,0,0),st),0,6.1,0)]
    for q,x,z,s in parts:
        for f in TT: q.location=(x+s*op(f),0,z+zt(f)); q.keyframe_insert('location',frame=f)
    wd=K.wood('postw',(.45,.27,.13),(.70,.48,.27),axis=2,rough=.5); wx=K.wood('beamw',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); zb=7.6
    for y in(-.18,.18): K.box('beam%d'%(y>0),(5.4,.22,.28),(1.3,y,zb),wx,.02)
    K.box('post',(.32,.58,zb+.14),(3.85,.0,(zb+.14)/2),wd,.02); K.box('foot',(1.3,2.0,.16),(3.85,.2,.08),wx,.03)
def faces(G,shot): watch(G,FC+4,True)
if __name__=='__main__':
    S=sim(); print(S.shape,'space inside',[round(crush.vol(S[i])/crush.vol(S[0]),2) for i in range(0,50,7)]); r=np.hypot(S[...,0],S[...,1]); print('widest',r.max().round(2),'low z',S[...,2].min().round(3))
