# evenodd.py epdir : are the made in-between frames (even) visibly softer than the rendered (odd) ones?  crops of the worst place -> chk.png
import cv2,numpy as np,os,sys,glob,re
o=sys.argv[1]+'/fn/'; w=(0,)
for s in sorted({os.path.basename(p)[0] for p in glob.glob(o+'?_????.png')}):
    ii=sorted(int(p[-8:-4]) for p in glob.glob(f'{o}{s}_????.png')); I=set(ii)
    v={i:cv2.Laplacian(cv2.imread(f'{o}{s}_{i:04d}.png',0),cv2.CV_32F).std() for i in ii}
    r={i:v[i]/((v[i-1]+v[i+1])/2)-1 for i in ii if i-1 in I and i+1 in I}; m=min(r,key=r.get); w=min(w,(r[m],s,m))
    print(s,len(ii),'even %.3f'%np.mean([r[i] for i in r if i%2==0]),'odd %.3f'%np.mean([r[i] for i in r if i%2]),'softest %.3f at %d'%(r[m],m))
_,s,m=w; q=[cv2.imread(f'{o}{s}_{i:04d}.png') for i in range(m-1,m+3)]; d=cv2.GaussianBlur(cv2.absdiff(q[0],q[1]).max(2).astype(np.float32),(0,0),60); y,x=np.unravel_index(d.argmax(),d.shape); h,W=d.shape; y=min(max(0,y-350),h-700); x=min(max(0,x-250),W-500)
cv2.imwrite(sys.argv[1]+'/chk.png',np.hstack([a[y:y+700,x:x+500] for a in q]))
