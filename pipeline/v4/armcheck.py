"""armcheck.py epNNN.. : finds solved takes whose elbow or forearm runs inside the trunk (an arm that seems to be missing). r = distance from the trunk axis in an oval of 15.5 x 11.5 cm half size; below 1 the joint is inside."""
import sys,os,glob,re,numpy as np
W=os.environ['MB_V2_WORK']+'/v4/'
def runs(d,w):
    nm=list(d[w+'_names']); P=d[w+'_pose'][:,:,:3,3].astype(float); pre=int(d['PRE']); g=lambda n:P[pre:,nm.index(n)]; out={}
    a,c=g('pelvis'),g('neck_01'); up=c-a; H=np.linalg.norm(up,axis=1,keepdims=True); up=up/H; lat=g('upperarm_l')-g('upperarm_r'); lat-=up*(lat*up).sum(1,keepdims=True); hw=np.linalg.norm(lat,axis=1,keepdims=True); lat/=hw; fw=np.cross(lat,up); k=H[:,0]/.50
    for s in 'lr':
        e,h=g('lowerarm_'+s),g('hand_'+s); r=[]
        for t in(0,.25,.5,.75): q=e+(h-e)*t-a; z=(q*up).sum(1)/H[:,0]; v=np.hypot((q*lat).sum(1)/(.155*k),((q*fw).sum(1)-.03*k)/(.115*k)); r.append(np.where((z>.05)&(z<.95),v,9))
        out[s]=np.min(r,0)
    return out
if __name__=='__main__':
    for e in sys.argv[1:]:
        for f in sorted(glob.glob(W+e+'/perf_*.npz')):
            d=np.load(f,allow_pickle=True)
            for w in('Bob','Luna'):
                if w+'_pose' not in d.files: continue
                for s,r in runs(d,w).items():
                    b=r<.85; n=int(b.sum())
                    if n>=4: i=np.flatnonzero(b); print(f"{e} {os.path.basename(f)[5:-4]} {w} {'left' if s=='l' else 'right'} arm inside {n}/{len(r)} frames, {i[0]+1}..{i[-1]+1}, worst {r.min():.2f} at {int(r.argmin())+1}")
