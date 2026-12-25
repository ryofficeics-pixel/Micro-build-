import runpy,json,sys; S='/tmp/claude-0/s/869988156575/scratchpad/v4/'; out=[]      # every line still to record, in render order
import os
for n in sys.argv[1:]:
    q=runpy.run_path(f'episodes_v2/episode-{n}/edit_spec.py'); L=[x for s in q['STORY'] for x,_ in s[3]]+[x for x,_ in q['EXPL']]+[q['PAY'][3]]
    for t in L:
        r=S+f'ep{n}/vo/'+''.join(c if c.isalnum() else '_' for c in t.lower())[:60]+'.raw.wav'
        if not os.path.exists(r) and [t,r] not in out: out.append([t,r])
json.dump(out,open(S+'lines.json','w')); print(len(out),'lines')
