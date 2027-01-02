"""temporal.py: takes noise out of frames rendered with few samples and a new random pattern per frame. Every frame is averaged with its neighbours (up to 2 before, 2 after), each moved
into place by the motion between them. A pixel of a neighbour counts only where it agrees with the frame itself, so nothing is invented: fast or newly seen parts keep their own pixels."""
import numpy as np,cv2
from collections import OrderedDict
cv2.setNumThreads(2); G=lambda a:cv2.cvtColor(a,cv2.COLOR_RGB2GRAY)
_FL=OrderedDict()
def flow(a,b):
    """motion from a to b. Kept for a while: the same pair is needed again when b is the frame being cleaned. Pictures are told apart by identity, so the stored entry also keeps them alive"""
    k=(id(a),id(b)); v=_FL.get(k)
    if v is None:
        d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); g=lambda x:cv2.GaussianBlur(G(x),(0,0),.8); v=(d.calc(g(a),g(b),None),a,b); _FL[k]=v
        while len(_FL)>40:
            try: _FL.popitem(last=False)
            except KeyError: break
    return v[0]
def pull(ref,nb,tau=9.,cap=16.):
    """neighbour moved onto ref, and how far to trust each pixel (0..1)"""
    h,w=ref.shape[:2]; F=flow(ref,nb); B=flow(nb,ref)
    X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32)); mx,my=X+F[...,0],Y+F[...,1]; W=cv2.remap(nb,mx,my,cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE); Bk=cv2.remap(B,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    e=np.linalg.norm(F+Bk,axis=2); D=cv2.GaussianBlur(np.abs(W.astype(np.float32)-ref).max(2),(0,0),1.2); m=np.linalg.norm(F,axis=2); inside=(mx>=0)&(my>=0)&(mx<=w-1)&(my<=h-1)
    return W,np.exp(-(D/tau)**2)*np.exp(-(e/1.)**2)*np.clip((cap*2-m)/cap,0,1)*inside
def smooth(frames,i,r=2,**k):
    """frames: list of uint8 RGB; returns frame i cleaned"""
    ref=frames[i]; A=ref.astype(np.float32); S=np.ones(ref.shape[:2],np.float32); 
    for j in range(max(0,i-r),min(len(frames),i+r+1)):
        if j==i: continue
        W,w=pull(ref,frames[j],**k); w=w.astype(np.float32); A+=W*w[...,None]; S+=w
    return np.clip(A/S[...,None]+.5,0,255).astype(np.uint8)
