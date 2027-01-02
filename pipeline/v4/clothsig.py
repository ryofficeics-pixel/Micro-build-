"""clothsig.py DIR TAKE Who : fingerprint of the movement the clothes are made for. clothsig.py DIR --check : removes clothes made for an older movement"""
import sys,os,glob,hashlib,numpy as np
def sig(d,t,w): return hashlib.md5(np.round(np.load(f'{d}/perf_{t}.npz',allow_pickle=True)[w+'_pose'][...,:3,:].astype(np.float64),2).tobytes()).hexdigest()
if __name__=='__main__':
    d=sys.argv[1]
    if sys.argv[2]!='--check': print(sig(d,*sys.argv[2:4]))
    else:
        for p in glob.glob(d+'/cl_?_*.sig'):
            t,w=os.path.basename(p)[3:-4].split('_')
            if os.path.exists(p[:-4]+'.npz') and open(p).read().strip()!=sig(d,t,w): os.remove(p[:-4]+'.npz'); print('clothes made for an older movement removed:',d[-5:],t,w)
