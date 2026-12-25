"""Ep 37: a prism turns in a beam of white light. 28 colours are traced through it with Snell's law; what lands on the white card is where each colour really goes. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); import props; from props import Kit,smooth as sm,watch
BOOKS=[]; DESK_Z=0.; TOP=0.; SIDE=1.15; HP=1.35; YC=2.15; XS=-2.55; BW=.13; ZP=.13; BY=-.24; NL=28; LAM=np.linspace(405,680,NL)
who=dict(Bob=('ep005:K',(1.75,-1.25,0,155),0),Luna=('ep009:U',(2.95,.55,0,-150),0)); bn=((-1.2,-6.4,4.2),(0,-.2,1.2),300)
SHOTS={s:dict(N=n,who=['Bob','Luna'],cast=who,bounce=bn) for s,n in(('H',130),('T',150))}
n_=lambda l:1.7280+.0134/(l/1000)**2      # dense flint glass (SF10-like): 1.810 violet, 1.757 red
ANG=lambda s,f:(0. if s=='H' else math.radians(-27)*(1-sm(8,96,f)))+math.radians(1.2)*math.sin(f*.05)*(s=='H')
def tri(a):
    """prism corners; at a = 0 the beam crosses it evenly (least bending)"""
    R=SIDE/math.sqrt(3); b=math.radians(-90)+a+math.radians(TILT); return [np.array([R*math.cos(b+k*2*math.pi/3),R*math.sin(b+k*2*math.pi/3)]) for k in range(3)]
def refr(d,n,r):
    """2D Snell; n points against d; r = n1/n2; None = reflected inside"""
    c=-d@n; k=1-r*r*(1-c*c); return None if k<0 else r*d+(r*c-math.sqrt(k))*n
def trace(y,l,a):
    P=tri(a); C=sum(P)/3; o,d=np.array([XS,y]),np.array([1.,0.]); path=[o]; ins=False
    for _ in range(2):
        best=None
        for k in range(3):
            p,q=P[k],P[(k+1)%3]; e=q-p; den=d[0]*e[1]-d[1]*e[0]
            if abs(den)<1e-9: continue
            w=p-o; t=(w[0]*e[1]-w[1]*e[0])/den; u=(w[0]*d[1]-w[1]*d[0])/den
            if t>1e-6 and 0<=u<=1 and (best is None or t<best[0]): best=(t,k)
        if best is None: return None
        t,k=best; e=P[(k+1)%3]-P[k]; nn=np.array([e[1],-e[0]])/np.linalg.norm(e); nn=nn if nn@(P[k]-C)>0 else -nn; o=o+t*d; path.append(o); d2=refr(d,nn if not ins else -nn,1/n_(l) if not ins else n_(l))
        if d2 is None: return None
        d=d2; ins=True
    if d[1]<.05: return None
    t=(YC-o[1])/d[1]; h=o+t*d; path.append(h); return path if abs(h[0])<6 else None
def best_tilt():
    """turn that bends green least"""
    global TILT; r=[]
    for q in np.arange(-60,60,.5):
        TILT=q; p=trace(BY,550,0.)
        if p: v=p[3]-p[2]; r.append((math.degrees(math.atan2(v[1],v[0])),q))
    return min(r)
DEV,TILT=(lambda r:(r[0],r[1]))(best_tilt())
def rgb(l):
    g=lambda m,s1,s2:math.exp(-.5*((l-m)/(s1 if l<m else s2))**2); X=1.056*g(599.8,37.9,31)+.362*g(442,16,26.7)-.065*g(501.1,20.4,26.2); Y=.821*g(568.8,46.9,40.5)+.286*g(530.9,16.3,31.1); Z=1.217*g(437,11.8,36)+.681*g(459,26,13.8)
    c=np.array([3.2406*X-1.5372*Y-.4986*Z,-.9689*X+1.8758*Y+.0415*Z,.0557*X-.2040*Y+1.0570*Z]); return np.maximum(c-min(0,c.min())*.35,0)
COL=np.array([rgb(l) for l in LAM]); COL=COL/COL.sum(0)*1.0
def set_(G):
    K=Kit(G); shot=G['shot']; K.park(); gl=K.mat('prismglass',(.99,.995,.99),rough=0,trans=1,ior=1.70); wh=K.mat('card',(.80,.79,.76),rough=.9); bk=K.mat('slit',(.02,.02,.022),rough=.8); wd=K.wood('disc',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5)
    K.box('whitecard',(4.6,.05,2.3),(1.15,YC+.03,1.15),wh,.008); K.box('foot',(1.2,.5,.12),(1.6,YC+.1,.06),wd,.02)
    for s in(-1,1): K.box(f'slit{s}',(.05,1.0,1.9),(XS,BY+s*(.5+BW/2),.95),bk,.006)
    K.box('slittop',(.05,BW+.02,.55),(XS,BY,1.625),bk,0); d=K.cyl('table',1.0,.10,(0,0,.06),wd,bev=.02,n=96)
    P=tri(0.); C=sum(P)/3; V=[(p[0]*q,p[1]*q,z) for z,q in((ZP,.985),(ZP+.015,1.),(ZP+HP-.015,1.),(ZP+HP,.985)) for p in P]; F=[(2,1,0),(9,10,11)]+[(i*3+j,i*3+(j+1)%3,(i+1)*3+(j+1)%3,(i+1)*3+j) for i in range(3) for j in range(3)]; pr=K.mesh('prism',V,F,gl,False); pr.visible_shadow=False
    for f in range(K.F0,K.F0+K.T):
        for o in(pr,d): o.rotation_euler=(0,0,ANG(shot,f)); o.keyframe_insert('rotation_euler',frame=f)
    # light: thin additive ribbons, one per colour, lying on the desk and standing on the card
    for i,l in enumerate(LAM):
        m,t,p=K.nt(f'ray{i}'); n=t.nodes.new; t.nodes.remove(p); out=next(q for q in t.nodes if q.type=='OUTPUT_MATERIAL'); em=n('ShaderNodeEmission'); em.inputs[0].default_value=(*COL[i],1); em.inputs[1].default_value=1.; tr=n('ShaderNodeBsdfTransparent'); ad=n('ShaderNodeAddShader'); at=n('ShaderNodeAttribute'); at.attribute_name='g'; mu=n('ShaderNodeMath'); mu.operation='MULTIPLY'; mu.inputs[1].default_value=1.; t.links.new(at.outputs['Fac'],mu.inputs[0]); t.links.new(mu.outputs[0],em.inputs[1]); t.links.new(em.outputs[0],ad.inputs[0]); t.links.new(tr.outputs[0],ad.inputs[1]); t.links.new(ad.outputs[0],out.inputs[0])
        fr=[]; e=.0012*i
        for f in range(K.F0,K.F0+K.T):
            ok=[q for q in(trace(y,l,ANG(shot,f)) for y in np.linspace(BY-BW/2,BY+BW/2,9)) if q]; a,b=(ok[0],ok[-1]) if len(ok)>1 else (None,None); V=[]
            if a is None or b is None: V=np.full((14,3),-9.); y0,y1=BY-BW/2,BY+BW/2; h=.45; V[0:4]=[(XS,y0,.006+e),(XS,y1,.006+e),(-1.0,y1,.006+e),(-1.0,y0,.006+e)]
            else:
                A,B=a,b; z=.006+e; V=[(XS,BY-BW/2,z),(XS,BY+BW/2,z),(-1.0,BY+BW/2,z),(-1.0,BY-BW/2,z)]      # white beam up to the turntable
                z2=ZP-.02+.005+e; V+=[(-.99,A[0][1],z2),(-.99,B[0][1],z2),(*B[1],z2),(*A[1],z2)]; V+=[(*A[2],z),(*B[2],z),(*B[3],z),(*A[3],z)]; V=V+[(A[3][0],YC-.004-e,0),(B[3][0],YC-.004-e,0)]
            V=np.array(V,float); s0,s1=V[12].copy(),V[13].copy(); V=np.vstack([V[:12],[s0+[0,0,.02],s1+[0,0,.02],s1+[0,0,1.05],s0+[0,0,1.05],s0+[0,0,1.20],s1+[0,0,1.20]]]); fr.append(V)
        o=K.mesh(f'ray{i}',fr[0],[(0,1,2,3),(4,5,6,7),(8,9,10,11),(12,13,14,15),(15,14,17,16)],m,False); g=o.data.attributes.new('g','FLOAT','POINT'); g.data.foreach_set('value',np.array([1.6]*8+[1.5,1.5,.8,.8]+[3.0]*4+[0.,0.],'f4')); o.visible_shadow=False; o.visible_diffuse=False; K.anim(o,fr)
def faces(G,shot): watch(G,50,shot=='T')
if __name__=='__main__':
    print('least bending',round(DEV,1),'deg at tilt',TILT)
    for s,f in(('H',1),('T',1),('T',30),('T',50),('T',70),('T',100)): q=[trace(BY,l,ANG(s,f)) for l in(405,550,680)]; print(s,f,[None if p is None else round(float(p[3][0]),2) for p in q])
