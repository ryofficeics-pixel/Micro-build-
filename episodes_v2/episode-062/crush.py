"""A thin metal can pushed in from outside. Wall = net of points; edges hardly stretch, folds resist and stay (metal), the space inside must shrink to what is left of the steam. Both ends stay round and may come closer, shift and tilt."""
import numpy as np,math
R,H=.82,3.05; NA,NZ=72,46
def rest():
    a=np.linspace(0,2*np.pi,NA,endpoint=False); z=np.linspace(0,H,NZ); r=np.full(NZ,R); n=3; r[:n]=R-.13*(1-np.arange(n)/n)**1.2; r[-n:]=R-.13*(np.arange(1,n+1)/n)**1.2; return np.stack([r[:,None]*np.cos(a),r[:,None]*np.sin(a),np.repeat(z[:,None],NA,1)],2)
def vol(X):
    c=X.mean((0,1)); Y=X-c; A=Y[:-1]; B=np.roll(Y,-1,1)[:-1]; C=Y[1:]; D=np.roll(Y,-1,1)[1:]; v=(np.einsum('ijk,ijk->',A,np.cross(B,D))+np.einsum('ijk,ijk->',A,np.cross(D,C)))/6
    for i,s in((0,-1),(-1,1)): m=Y[i].mean(0); v+=s*np.einsum('jk,jk->',np.broadcast_to(m,Y[i].shape),np.cross(Y[i],np.roll(Y[i],-1,0)))/6
    return v
def normals(X): du=np.roll(X,-1,1)-np.roll(X,1,1); dv=np.empty_like(X); dv[1:-1]=X[2:]-X[:-2]; dv[0]=X[1]-X[0]; dv[-1]=X[-1]-X[-2]; return np.cross(du,dv)*.25      # area-weighted, outwards
def run(frames,vt,sub=10,it=26,seed=3):
    """vt(f) = share of the first volume that the steam still fills"""
    g=np.random.default_rng(seed); X=rest(); X0=X.copy(); a=np.linspace(0,2*np.pi,NA,endpoint=False); z=np.linspace(0,1,NZ)[:,None]; X[...,:2]*=1+(-.030*np.exp(-((z-.56)/.20)**2)*np.exp(-(np.angle(np.exp(1j*(a+1.9)))/.5)**2)-.022*np.exp(-((z-.36)/.2)**2)*np.exp(-(np.angle(np.exp(1j*(a-.5)))/.5)**2)-.018*np.exp(-((z-.62)/.2)**2)*np.exp(-(np.angle(np.exp(1j*(a-2.5)))/.5)**2)+.0006*g.normal(size=(NZ,NA))*np.sin(np.pi*z))[...,None]
    V0=vol(X0); P=X.copy(); L=lambda D:np.linalg.norm(D,axis=2); links=[(0,1,1.),(1,0,1.),(1,1,.8),(1,-1,.8),(0,2,.5),(2,0,.5),(0,4,.5),(4,0,.5),(0,7,.45),(8,0,.45)]; ro=[]
    for i,j,k in links: Q=np.roll(X0,-j,1); ro.append(np.linalg.norm(Q[i:]-X0[:NZ-i],axis=2))
    rm=[r.copy() for r in ro]; out=[]; Vn=V0
    for f in frames:
        for s in range(sub):
            v=(X-P)*.93; P=X.copy(); X=X+v; tg=vt(f+(s+1)/sub)*V0
            for q in range(it):
                C=np.zeros_like(X); W=np.zeros((NZ,NA,1))
                for (i,j,k),r in zip(links,rm):
                    A=X[:NZ-i]; B=np.roll(X,-j,1)[i:]; D=B-A; l=np.linalg.norm(D,axis=2); c=(k*.5*(l-r)/np.maximum(l,1e-9))[...,None]*D; C[:NZ-i]+=c; W[:NZ-i]+=k; C[i:]-=np.roll(c,j,1); W[i:]+=k
                X=X+1.35*C/np.maximum(W,1e-9)*.9
                N=normals(X); N[:2]=0; N[-2:]=0; N[-1,:,2]=math.pi*.69**2/NA; e=vol(X)-tg
                if e>0: X=X-N*(e/np.maximum((N**2).sum(),1e-9)*.5)
                for i in(slice(0,3),slice(-3,None)):      # ends: stiff discs with their necks; the lower one stands in the water
                    Y=X[i].reshape(-1,3); Z=X0[i].reshape(-1,3); c=Y.mean(0); M=(Y-c).T@(Z-Z.mean(0)); U,_,Vt=np.linalg.svd(M); d=np.sign(np.linalg.det(U@Vt)); Rm=U@np.diag([1,1,d])@Vt
                    if i.start==0: c=Z.mean(0); Rm=np.eye(3)
                    X[i]=(c+(Z-Z.mean(0))@Rm.T).reshape(3,NA,3)
            for n,((i,j,k),r) in enumerate(zip(links,rm)):      # metal: a fold beyond the limit stays
                l=np.linalg.norm(np.roll(X,-j,1)[i:]-X[:NZ-i],axis=2); lim=.006 if n>3 else .03; ex=(l-r)/ro[n]; rm[n]=r+np.where(np.abs(ex)>lim,(ex-np.sign(ex)*lim)*ro[n],0)*(.5 if n>3 else .05)
        out.append(X.copy())
    return np.array(out)
if __name__=='__main__':
    import time; t=time.time(); F=range(0,46); o=run(F,lambda f:1-.58*(lambda u:u*u*(3-2*u))(min(1,max(0,(f-4)/20)))); print(round(time.time()-t,1),'s')
    V0=vol(rest())
    for i in range(0,46,5): X=o[i]; r=np.hypot(X[...,0],X[...,1]); print(i,'vol',round(vol(X)/V0,3),'top',round(float(X[-1,:,2].mean()),2),'r',round(float(r.min()),2),round(float(r.max()),2),'step',round(float(np.linalg.norm(X-o[max(0,i-1)],axis=2).max()),3))
    from PIL import Image,ImageDraw; ims=[]
    for i in(0,8,14,24,45):
        X=o[i]; im=Image.new('L',(330,560),255); D=ImageDraw.Draw(im); N=normals(X); N/=np.linalg.norm(N,axis=2)[...,None]; Q=[]
        for a in range(NZ-1):
            for b in range(NA): b2=(b+1)%NA; p=[X[a,b],X[a,b2],X[a+1,b2],X[a+1,b]]; Q.append((np.mean([q[1] for q in p]),p,N[a,b]))
        for y,p,n in sorted(Q,key=lambda q:-q[0]): D.polygon([(165+150*(q[0]),520-150*q[2]) for q in p],fill=int(40+200*max(0,min(1,.35+.5*np.dot(n,[-.5,-.6,.6])))))
        ims.append(np.asarray(im))
    Image.fromarray(np.hstack(ims)).save('/tmp/claude-0/s/869988156575/scratchpad/v4/ep062/crush.png')
