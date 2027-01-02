"""framing.py EP.. [--fix] : who is cut by the picture edge, per shot, worked out from the solved bodies (nothing is rendered).
--fix appends wide(...) lines to shots.py: the lens is opened and the camera moved sideways just enough that everybody in the shot is whole at the end of the push-in.
A locked shot stands still at cam(middle). wide(cam,q,t): lens x q, camera and target moved t picture widths to the right."""
import sys,os,runpy,re,numpy as np
def axes(c):
    e,t=np.array(c[0],float),np.array(c[1],float); d=t-e; L=np.linalg.norm(d); d/=L; r=np.cross(d,[0,0,1]); r/=np.linalg.norm(r); return e,t,d,r,np.cross(r,d),L
def move(c,q,t):
    e,a,d,r,u,L=axes(c); s=r*t*L*36/(c[2]*q)*1080/1920; return (tuple(e+s),tuple(a+s),c[2]*q,tuple(np.array(c[3],float)))+tuple(c[4:])
def wide(cam,q,t): return lambda f,u:(lambda c:None if c is None else move(c,q,t))(cam(f,u))
def prj(P,c):
    e,a,d,r,u,L=axes(c); k=c[2]/36; v=P-e; z=np.maximum(v@d,1e-3); return v@r/z*k*1920/1080+.5,.5-v@u/z*k
class _O:
    def __init__(s,n): s.__dict__.update(name=n,hide_render=False)
    def __getattr__(s,k): return _O(k)
    def __setattr__(s,k,v): s.__dict__[k]=v
    def __iter__(s): return iter(())
    def __lt__(s,o): return True
    def __gt__(s,o): return False
class _L(list):
    def __getitem__(s,k): return next((o for o in s if o.name==k),_O(str(k)))
    def get(s,k,*a): return s[k]
def hidden(d):
    b=_O('bpy'); D=_O('data'); obs=_L(_O(n) for n in('Bob','Bob.body','Luna','Luna.body')); D.objects=obs; b.data=D
    try: d['tweak'](b)
    except Exception: pass
    return {w for w in('Bob','Luna') if next(o for o in obs if o.name==w+'.body').hide_render}
def spans(ep):
    E=runpy.run_path(ep+'/edit_spec.py'); q={}
    for s in E['STORY']: q.setdefault(s[0],set()).update(range(s[1],s[1]+s[2]-4,4))
    p=E['PAY']; q.setdefault(p[0],set()).update(range(p[1],p[1]+p[2],6)); return {k:sorted(v) for k,v in q.items()}
IN=(.05,.95)      # what the push-in leaves, with a little air
def shot(ep,w,n,d,F):
    sc=re.search(r'w(\w+)\.blend',d['blend'])[1]; z=np.load(f'{w}/perf_{sc}.npz',allow_pickle=True); L=d.get('lock'); cam=d['cam']; hid=hidden(d); W={}
    C=[cam((L[0]+L[1])//2 if L else f,.5 if L else (f-1)/max(1,d['N']-1)) for f in F]
    if C[0] is None: return None
    for who in('Bob','Luna'):
        if who+'_pose' in z.files and who not in hid:
            N=[str(x).lower() for x in z[who+'_names']]; I=[i for i,x in enumerate(N) if x!='root']; A=z[who+'_pose']; W[who]=[A[min(len(A)-1,int(z['PRE'])+f-1)][I][:,:3,3] for f in F]
    return C,W
def rng(C,P,q=1,t=0):
    X=[prj(p,move(c,q,t) if (q,t)!=(1,0) else c) for c,p in zip(C,P)]; x=np.array([a for a,_ in X]); y=np.array([b for _,b in X]); return x,y
def solve(C,W):
    """(state, q, t): whole -> nothing to do; fix -> lens and shift; hand -> look at it"""
    R={w:rng(C,P) for w,P in W.items()}; here={w for w,(x,y) in R.items() if ((x>0)&(x<1)&(y>0)&(y<1)).mean()>.02}
    ok=lambda w,q,t:(lambda x:x.min()>=IN[0] and x.max()<=IN[1])(rng(C,W[w],q,t)[0]); out=lambda w,q,t:(lambda x:x.min()>.965 or x.max()<.035)(rng(C,W[w],q,t)[0])
    if all(ok(w,1,0) or out(w,1,0) for w in here): return 'whole',1,0
    T=[s*i*.01 for i in range(0,40) for s in((1,-1) if i else (1,))]
    for q in np.arange(1,.715,-.02):
        for t in T:
            if abs(t)<=(1-q)/2+.03 and all(ok(w,q,t) for w in here): return 'fix',round(float(q),2),round(t,2)
    sh={w:((R[w][0]>0)&(R[w][0]<1)).mean() for w in here}; main=max(sh,key=sh.get); rest=here-{main}; main=main if sh[main]>.35 else None; rest=here-{main}
    for q in np.r_[np.arange(1.0,.84,-.02),np.arange(1.02,1.2,.02)]:
        for t in T:
            if abs(t)<=.2 and (main is None or ok(main,q,t)) and all(out(w,q,t) for w in rest): return 'fix alone',round(float(q),2),round(t,2)
    for q in np.arange(.72,.62,-.01):
        for t in T:
            if abs(t)<=(1-q)/2+.08 and all(ok(w,q,t) for w in here): return 'fix wide',round(float(q),2),round(t,2)
    return 'hand',1,0
if __name__=='__main__':
    V=os.environ.get('MB_V2_WORK','.')+'/v4/'; fix='--fix' in sys.argv
    for e in [a for a in sys.argv[1:] if a[0]!='-']:
        ep=f'episodes_v2/episode-{e}'; SH=runpy.run_path(ep+'/shots.py')['SHOTS']; G={}; H=[]
        for n,F in spans(ep).items():
            try: q=shot(ep,V+f'ep{e}',n,SH[n],F)
            except Exception as x: H.append(f'{n} {x!r}'[:60]); continue
            if q is None or not q[1]: continue
            s,k,t=solve(*q)
            if s.startswith('fix'): G[n]=(k,t); s!='fix' and H.append(f'{n} {s[4:]}')
            elif s=='hand': H.append(n+' HAND '+' '.join(f'{w} {rng(q[0],P)[0].min():.2f}..{rng(q[0],P)[0].max():.2f}' for w,P in q[1].items()))
        print(e,G or 'whole',H or '',flush=True)
        if fix and G:
            open(ep+'/shots.py','a').write("\nimport sys; sys.path.insert(0,'pipeline/v4'); from framing import wide      # everybody whole in the picture (framing.py --fix)\nfor n_,a_ in dict("+','.join(f'{n}={a}' for n,a in G.items())+").items(): SHOTS[n_]['cam']=wide(SHOTS[n_]['cam'],*a_)\n")
