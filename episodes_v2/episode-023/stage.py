"""Ep 23: a folded kitchen-paper strip carries blue water from a full glass over the rim into an empty one. Time lapse. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); import props; from props import Kit,smooth as sm,strip,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; XG=1.17; RG=.80; HG=2.35; L0=1.78
who=dict(Bob=('ep005:K',(2.75,-.75,0,150),0),Luna=('ep009:U',(-2.65,-.75,0,20),0)); bn=((-1.2,-6.,3.4),(0,-.2,1.3),300)
SHOTS=dict(H=dict(N=130,who=['Bob','Luna'],cast=who,bounce=bn),T=dict(N=150,who=['Bob','Luna'],cast=who,bounce=bn),E=dict(N=108,who=['Bob','Luna'],cast=who,bounce=bn))
moved=lambda s,f:0. if s=='H' else (L0/2*.985 if s=='E' else .80*sm(62,190,f)*1.0)      # level change
front=lambda s,f:.30 if s=='H' else (1. if s=='E' else .30+.70*min(1,max(0,(f-4)/70))**.62)      # wet share of the strip: fast at first, slower later
def set_(G):
    K=Kit(G); bpy=K.bpy; shot=G['shot']; K.park(); gl=K.mat('glass',(.97,.99,.985),rough=0,trans=1,ior=1.47); wt=K.mat('bluewater',(.16,.50,.93),rough=0,trans=1,ior=1.333)
    for sg in(-1,1):
        o=K.lathe(f'glass{sg}',tight([(0,.0),(RG-.05,0),(RG,.05),(RG+.03,HG-.02),(RG+.015,HG),(RG-.015,HG-.01),(RG-.045,.20),(RG-.09,.15),(0,.14)]),gl); o.visible_shadow=False; o.location=(sg*XG,0,0)
        lv=lambda f,sg=sg:(L0-moved(shot,f)) if sg<0 else moved(shot,f); m=72; a=np.linspace(0,2*np.pi,m,endpoint=False); rw=lambda z:RG-.047+.030*(z-.2)/2.15+.004; fr=[]
        for f in range(K.F0,K.F0+K.T):
            h=.135+max(.004,lv(f)); zs=[.135,.155,.21]+list(np.linspace(.24,1,8)*(h-.0) if h>.35 else np.linspace(.212,max(.214,h),8)); zs=[min(z,h) for z in zs]; rs=[RG-.088,RG-.075,rw(.21)]+[rw(z)+(.0) for z in zs[3:]]; pr=[(0,.135)]+list(zip(rs,zs))+[(rw(h)-.05,h-.022),(0,h-.024)]; fr.append(np.array([(r*math.cos(q)+sg*XG,r*math.sin(q),z if lv(f)>.004 else z-9) for r,z in pr for q in a]))
        k=len(fr[0])//m; F=[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(k-1) for j in range(m)]; w=K.mesh(f'water{sg}',fr[0],F,wt); w.visible_shadow=False; K.anim(w,fr)
    # strip: down in the left water, up along the wall, over both rims, down into the right glass
    P=np.array([(-1.42,.22),(-1.15,.70),(-.78,1.45),(-.47,2.10),(-.34,2.42),(-.17,2.56),(0,2.60),(.17,2.56),(.34,2.42),(.47,2.10),(.74,1.45),(1.02,.80),(1.18,.42)]); t=np.linspace(0,1,len(P)); u=np.linspace(0,1,150); from numpy.polynomial import polynomial
    d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; d/=d[-1]; X_=np.interp(u,d,P[:,0]); Z_=np.interp(u,d,P[:,1]); ker=np.hanning(15); ker/=ker.sum(); sf=lambda v:np.convolve(np.pad(v,7,mode='reflect',reflect_type='odd'),ker,'valid'); X_,Z_=sf(X_),sf(Z_); C=np.stack([X_,.015*np.sin(u*9),Z_],1)
    m_,tr,p=K.nt('paper'); n=tr.nodes.new; k=tr.links.new; at=n('ShaderNodeAttribute'); at.attribute_name='s'; no=n('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=7; tc=n('ShaderNodeTexCoord'); k(tc.outputs['Object'],no.inputs['Vector']); ad=n('ShaderNodeMath'); ad.operation='MULTIPLY_ADD'; k(no.outputs[0],ad.inputs[0]); ad.inputs[1].default_value=.05; k(at.outputs['Fac'],ad.inputs[2]); fv=n('ShaderNodeValue'); lt=n('ShaderNodeMapRange'); k(ad.outputs[0],lt.inputs[0]); k(fv.outputs[0],lt.inputs[1]); a2=n('ShaderNodeMath'); a2.operation='ADD'; a2.inputs[1].default_value=.035; k(fv.outputs[0],a2.inputs[0]); k(a2.outputs[0],lt.inputs[2]); mx=n('ShaderNodeMix'); mx.data_type='RGBA'; k(lt.outputs[0],mx.inputs[0]); ci=[q for q in mx.inputs if q.type=='RGBA']; ci[0].default_value=(.10,.34,.70,1); ci[1].default_value=(.86,.85,.81,1); k([q for q in mx.outputs if q.type=='RGBA'][0],p.inputs['Base Color']); r2=n('ShaderNodeMapRange'); r2.inputs[3].default_value=.22; r2.inputs[4].default_value=.92; k(lt.outputs[0],r2.inputs[0]); k(r2.outputs[0],p.inputs['Roughness'])
    vo=n('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value=16; k(tc.outputs['Object'],vo.inputs['Vector']); b=n('ShaderNodeBump'); b.inputs['Strength'].default_value=.45; b.inputs['Distance'].default_value=.02; k(vo.outputs[0],b.inputs['Height']); k(b.outputs[0],p.inputs['Normal'])
    for i in range(K.T): f=K.F0+i; fv.outputs[0].default_value=front(shot,f)*1.09-.01; fv.outputs[0].keyframe_insert('default_value',frame=f)
    for q,(dy,w) in enumerate(((-.0,.62),)):
        o=strip(K,'paper',C,np.full(150,w),np.full(150,.055),m_,(0,1.,0) if 0 else (0,0,1.),12,.35) if 0 else None
    T_=np.gradient(C,axis=0); T_/=np.linalg.norm(T_,axis=1)[:,None]; N_=np.stack([-T_[:,2],0*u,T_[:,0]],1); V=[]; ny=14
    for lay in(0,1):
        for i in range(150):
            for j in range(ny): y=(j/(ny-1)-.5)*.66; V.append(C[i]+[0,y+.01*math.sin(i*.35),0]+N_[i]*((.034 if lay==0 else -.034)+.008*math.sin(j*2.1+i*.25)))
    w=150*ny; F=[(i*ny+j,(i+1)*ny+j,(i+1)*ny+j+1,i*ny+j+1) for i in range(149) for j in range(ny-1)]; F=F+[tuple(w+q for q in f)[::-1] for f in F]
    for i in range(149): F+=[(i*ny,w+i*ny,w+(i+1)*ny,(i+1)*ny),(i*ny+ny-1,(i+1)*ny+ny-1,w+(i+1)*ny+ny-1,w+i*ny+ny-1)]
    for i in(0,149): F+=[(i*ny+j,i*ny+j+1,w+i*ny+j+1,w+i*ny+j) for j in range(ny-1)]
    o=K.mesh('paper',np.array(V),F,m_); s=o.data.attributes.new('s','FLOAT','POINT'); s.data.foreach_set('value',np.tile(np.repeat(u,ny),2).astype('f4'))
def faces(G,shot):
    face,eyes,blink=G['face'],G['eyes'],G['blink']; w=lambda *a:list(a); e=shot!='H'
    face('Bob',dict(browInnerUp=w((1,.3),(50,.8),(108,.5)),eyeWide=w((1,.1),(50,.5),(108,.3)),jawOpen=w((1,.02),(50,.15 if e else .05),(100,.05)),mouthSmile=w((1,.2),(70,.4),(108,.8)),eyeBlink=blink([22,74,108])))
    face('Luna',dict(browInnerUp=w((1,.2),(46,.5),(108,.3)),eyeWide=w((1,.1),(46,.3),(90,.2)),mouthSmile=w((1,.3),(50,.5),(100,.9)),eyeBlink=blink([12,62,98])))
