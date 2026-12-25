"""frame.py NNN "A=6.9@.3,-.1,2.3 W=6.6" : moves the still cameras of an episode along their view line until WIDTH units fit across the picture at the target (optional new target)"""
import re,sys,math
n=sys.argv[1]; p=f'episodes_v2/episode-{n}/shots.py'; t=open(p).read(); num=r'(-?[\d.]+)'
for q in sys.argv[2].split():
    k,v=q.split('='); w,_,at=v.partition('@'); w=float(w); r=re.compile(rf"(\b{k}=dict\(k,(?:[^\n]*?)cam=lambda f,u:\(\()"+num+','+num+','+num+r"\),\("+num+','+num+','+num+r"\),"+num); m=r.search(t); assert m,(n,k); lo=[float(m[i]) for i in(2,3,4)]; a=[float(m[i]) for i in(5,6,7)]; lens=float(m[8]); b=[float(x) for x in at.split(',')] if at else a; d=[x-y for x,y in zip(lo,a)]; L=math.hypot(*d); s=w*lens/20.25/L; lo=[y+x*s for x,y in zip(d,b)]
    f=lambda c:','.join(f'{x:.2f}' for x in c); t=t[:m.start()]+m[1]+f(lo)+'),('+f(b)+'),'+m[8]+t[m.end():]; print(n,k,'was',round(L*20.25/lens,1),'wide, now',w)
open(p,'w').write(t)
