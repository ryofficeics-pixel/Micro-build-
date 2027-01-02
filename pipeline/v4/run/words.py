import json,runpy,sys,numpy as np
# when is each spoken line heard (scene frames), and every sound's scene frame: to compare with the events
S='/tmp/claude-0/s/869988156575/scratchpad/v4/'
for n in map(int,sys.argv[1:]):
    d=json.load(open(f'{S}ep{n:03d}/ep.json')); t=0; st=[]
    for q in d['shots']: st.append((t,q)); t+=q[4]/30
    P=runpy.run_path(f'episodes_v2/episode-{n:03d}/edit_spec.py'); sh=[(x[0],x[1]) for x in P['STORY']]+[P['PAY'][:2]]; print('==',n,round(t,1),'s')
    for a,l,_ in d['vo']:
        q=[(t0,q) for t0,q in st if t0<=a+.01][-1]
        if q[1][0]=='r': print('  ',q[1][2],f'{q[1][3]}-{q[1][3]+q[1][4]-1}','words',round(q[1][3]+(a-q[0])*30),'-',round(q[1][3]+q[1][4]-15),l)
    print('    fx',[f"{x[0]} {sh[x[1]][0]}@{round(sh[x[1]][1]+x[2]*30)}" for x in P['FX']])
