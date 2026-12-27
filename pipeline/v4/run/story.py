import runpy,sys,json,math,os
W='/tmp/claude-0/s/869988156575/scratchpad/v4/'      # shot table: frames wanted, cap, what the scene still has
for n in sys.argv[1:]:
    P=runpy.run_path(f'episodes_v2/episode-{n}/edit_spec.py'); SH=runpy.run_path(f'episodes_v2/episode-{n}/shots.py')['SHOTS']; ix=json.load(open(W+f'ep{n}/vo/index.json')); ln=lambda x:(ix[x][1] if isinstance(ix[x],list) else ix[x])
    q=P['PAY']; print('==',n)
    for i,(s,a,mx,ls,e) in enumerate([(x[0],x[1],x[2],x[3],.7+.28*(len(x[3])-1)) for x in P['STORY']]+[(q[0],q[1],q[2],[(q[3],0)],1.03)]):
        N=min(SH[s]['N'],(SH[s].get('lock') or(1,SH[s]['N']))[1]); k=math.ceil((sum(ln(x) for x,_ in ls)+e)*30)
        print(f'{i} {s} {a}-{a+mx-1} room {N-a+1} needs {k}', '<<<' if k>mx else '', '| '+' / '.join(x for x,_ in ls))
