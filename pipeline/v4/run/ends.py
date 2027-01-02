"""ends.py OUT.png NNN.. : left and right 150 px of the finished film at 3 moments of every rendered shot (start+4, middle, end-2), half size; each episode one row"""
import sys,json,cv2,numpy as np
S='/tmp/claude-0/s/869988156575/scratchpad/v4/'; R=[]
for n in sys.argv[2:]:
    J=json.load(open(f'{S}ep{n}/ep.json'))['shots']; c=cv2.VideoCapture(f'{S}ep{n}/MICRO_BUILD_EP{n}.mp4'); t=0; L=[]
    for q in J:
        k=q[4]
        if q[0]!='diagram':
            for i,f in enumerate((t+4,t+k//2,t+k-2)):
                c.set(1,f); ok,im=c.read(); im=im[700:1700]; a=np.hstack([im[:,:150],np.full((1000,8,3),255,np.uint8),im[:,-150:],np.zeros((1000,12,3),np.uint8)]); a=cv2.resize(a,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)
                if i==0: cv2.putText(a,n+q[2],(2,22),0,.7,(0,255,255),2)
                L.append(a)
        t+=k
    R.append(np.hstack(L))
w=max(r.shape[1] for r in R); cv2.imwrite(sys.argv[1],np.vstack([np.pad(r,((0,10),(0,w-r.shape[1]),(0,0))) for r in R]))
