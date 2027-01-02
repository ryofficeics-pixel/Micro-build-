"""vestslip.py EP.. : vest or shirt that the arms have dragged off its place, from the finished clothes (no render).
Each vest point is carried along with the nearest of pelvis / spine bones from its first story frame; slip = how far the 15 % most moved points have gone (cm of a 1.75 m person). Films approved so far stay below 13. Above LIM: look at cl_TAKE_NAME_?.png"""
import sys,os,glob,numpy as np
S=os.environ['MB_V2_WORK']+'/v4/'; LIM=float(os.environ.get('LIM','16'))
def slip(e,t,w):
    c=np.load(f'{S}ep{e}/cl_{t}_{w}.npz',allow_pickle=True); k=[x for x in c.files if x.endswith('.vest')][0]; X=c[k].astype(float)+c['DRIFT'][:,None]; z=np.load(f'{S}ep{e}/perf_{t}.npz',allow_pickle=True); N=[str(x).lower() for x in z[w+'_names']]; M=z[w+'_pose'].astype(float); pre=int(z['PRE']); I=N.index
    H=np.linalg.norm(M[pre][I('head')][:3,3]-M[pre][I('foot_l')][:3,3]); B=[I(n) for n in('pelvis','spine_01','spine_02','spine_03')]; X0=X[pre]; b=np.array([np.linalg.norm(X0-(M[pre][q][:3,3]+(M[pre][min(q_,I('neck_01'))][:3,3]-M[pre][q][:3,3])*.5),axis=1) for q,q_ in zip(B,B[1:]+[I('neck_01')])]).argmin(0); o=[]
    for f in np.linspace(pre,min(len(X),len(M))-1,12).astype(int):
        Y=np.zeros_like(X0)
        for i,q in enumerate(B):
            m=b==i; A=M[f][q]@np.linalg.inv(M[pre][q]); Y[m]=X0[m]@A[:3,:3].T+A[:3,3]
        o.append(np.percentile(np.linalg.norm(X[f]-Y,axis=1),85)*155/H)
    return o
if __name__=='__main__':
    for e in sys.argv[1:]:
        for p in sorted(glob.glob(f'{S}ep{e}/cl_?_*.npz')):
            t,w=os.path.basename(p)[3:-4].split('_')
            try: o=slip(e,t,w)
            except Exception as x: print(e,t,w,'?',repr(x)[:80]); continue
            print(e,t,w,'SLIPPED' if max(o)>LIM else 'ok',' '.join(f'{v:.0f}' for v in o),flush=True)
