"""legcheck.py [epNNN ..] : finds simulated trousers that collapsed or tore (every leg band must keep the width it has in the reference take; edges must not overstretch). Prints only takes that fail; ends with a count."""
import sys,glob,os,numpy as np
W=os.environ['MB_V2_WORK']+'/v4/'; L=.62      # smallest allowed share of the reference width
def bands(P):      # groups of points: leg side x height, from a standing frame
    z=P[:,2]; lo,hi=z.min(),z.max(); h=(z-lo)/(hi-lo); mid=np.median(P[h>.8][:,0]); out=[]
    for s in(-1,1):
        for a in np.arange(.06,.66,.1): i=np.where((h>=a)&(h<a+.1)&(s*(P[:,0]-mid)>.005))[0]; out.append(i)
    return out
def widths(X,G):
    r=[]
    for i in G: Q=X[:,i]; Q=Q-Q.mean(1,keepdims=True); c=np.einsum('fni,fnj->fij',Q,Q)/len(i); e=np.linalg.eigvalsh(c); r.append(np.sqrt(np.maximum(e[:,0],0)))      # thinnest direction of the band
    return np.array(r)
def key(d): return next(k for k in d.files if 'trousers' in k)
def split(f):      # bands of a standing frame whatever its axes
    up=np.argmax(np.ptp(f,axis=0)); ax=[a for a in range(3) if a!=up]; sd=ax[np.argmax([np.ptp(f[:,a]) for a in ax])]; return bands(np.c_[f[:,sd],f[:,sd],f[:,up]]),f[:,up]
def smooth1(x,s):      # gaussian along the last axis, edges held
    r=int(4*s); k=np.exp(-.5*(np.arange(-r,r+1)/s)**2); k/=k.sum(); return np.array([np.convolve(np.pad(q,r,mode='edge'),k,'valid') for q in x])
def mend(A,K):
    for _ in range(3): A=mend1(A,K)
    return A
def mend1(A,K):
    """A simulated, K skin-following (frames,verts,3): blends A to K where a leg band is much thinner than in K"""
    G,z=split(K[0]); q=widths(A,G)/widths(K,G); w=np.clip((.86-q)/.16,0,1); n=w.shape[1]
    if w.max()<=0: print(f'MEND none, thinnest {q.min():.2f}'); return A
    m=np.array([w[:,max(0,i-8):i+9].max(1) for i in range(n)]).T; m=np.clip(smooth1(m,3),0,1); V=np.zeros((n,A.shape[1]),np.float32); h=len(G)//2
    for s in range(2):
        g=G[s*h:s*h+h]; ok=[i for i in range(h) if len(g[i])]; zc=np.array([z[g[i]].mean() for i in ok]); ids=np.concatenate([g[i] for i in ok]); ms=m[s*h:s*h+h][ok]; ms=np.maximum(ms,np.where(q[s*h:s*h+h][ok].min()<.7,ms.max(0,keepdims=True),0))      # a bad collapse takes the whole leg along
        top=zc[-1]+(zc[1]-zc[0]); all_=np.where(z<top)[0]; sd=set(ids.tolist()); all_=np.array([i for i in all_ if i in sd])
        for f in range(n): V[f,all_]=np.interp(z[all_],np.r_[zc,top],np.r_[ms[:,f],0])
    B=A*(1-V[...,None])+K*V[...,None]; print(f'MEND thinnest {q.min():.2f} -> {(widths(B,G)/widths(K,G)).min():.2f}, {int((w.max(0)>0).sum())} frames of {n}',flush=True); return B.astype(np.float32)
ref={}
def reference(nm):      # bands from the first take of this person, widths = median over up to 10 takes
    if nm not in ref:
        G=None; w=[]
        for p in sorted(glob.glob(W+f'ep[0-9][0-9][0-9]/cl_*_{nm}.npz'))[:10]:
            d=np.load(p); X=d[key(d)]
            if G is None: G=split(X[0])[0]
            w.append(np.median(widths(X,G),1))
        ref[nm]=(G,np.median(w,0))
    return ref[nm]
if __name__=='__main__':
    E=sys.argv[1:] or sorted(os.path.basename(p) for p in glob.glob(W+'ep[0-9][0-9][0-9]')); bad=n=0
    for e in E:
        for p in sorted(glob.glob(W+f'{e}/cl_*.npz')):
            nm=p[:-4].split('_')[-1]
            try: d=np.load(p); X=d[key(d)]
            except Exception as x: continue
            G,w0=reference(nm); r=widths(X,G)/w0[:,None]; n+=1; m=r.min(0); f=int(m.argmin())
            if m.min()<L or '-v' in os.environ.get('V',''): bad+=m.min()<L; print(e,os.path.basename(p),f'thinnest {m.min():.2f} at frame {f+1}, band {int(r[:,f].argmin())}, {int((m<L).sum())} frames of {len(m)}',flush=True)
    print(f'LEGS checked {n}, bad {bad}')
