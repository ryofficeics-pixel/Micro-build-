"""auto.py episode_dir : lays the whole episode out from the recorded line lengths -> ep.json (work + episode folder) and secs.js (section times for diagram.html).
edit_spec.py: STORY=[(shot, first frame, most frames, [(text,[captions])..], feet or None)], EXPL=[(text,[captions])..] one drawing section per line, PAY=(shot,first,most,text,[captions]),
CHORDS, FX=[(kind, 'A0' or a number, seconds after it starts, opts)]; the number is an explainer section up to Ep 43 and a story shot from Ep 44 on. feet='ep007:R/Bob' adds footsteps from a solved take. Caption with a leading * is highlighted.
Keeps the hard rules: animation >=17 s, explainer >=20 s."""
import sys,os,json,runpy,math,numpy as np
W=os.environ['MB_V2_WORK']+'/'; epd=sys.argv[-1].rstrip('/'); n=epd[-3:]; ED=W+f'v4/ep{n}/'; P=runpy.run_path(epd+'/edit_spec.py'); SH=runpy.run_path(epd+'/shots.py')['SHOTS']; ix=json.load(open(ED+'vo/index.json')); ln=lambda s:ix[s][1]; cap=lambda q:[[c.lstrip('*'),int(c[0]=='*')] for c in q]
G1,LEAD,TAIL=.28,.18,.24; S=[]
for i,(p,a,mx,ls,ft) in enumerate(P['STORY']): need=math.ceil((LEAD+sum(ln(x) for x,_ in ls)+G1*(len(ls)-1)+TAIL)*30) if ls else 45; S.append([p,a,mx,ls,ft,max(45,need)])
p,a,mx,x,c=P['PAY']; S.append([p,a,mx,[(x,c)],None,max(60,math.ceil((LEAD+ln(x)+.75)*30))])
for q in S:      # never past the end of the scene
    c=SH[q[0]]; q[2]=min(q[2],min(c['N'],(c.get('lock') or(1,c['N']))[1])-q[1]+1)
    if q[5]>q[2]: sys.exit(f'shot {q[0]}: needs {q[5]} frames, has {q[2]}')
short=P.get('MIN',516)-sum(q[5] for q in S)
while short>0:      # stretch the shots that have frames left
    r=[q for q in S if q[5]<q[2]]
    if not r: sys.exit(f'animation {short} frames too short')
    for q in r:
        if short>0: q[5]+=1; short-=1
EX=P['EXPL']; tot=sum(ln(x) for x,_ in EX); g=max(P.get('GAP',.38),(20.4-tot)/len(EX)); T=[];t=.15
for x,_ in EX: T.append(round(t-.15,3)); t+=ln(x)+g
DN=math.ceil(t*30); DUR=DN/30; js=f'const T={json.dumps(T)},DUR={DUR:.4f};\n'; open(epd+'/secs.js','w').write(js)
shots=[];vo=[];fx=[];steps=[];st={};BEAT=[];t=0.
def foot(ft,a,cnt,t):
    k,who=ft.split('/'); d,q=k.split(':'); D=np.load(W+('v3/' if d=='v3' else f'v4/{d}/')+f'perf_{q}.npz',allow_pickle=True)
    for w in who.split(','):
        for s in(0,1): on=D[w+'_con'][:,s]>.6; steps.extend([round(t+(f+1-a)/30,3),.42,.15*(1 if s else -1)] for f in np.where(on[1:]&~on[:-1])[0]+1 if a<=f+1<a+cnt)
def shot(q):
    global t
    p,a,mx,ls,ft,cnt=q; z=SH[p].get(f'zoom{sum(s[2]==p for s in shots)}',SH[p].get('zoom',(1.,1.07,.5,.45))) if SH[p].get('lock') else None; assert a+cnt-1<=SH[p]['N'],(p,a,cnt); lk=SH[p].get('lock'); assert not lk or(lk[0]<=a and a+cnt-1<=lk[1]),(p,a,cnt,lk); shots.append(['r','fn',p,a,cnt]+([list(z)] if z else [])); st.setdefault(p+str(sum(s[2]==p for s in shots)-1),t); BEAT.append((t,cnt/30))
    if t: fx.append(['whoosh',round(t,3),{}])
    slack=cnt/30-LEAD-TAIL-sum(ln(x) for x,_ in ls)-G1*max(0,len(ls)-1); u=t+LEAD+(min(.35,slack*.25) if t else 0); gp=G1+(min(.5,slack*.5/(len(ls)-1)) if len(ls)>1 else 0)
    for x,c in ls: vo.append([round(u,3),x,cap(c)]); u+=ln(x)+gp
    if ft: foot(ft,a,cnt,t)
    t+=cnt/30
for q in S[:-1]: shot(q)
td=t; shots.append(['diagram','diag','D',1,DN]); fx.append(['whoosh',round(t,3),{}])
for i,((x,c),a) in enumerate(zip(EX,T)):
    vo.append([round(td+a+.15,3),x,cap(c)]); st[str(i)]=td+a
    if i: fx.append(['whoosh',round(td+a,3),dict(d=.6,g=.8)])
t+=DUR; shot(S[-1])
# a plain number: Eps 1-43 explainer section, from Ep 44 on the story shot (0 = first; the number after the last one = closing shot). A sound that would start after its shot has ended is left out
FX=list(P.get('FX',[])); ST,PY=P['STORY'],P['PAY']; NEW=int(n)>=44 or 'GAP' in P      # remakes count like Ep 44 on
if NEW and not any(f[1]==len(ST) for f in FX):      # the closing shot replays an action from the story: give it that action's sound too, a little softer
    seen=set()
    for k,w,dt,o in list(FX):
        if isinstance(w,int) and w<len(ST) and ST[w][0]==PY[0]:
            f=round(ST[w][1]+dt*30)
            if PY[1]<=f<=PY[2] and (k,f) not in seen: seen.add((k,f)); FX.append((k,len(ST),(f-PY[1])/30,{**o,'g':round(.8*o.get('g',1.),3)}))
for k,w,dt,o in FX:
    if isinstance(w,int) and NEW:
        t0,len_=BEAT[w]
        if dt<len_-.05: fx.append([k,round(t0+dt,3),o])
        else: print('sound left out: shot',w,'is only',round(len_,2),'s long,',k,'at',round(dt,2))
    else: fx.append([k,round(st[str(w)]+dt,3),o])
J=dict(dur=round(sum(s[4] for s in shots)/30,3),out=f'MICRO_BUILD_EP{n}.mp4',shots=shots,chords=P['CHORDS'],vo=vo,steps=sorted(steps),fx=sorted(fx,key=lambda q:q[1]),capy=P.get('CAPY',{}))
for f in(ED+'ep.json',): json.dump(J,open(f,'w'),indent=1,ensure_ascii=False)
print(f'Ep {n}: {J["dur"]} s = {(J["dur"]-DUR):.1f} s animation + {DUR:.1f} s explainer | render list:',';'.join(f'{s[2]}|{s[3]}|{s[3]+s[4]-1}|{16 if s[2]=="B" else 10}' for s in shots if s[0]=='r'))
