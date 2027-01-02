"""inbody.py EP.. : arms that run through a body, from the solved poses (no render).
Every arm point (lower half of the upper arm .. wrist) is compared with the trunk's cross-section at its height: an ellipse round the spine, half as wide as the shoulders.
depth 1 = on the spine, 0 = on the skin. Prints take/person, arm, share of frames deeper than LIM, deepest place."""
import sys,os,runpy,numpy as np
V=os.environ.get('MB_V2_WORK','.')+'/v4/'; LIM=float(os.environ.get('LIM','.35')); A,B=dict(Luna=(.118,.105),Bob=(.135,.125)),.0      # half width and half depth of the trunk / height head-foot
def depth(Q,I,H,w,k):
    ch=np.array([Q[I(n)] for n in('pelvis','spine_01','spine_02','spine_03','neck_01')]); l=Q[I('upperarm_l')]-Q[I('upperarm_r')]; l/=np.linalg.norm(l); up=ch[-1]-ch[0]; up/=np.linalg.norm(up); l-=up*(l@up); l/=np.linalg.norm(l); fw=np.cross(l,up)
    s,e,h=(Q[I(n+k)] for n in('upperarm_','lowerarm_','hand_')); P=[s+(e-s)*u for u in(.5,.7,.85,1.)]+[e+(h-e)*u for u in(.25,.5,.75,1.)]; t=(ch-ch[0])@up; d=-9.
    for p in P:
        z=(p-ch[0])@up
        if not 0<z<t[-1]: continue
        c=np.array([np.interp(z,t,ch[:,i]) for i in range(3)]); q=p-c; a,b=A[w]; d=max(d,1-np.hypot((q@l)/(a*H),(q@fw)/(b*H)))
    return d
def used(e):      # the frames of every take that are in the film: {take: set}
    d=f'episodes_v2/episode-{e}/'; E=runpy.run_path(d+'edit_spec.py'); SH=runpy.run_path(d+'shots.py')['SHOTS']; U={}
    for x in list(E['STORY'])+[E['PAY']]:
        t=os.path.basename(SH[x[0]]['blend'])[1:-6]; U.setdefault(t,set()).update(range(x[1],min(x[1]+x[2],SH[x[0]].get('N',9999)+1)))
    return U
if __name__=='__main__':
    for e in sys.argv[1:]:
        m=runpy.run_path(f'episodes_v2/episode-{e}/stage.py'); out=[]; US=used(e)
        for t,T in m['TAKES'].items():
            try: z=np.load(V+f'ep{e}/perf_{t}.npz',allow_pickle=True)
            except Exception: continue
            for w in T['cast']:
                if w+'_pose' not in z.files: continue
                N=[str(x).lower() for x in z[w+'_names']]; I=N.index; P=z[w+'_pose'][:,:,:3,3]; pre=int(z['PRE']); H=np.linalg.norm(P[pre][I('head')]-P[pre][I('foot_l')])
                for k in 'lr':
                    F=[f for f in range(1,T['N']+1,3) if f in US.get(t,())]; c=np.array([depth(P[min(len(P)-1,pre+f-1)],I,H,w,k) for f in F] or [0.]); s=(c>LIM).mean()
                    if s>.03: out.append(f'{t}/{w} {k} {s*100:.0f}% max {c.max():.2f} at f{(F or [0])[int(c.argmax())]}')
        print(e,'ok' if not out else ' ; '.join(out),flush=True)
