"""edge.py NNN.. : follows both heads through every frame of every used shot and reports where the picture's edge cuts one. Needs epNNN/list.txt or list.hold (shot|from|to). A person taken out of a shot (tweak=no(..)) is skipped."""
import sys,os,math,runpy,numpy as np
W=os.environ['MB_V2_WORK']+'/v4/'; PRE=40; HR=.155; OFF=.09; BODY=os.environ.get('BODY')
if BODY: HR,OFF=.27,-.33      # second pass: shoulders and back (Ep 87)
#     # radius that holds head, face and hat (measured on Ep 73)
def fill(A,T):      # same as scene.py
    n=len(A)
    if n>=T: return A[:T]
    i=np.arange(T+24); v=np.abs((i+n-1)%(2*n-2)-(n-1)).astype(float); k=np.exp(-.5*(np.arange(-12,13)/4.5)**2); k/=k.sum(); w=np.convolve(np.pad(v,(12,0),mode='reflect',reflect_type='odd'),k,'valid')[:T]; w[:n-14]=np.arange(n-14); w=np.clip(w,0,n-1); j=np.minimum(w.astype(int),n-2); q=(w-j).reshape(-1,1); return A[j]*(1-q)+A[j+1]*q
PF={}
def head(nm,tk,mv,o,N):
    if tk not in PF: d,k=tk.split(':'); PF[tk]=np.load(W+f'{d}/perf_{k}.npz',allow_pickle=True)
    q=PF[tk]; nn=list(q[nm+'_names']); P=q[nm+'_pose'][o:]; T=N+PRE; M=P[:,nn.index('head')].astype(float); h=fill(M[:,:3,3],T); c=fill(P[:,nn.index('pelvis'),:3,3].astype(float),T)[PRE]; c[2]=0; a=math.radians(mv[3]); R=np.array([[math.cos(a),-math.sin(a),0],[math.sin(a),math.cos(a),0],[0,0,1]]); return ((h-c)@R.T+np.array(mv[:3]))[PRE:]+np.array([0,0,OFF])
bad=0
for n in sys.argv[1:]:
    e=f'episodes_v2/episode-{n}/'; f=next((W+f'ep{n}/{x}' for x in('list.txt','list.hold') if os.path.exists(W+f'ep{n}/{x}')),None)
    if not f: print(n,'no list'); continue
    st=runpy.run_path(e+'stage.py'); sh=runpy.run_path(e+'shots.py')['SHOTS']; src=open(e+'shots.py').read(); C=next(iter(st['SHOTS'].values())); N=C['N']; H={k:head(k,v[0],v[1],v[2],N) for k,v in C.get('cast',{}).items()}; use={}
    for x in open(f).read().strip().split(';'):
        s,a,b=x.split('|')[:3]; use.setdefault(s,set()).update(range(int(a),min(int(b),N)+1))
    for s,F in sorted(use.items()):
        hid=set()
        class O:
            def __init__(o,nm): o.name=nm; o.hide_render=False
        class B: pass
        tw=sh[s].get('tweak')
        if tw and tw.__closure__:
            for c in tw.__closure__:
                v=c.cell_contents
                for w in ((v,) if isinstance(v,str) else v if isinstance(v,(tuple,list)) else ()): hid.add(w)
        for nm,h in H.items():
            if any(nm.startswith(w) for w in hid if w): continue
            L=[]
            for f_ in sorted(F):
                loc,at,lens=sh[s]['cam'](f_,(f_-1)/(sh[s]['N']-1))[:3]; loc=np.array(loc,float); z=np.array(at,float)-loc; z/=np.linalg.norm(z); x=np.cross(z,[0,0,1]); x/=np.linalg.norm(x); y=np.cross(x,z); p=h[min(f_-1,len(h)-1)]-loc; d=p@z; k=lens/36*1440/d
                if d<=0: continue
                X=405+k*(p@x); Y=720-k*(p@y); r=HR*k; L.append((f_,(X-r)/810,(X+r)/810,(Y-r)/1440,(Y+r)/1440))
            cut=[q for q in L if (q[1]<-.004 and q[2]>.0) or (q[2]>1.004 and q[1]<1) and q[3]<1]
            low=[q for q in L if q[2]>0 and q[1]<1 and q[3]<1 and q[4]>1]
            if cut or low:
                bad+=1; w=min(cut or low,key=lambda q:min(q[1],1-q[2])); print(n,s,nm,'cut in',len(cut) or len(low),'of',len(L),'frames, worst',w[0],'head x',round(w[1],3),round(w[2],3),'below' if low and not cut else '')
print('body problems' if BODY else 'problems',bad,flush=True)
if not BODY: import subprocess; subprocess.run([sys.executable]+sys.argv,env=dict(os.environ,BODY='1'))
