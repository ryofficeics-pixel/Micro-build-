"""edit.py episode_dir : episode's short edit spec (edit_spec.py) -> ep.json for finish.py, in the work folder and the episode folder.
spec: SHOTS=[(prefix,first,count[,take,who])] in order ('D' = explainer), VO=[(t,text,[captions, '*' = highlighted])], FX=[(kind,t,opts)], CHORDS, optional STEP (sound kind) and DUR.
Footstep times come from the solved foot contacts of the take; a narration line may not run into the next one."""
import sys,os,json,runpy,numpy as np
epd=sys.argv[-1].rstrip('/'); n=epd[-3:]; ED=os.environ['MB_V2_WORK']+f'/v4/ep{n}/'; P=runpy.run_path(epd+'/edit_spec.py'); SH=runpy.run_path(epd+'/shots.py')['SHOTS']; ZF={p:q.get('zoom',(1.,1.07,.5,.45)) for p,q in SH.items() if q.get('lock')}; idx=json.load(open(ED+'vo/index.json')); shots=[];steps=[];t=0.;cuts=[]
for sh in P['SHOTS']:
    p,first,cnt=sh[:3]; shots.append(['diagram' if p=='D' else 'r','diag' if p=='D' else P.get('DIR','fr'),p,first,cnt]+([list(ZF[p])] if p in ZF and p!='D' else []))
    if len(sh)>3:
        D=np.load(ED+f'perf_{sh[3]}.npz',allow_pickle=True)
        for w in sh[4].split(','):
            for s in(0,1):
                on=D[w+'_con'][:,s]>.6; steps+=[[round(t+(f+1-first)/30,3),.42,.15*(1 if s else -1)] for f in np.where(on[1:]&~on[:-1])[0]+1 if first<=f+1<first+cnt]
    t+=cnt/30; cuts.append(round(t,3))
vo=[]
for i,(a,s,c) in enumerate(P['VO']):
    e=a+idx[s][1]; nx=P['VO'][i+1][0] if i+1<len(P['VO']) else t
    if e>nx-.05: sys.exit(f'line {i+1} ends {e:.2f}, next starts {nx:.2f}')
    vo.append([a,s,[[q.lstrip('*'),int(q[0]=='*')] for q in c]]); print(f'{a:6.2f}-{e:5.2f}  {s}')
fx=[['whoosh',q,{}] for q in cuts[:-1]]+[[k,a,o] for k,a,o in P['FX']]
ep=dict(dur=round(t,3),out=f'MICRO_BUILD_EP{n}.mp4',shots=shots,chords=P['CHORDS'],vo=vo,steps=sorted(steps),fx=fx); print('cuts',cuts,'steps',len(steps))
for f in(ED+'ep.json',epd+'/ep.json'): json.dump(ep,open(f,'w'),indent=1,ensure_ascii=False)
