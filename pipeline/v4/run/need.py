import json,runpy,sys,math,os
W=os.environ.get('MB_V2_WORK','/tmp/claude-0/s/869988156575/scratchpad')+'/v4/'
for n in sys.argv[1:]:
    P=runpy.run_path(f'episodes_v2/episode-{n}/edit_spec.py'); SH=runpy.run_path(f'episodes_v2/episode-{n}/shots.py')['SHOTS']; ix=json.load(open(W+f'ep{n}/vo/index.json')); ln=lambda x:(ix[x][1] if isinstance(ix[x],list) else ix[x])
    q=P['PAY']; r=[(s,a,mx,ls,.7+.28*(len(ls)-1)) for s,a,mx,ls,_ in P['STORY']]+[(q[0],q[1],q[2],[(q[3],0)],1.03)]
    for s,a,mx,ls,e in r:
        c=SH[s]; mx=min(mx,min(c['N'],(c.get('lock') or(1,c['N']))[1])-a+1)
        try: k=math.ceil((sum(ln(x) for x,_ in ls)+e)*30)
        except KeyError as x: k=f'? {x}'
        print(n,s,'from',a,'needs',k,'has',mx,'scene',SH[s]['N'],SH[s].get('lock'),SH[s].get('blend')[-8:-6],'' if isinstance(k,int) and k<=mx else '<<<')
