import sys,numpy as np
for p in sys.argv[1:]:
    d=np.load(p,allow_pickle=True); pre=int(d['PRE'])
    for w in('Bob','Luna'):
        if w+'_pose' not in d.files: continue
        nm=list(d[w+'_names']); P=d[w+'_pose'][pre:,:,:3,3].astype(float)
        for j in('lowerarm_l','hand_l','lowerarm_r','hand_r'):
            x=P[:,nm.index(j)]; a=np.linalg.norm(x[2:]-2*x[1:-1]+x[:-2],axis=1); v=np.linalg.norm(np.diff(x,axis=0),axis=1); print(p.split('/')[-2],p.split('/')[-1][5:-4],w,j,'max accel cm/f2 %.2f at %d, max speed %.1f'%(a.max()*100,a.argmax()+2,v.max()*100))
