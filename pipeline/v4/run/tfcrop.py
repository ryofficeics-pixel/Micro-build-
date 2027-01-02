"""tfcrop.py EPDIR TFDIR : draws on every test frame what stays in view at the end of the slow push-in (shots with lock), then joins them to s.png"""
import sys,glob,runpy,cv2,numpy as np
SH=runpy.run_path(sys.argv[1]+'/shots.py')['SHOTS']; d=sys.argv[2]; ims=[]
for k in SH:
    for p in sorted(glob.glob(f'{d}/{k}_[0-9][0-9][0-9][0-9].png')):
        im=cv2.imread(p); h,w=im.shape[:2]
        if SH[k].get('lock'):
            z=SH[k].get('zoom',(1.,1.07,.5,.45)); m=z[1]*1.01; x0=z[2]*(1-1/m)*w; y0=z[3]*(1-1/m)*h; cv2.rectangle(im,(int(x0),int(y0)),(int(x0+w/m),int(y0+h/m)),(40,40,255),1)
        ims.append(im)
cv2.imwrite(d+'/s.png',np.hstack(ims))
