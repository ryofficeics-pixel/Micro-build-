# miss.py NNN.. : takes in which a hand that should hold something is >3 cm from its mark
import sys,runpy,os,numpy as np; sys.path.insert(0,'pipeline/v4'); S='/tmp/claude-0/s/869988156575/scratchpad/v4/'
n=sys.argv[1]; s=runpy.run_path(f'episodes_v2/episode-{n}/stage.py')
for t,T in s['TAKES'].items():
    d=np.load(f'{S}ep{n}/perf_{t}.npz',allow_pickle=True); pre=int(d['PRE'])
    for w,c in T['cast'].items():
        if not c.get('hold'): continue
        nm=list(d[w+'_names']); P=d[w+'_pose']; R={'l':[],'r':[]}
        for f in range(1,T['N']+1,3):
            Q=P[f+pre-1]; Sm=(Q[nm.index('upperarm_l')][:3,3]+Q[nm.index('upperarm_r')][:3,3])/2; I=np.linalg.inv(c['carry'](f)) if c.get('carry') else np.eye(4); h=c['hold'](f,I[:3,:3]@Sm+I[:3,3]) or {}
            for k,v in h.items():
                if (v[3] if len(v)>3 else 1)>.95: R[k].append((f,float(np.linalg.norm(I[:3,:3]@d[w+'_palm_'+k][f-1]+I[:3,3]-np.array(v[0])))))
        for k,L in R.items():
            b=[q for q in L if q[1]>.055]
            if b: m=max(b,key=lambda q:q[1]); print(n,t,w,k,f'{len(b)*3} frames {b[0][0]}..{b[-1][0]} worst {m[1]*100:.0f} cm at {m[0]}',flush=True)
