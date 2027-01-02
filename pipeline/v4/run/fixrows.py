# fixrows.py NNN.. : makes room for the recorded narration: longer shot window if the take has more frames, else an earlier start (sound cues keep their film frame)
import sys,re,runpy,subprocess,os
S='/tmp/claude-0/s/869988156575/scratchpad'; R='/home/user/Micro-build-/'; os.chdir(R); env=dict(os.environ,MB_V2_WORK=S,PYTHONPATH=S+'/lib')
for n in sys.argv[1:]:
    p=f'episodes_v2/episode-{n}/edit_spec.py'; note=[]
    for _ in range(9):
        o=subprocess.run(['.venv/bin/python','pipeline/v4/auto.py',f'episodes_v2/episode-{n}'],capture_output=True,text=True,env=env); l=((o.stdout+o.stderr).strip().split('\n') or ['?'])[-1]
        m=re.match(r'shot (\w+): needs (\d+) frames, has (\d+)',l)
        if not m: break
        k,a,b=m[1],int(m[2]),int(m[3]); E=runpy.run_path(p); SH=runpy.run_path(f'episodes_v2/episode-{n}/shots.py')['SHOTS']; N=SH[k]['N']; rows=[x[:3] for x in E['STORY']]+[E['PAY'][:3]]; c=[i for i,x in enumerate(rows) if x[0]==k and x[2]==b]
        if not c: note.append(f'no row for {l}'); break
        i=c[0]; s0=rows[i][1]; s1=min(s0,N-a+1)
        if s1<1: note.append(f'TAKE TOO SHORT {k}: needs {a} of {N}'); break
        t=open(p).read(); mx=max(a,min(N-s1+1,a+4)); pat=f"('{k}',{s0},{b},"; assert pat in t,(n,pat); j=t.index(pat) if i<len(rows)-1 else t.rindex(pat); t=t[:j]+f"('{k}',{s1},{mx},"+t[j+len(pat):]
        if s1<s0:
            FX=[list(q) for q in E['FX']]; h=False
            for q in FX:
                if q[1]==i: q[2]=round(q[2]+(s0-s1)/30,3); h=True
            if h: w=t.index('FX=['); t=t[:w]+'FX='+repr([tuple(q) for q in FX])+'\n'
            note.append(f'{k} row {i}: start {s0}->{s1} ({a} frames)')
        open(p,'w').write(t)
    print(n,l[:60],'|','; '.join(note),flush=True)
