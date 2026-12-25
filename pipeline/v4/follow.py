"""follow.py : smoothed path of a joint, for cameras that travel with someone. P=path('v4/ep003/perf_P.npz','Bob'); P(frame) -> (x,y,z); f = facing (unit, level)"""
import os,numpy as np
def path(perf,who='Bob',joint='head',sm=12.):
    D=np.load(os.environ['MB_V2_WORK']+'/'+perf,allow_pickle=True); n=list(D[who+'_names']); P=D[who+'_pose'].astype(float); k=np.exp(-.5*(np.arange(-40,41)/sm)**2); k/=k.sum(); g=lambda a:np.stack([np.convolve(np.pad(a[:,i],40,mode='edge'),k,'valid') for i in range(a.shape[1])],1)
    H=g(P[:,n.index(joint),:3,3]); s=P[:,n.index('upperarm_l'),:3,3]-P[:,n.index('upperarm_r'),:3,3]; f=np.cross(s,[0,0,1.]); f=g(f/np.linalg.norm(f,axis=1)[:,None]); f/=np.linalg.norm(f,axis=1)[:,None]
    q=lambda fr:H[min(max(int(fr)+39,0),len(H)-1)]; q.face=lambda fr:f[min(max(int(fr)+39,0),len(f)-1)]; return q
def orbit(q,deg,r,up=0.,drop=.25,lens=50,fs=.6,foc=None,push=.88):
    """camera at `deg` round from where he faces, r away, looking a little below the head; pushes in slowly"""
    def cam(f,u,a=1,b=90):
        k=min(1,max(0,(f-a)/(b-a))); k=k*k*(3-2*k); h=q(f); v=q.face(a+(b-a)//2); t=np.radians(deg+5*k); d=np.array([v[0]*np.cos(t)-v[1]*np.sin(t),v[0]*np.sin(t)+v[1]*np.cos(t),0]); R=r*(1-(1-push)*k); return tuple(h+d*R+[0,0,up]),tuple(h+[0,0,-drop]),lens,tuple(h+d*.08),fs
    return cam
