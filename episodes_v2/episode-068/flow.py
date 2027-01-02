"""Water in a round glass, solved: Boussinesq flow with a free top, heat lost at the top and the wall, and ink carried along as small particles that are slightly heavier than water. Units: cm, s. Result: ink per cell, frames x n x n x m."""
import numpy as np, os
from scipy.fft import dctn,idctn
from scipy.ndimage import map_coordinates as mc, gaussian_filter as gf
def run(hot,path,R=5.2,H=8.8,N=280,t0=44,lapse=3.,n=44,seed=1,sub=6,out=(52,52,44)):
    if os.path.exists(path): return np.load(path)
    m=int(round(H/(2*R)*n)); dx=2*R/n; g=np.random.default_rng(seed); dt=lapse/30/sub; x=(np.arange(n)+.5)*dx-R; X,Y=np.meshgrid(x,x,indexing='ij'); rr=np.hypot(X,Y); inn=(rr<R-.5*dx)[:,:,None]*np.ones(m); wall=((rr<R-.5*dx)&(rr>R-2.*dx))[:,:,None]*np.ones(m)
    beta,nu,q_top,q_w=(5.8e-4,.0041,.30,.10) if hot else (1.6e-5,.0152,-.012,-.010)      # expansion 1/K, viscosity cm2/s, heat lost as W/cm2: 70 C or 5 C in a 21 C room (minus = gains)
    kx=2*(np.cos(np.pi*np.arange(n)/n)-1); kz=2*(np.cos(np.pi*np.arange(m)/m)-1); lam=(kx[:,None,None]+kx[None,:,None]+kz)/dx**2; lam[0,0,0]=1
    U=np.zeros((3,n,n,m)); T=np.zeros((n,n,m)); I=np.stack(np.meshgrid(np.arange(n),np.arange(n),np.arange(m),indexing='ij')).astype(float); hi=np.array([n-1,n-1,m-1])[:,None]
    def project(U):
        for _ in range(2):
            U*=inn; d=np.zeros((n,n,m))
            for a in range(3): d+=np.gradient(U[a],dx,axis=a)
            p=idctn(dctn(d)/lam); 
            for a in range(3): U[a]-=np.gradient(p,dx,axis=a)
            U[2][:,:,-1]=np.minimum(U[2][:,:,-1],0)*0; U[2][:,:,0]=0
        return U*inn
    def step(U,T,C,dt):
        B=I-U*dt/dx; U=np.stack([mc(u,B,order=1,mode='nearest') for u in U]); T=mc(T,B,order=1,mode='nearest'); s=np.sqrt(2*(nu if hot else nu)*dt)/dx; U=np.stack([gf(u,s) for u in U]); noi=1+.6*gf(g.normal(size=(n,n)),2.)*4
        T[:,:,-1]-=q_top*noi*dt/(4.18*dx); T-=wall*q_w*dt/(4.18*2*dx); T-=T[inn>0].mean()*inn
        U[2]+=dt*981*(beta*T-.0045*C)*inn; U*=.9995; return project(U),T
    C=np.zeros((n,n,m))
    for i in range(int(70/ (dt*2)) if hot else 0): U,T=step(U,T,C,dt*2)      # the hot glass has been standing for a minute: it already stirs itself
    v0=float(np.sqrt((U**2).sum(0)[inn>0].mean())); M=36000; P=[]; a=g.uniform(0,2*np.pi,M); q=.17*g.uniform(0,1,M)**(1/3); c=g.uniform(-1,1,M); s=np.sqrt(1-c*c); P=np.stack([.15+q*s*np.cos(a),q*s*np.sin(a),H-.62+q*c],1); born=np.repeat([t0,t0+9,t0+18],M//3); F=np.zeros((N,)+out,np.float32); D=.6e-5 if not hot else 2.8e-5
    for f in range(N):
        for j in range(sub):
            t=f+j/sub; on=born<=t; G=((P+[R,R,0])/dx-.5).T
            C=np.histogramdd(P[on]+[R,R,0],bins=(n,n,m),range=((0,2*R),(0,2*R),(0,H)))[0]*(.15/M)/dx**3 if on.any() else C*0; C=np.minimum(C*6,1.)      # 0.15 cm3 of ink
            for b in(t0,t0+9,t0+18):      # each drop arrives with a push
                if 0<=t-b<2: U[2]-=np.exp(-((X-.15)**2+Y**2)[:,:,None]/.12-((I[2]+.5)*dx-H+.5)**2/.25)*5./(2*sub)
            U,T=step(U,T,C,dt)
            if on.any():
                V=np.stack([mc(u,G,order=1,mode='nearest') for u in U],1); P=P+(V*dt+g.normal(0,np.sqrt(2*D*dt),P.shape))*on[:,None]; r=np.hypot(P[:,0],P[:,1]); k=np.minimum(1,(R-.12)/np.maximum(r,1e-6)); P[:,:2]*=k[:,None]; P[:,2]=np.clip(P[:,2],.04,H-.05)
        if on.any(): h=np.histogramdd(P[on]+[R,R,0],bins=out,range=((0,2*R),(0,2*R),(0,H)))[0]; F[f]=gf(h,.75)
    F*=(.15/M)/((2*R/out[0])**2*H/out[2]); print('hot' if hot else 'cold','speed before ink %.2f cm/s'%v0,'after %.2f'%np.sqrt((U**2).sum(0)[inn>0].mean())); np.save(path,F.astype(np.float16)); return F
