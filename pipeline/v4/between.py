"""between.py shots.py outdir "SHOT|first|last|spp;..." : makes the frames that render.sh HALF left out, from the two around them (standing camera only).
Shots marked every=True (sparks, flashes of a single frame) are left to the renderer. Each is guessed twice, once from the frame before and once from the frame after. Where the two guesses differ on more than BAD pixels only those spots are rendered in the next pass (outdir_mid/ holds the guess and the spots; cam.py uses and deletes them). Very fast movement: the whole frame is rendered.
Both guesses assume even movement, so they can agree on a wrong place where something speeds up, turns or bounces: turn() measures that from the frames further out, and marks those spots too (found on Ep 48's rocking board, checked against 5 real frames: nothing wrong left outside the spots).
Checked against 170 real frames of Ep 7: accepted ones cannot be told from the rendered ones at the worst spot."""
import cv2,numpy as np,sys,os,runpy
BAD,FAR,SPOT,TURN,FAST=120,45.,32,10,6.; cv2.setNumThreads(1)
G=lambda a:cv2.GaussianBlur(cv2.cvtColor(a,cv2.COLOR_BGR2GRAY),(0,0),.8)
def mid(a,b):
    d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); F=d.calc(G(a),G(b),None); B=d.calc(G(b),G(a),None); h,w=a.shape[:2]; X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32)); at=lambda q,x,y,i=1:cv2.remap(q,x,y,i,borderMode=1)
    f=.5*(at(F,X-.5*F[...,0],Y-.5*F[...,1])-at(B,X-.5*B[...,0],Y-.5*B[...,1])); f=.5*(f+.5*(at(F,X-.5*f[...,0],Y-.5*f[...,1])-at(B,X+.5*f[...,0],Y+.5*f[...,1])))
    p=at(a,X-.5*f[...,0],Y-.5*f[...,1],2); q=at(b,X+.5*f[...,0],Y+.5*f[...,1],2); D=cv2.GaussianBlur(np.abs(p.astype(np.float32)-q).max(2),(0,0),2.5)
    return cv2.addWeighted(p,.5,q,.5,0),int((D>45).sum()),float(np.linalg.norm(f,axis=2).max()),D>SPOT,f
def drag(a,b,m):
    """a thin line moving over a patterned background drags the background with it (book lettering behind Ep 91's hoist rope). Where the frames before and after agree the picture should stand still: marks where the guess does not"""
    a,b=a.astype(np.float32),b.astype(np.float32); g=lambda q:cv2.GaussianBlur(np.abs(q).max(2),(0,0),1.5); return (g(a-b)<5)&(g(m-.5*(a+b))>11)
def whole(D,f):
    """fast movement (a spinning wire): spots alone leave the rest of the thing at its guessed place, broken where they meet (Ep 81). Take every moving patch a spot touches, whole"""
    mv=cv2.dilate((np.linalg.norm(f,axis=2)>3.).astype(np.uint8)|D.astype(np.uint8),np.ones((25,25),np.uint8)); _,L=cv2.connectedComponents(mv); ids=np.unique(L[D]); return np.isin(L,ids[ids>0])
def turn(z,a,b,c,f,m):
    """z a [m] b c = frames i-3, i-1, (i), i+1, i+3. How far, in brightness, uneven movement puts the true picture away from the even guess m"""
    d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); fl=lambda p,q:d.calc(G(p),G(q),None); h,w=m.shape[:2]; X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32)); at=lambda q,s:cv2.remap(q,X+s*f[...,0],Y+s*f[...,1],1,borderMode=1)
    v0=None if z is None else -at(fl(a,z),-.5); v1=None if c is None else at(fl(b,c),.5)
    e=0*f if v0 is None and v1 is None else (v1-f)/8 if v0 is None else (f-v0)/8 if v1 is None else (v1-v0)/16
    M=cv2.GaussianBlur(m,(0,0),1.).astype(np.float32); gx=cv2.Sobel(M,cv2.CV_32F,1,0,scale=.125); gy=cv2.Sobel(M,cv2.CV_32F,0,1,scale=.125)
    return cv2.GaussianBlur(np.abs(gx*e[...,:1]+gy*e[...,1:]).max(2),(0,0),2.5)
if __name__=='__main__':
    from concurrent.futures import ThreadPoolExecutor
    SH=runpy.run_path(sys.argv[1])['SHOTS']; o=sys.argv[2]; P=lambda s,i:f'{o}/{s}_{i:04d}.png'; there=lambda p:os.path.exists(p) and os.path.getsize(p)>5000
    jobs=[(s,i) for q in sys.argv[3].strip().split(';') for s,a,b,_ in [q.split('|')] if SH[s].get('lock') and not SH[s].get('every') for i in range(int(a)+1,int(b)) if i%2==0 and not there(P(s,i)) and there(P(s,i-1)) and there(P(s,i+1))]
    def one(j):
        s,i=j; A,B=(cv2.imread(P(s,k)) for k in(i-1,i+1))
        if A is None or B is None:      # damaged file: remove it, the next pass renders it again
            for k,q in((i-1,A),(i+1,B)):
                if q is None and os.path.exists(P(s,k)): print('BAD',P(s,k),flush=True); os.remove(P(s,k))
            return s,0
        m,n,v,D,f=mid(A,B)
        if v>FAR: return s,0
        Z,C=(cv2.imread(P(s,k)) if there(P(s,k)) else None for k in(i-3,i+3)); U=turn(Z,A,B,C,f,m); n=max(n,int((U>1.4*TURN).sum())); D=D|(U>TURN); R_=drag(A,B,m); n=max(n,2*int(R_.sum())); D=D|cv2.dilate(R_.astype(np.uint8),np.ones((9,9),np.uint8)).astype(bool)
        if n>BAD:
            if v>FAST: D=whole(D,f)
            M=o.rstrip('/')+'_mid'; os.makedirs(M,exist_ok=True); k=8; h,w=D.shape; g=np.zeros((h//k+1,w//k+1),np.uint8); y,x=np.nonzero(D); np.add.at(g,(y//k,x//k),1); g=(g>0).astype(np.uint8)
            if g.mean()<.25: cv2.imwrite(f'{M}/{s}_{i:04d}.m.png',g*255); cv2.imwrite(f'{M}/{s}_{i:04d}.png',m); return s,2
            return s,0
        t=P(s,i)[:-4]+'.tmp.png'; cv2.imwrite(t,m); os.replace(t,P(s,i)); return s,1
    with ThreadPoolExecutor(4) as ex: R=list(ex.map(one,jobs))
    print('BETWEEN made',sum(k==1 for _,k in R),'of',len(R),'spots only',sum(k==2 for _,k in R),{s:f"{sum(k==1 for q,k in R if q==s)}/{sum(q==s for q,_ in R)}" for s in sorted({q for q,_ in R})},flush=True)
