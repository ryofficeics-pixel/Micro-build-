"""longer.py N : turns the first (31-33 s) edit of Ep N into the 37 s+ one: extra close-up W after shot C, extra "try it at home" section at the end of the explainer.
Reads ep.short.json (first run: copy of ep.json), writes ep.json. Frames come from fn/ (straightened neck)."""
import sys,json,os,shutil,numpy as np; W=os.environ['MB_V2_WORK']+'/v4/'
# W shot: first frame, count, take with the footsteps, who | line, captions | explainer: section start, length | line, captions
E={1:(10,90,'v3/perf_C','Bob,Luna',("Both of them, and it barely bends.",["BOTH OF THEM,","*AND IT BARELY BENDS."]),17.0,20.6,("Try it. Fold a page like a fan, and stand a cup on it.",["*TRY IT.","FOLD A PAGE","LIKE A FAN,","AND STAND A CUP ON IT."])),
2:(5,102,'v3/perf_C','Bob,Luna',("Look. The wire dents the water, but never breaks through.",["LOOK.","THE WIRE DENTS","THE WATER,","*BUT NEVER BREAKS THROUGH."]),17.9,21.3,("Try it. Lay a paper clip flat on water, and it floats.",["*TRY IT.","LAY A PAPER CLIP","FLAT ON WATER,","*AND IT FLOATS."])),
3:(100,90,'v4/ep003/perf_P','Bob',("Every step out gives him more lift.",["EVERY STEP OUT","*GIVES HIM MORE LIFT."]),16.9,20.4,("Try it. Lift a heavy book with a ruler, over a pencil.",["*TRY IT.","LIFT A HEAVY BOOK","WITH A RULER,","OVER A PENCIL."])),
4:(80,90,None,'',("Look at the shell. Not even a crack.",["LOOK AT THE SHELL.","*NOT EVEN A CRACK."]),18.9,22.5,("Try it. Squeeze an egg end to end, over the sink.",["*TRY IT.","SQUEEZE AN EGG","END TO END,","OVER THE SINK."])),
5:(1,90,None,'',("Nobody is sucking. So what's lifting it?",["NOBODY IS SUCKING.","*SO WHAT'S LIFTING IT?"]),18.25,22.9,("Try it. Cap a full straw with your finger. The juice stays in.",["*TRY IT.","CAP A FULL STRAW","WITH YOUR FINGER.","*THE JUICE STAYS IN."])),
6:(1,90,None,'',("Two builders on board, and it still floats.",["TWO BUILDERS","ON BOARD,","*AND IT STILL FLOATS."]),15.45,20.5,("Try it. Mark the water, then let the ice melt. The level won't move.",["*TRY IT.","MARK THE WATER,","THEN LET THE ICE MELT.","*THE LEVEL WON'T MOVE."])),
7:(20,96,'v4/ep007/perf_R','Bob',("Now one small push keeps it moving.",["NOW ONE SMALL PUSH","*KEEPS IT MOVING."]),19.05,22.4,("Try it. Put two round pencils under a heavy book.",["*TRY IT.","PUT TWO ROUND PENCILS","UNDER A HEAVY BOOK."]))}
n=int(sys.argv[1]); a,cnt,perf,who,wl,t0,dl,tl=E[n]; D=W+f'ep{n:03d}/'
if not os.path.exists(D+'ep.short.json'): shutil.copy(D+'ep.json',D+'ep.short.json')
J=json.load(open(D+'ep.short.json')); ix=json.load(open(D+'vo/index.json')); sh=J['shots']; di=next(i for i,s in enumerate(sh) if s[0]=='diagram'); td=sum(s[4] for s in sh[:di])/30; ty=td+sh[di][4]/30; w=cnt/30; e='episodes_v2/episode-%03d/'%n+('v4/' if n==1 else '')
off=J['vo'][-1][0]-ty; dl=max(dl,round(t0+.1+ix[tl[0]][1]+.35-min(off,0),2)); dl=round(dl*30)/30
import re; h=open(e+'diagram.html').read(); open(e+'diagram.html','w').write(re.sub(r'const DUR=[\d.]+',f'const DUR={dl:.4f}',h,count=1)); ext=round(dl*30)/30-sh[di][4]/30; ls=J['vo'][-1][0]
mv=lambda t,last=False: t if t<td-.02 else t+w+(ext if (t>=ty-.02 or last) else 0)
vo=[[mv(t,i==len(J['vo'])-1),x,c] for i,(t,x,c) in enumerate(J['vo'])]; cap=lambda q:[[c.lstrip('*'),int(c[0]=='*')] for c in q]
prev=max(t+ix[x][1] for t,x,_ in J['vo'] if t<td); vo+=[[max(td+.2,prev+.15),wl[0],cap(wl[1])],[td+w+t0+.1,tl[0],cap(tl[1])]]; vo.sort(key=lambda q:q[0])
for p,q in zip(vo,vo[1:]):
    if p[0]+ix[p[1]][1]>q[0]-.05: print(f'TIGHT: "{p[1]}" ends {p[0]+ix[p[1]][1]:.2f}, next starts {q[0]:.2f}')
steps=[[mv(s[0]),*s[1:]] for s in J.get('steps',[])]
if perf:
    if 'v3/' in perf: c0=sum(s[4] for s in sh[:di-1])/30; steps+=[[round(td+s[0]-c0-(a-1)/30,3),*s[1:]] for s in J['steps'] if c0+(a-1)/30<=s[0]<c0+(a-1+cnt)/30]      # same walk as shot C
    P=np.load(os.environ['MB_V2_WORK']+f'/{perf}.npz',allow_pickle=True)
    for h in who.split(','):
        if h+'_con' in P.files:
            for s in(0,1): on=P[h+'_con'][:,s]>.6; steps+=[[round(td+(f+1-a)/30,3),.40,.15*(1 if s else -1)] for f in np.where(on[1:]&~on[:-1])[0]+1 if a<=f+1<a+cnt]
fx=[[k,mv(t),o] for k,t,o in J['fx']]+[['whoosh',td+.0,{}],['whoosh',td+w+t0,dict(d=.6,g=.8)],['pop',td+w+t0+1.6,{}]]; shots=[[s[0],s[1] if s[0]=='diagram' else 'fn',*s[2:]] for s in sh]; shots[di][3:]=[1,round(dl*30)]; shots.insert(di,['r','fn','W',a,cnt])
import runpy; ZF={p:list(q.get('zoom',(1.,1.07,.5,.45))) for p,q in runpy.run_path('episodes_v2/episode-%03d/shots.py'%n)['SHOTS'].items() if q.get('lock')}; shots=[s+[ZF[s[2]]] if s[2] in ZF and s[0]!='diagram' else s for s in shots]
J.update(shots=shots,vo=[[round(t,3),x,c] for t,x,c in vo],steps=sorted(steps),fx=sorted(fx,key=lambda q:q[1]),dur=round(sum(s[4] for s in shots)/30,3))
json.dump(J,open(D+'ep.json','w'),indent=1,ensure_ascii=False); json.dump(J,open(e+'ep.json','w'),indent=1,ensure_ascii=False)
st=sum(s[4] for s in shots if s[0]!='diagram')/30; print(f'Ep {n}: {J["dur"]} s = {st:.1f} s animation + {J["dur"]-st:.1f} s explainer'); [print(f'  {t:6.2f}-{t+ix[x][1]:5.2f} {x}') for t,x,_ in vo]
