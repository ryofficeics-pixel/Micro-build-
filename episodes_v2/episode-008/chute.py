"""paper tissue on four threads: mass-spring sheet with air pressure on every patch, in Bob's frame. Units 1 = 4 cm, time slowed x5 (gravity stays 9.81)."""
import numpy as np
SIDE,NG,LINE=5.25,41,1.9; SIG,CDN=.030,1.3        # 21 cm square, 30 g/m2 (1.3 g); KA*v^2 = air push per mass of sheet
KA=.5*1.2*CDN/SIG*.04
def run(hl,hr,wind,ground,body,sub=14,it=9,seed=3):
    """hl,hr: F x 3 fists; wind: F x 3 air velocity; ground: F floor height; body: F x 3 head centre -> F x NG*NG x 3"""
    F=len(hl); n=NG; d=SIDE/(n-1); R=np.random.default_rng(seed); u=np.linspace(-SIDE/2,SIDE/2,n); X,Y=np.meshgrid(u,u,indexing='ij'); m=(hl[0]+hr[0])/2; r2=(X**2+Y**2)/(SIDE**2/2)
    x=np.stack([X*.8+m[0],Y*.8+m[1],m[2]+LINE*.72+1.1*(1-r2)],-1).reshape(-1,3); v=np.zeros_like(x); I=np.arange(n*n).reshape(n,n); C=[]
    def add(a,b,L,k):
        a,b=a.ravel(),b.ravel(); L=np.full(len(a),L)
        C.append((a,b,L,k))
    for q in(0,1):
        add(I[q:-1:2,:],I[q+1::2,:],d,1.); add(I[:,q:-1:2],I[:,q+1::2],d,1.)
    for q in(0,1):
        add(I[q:-1:2,:-1],I[q+1::2,1:],d*2**.5,.35); add(I[q:-1:2,1:],I[q+1::2,:-1],d*2**.5,.35)
    for q in range(4): add(I[q:-2:4,:],I[q+2::4,:],2*d,.10); add(I[:,q:-2:4],I[:,q+2::4],2*d,.10)      # paper is stiff to fold
    cor=[I[0,0],I[0,-1],I[-1,0],I[-1,-1]]; y_=hl[0]-hr[0]; ax=0 if abs(y_[0])>abs(y_[1]) else 1; hand=[0 if x[c][ax]*1.>m[ax] and y_[ax]>0 or x[c][ax]<m[ax] and y_[ax]<0 else 1 for c in cor]; dt=1/30/sub; out=[]; ph=R.uniform(0,6.28,6)
    for f in range(F):
        a=max(f-1,0)
        for s in range(sub):
            w=(s+1)/sub; H=[h[a]*(1-w)+h[f]*w for h in(hl,hr)]; t=(f+w)/30; g=x.reshape(n,n,3); gx=np.gradient(g,axis=0); gy=np.gradient(g,axis=1); N=np.cross(gx,gy); N/=np.linalg.norm(N,axis=2)[...,None]+1e-9; N=N.reshape(-1,3)
            W=wind[a]*(1-w)+wind[f]*w; gust=1+.05*np.sin(1.7*t+ph[0]+x[:,0]*.8)+.05*np.sin(2.3*t+ph[1]+x[:,1]*.9); rel=W*gust[:,None]-v; vn=(rel*N).sum(1); ar=KA*np.abs(vn)*vn; acc=ar[:,None]*N+.10*KA*rel*np.linalg.norm(rel,axis=1)[:,None]*.25; acc[:,2]-=9.81
            v+=dt*acc; v*=.9985; p=x+dt*v
            for _ in range(it):
                for i,j,L,k in C:
                    e=p[j]-p[i]; l=np.linalg.norm(e,axis=1)+1e-9; q=(.5*k*(l-L)/l)[:,None]*e; p[i]+=q; p[j]-=q
                for c,h in zip(cor,hand):
                    e=p[c]-H[h]; l=np.linalg.norm(e)
                    if l>LINE: p[c]=H[h]+e/l*LINE
            hc=body[a]*(1-w)+body[f]*w
            for ce,r_ in((hc,.25),(hc-[0,0,.42],.30),(hc-[0,0,.8],.28),(hc-[0,0,1.15],.24),(H[0]+[0,0,.02],.11),(H[1]+[0,0,.02],.11),(.5*(H[0]+hc),.13),(.5*(H[1]+hc),.13)):
                e=p-ce; l=np.linalg.norm(e,axis=1); k=l<r_; p[k]+=(e[k]/(l[k][:,None]+1e-9))*(r_-l[k])[:,None]
            zf=ground[a]*(1-w)+ground[f]*w+.012; k=p[:,2]<zf; p[k,2]=zf; p[k,:2]=x[k,:2]+(p[k,:2]-x[k,:2])*.2; v=(p-x)/dt; sp=np.linalg.norm(v,axis=1); v*=np.minimum(1,25/np.maximum(sp,1e-6))[:,None]; x=p
        out.append(x.copy())
    return np.array(out),cor,hand
