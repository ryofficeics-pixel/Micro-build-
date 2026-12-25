#!/bin/bash
# retake.sh NNN.. : lines whose pitch sits away from the narrator's usual range get 4 more takes; the closest one (225 Hz) wins. The old take is kept as .first.wav
cd /home/user/Micro-build-; S=/tmp/claude-0/s/869988156575/scratchpad; export PYTHONPATH=$S/lib OMP_NUM_THREADS=1
cat > $S/v4/rt.py <<'P'
import sys,json,os,shutil,runpy,numpy as np
S='/tmp/claude-0/s/869988156575/scratchpad/v4/'; exec(open(S+'vcheck.py').read().split('for lab')[0])
P=lambda p:float(np.median(f0(*rd(p)))); mode=sys.argv[1]; J=S+'retake.json'
if mode=='find':
    out=[]
    for n in sys.argv[2:]:
        q=runpy.run_path(f'episodes_v2/episode-{n}/edit_spec.py'); L=[x for s in q['STORY'] for x,_ in s[3]]+[x for x,_ in q['EXPL']]+[q['PAY'][3]]
        for t in L:
            r=S+f'ep{n}/vo/'+''.join(c if c.isalnum() else '_' for c in t.lower())[:60]+'.raw.wav'
            if os.path.exists(r) and not 172<=P(r)<=290: out+=[[t,r[:-8]+f'.take{k}.wav'] for k in range(4)]
    json.dump(out,open(J,'w')); print(len(out)//4,'lines to retake')
else:
    G={}
    for t,o in json.load(open(J)): G.setdefault(o.rsplit('.take',1)[0],[]).append(o)
    for b,T in G.items():
        r=b+'.raw.wav'; old=P(r); c=[(abs(P(o)-225),P(o),o) for o in T if os.path.exists(o)]; e=min(c)
        if e[0]<abs(old-225): shutil.copy(r,b+'.first.wav'); shutil.copy(e[2],r)
        print(b.split('/')[-1][:40],round(old),'->',round(P(r)),'takes',[round(x[1]) for x in c]); [os.remove(o) for o in T if os.path.exists(o)]
P
.venv/bin/python $S/v4/rt.py find $*; .venv-tts/bin/python -u -W ignore pipeline/v4/vobatch.py $S/v4/retake.json 8 4 2>&1 | grep -E "^batch|RETRY|Error"; .venv/bin/python $S/v4/rt.py pick
