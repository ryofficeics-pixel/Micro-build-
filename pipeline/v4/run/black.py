"""black.py dir.. : frames with a large pure-black area their neighbor does not have (a half-made frame left by a stop)"""
import cv2,sys,glob,os
from concurrent.futures import ThreadPoolExecutor
cv2.setNumThreads(1)
def z(p):
    i=cv2.imread(p,cv2.IMREAD_REDUCED_COLOR_4); return p,1. if i is None else float((i.max(2)==0).mean())
for d in sys.argv[1:]:
    fs=[p for p in sorted(glob.glob(d+'/*_[0-9]*.png')) if 'tmp' not in os.path.basename(p) and 'plate' not in os.path.basename(p)]
    with ThreadPoolExecutor(3) as ex: R=list(ex.map(z,fs))
    med={}
    for p,v in R: med.setdefault(os.path.basename(p).split('_')[0],[]).append(v)
    med={k:sorted(v)[len(v)//2] for k,v in med.items()}
    B=[(os.path.basename(p),round(v,2)) for p,v in R if v>med[os.path.basename(p).split('_')[0]]+.12]
    print(d.split('/')[-2],len(fs),'BLACK' if B else 'ok',B[:9])
    if '--del' in os.environ.get('BLACK',''):
        for n,_ in B: print('BAD',n); os.remove(d+'/'+n)
