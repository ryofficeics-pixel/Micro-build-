"""cutshow.py out.png NNN:S:frame .. : frame | how far each redrawn border is off (white = cut off)"""
import sys,json,glob; sys.path[:0]=['/tmp/claude-0/s/869988156575/scratchpad/lib','/tmp/claude-0/s/869988156575/scratchpad/v4']
import cv2,numpy as np
S='/tmp/claude-0/s/869988156575/scratchpad/v4/'; R=[]
for q in sys.argv[2:]:
    n,s,i=q.split(':'); k=S+f'ep{n}/fn.pack/'; x=json.load(open(k+'index.json'))[s]; c=cv2.VideoCapture(k+s+'.mkv')
    for j in range(x['frames'].index(int(i))+1): ok,T=c.read()
    P=cv2.imread(glob.glob(k+f'plate*_{s}.png')[0]); d=cv2.absdiff(T,P).max(2); g=T.copy(); e=cv2.Canny(((cv2.blur((d==0).astype(np.float32),(9,9))>.97)*255).astype(np.uint8),50,100); g[cv2.dilate(e,np.ones((3,3)))>0]=(255,0,255); R.append(np.hstack([cv2.resize(z,(400,711)) for z in(T,g)][:1 if len(sys.argv)>8 else 2]))
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(R[j:j+(6 if len(sys.argv)>8 else 3)]) for j in range(0,len(R),6 if len(sys.argv)>8 else 3)]))
