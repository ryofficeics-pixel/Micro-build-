"""Ep 47: sand on a singing plate. Every grain is thrown about as strongly as the plate shakes under it; it comes to rest where the plate stands still. Two notes, two pictures. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch
BOOKS=[]; DESK_Z=0.; TOP=0.; HL=1.85; ZP=1.30; NG=6500; N1=(4,2,1),24,118; N2=(6,4,1),126,240      # half side, height of the plate, grains; mode, first and last frame
who=dict(Bob=('ep005:K',(-2.65,-1.0,0,-45),0),Luna=('ep009:U',(2.70,-.95,0,-150),0)); bn=((-1.2,-6.4,4.2),(0,-.2,1.2),300)
SHOTS=dict(T=dict(N=240,who=['Bob','Luna'],cast=who,bounce=bn))
def psi(m,x,y): a,b,s=m; c=math.pi; u,v=(x/HL+1)/2,(y/HL+1)/2; return (np.cos(a*c*u)*np.cos(b*c*v)+s*np.cos(b*c*u)*np.cos(a*c*v))/2
def drive(f):
    for m,a,b in(N1,N2):
        if a<=f<=b: return m,sm(a,a+8,f)*(1-sm(b-5,b,f) if b<240 else 1)
    return N1[0],0.
def sand(seed=2):
    rn=np.random.default_rng(seed); P=np.c_[rn.uniform(-HL*.97,HL*.97,(NG,2)),np.zeros(NG)]; R=rn.uniform(.011,.019,NG); gone=np.zeros(NG,bool); vz=np.zeros(NG); d_=np.zeros((NG,2)); O=[]
    for f in range(-39,241):
        m,A=drive(f); a=np.abs(psi(m,P[:,0],P[:,1]))*A; on=~gone
        P[on,:2]+=rn.normal(0,1,(on.sum(),2))*(.15*a[on]**1.25)[:,None]; P[on,2]=np.abs(rn.normal(0,1,on.sum()))*.075*a[on]
        e=on&((np.abs(P[:,0])>HL)|(np.abs(P[:,1])>HL)); k=e&(rn.uniform(0,1,NG)<.88); P[k,:2]=np.clip(P[k,:2],-HL*.995,HL*.995); g=e&~k; gone|=g; d_[g]=P[g,:2]/np.linalg.norm(P[g,:2],axis=1,keepdims=True)*rn.uniform(.01,.05,(g.sum(),1)); P[g,2]=0; vz[g]=0
        fl=gone&(P[:,2]>-ZP); vz[fl]-=.05; P[fl,2]=np.maximum(-ZP,P[fl,2]+vz[fl]); P[fl,:2]+=d_[fl]; O.append(P.copy())
    return np.array(O,'f4'),R
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); O,R=sand(); mt=K.mat('plate',(.035,.036,.04),rough=.34,metal=1); sd=K.mat('sand',(.86,.72,.48),rough=.8); st=K.mat('steel',(.6,.6,.62),rough=.25,metal=1); bk=K.mat('driver',(.03,.03,.033),rough=.5)
    K.box('plate',(2*HL,2*HL,.045),(0,0,ZP-.0225),mt,.01); K.cyl('post',.075,ZP-.55,(0,0,.5+(ZP-.55)/2),st); K.lathe('driver',[(0,0),(.62,0),(.66,.03),(.66,.40),(.60,.46),(.30,.48),(.26,.55),(0,.55)],bk,(0,0,0),64); K.lathe('screw',[(0,.05),(.05,.045),(.09,.02),(.095,0)],st,(0,0,ZP),24)
    U=np.array([(1,0,-.2),(-.5,.87,-.2),(-.5,-.87,-.2),(0,0,.9)],'f4'); F=[(0,1,3),(1,2,3),(2,0,3),(0,2,1)]; rn=np.random.default_rng(9); q=rn.uniform(0,2*np.pi,NG); c,s=np.cos(q),np.sin(q); B=np.stack([U[None,:,0]*c[:,None]-U[None,:,1]*s[:,None],U[None,:,0]*s[:,None]+U[None,:,1]*c[:,None],np.broadcast_to(U[None,:,2],(NG,4))],2)*R[:,None,None]
    fr=[(B+O[min(f+39,len(O)-1)][:,None,:]+[0,0,ZP+.004]).reshape(-1,3) for f in TT]; o=K.mesh('sand',fr[0],[tuple(v+4*j for v in t) for j in range(NG) for t in F],sd,False); K.anim(o,fr)
def faces(G,shot): watch(G,60,True)
if __name__=='__main__':
    from PIL import Image,ImageDraw; O,R=sand(); W=Image.new('RGB',(1600,400))
    for j,f in enumerate((1,60,116,232)):
        im=Image.new('RGB',(400,400),(15,15,17)); d=ImageDraw.Draw(im)
        for x,y,z in O[f+39]:
            if z>-.1: a,b=200+x*100,200-y*100; d.ellipse((a-1.4,b-1.4,a+1.4,b+1.4),fill=(230,200,140))
        W.paste(im,(400*j,0))
    W.save(os.environ['MB_V2_WORK']+'/v4/sand.png'); print('fallen off',int((O[-1][:,2]<-.1).sum()))
