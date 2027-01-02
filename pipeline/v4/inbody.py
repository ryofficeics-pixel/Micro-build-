"""inbody.py EP.. : props and arms that run through a body, from the solved poses (no render).
Arm: wrist or middle of the forearm nearer than .12 x height to the spine line while in front; upper arm (lower half) nearer than .055 x height to the chest line. Prints the share of story frames per take."""
import sys,os,runpy,numpy as np
V=os.environ.get('MB_V2_WORK','.')+'/v4/'
def seg(p,a,b): d=b-a; t=np.clip(((p-a)@d)/max(1e-9,d@d),0,1); return np.linalg.norm(p-a-t*d)
if __name__=='__main__':
    for e in sys.argv[1:]:
        m=runpy.run_path(f'episodes_v2/episode-{e}/stage.py'); out=[]
        for t,T in m['TAKES'].items():
            try: z=np.load(V+f'ep{e}/perf_{t}.npz',allow_pickle=True)
            except Exception: continue
            for w in T['cast']:
                if w+'_pose' not in z.files: continue
                N=[str(x).lower() for x in z[w+'_names']]; I=N.index; P=z[w+'_pose'][:,:,:3,3]; pre=int(z['PRE']); H=np.linalg.norm(P[pre][I('head')]-P[pre][I('foot_l')]); C={k:[] for k in 'lr'}; U={k:[] for k in 'lr'}
                for f in range(1,T['N']+1,4):
                    Q=P[min(len(P)-1,pre+f-1)]; ch=[I('pelvis'),I('spine_01'),I('spine_02'),I('spine_03'),I('neck_01')]
                    for k in 'lr':
                        pts=[(Q[I('lowerarm_'+k)]*(1-u)+Q[I('hand_'+k)]*u) for u in(.4,.7,1.)]; C[k].append(min(seg(p,Q[a],Q[b]) for p in pts for a,b in zip(ch,ch[1:]))/H)
                        U[k].append(min(seg(Q[I('upperarm_'+k)]*(1-u)+Q[I('lowerarm_'+k)]*u,Q[I('spine_03')],Q[I('neck_01')]) for u in(.5,.75,1.))/H)
                for k,c in C.items():
                    c=np.array(c); s=(c<.095).mean()
                    if s>.08: out.append(f'{t}/{w} {k} {s*100:.0f}% min {c.min():.3f} at f{1+4*int(c.argmin())}')
                for k,c in U.items():
                    c=np.array(c); s=(c<.055).mean()
                    if s>.04: out.append(f'{t}/{w} upper {k} {s*100:.0f}% min {c.min():.3f} at f{1+4*int(c.argmin())}')
        print(e,'ok' if not out else ' ; '.join(out),flush=True)
