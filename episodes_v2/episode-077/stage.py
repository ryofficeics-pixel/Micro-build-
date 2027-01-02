"""Ep 77: iron filings on a white card. A bar magnet rises beneath it; each filing becomes a small magnet, turns along the field, and links to its neighbours. Light taps let them hop. Nobody draws the lines. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch
BOOKS=[]; DESK_Z=0.; TOP=0.; N=310; HL=1.85; ZP=1.42; NG=5200; ML,MW,MH=1.70,.46,.30; UP=80,126; TAPS=list(range(132,274,14)); LF=.062      # half side, card height, filings; magnet; lift; taps; filing length
depth=lambda f:.075+MH/2+.80*(1-sm(*UP,f))      # magnet middle below the card's top
Q=[(sx*ML/2,sy*MW*.38,sz*MH*.3,sx/9.) for sx in(-1,1) for sy in(-1,0,1) for sz in(-1,0,1)]
def field(X,d):
    B=np.zeros((len(X),3))
    for x,y,z,q in Q: r=np.c_[X[:,0]-x,X[:,1]-y,np.full(len(X),d-z)]; B+=q*r/(np.sum(r*r,1)[:,None]+1e-4)**1.5
    return B
def solve(seed=4):
    from scipy.spatial import cKDTree
    c=os.environ.get('MB_V2_WORK','.')+'/v4/ep077/solve.npz'
    if os.path.exists(c): z=np.load(c); return z['P'],z['D'],z['L']
    rn=np.random.default_rng(seed); X=rn.uniform(-HL*.95,HL*.95,(NG,2)); L=LF*rn.uniform(.6,1.35,NG); a=rn.uniform(0,math.pi,NG); D=np.c_[np.cos(a),np.sin(a),0*a]; OP,OD=[],[]
    for f in range(-39,N+6):
        t=[f-q for q in TAPS if 0<=f-q<7]; hop=(1-t[0]/7) if t else 0.; d=depth(f); B=field(X,d); b=np.linalg.norm(B,axis=1); e=B/b[:,None]; e*=np.where(np.sum(e*D,1)<0,-1,1)[:,None]; e[:,2]*=np.minimum(1,b/3.)*.9; e/=np.linalg.norm(e,axis=1)[:,None]
        turn=np.clip((b-1.25)*.30,0,.55)+hop*np.clip(b*1.2,0,.6); turn=np.minimum(turn,.85)[:,None]; D=D+(e-D)*turn; D/=np.linalg.norm(D,axis=1)[:,None]
        if hop>0:
            for _ in range(6):
                h=.02; g=np.stack([(np.linalg.norm(field(X+[h*(i==0),h*(i==1)],d),axis=1)-np.linalg.norm(field(X-[h*(i==0),h*(i==1)],d),axis=1))/(2*h) for i in(0,1)],1); m=np.minimum(1,b/.8)
                F=.00010*g*m[:,None]; T=cKDTree(X); I=T.query_pairs(.16,output_type='ndarray'); s=np.sign(np.sum(D*field(X,d),1)); s[s==0]=1; E=D[:,:2]*(L/2*.92)[:,None]; i,j=I[:,0],I[:,1]
                for a in(-1,0,1):
                    for c_ in(-1,0,1):
                        r=X[i]+a*E[i]-X[j]-c_*E[j]; q=np.linalg.norm(r,axis=1)+1e-5; u=r/q[:,None]; w=np.maximum(0,.021-q)*.16
                        if a and c_: w=w+a*c_*s[i]*s[j]*m[i]*m[j]*1.1e-6/(q*q+.022**2)
                        w=w[:,None]*u; np.add.at(F,i,w); np.add.at(F,j,-w)
                k=np.linalg.norm(F,axis=1); F*=np.minimum(1,.010/np.maximum(k,1e-9))[:,None]; X=np.clip(X+hop*(F+rn.normal(0,.0008,X.shape)),-HL*.985,HL*.985)
        z=hop*(1-hop)*4*.018*rn.uniform(.2,1,NG) if hop else np.zeros(NG); OP.append(np.c_[X,z+.006+np.abs(D[:,2])*L*.5]); OD.append(D.copy())
    P,D=np.array(OP,'f4'),np.array(OD,'f4'); os.makedirs(os.path.dirname(c),exist_ok=True); np.savez(c,P=P,D=D,L=L); return P,D,L
who=dict(Bob=('ep005:K',(-2.70,-1.2,0,-45),0),Luna=('ep009:U',(2.75,-1.15,0,-150),0)); bn=((-1.2,-6.4,4.2),(0,-.2,1.3),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); P,D,L=solve(); ix=lambda f:min(max(0,f+39),len(P)-1); cd=K.mat('card',(.88,.87,.83),rough=.75); fe=K.mat('iron',(.055,.055,.06),rough=.45,metal=.7); wd=K.wood('stand',(.45,.27,.13),(.70,.48,.27),axis=2,rough=.5); wx=K.wood('dstand',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); rd=K.mat('mred',(.76,.04,.03),rough=.3,coat=.5); bu=K.mat('mblue',(.03,.13,.58),rough=.3,coat=.5); st=K.mat('steel',(.7,.7,.72),rough=.25,metal=1)
    K.box('card',(2*HL+.12,2*HL+.12,.045),(0,0,ZP-.0225),cd,.012)
    for i,(x,y) in enumerate(((-1,-1),(1,-1),(1,1),(-1,1))): K.box(f'leg{i}',(.15,.15,ZP-.045),(x*(HL-.05),y*(HL-.05),(ZP-.045)/2),wd,.02)
    A=K.box('magS',(ML/2,MW,MH),(0,0,0),bu,.02); C=K.box('magN',(ML/2,MW,MH),(0,0,0),rd,.02); H=K.box('hoist',(1.1,.62,.09),(0,0,0),wx,.015); R=[K.cyl(f'rod{i}',.045,1.0,(0,0,0),st) for i in(0,1)]; K.box('hbase',(1.3,.8,.16),(0,0,.08),wx,.03); S_=[K.cyl(f'sleeve{i}',.085,.40,(x,0,.32),wd) for i,x in enumerate((-.35,.35))]
    for f in TT:
        z=ZP-depth(f); A.location=(-ML/4,0,z); C.location=(ML/4,0,z); H.location=(0,0,z-MH/2-.045); [o.keyframe_insert('location',frame=f) for o in(A,C,H)]
        for o,x in zip(R,(-.35,.35)): o.location=(x,0,z-MH/2-.09-.5); o.scale=(1,1,1); o.keyframe_insert('location',frame=f)
    fr=[]; w=.0085; sg=[(-1,-1),(1,-1),(0,1.2)]
    for f in TT:
        p,d=P[ix(f)],D[ix(f)]; s=np.cross(d,[0,0,1.]); n=np.linalg.norm(s,axis=1); s=np.where(n[:,None]>1e-3,s/np.maximum(n,1e-3)[:,None],[1.,0,0]); t=np.cross(s,d); V=[]
        for e in(-1,1):
            for a,b in sg: V.append(p+d*(e*L/2)[:,None]+(s*a+t*b)*w*(1.0 if e<0 else .75))
        fr.append((np.stack(V,1)+[0,0,ZP]).reshape(-1,3))
    F=[(2,1,0),(3,4,5),(0,1,4,3),(1,2,5,4),(2,0,3,5)]; o=K.mesh('filings',fr[0],[tuple(v+6*j for v in q) for j in range(NG) for q in F],fe,False); K.anim(o,fr)
def faces(G,shot): watch(G,130,True)
if __name__=='__main__':
    from PIL import Image,ImageDraw; P,D,L=solve(); W=Image.new('RGB',(2400,600))
    for j,f in enumerate((1,78,130,255)):
        im=Image.new('RGB',(600,600),(235,232,224)); dr=ImageDraw.Draw(im)
        for p,d,l in zip(P[f+39],D[f+39],L): a,b=300+p[0]*155,300-p[1]*155; u,v=d[0]*l*77,-d[1]*l*77; dr.line((a-u,b-v,a+u,b+v),fill=(30,30,34),width=2)
        W.paste(im,(600*j,0))
    W.save(os.environ['MB_V2_WORK']+'/v4/ep077/pat.png')
