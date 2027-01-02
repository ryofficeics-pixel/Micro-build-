"""posture.py perf.npz.. : how straight people stand. Degrees, seen from the side of the body: lower back, upper back, neck (bend forward +, back -) and how far the head sits in front of the shoulders (cm in scene metres x100). Rest pose = standing model"""
import sys,numpy as np
def measure(names,P):
    g=lambda n:P[:,names.index(n),:3,3]; nz=lambda v:v/(np.linalg.norm(v,axis=-1,keepdims=True)+1e-9)
    ac=nz(g('upperarm_l')-g('upperarm_r')); hip=nz(g('thigh_l')-g('thigh_r')); side=nz(ac+hip); 
    seg=[('low',g('spine_02')-g('pelvis')),('mid',g('neck_01')-g('spine_02')),('neck',g('head')-g('neck_01'))]
    def ang(v,ref=None):
        up=np.array([0,0,1.])*np.ones_like(v); f=nz(np.cross(side,up)); return np.degrees(np.arctan2((v*f).sum(-1),(v*nz(np.cross(f,side))).sum(-1)))
    a={k:ang(v) for k,v in seg}; H=P[:,names.index('head'),:3,:3]
    return dict(trunk=a['low'],back=a['mid']-a['low'],neck=a['neck']-a['mid'],lean=a['neck'])
if __name__=='__main__':
    for p in sys.argv[1:]:
        D=np.load(p,allow_pickle=True); pre=int(D['PRE'])
        for w in ('Bob','Luna'):
            if w+'_pose' in D:
                M=measure(list(D[w+'_names']),D[w+'_pose'].astype(float)[pre:]); R=measure(list(D[w+'_names']),D[w+'_pose'].astype(float)[:1]); print(p.split('/')[-2][-5:],p.split('_')[-1],w,{k:(int(np.percentile(v,5)),int(np.median(v)),int(np.percentile(v,95)),'rest',int(R[k][0])) for k,v in M.items()})
