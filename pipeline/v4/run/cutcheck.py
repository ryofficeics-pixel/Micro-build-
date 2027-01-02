"""cutcheck.py NNN.. : frames are a still picture with only the moving part redrawn. Finds rendered frames where the redrawn part ends in the middle of something (a shadow or object cut off): just inside its border the picture should equal the still one"""
import sys,os,json,glob,subprocess as sp; sys.path[:0]=['/tmp/claude-0/s/869988156575/scratchpad/lib']
import cv2,numpy as np
S='/tmp/claude-0/s/869988156575/scratchpad/v4/'; cv2.setNumThreads(1); K=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))
def chk(T,P):
    d=cv2.absdiff(T,P).max(2); same=(cv2.blur((d==0).astype(np.float32),(9,9))>.97).astype(np.uint8); same=cv2.morphologyEx(same,cv2.MORPH_OPEN,K(6)); D=cv2.distanceTransform(1-same,cv2.DIST_L2,5); E=cv2.GaussianBlur(d.astype(np.float32),(0,0),1.5)
    E[:24]=E[-24:]=0; E[:,:24]=E[:,-24:]=0; return int(((D>6)&(D<=11)&(E>25)).sum()),float(same.mean())
if __name__=='__main__':
  for n in sys.argv[1:]:
    k=S+f'ep{n}/fn.pack/'
    if not os.path.exists(k+'index.json'): print(n,'not packed',flush=True); continue
    for s,x in json.load(open(k+'index.json')).items():
        pl=glob.glob(k+f'plate*_{s}.png')
        if not pl: print(n,s,'no plate',flush=True); continue
        P=cv2.imread(pl[0]); W,h=x['size']; r=sp.Popen(['ffmpeg','-v','error','-threads','1','-i',f'{k}{s}.mkv','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=sp.PIPE); b=[]; m=[]
        for i in x['frames']:
            T=np.frombuffer(r.stdout.read(W*h*3),np.uint8).reshape(h,W,3)
            if i%2: c,sm=chk(T,P); b.append((c,i)); m.append(sm)
        q=sorted([a for a in b if a[0]>150],reverse=True); print(n,s,f'{len(q)}/{len(b)}',q[:5],f'still part {np.mean(m):.2f}',flush=True)
