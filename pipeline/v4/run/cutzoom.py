"""cutzoom.py out.png [min] : zoom on the spot where each shot flagged in cut.log is most cut off"""
import sys,json,glob,re; sys.path[:0]=['/tmp/claude-0/s/869988156575/scratchpad/lib','/tmp/claude-0/s/869988156575/scratchpad/v4']
import cv2,numpy as np
from cutcheck import K,S
R=[]; L=[]
for l in open(S+'cut.log'):
    m=re.match(r'(\d+) (\w) \d+/\d+ \[\((\d+), (\d+)\)',l)
    if m and int(m[3])>=int(sys.argv[2]): L.append((int(m[3]),m[1],m[2],int(m[4])))
for sc,n,s,i in sorted(L,reverse=True):
    k=S+f'ep{n}/fn.pack/'; x=json.load(open(k+'index.json'))[s]; c=cv2.VideoCapture(k+s+'.mkv'); j=x['frames'].index(i)
    for _ in range(j+1): c.grab()
    T=c.retrieve()[1]; P=cv2.imread(glob.glob(k+f'plate*_{s}.png')[0]); d=cv2.absdiff(T,P).max(2); same=(cv2.blur((d==0).astype(np.float32),(9,9))>.97).astype(np.uint8); same=cv2.morphologyEx(same,cv2.MORPH_OPEN,K(6)); D=cv2.distanceTransform(1-same,cv2.DIST_L2,5); E=cv2.GaussianBlur(d.astype(np.float32),(0,0),1.5); E[:24]=E[-24:]=0; E[:,:24]=E[:,-24:]=0
    q=((D>2)&(D<=7)&(E>25)).astype(np.float32)*E; H=cv2.blur(q,(121,121)); y,X=np.unravel_index(H.argmax(),H.shape); h,w=d.shape; X=min(max(X,110),w-110); y=min(max(y,110),h-110); z=cv2.resize(T[y-110:y+110,X-110:X+110],(330,330),interpolation=cv2.INTER_CUBIC); cv2.putText(z,f'{n}{s} {i} {int((q>0).sum())}',(6,24),0,.7,(0,0,255),2); R.append(((q>0).sum(),z))
R=[r for _,r in sorted(R,key=lambda a:-a[0])]
while len(R)%8: R.append(R[0]*0)
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(R[j:j+8]) for j in range(0,len(R),8)])); print(len(R))
